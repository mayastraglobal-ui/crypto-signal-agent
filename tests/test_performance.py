"""Reporting boundaries for model signals, Telegram events and PC-only fills."""
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import journal_review as review
from engine import dashboard, fill_journal, journal, track_record as tr, weekly_review

UTC = "2026-10-01 12:00"


def signal(i, r=1, **fields):
    row = dict(id=str(i), coin="BTC", direction="LONG", strategy="S", version="1.0", tf="1h",
               stage="APPROVED", signal_time_utc=UTC, closed_time_utc=UTC, result_r=r,
               status="TP1", state="CLOSED")
    return dict(row, **fields)


def event(aid, action, r=None, label="LIVE"):
    return dict(alert_id=aid, event=action, label=label, result_r=r, coin="BTC", side="LONG",
                strategy="S", version="1.0", tf="1h", time_utc=UTC, entry=100, stop=99)


class Performance(unittest.TestCase):
    def test_stage_is_historical_even_for_a_promoted_strategy(self):
        df = pd.DataFrame([signal(1, 2), signal(2, -1, stage="TEST"), signal(3, 7, stage="PAPER_TRADING"),
                           signal(4, -6, stage="VALIDATION"), signal(5, 3, version="2.0")])
        original = df.copy()
        record = tr.build(df, UTC)
        perf = record["performance"]
        self.assertEqual((perf["closed"], record["total"]["n"]), (5, 4))
        self.assertEqual(perf["by_stage"]["APPROVED"]["total_r"], 5)
        board = [dict(strategy="S", version="1.0", tf="1h"), dict(strategy="S", version="2.0", tf="4h")]
        result = tr.approved_board(board, perf)
        self.assertEqual([(x["live_signals"], x["live_avg_r"]) for x in result], [(1, 2), (0, None)])
        self.assertNotIn("live_signals", board[0])
        pd.testing.assert_frame_equal(df, original)
        for label in ("LIVE", "TEST", "PAPER", "VALIDATION"):
            self.assertIn(f"<b>{label}</b>", tr.telegram(record))
            self.assertIn(f"| {label} |", "\n".join(tr.md_lines(record)))
            self.assertIn(f"<td>{label}</td>", dashboard.render({"latest": {"performance": perf}}))

    def test_lifecycle_precedes_stale_result(self):
        rows = [signal(i, 99, state=state, status="OPEN") for i, state in enumerate(
                ["AWAITING_FILL", "AWAITING_5M", "EXPIRED", "INVALIDATED", "NO_TRADE", "TP1_HIT"])]
        rows += [signal(6, 0), signal(7, None), signal(8, float("inf")), signal(9, 3, state="", status="unknown")]
        p = tr.accounting(pd.DataFrame(rows))
        g = p["by_stage"]["APPROVED"]
        self.assertEqual([g[k] for k in ("logged", "n", "wins", "open", "pending", "unfilled", "blocked",
                                          "unresolved", "total_r")], [10, 1, 0, 1, 2, 2, 1, 3, 0])
        json.dumps(p, allow_nan=False)

    def test_id_conflicts_and_unknown_stage_are_explicit(self):
        p = tr.accounting(pd.DataFrame([signal(1), signal(1), signal(2), signal(2, -1), signal(3, stage="NEW")]))
        self.assertEqual([p[k] for k in ("rows", "closed", "duplicates", "conflicts", "unknown")], [5, 1, 1, 2, 1])

    def test_drawdown_in_close_order_and_costs_counted_once(self):
        rows = [signal(1, -1, closed_time_utc="2026-10-03", fees_r=0.2),
                signal(2, 3, closed_time_utc="2026-10-01", fees_r=0.1),
                signal(3, -1, closed_time_utc="2026-10-02", state="", status="SL")]
        g = tr.accounting(pd.DataFrame(rows))["by_stage"]["APPROVED"]
        self.assertEqual((g["max_dd_r"], g["total_r"], g["fees_r"], g["fees_known"]), (2, 1, 0.3, 2))

    def test_weekly_snapshot_must_match_scan_and_drift_survives_report_error(self):
        now = dt.datetime.fromisoformat(UTC).replace(tzinfo=dt.timezone.utc)
        df = pd.DataFrame([signal(i, -1) for i in range(10)])
        research = {"cells": {"S@1.0|1h": {"evidence": {"by_coin": {"BTC": dict(n=100, win_rate=80)}}}}}
        record = tr.build(df, UTC, research)
        rv = weekly_review.build(now, df, {}, {}, {}, [], [], track=record)
        self.assertIn("LIVE 10", weekly_review.telegram(rv))
        old = weekly_review.build(now, df, {}, {}, {}, [], [], track=dict(record, utc="older"))
        self.assertIsNone(old["track"]["by_stage"])
        with patch.object(tr, "accounting", side_effect=ValueError):
            degraded = tr.build(df, UTC, research)
        self.assertTrue(record["paused"])
        self.assertEqual(degraded["paused"], record["paused"])
        self.assertIn("unavailable", tr.telegram(degraded))

    def test_plan_and_self_report_use_separate_denominators(self):
        rows = [event("a", "alert"), event("a", "took"), event("a", "your result", 1),
                event("a", "your result", 0), event("a", "stop", -1), event("a", "plan not filled"),
                event("b", "alert", label="TEST"), event("b", "plan", 2), event("b", "your result", 3)]
        rv = journal.review(rows, 0)["by_label"]
        self.assertEqual((rv["LIVE"]["yours"]["n"], rv["LIVE"]["yours"]["total_r"]), (1, 0))
        self.assertEqual((rv["LIVE"]["plan_all"]["n"], rv["LIVE"]["gap"]["n"]), (0, 0))
        self.assertEqual((rv["TEST"]["plan_all"]["n"], rv["TEST"]["yours"]["n"]), (1, 0))

    def test_blocked_pair_and_zero_are_visible(self):
        pairs = review.reconcile([event("a", "alert"), event("a", "your result", 0)],
                                 [signal(1, None, status="NO_TRADE", risk_blocks="correlated")])
        self.assertEqual((pairs[0]["trade_id"], pairs[0]["alert_id"]), ("scan:1", "a"))
        lines = review.comparison_lines({"live_comparison": pairs})
        self.assertIn("blocked by scanner 1", lines[3])
        self.assertIn("correlated 1", lines[4])
        self.assertIn("| 0 | a |", lines[-1])

    def test_pc_summary_replaces_corrections_without_touching_synced_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "my_trades.csv"
            pd.DataFrame([event(i, e) for i in "abc" for e in ("alert", "took")]).to_csv(path, index=False)
            before = path.read_bytes()
            now = 1800000000000
            for key, price in [("a", 106), ("a", 102), ("b", 99)]:
                args = f"{key} 2026-10-01 12:01 100 {price} 2 0.3 -0.1"
                self.assertIn("Saved", fill_journal.command("fill", args, now, path))
            text = fill_journal.command("fills", "", now, path)
            self.assertIn("2 of 3", text)
            self.assertIn("1/2 wins", text)
            self.assertIn("+1.6000 USDT (+0.80R)", text)
            self.assertEqual(before, path.read_bytes())


if __name__ == "__main__":
    unittest.main()
