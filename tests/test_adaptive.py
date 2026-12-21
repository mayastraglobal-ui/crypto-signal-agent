"""Priority 11. Offline scanner history, simulated future closes and cached Telegram queries."""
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
from engine import adaptive, regime_monitor as monitor, track_record as tr

NOW = "2026-12-11 00:00"
LATER = "2026-12-22 00:00"
MS = int(pd.Timestamp(NOW, tz="UTC").timestamp() * 1000)
KEY = "A@1.0|1h"


def row(i, result=1, **kw):
    t = pd.Timestamp("2026-12-01") + pd.Timedelta(days=i)
    return dict(dict(id=str(i), stage="APPROVED", strategy="A", version="1.0", tf="1h", coin="BTC",
                     direction="LONG", regime_at_entry="WEAK_BULL", signal_time_utc=str(t)[:16],
                     closed_time_utc=str(t + pd.Timedelta(hours=1))[:16], state="CLOSED", status="TP1",
                     result_r=result, fees_r=.1), **kw)


def build(rows, now=NOW, prev=None):
    _, closed = tr.accounting(pd.DataFrame(rows), with_closed=True)
    return adaptive.build(closed, now, tr.REPORT_STAGES, prev)


def main_cell(report):
    return report["LIVE"][KEY]["uptrend"]


class History(unittest.TestCase):
    def test_only_unique_costed_closes_in_time(self):
        r = build([row(0), row(0), row(1), row(1, -1), row(2, fees_r=None), row(3, status="OPEN"),
                   row(4, state="NO_TRADE"), row(5, closed_time_utc=""), row(6, result=float("inf")),
                   row(7, id=""), row(8, closed_time_utc="2026-12-01 00:00"), row(9, state="EXPIRED"),
                   row(10), row(11)])
        self.assertEqual(main_cell(r)["base"]["n"], 1)
        json.dumps(r, allow_nan=False)

    def test_parallel_coins_share_one_minute_and_scopes_stay_separate(self):
        rows = [row(0), row(0, -2, coin="ETH", id="e"), row(1, stage="TEST"), row(2, stage="VALIDATION"),
                row(3, stage="PAPER_TRADING"), row(4, version="2.0"), row(5, tf="4h"), row(6, -1)]
        r = build(rows)
        self.assertEqual(r, build(rows[::-1]))
        self.assertEqual((main_cell(r)["base"]["n"], main_cell(r)["base"]["avg_r"]), (2, -.75))
        self.assertEqual(set(r["LIVE"]), {KEY, "A@2.0|1h", "A@1.0|4h"})
        for stage in ("TEST", "PAPER", "VALIDATION"):
            self.assertEqual(r[stage][KEY]["uptrend"]["base"]["n"], 1)

    def test_trigger_only_no_reconstruction_from_post_trade_outcomes(self):
        rows = [row(0, tags="false_breakout", market_type="DOWN", regime_at_entry="TRANSITION"),
                row(1, regime_at_entry="HIGH_VOL_RANGE"), row(2, regime_at_entry="STRONG_BEAR"),
                row(3, regime_at_entry="RANGE"), row(4, regime_at_entry="COMPRESSION"),
                row(5, regime_at_entry="UNCLEAR", market_context="low volatility;unrecognized")]
        self.assertEqual(set(build(rows)["LIVE"][KEY]),
                         {"transition", "volatile range", "downtrend", "range", "compression", "low volatility"})

    def test_freezes_at_first_scan_and_excludes_straddling_and_same_minute_signals(self):
        rows = [row(i) for i in range(10)]
        prior = json.loads(json.dumps(build(rows)))
        self.assertEqual(main_cell(prior)["frozen_utc"], NOW)
        rows += [row(9.5, -40, closed_time_utc="2026-12-12 00:00"), row(10, -40)]
        rows += [row(i) for i in range(11, 21)]
        partial = build(rows[:-1], LATER, prior)
        self.assertEqual(main_cell(partial)["status"], "checking")
        result = main_cell(build(rows, LATER, partial))
        self.assertEqual(result["base"], main_cell(prior)["base"])
        self.assertEqual((result["forward"]["n"], result["status"]), (10, "positive repeated"))
        self.assertEqual(main_cell(build(rows, LATER))["forward"]["n"], 0)

    def test_day_concentration_and_single_outlier_cannot_freeze(self):
        for rows in ([row(i / 24) for i in range(10)], [row(i, -1 if i else 30) for i in range(10)]):
            self.assertIsNone(main_cell(build(rows))["frozen_utc"])

    def test_decay_in_latest_five_and_stale_history(self):
        first = [row(i) for i in range(10)]
        prior = build(first)
        rows = first + [row(i, 3 if i < 16 else -1) for i in range(11, 21)]
        self.assertEqual(main_cell(build(rows, LATER, prior))["status"], "weakened")
        self.assertEqual(main_cell(build(rows, "2027-03-01 00:00", prior))["status"], "stale")

    def test_repeated_negative_evidence(self):
        rows = [row(i, -1) for i in range(21)]
        self.assertEqual(main_cell(build(rows, LATER, build(rows)))["status"], "negative repeated")

    def test_optional_failure_never_changes_pauses_or_track_accounting(self):
        df = pd.DataFrame([row(i, -1) for i in range(10)])
        bt = {"cells": {KEY: {"evidence": {"by_coin": {"BTC": {"n": 100, "win_rate": 80}}}}}}
        expected = tr.build(df, NOW, bt)
        self.assertTrue(expected["paused"])
        self.assertIn("## Adaptive market intelligence", tr.md_lines(expected))
        with patch.object(adaptive, "build", side_effect=RuntimeError):
            failed = tr.build(df, NOW, bt)
        self.assertIsNone(failed.pop("adaptive"))
        expected.pop("adaptive")
        self.assertEqual(failed, expected)


