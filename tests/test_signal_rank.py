"""Offline ranking checks. Only synthetic journal rows."""
import csv
import datetime as dt
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine import signal_rank as rank  # noqa: E402

NOW = dt.datetime(2026, 12, 18, 12)
MS = int(NOW.replace(tzinfo=dt.timezone.utc).timestamp() * 1000)
SIGNAL = rank.Signal("LIVE", "Breakout", "1.0", "4h", "BTC", "LONG", NOW)


def prior(i, value=1, **kwargs):
    start = NOW - dt.timedelta(hours=i)
    return rank.Outcome(replace(SIGNAL, minute=start, **kwargs), start + dt.timedelta(minutes=30), value)


class Ranking(unittest.TestCase):
    def test_no_leakage_across_stage_strategy_version_time_or_unfinished_outcomes(self):
        rows = [prior(1), prior(2), prior(3), prior(4)]
        other = [prior(5, stage="PAPER"), prior(6, stage="TEST"), prior(7, strategy="Other"),
                 prior(8, version="2.0"), prior(9, tf="1h"), prior(24 * 181),
                 replace(prior(10), closed=NOW), replace(prior(11), closed=NOW + dt.timedelta(minutes=1))]
        self.assertEqual(rank._estimate(SIGNAL, rows + other), rank.Estimate(4))
        self.assertIsNotNone(rank._estimate(SIGNAL, rows + [prior(5)]).score)

    def test_weights_clipping_and_negative_outcomes(self):
        group = [prior(i, -1) for i in range(1, 6)]
        score = rank._estimate(SIGNAL, group)
        self.assertLess(score.score, 0)
        self.assertGreater(score.score, -1)
        self.assertEqual(score.baseline, -1)
        self.assertAlmostEqual(rank._estimate(SIGNAL, group + [prior(1, -1)] * 30).score, score.score)
        self.assertEqual(rank._estimate(SIGNAL, group + [prior(6, 100)]),
                         rank._estimate(SIGNAL, group + [prior(6, 3)]))
        self.assertIsNone(rank._estimate(SIGNAL, [prior(1)] * 50).score)

    def test_coin_and_side_affect_order_without_changing_history(self):
        group = [prior(i) for i in range(1, 6)] + [prior(i, -1, coin="ETH", side="SHORT") for i in range(6, 11)]
        score = lambda **kw: rank._estimate(replace(SIGNAL, **kw), group).score
        self.assertGreater(score(), score(coin="ETH"))
        self.assertGreater(score(), score(side="SHORT"))
        self.assertGreater(score(), score(coin="XRP"))


class JournalReplay(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "my_trades.csv"

    def event(self, aid, minutes, event="alert", result=None, coin="BTC", strategy="A&B", stage="LIVE"):
        with self.path.open("a", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rank.journal.COLS)
            if not f.tell():
                writer.writeheader()
            writer.writerow(dict(time_utc=(NOW - dt.timedelta(minutes=minutes)).strftime("%Y-%m-%d %H:%M"),
                                 alert_id=aid, event=event, label=stage, coin=coin, side="LONG",
                                 strategy=strategy, version="1.0", tf="4h", result_r=result))

    def test_duplicate_bad_or_unfilled_plans_and_real_results_ignored(self):
        self.event("a", 40)
        for event in ("plan no5m", "your result", "stop", "plan not filled", "plan"):
            self.event("a", 35, event, 2)
        self.event("b", 30)
        self.event("b", 28, "plan", "NaN")
        self.event("b", 33, "plan", 4)
        self.event("c", 25)
        self.event("c", 20, "plan", -1)
        self.event("c", 15, "plan", 5)
        h = rank.read_history(self.path)
        self.assertIn("0/1 finished plans", rank.report(h, "check", MS))
        self.assertEqual(h["c"].outcome.result, -1)
        self.assertIn("Learning · 1/5", rank.alert_note(h, dict(label="LIVE", strategy="A&B", version="1.0",
                                                               tf="4h", coin="BTC", d=1, sent_ms=MS)))

    def test_replay_excludes_late_appends_and_sorts_scored_signals(self):
        for i in range(5):
            self.event(str(i), 100 + i * 10)
            if i != 4:
                self.event(str(i), 95 + i * 10, "plan", 1)
        self.event("early", 65)
        self.event("4", 95, "plan", 1)  # old close time appended after early alert
        self.event("a", 60, coin="ETH")
        self.event("b", 60, coin="BTC")
        self.event("a", 40, "plan", -1)
        self.event("b", 40, "plan", 1)
        self.event("early", 35, "plan", 2)
        before = self.path.read_bytes()
        h = rank.read_history(self.path)
        msg = rank.report(h, "", MS)
        self.assertLess(msg.index("11:00 · BTC"), msg.index("11:00 · ETH"))
        self.assertIn("A&amp;B", msg)
        self.assertIn("11:00 · BTC LONG 4h A&amp;B@1.0\n+0.60R", msg)
        check = rank.report(h, "check", MS)
        self.assertIn("LIVE · 2/8 finished plans scored", check)
        self.assertIn("1/1 same-minute pairs ordered correctly", check)
        self.assertEqual(self.path.read_bytes(), before)

    def test_command_length_and_no_history(self):
        self.assertIn("LIVE · 0", rank.report(rank.read_history(self.path), "", MS))
        self.assertIn("Use /rank", rank.report({}, "buy", MS))
        for stage in rank.STAGES:
            for i in range(6):
                self.event(stage + str(i), i, stage=stage, strategy="&" * 300)
        text = rank.report(rank.read_history(self.path), "", MS)
        self.assertLess(len(text), 4000)
        self.assertEqual(text.count("5 most recent"), 3)
