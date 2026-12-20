"""Priority 10. Exercise the scanner report and PC watcher offline, with delivery mocked."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import live_watcher as lw
import scanner
from engine import signal_overlap as so, track_record as tr

NOW = "2026-12-02 00:00"
MS = int(pd.Timestamp(NOW, tz="UTC").timestamp() * 1000)
GROUPS = {"BTC": "BTC+ETH", "ETH": "BTC+ETH", "SOL": "SOL"}
SNAP = dict(updated_utc=NOW, groups=GROUPS)


def row(i, strategy="A", result=-1.1, **kw):
    start = pd.Timestamp("2026-12-01") + pd.Timedelta(hours=i)
    return dict(dict(id=f"{i}-{strategy}", coin="BTC", direction="LONG", strategy=strategy, version="1.0",
                     tf="1h", status="SL", stage="PAPER_TRADING", state="CLOSED", fees_r=.1, result_r=result,
                     signal_time_utc=str(start)[:16], closed_time_utc=str(start + pd.Timedelta(minutes=30))[:16]), **kw)


def report(rows):
    return tr.build(pd.DataFrame(rows), NOW)["overlap"]["PAPER"]


class Replay(unittest.TestCase):
    def test_separate_stages_sides_minutes_and_observed_groups(self):
        group = "BTC+ETH"
        rows = [row(1, scan_group=group), row(1, "B", coin="ETH", scan_group=group),
                row(1, "C", coin="SOL", scan_group="SOL"), row(1, "D", direction="SHORT"),
                row(1, "E", stage="APPROVED"), row(2), row(2, "B")]
        r = report(rows)
        self.assertEqual((r["recorded"], r["coin"]["models"], r["market"]["models"]), (3, 2, 5))
        self.assertEqual((r["observed"]["models"], r["observed"]["batches"]), (2, 1))
        self.assertEqual(r["observed"]["all_r"], -2.2)  # costs already included
        self.assertEqual(r["observed"]["split_r"], -1.1)
        self.assertEqual(r, report(rows[::-1]))
        json.dumps(r, allow_nan=False)

    def test_no_backfill_or_learning_from_incomplete_rows(self):
        rows = [row(0), row(0), row(1), row(1, result=4), row(2, fees_r=None),
                row(3, closed_time_utc=""), row(4, closed_time_utc="2027-01-01 00:00"),
                row(5, id=""), row(6, state="NO_TRADE"), row(7, status="OPEN"),
                row(8, closed_time_utc="2026-11-30 00:00"), row(9, fees_r=float("inf")),
                row(10), row(10, id="duplicate-cell"), row(0, "B", coin="ETH")]
        r = report(rows)
        self.assertEqual((r["eligible"], r["market"]["models"], r["recorded"]), (2, 2, 0))
        self.assertEqual(r["observed"]["batches"], 0)

    def test_prior_leader_loses_and_future_or_same_minute_close_cannot_rank(self):
        rows = [row(i, s, 1 if s == "A" else -1) for i in range(5) for s in ("A", "B")]
        rows += [row(6, "A", -2), row(6, "B", 4)]
        r = report(rows)
        self.assertEqual(r["repeated"]["batches"], 6)
        self.assertEqual((r["coin"]["ranked"], r["coin"]["pick_r"], r["coin"]["split_r"]), (1, -2, 1))
        for end in ("2026-12-01 06:00", "2026-12-01 09:00"):
            rows[0]["closed_time_utc"] = end
            self.assertEqual(report(rows)["coin"]["ranked"], 0)
        rows[0] = row(0, version="2.0")
        self.assertEqual(report(rows)["coin"]["ranked"], 0)

    def test_ties_split_and_simultaneous_exits_net_before_drawdown(self):
        rows = [row(i, s, 1) for i in range(5) for s in ("A", "B")]
        r = report(rows + [row(6, "A", -3), row(6, "B", 1)])["market"]
        self.assertEqual((r["ranked"], r["all_dd"], r["split_dd"], r["pick_dd"]), (0, 2, 1, 1))

    def test_optional_failure_does_not_affect_pauses_or_reports(self):
        df = pd.DataFrame([row(i) for i in range(10)])
        before = df.copy()
        research = {"cells": {"A@1.0|1h": {"evidence": {"by_coin": {"BTC": {"n": 100, "win_rate": 80}}}}}}
        expected = tr.build(df, NOW, research)
        self.assertTrue(expected["paused"])
        self.assertIn("## Correlated signals", tr.md_lines(expected))
        with patch.object(so, "build", side_effect=RuntimeError):
            failed = tr.build(df, NOW, research)
        self.assertIsNone(failed.pop("overlap"))
        expected.pop("overlap")
        self.assertEqual(failed, expected)
        pd.testing.assert_frame_equal(df, before)

    def test_legacy_log_and_new_column_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "signals.csv"
            pd.DataFrame([row(1)]).to_csv(path, index=False)
            legacy = scanner.load_log(path)
            self.assertTrue(legacy.scan_group.isna().all())
            legacy.loc[0, "scan_group"] = "BTC+ETH"
            legacy.to_csv(path, index=False)
            self.assertEqual(scanner.load_log(path).scan_group.iloc[0], "BTC+ETH")


def setup(coin, **kw):
    return dict(dict(coin=coin, d=1, label="LIVE", tf="1h", strategy="S", version="1.0", entry=100,
                     R=2, size=dict(risk_usdt=2.5), tps=[104], sent_ms=MS, close_ms=MS - 1), **kw)


class Watcher(unittest.TestCase):
    def test_missing_future_stale_and_partial_maps(self):
        self.assertEqual(so.current_groups(SNAP, MS + 7200000), GROUPS)
        for when in (MS - 1, MS + 7200001):
            self.assertEqual(so.current_groups(SNAP, when), {})
        for snapshot in (None, {}, dict(SNAP, groups={"BTC": "BTC+ETH"}), dict(SNAP, groups=[])):
            self.assertEqual(so.current_groups(snapshot, MS), {})

    def test_only_matching_candidates_and_one_allocation_per_merged_setup(self):
        a = setup("BTC", same=["variant"])
        batch = [a, setup("ETH"), setup("SOL"), setup("BTC", d=-1), setup("ETH", label="PAPER")]
        before = copy.deepcopy(batch)
        note = so.alert_note(a, batch, GROUPS, 1000)
        self.assertIn("0.50%", note)
        self.assertIn("extra variants merged 1", note)
        self.assertNotIn("SOL", note)
        self.assertEqual(so.alert_note(batch[1], batch, {}, 1000), "")
        self.assertEqual(batch, before)

    def test_command_tracked_risk_and_unknown_sizes(self):
        w = lw.Watcher.__new__(lw.Watcher)
        w._json = lambda _: SNAP
        w.track = {}
        w.state = dict(trades={"a": setup("BTC", id="a", stop=99, remaining=.5),
                               "b": setup("ETH", id="b", filled=False, stop=98, remaining=1),
                               "c": setup("ETH", closed=True), "d": setup("ETH", label="TEST"),
                               "e": setup("ETH", label="PAPER"), "f": setup("ETH", d=-1, id="f")},
                       alerts={"a": dict(initial_risk_pct=.4), "b": dict(initial_risk_pct=.5)})
        before = copy.deepcopy(w.state)
        text = w.command("overlap", "", MS)
        self.assertIn("Shared risk", text)
        self.assertIn("plans 2 (1 pending) · 0.60%", text)
        self.assertIn("SHORT ETH · plans 1 (0 pending) · unknown", text)
        self.assertIn("Replay unavailable", text)
        self.assertEqual(w.state, before)
        self.assertIn("/overlap", lw.lv.HELP)
        self.assertIn("engine/signal_overlap.py", lw.CODE_FILES)

    def test_html_and_stale_report(self):
        t = tr.build(pd.DataFrame([row(i, s) for i in range(2) for s in ("A&B", "<B>")]), NOW)
        msg = so.telegram(SNAP, {}, {}, t, "paper", MS + 10800001)
        self.assertIn("&lt;B&gt;", msg)
        self.assertIn("A&amp;B", msg)
        self.assertIn("stale", msg)
        self.assertLess(len(msg), 4000)
        self.assertIn("Replay unavailable", so.telegram(None, {}, {}, t, "", MS - 1))
        self.assertIn("Try /overlap", so.telegram(None, {}, {}, t, "execute", MS))

    def test_delivery_and_existing_correlation_block_survive_note_failure(self):
        for fail in (False, True):
            w = lw.Watcher.__new__(lw.Watcher)
            w.state = dict(trades={}, alerts={}, next_id=0, shadow={}, paused_until=0)
            w.cfg = {"account": {"size_usdt": 1000}}
            w.RK = lw.rk.settings({}, [])
            w._json = lambda _: SNAP
            w.regime_snapshots = {}
            w.send = True
            w.say = Mock(return_value=(True, None, 10))
            w.journal = Mock()
            with patch.object(lw.lv, "message", return_value="original"), patch.object(lw, "log"), \
                    patch.object(lw.signal_rank, "read_history", return_value=[]), \
                    patch.object(so, "alert_note", wraps=so.alert_note, side_effect=ValueError if fail else None):
                w.deliver([setup("BTC"), setup("ETH"), setup("BTC", tps=[101])], MS)
            self.assertEqual(w.say.call_count, 3)
            first, second, third = [c.args[0] for c in w.say.call_args_list]
            if not fail:
                self.assertIn("0.50%", first)  # The third setup fails TP1 even in isolation.
            self.assertIn("LIVE blocked", third)
            self.assertEqual("/overlap" in first, not fail)
            self.assertIn("original", first)
            self.assertIn("LIVE blocked", second)
            self.assertEqual(len(w.state["alerts"]), 1)
            w.journal.assert_called_once()


if __name__ == "__main__":
    unittest.main()
