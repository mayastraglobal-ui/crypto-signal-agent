"""Priority 12. Isolated simulations, prospective comparisons and Telegram access."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import live_watcher as lw
import scanner as sc
from engine import challengers as ch

START = "2026-11-01 00:00"
NOW = "2026-12-01 00:00"
MS = int(pd.Timestamp(NOW, tz="UTC").timestamp() * 1000)
A, B = "A@1.0|1h", "B@1.0|1h"
CARDS = {"A@1.0": dict(timeframes=["1h"]), "B@1.0": dict(timeframes=["1h"], variant_of="A@1.0")}
HISTORY = dict(last_checked_utc=NOW, trades=100, avg_r=.2, test_avg_r=.2, stress_avg_r=.1, max_dd_r=5)
CELLS = {A: dict(HISTORY, status=ch.LIVE), B: dict(HISTORY, status=ch.PAPER, avg_r=.4, test_avg_r=.3,
                                                   stress_avg_r=.25, max_dd_r=4)}


def row(day, who="B", **kw):
    t = pd.Timestamp(START) + pd.Timedelta(days=day)
    return dict(dict(id=f"{who}-{day}", strategy=who, version="1.0", tf="1h", coin="BTC", direction="LONG",
                     stage=ch.SHADOW if who == "A" else ch.PAPER, status="TP1", state="CLOSED",
                     regime_at_entry="WEAK_BULL", signal_time_utc=str(t)[:16], fees_r=.1,
                     closed_time_utc=str(t + pd.Timedelta(hours=1))[:16], result_r=.2 if who == "A" else .5), **kw)


def batches(n=20):
    return [row(i + 1, "A") for i in range(n)], [row(i + 1) for i in range(n)]


def report(a, b, old=None, **kw):
    if old is None:
        old = ch.build(START, CARDS, CELLS, None, None)
    return ch.build(NOW, CARDS, CELLS, pd.DataFrame(b), pd.DataFrame(a), old, **kw)


def pair(*args, **kw):
    return report(*args, **kw)["pairs"][0]


class Comparison(unittest.TestCase):
    def test_version_timeframe_stage_and_twin(self):
        for change in [dict(variant_of="A@1.1"), dict(timeframes=["4h"]), dict(twin_of="X"),
                       dict(variant_of=None, parent="result: A@1.0 4h"), dict(parent="card: C@1.0")]:
            cards = copy.deepcopy(CARDS)
            cards["B@1.0"].update(change)
            self.assertFalse(ch.build(NOW, cards, CELLS, None, None)["pairs"])
        for stage in (ch.LIVE, "TEST", "VALIDATION", "RETIRED"):
            cells = {**CELLS, B: dict(CELLS[B], status=stage)}
            self.assertIn(A, ch.build(NOW, CARDS, cells, None, None)["unmatched"])

    def test_freeze_and_reset_when_status_changes(self):
        a, b = batches()
        self.assertEqual(pair(a, b, {})["stats"]["minutes"], 0)
        old = json.loads(json.dumps(report(a, b), allow_nan=False))
        self.assertEqual(pair([*a, row(0, "A")], [*b, row(0)], old)["stats"]["minutes"], 20)
        cells = {**CELLS, B: dict(CELLS[B], since_utc=NOW)}
        p = ch.build(NOW, CARDS, cells, pd.DataFrame(b), pd.DataFrame(a), old)["pairs"][0]
        self.assertEqual(p["start"], NOW)
        self.assertEqual(p["stats"]["minutes"], 0)

    def test_matched_paper_only_never_uses_live_executions_or_test(self):
        a, b = batches(3)
        b[0]["stage"] = "TEST"
        a[1]["stage"] = ch.LIVE
        b[2]["direction"] = "SHORT"
        self.assertEqual(pair(a, b)["stats"]["minutes"], 0)
        cells = {**CELLS, A: dict(CELLS[A], status=ch.PAPER)}
        old = ch.build(START, CARDS, cells, None, None)
        a, b = batches()
        paper = pd.DataFrame([dict(r, stage=ch.PAPER) for r in a] + b)
        p = ch.build(NOW, CARDS, cells, paper, None, old)["pairs"][0]
        self.assertEqual((p["stage"], p["stats"]["minutes"]), ("PAPER", 20))

    def test_coincident_coins_share_one_budget_and_unmatched_are_excluded(self):
        a, b = batches(1)
        a += [row(1, "A", id="aa", coin="ETH"), row(2, "A")]
        b += [row(1, id="bb", coin="ETH", result_r=-1.5), row(2, coin="SOL")]
        s = pair(a, b)["stats"]
        self.assertEqual((s["matches"], s["minutes"], s["only_a"], s["only_b"]), (2, 1, 1, 1))
        self.assertEqual((s["b"]["total"], s["b"]["dd"], s["b"]["stress"]), (-.5, .5, -.55))
        self.assertEqual(s, pair(a[::-1], b[::-1])["stats"])

    def test_pending_uncosted_ambiguous_future_and_bad_time_are_unresolved(self):
        a, b = batches(8)
        changes = [dict(state="AWAITING_FILL", status="OPEN"), dict(fees_r=float("inf")),
                   dict(result_r=None), dict(closed_time_utc="2026-10-01 00:00"),
                   dict(closed_time_utc="2027-01-01 00:00"), dict(regime_at_entry="RANGE"), dict(id="")]
        for r, change in zip(b, changes):
            r.update(change)
        b.append(dict(b[-1], id="other"))
        stats = pair(a, b)["stats"]
        self.assertEqual((stats["minutes"], stats["pending"]), (0, 8))

    def test_unfilled_limit_gets_zero_only_after_expiry(self):
        a, b = batches()
        b[-1].update(state="EXPIRED", status="EXPIRED", result_r=None, fees_r=None)
        p = pair(a, b)
        self.assertEqual(p["verdict"], "Collecting")
        self.assertEqual((p["stats"]["b"]["fills"], p["stats"]["b"]["avg_r"]), (19, .475))
        self.assertEqual(p["paper"]["n"], 19)

    def test_historical_requirements_and_bias(self):
        for change in [dict(bias="lookahead"), dict(trades=0), dict(stress_avg_r=None), dict(max_dd_r=6),
                       dict(test_avg_r=.1), dict(last_checked_utc=START), dict(avg_r=float("nan"))]:
            cells = {**CELLS, B: dict(CELLS[B], **change)}
            p = ch.build(NOW, CARDS, cells, None, None)["pairs"][0]
            self.assertEqual(p["verdict"], "Evidence gap")
            json.dumps(p, allow_nan=False)

    def test_no_review_if_one_day_or_regime_drives_the_result(self):
        a, b = batches()
        for i, r in enumerate(b):
            r["result_r"] = 10 if i == 0 else .1
        self.assertLess(pair(a, b)["stats"]["without_best"], 0)
        self.assertEqual(pair(a, b)["verdict"], "Evidence gap")
        for i, r in enumerate(b):
            r["result_r"] = .1 if i < 5 else .8
            if i < 5:
                r["regime_at_entry"] = a[i]["regime_at_entry"] = "RANGE"
        self.assertIn("regime", pair(a, b)["reason"])

    def test_cost_stress_and_full_paper_results_can_veto_review(self):
        a, b = batches()
        self.assertEqual(pair(a, b)["verdict"], "Review only")
        self.assertEqual(pair(a, b, rules={"min_paper_signals": 30})["verdict"], "Evidence gap")
        self.assertEqual(pair(a, b + [row(21, result_r=-12)])["verdict"], "Evidence gap")
        for r in b:
            r["fees_r"] = 1
        self.assertEqual(pair(a, b)["verdict"], "Evidence gap")


class Integration(unittest.TestCase):
    def test_separate_ledger_replay_and_no_side_effects(self):
        cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
        setup = row(1, "A", signal_time_utc="2026-11-01 00:59", status="OPEN", state="POSITION_ACTIVE",
                    entry_time_utc="2026-11-01 00:59", closed_time_utc="", entry=100., stop=99., tp1=102.,
                    tp_split="1", sim_tf="1h", entry_type="market", max_hold_bars=5, risk_blocks="heat",
                    result_r=None, fees_r=None)
        orig = pd.DataFrame([dict(setup, stage=ch.LIVE, status="NO_TRADE", state="NO_TRADE"),
                             row(1, signal_time_utc="2026-11-01 00:59")])
        before = orig.copy(deep=True)
        bars = pd.DataFrame([dict(open_time=sc.ts_ms("2026-11-01 01:00"), close_time=sc.ts_ms("2026-11-01 02:00")-1,
                                  open=100., close=99., high=101., low=98.)])
        data = {("BTC" + cfg["market"]["quote"], "1h"): bars}
        quality = {("BTC", "1h"): {"state": "GOOD"}}
        with tempfile.TemporaryDirectory() as tmp, patch.object(sc, "REPORTS", tmp), \
                patch.object(sc, "fetch_checked", side_effect=AssertionError) as fetch:
            def scan(t, rows):
                return sc.challenger_report(t, orig, rows, {"cells": CELLS}, CARDS, cfg, True,
                                            data, quality, {}, {})
            self.assertTrue(scan(START, []))
            first = scan(NOW, [setup])
            self.assertEqual(first["pairs"][0]["stats"]["minutes"], 1)
            self.assertEqual(first, scan(NOW, [setup]))
            ledger = sc.load_log(Path(tmp) / "challenger_shadow_offline.csv")
            self.assertEqual(len(ledger), 1)
            self.assertEqual(ledger.iloc[0].stage, "SHADOW")
            self.assertLess(ledger.iloc[0].result_r, -1)
            self.assertEqual(set(p.name for p in Path(tmp).iterdir()), {"challenger_shadow_offline.csv",
                             "challengers_offline.json", "challengers_offline.md"})
            self.assertEqual(json.loads((Path(tmp) / "challengers_offline.json").read_text()), first)
            fetch.assert_not_called()
            with patch.object(ch, "build", side_effect=ValueError), patch.object(sc, "log"):
                self.assertIsNone(scan(NOW, []))
            pd.testing.assert_frame_equal(orig, before)

    def test_telegram_read_only_and_configured_chat_only(self):
        w = lw.Watcher.__new__(lw.Watcher)
        w.state = {"alerts": {}, "trades": {}}
        w.say = Mock()
        w._json = Mock(return_value=report(*batches()))
        with patch.dict(lw.os.environ, TELEGRAM_CHAT_ID="42"), patch.object(lw, "log"):
            for chat in (50, 42):
                w.on_update(dict(message=dict(chat=dict(id=chat), date=MS // 1000, text="/challengers 1")), MS)
        w.say.assert_called_once()
        self.assertIn("Review only", w.say.call_args.args[0])
        self.assertIn("No replacement", w.say.call_args.args[0])
        self.assertEqual(w.state, {"alerts": {}, "trades": {}})
        self.assertIn(("main", ch.PATH), lw.SYNC_FILES)
        self.assertIn("engine/challengers.py", lw.CODE_FILES)
        self.assertIn("/challengers", lw.lv.HELP)
        with patch.object(ch, "telegram", side_effect=KeyError), patch.object(lw, "log"):
            self.assertIn("unavailable", w.command("challengers", "", MS))

    def test_telegram_bounds_escaping_freshness_and_no_action_commands(self):
        r = report(*batches())
        r["pairs"][0]["champion"] = "A&B<1>"
        r["pairs"] *= 200
        text = ch.telegram(r, "", MS)
        self.assertIn("A&amp;B&lt;1&gt;", text)
        self.assertLess(len(text), 4000)
        for arg in ("approve", "0", "-1", "10001"):
            self.assertIn("Use /challengers", ch.telegram(r, arg, MS))
        for t in (MS - 1, MS + 10800001):
            self.assertIn("stale", ch.telegram(r, "", t))
        self.assertIn("Waiting", ch.telegram(None, "", MS))