def snapshot(now=MS, quality="GOOD"):
    key = ("BTC", "1h")
    pc = dict(rg_series={key: ([MS - 1], ["STRONG_BULL"])},
              recs={"1h": dict(label="STRONG_BULL", states={"volatility": "high"})},
              context_features={"1h": pd.DataFrame(dict(range_atr=[1, 2], rel_vol=[1, 2],
                                                        failed_breakout_up=[True, False],
                                                        failed_breakout_down=[False, False]))})
    return monitor.snapshot("BTC", pc, {key: dict(state=quality)}, now)


class Context(unittest.TestCase):
    def test_correct_regime_frame_only_and_no_later_data(self):
        snap = snapshot()
        self.assertEqual(monitor.signal_context(snap, "15m", MS - 1, "STRONG_BULL"),
                         "high volatility;liquidity shock proxy;failed breakout")
        self.assertEqual(monitor.signal_context(snap, "15m", MS - 900001, "STRONG_BULL"), "")
        self.assertEqual(monitor.signal_context(snap, "4h", MS - 1, "STRONG_BULL"), "")
        self.assertEqual(monitor.signal_context(snap, "1h", MS - 1, "RANGE"), "")
        self.assertFalse(snapshot(MS + 3600000))
        self.assertFalse(snapshot(quality="DEGRADED"))

    def test_csv_upgrade_and_context_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "signals.csv"
            pd.DataFrame([row(0), row(1)]).to_csv(path, index=False)
            d = scanner.load_log(path)
            self.assertTrue(d.market_context.isna().all())
            d.loc[1, "market_context"] = monitor.signal_context(snapshot(), "1h", MS - 1, "STRONG_BULL")
            d.to_csv(path, index=False)
            cells = tr.build(scanner.load_log(path), NOW)["adaptive"]["LIVE"][KEY]
            self.assertEqual(cells["failed breakout"]["base"]["n"], 1)
            self.assertEqual(cells["uptrend"]["base"]["n"], 2)

    def setUp(self):
        w = self.w = lw.Watcher.__new__(lw.Watcher)
        w.state = dict(trades={}, alerts={})
        w.tests, w.promoted = {KEY: {"ETH": {}}}, {KEY: ["ETH"]}
        w.coins, w.regime_snapshots = ["BTC"], {"BTC": snapshot()}
        w.watch = [(dict(id="A", version="1.0"), "1h", stage) for stage in ["LIVE", "PAPER", "TEST"]]
        w.track = tr.build(pd.DataFrame([row(i) for i in range(10)]), NOW)

    def test_operator_only_read_only_telegram(self):
        w = self.w
        before = copy.deepcopy((w.track, w.state))
        w.say = Mock()
        with patch.dict(lw.os.environ, TELEGRAM_CHAT_ID="42"), patch.object(lw, "log"):
            for chat in (99, 42):
                w.on_update(dict(message=dict(chat=dict(id=chat), date=MS // 1000, text="/adaptive BTC")), MS)
        w.say.assert_called_once()
        text = w.say.call_args.args[0]
        self.assertIn("uptrend · checking", text)
        self.assertIn("failed breakout · collecting", text)
        self.assertEqual(before, (w.track, w.state))
        self.assertIn("engine/adaptive.py", lw.CODE_FILES)
        self.assertIn("/adaptive", lw.lv.HELP)

    def test_freshness_stage_scope_and_bad_inputs(self):
        cmd = self.w.command
        for arg in ("BTC TEST", "btc paper"):
            self.assertIn("No watched", cmd("adaptive", arg, MS))
        self.assertIn("Try /adaptive", cmd("adaptive", "BTC execute", MS))
        self.assertIn("unavailable or stale", cmd("adaptive", "", MS + 3600000))
        for now in (MS - 1, MS + 10800001):
            self.assertIn("stale", cmd("adaptive", "", now))
        self.w.track = {}
        self.assertIn("Waiting", cmd("adaptive", "", MS))

    def test_escapes_and_bounds_output(self):
        self.w.watch = [(dict(id="A&B<", version="1.0"), "1h", "LIVE")] * 100
        text = self.w.command("adaptive", "btc", MS)
        self.assertIn("A&amp;B&lt;", text)
        self.assertLess(len(text), 4000)
