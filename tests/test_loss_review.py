"""Learning from scanner losses is report-only. No remote data or credentials."""
import copy
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import live_watcher as watcher  # noqa: E402
from engine import loss_review as lr, track_record as tr  # noqa: E402

NOW = "2026-12-01 00:00"


def signal(i, result=-1, **changes):
    t = pd.Timestamp("2026-10-01") + pd.Timedelta(hours=i)
    row = dict(id=str(i), coin="BTC", tf="1h", strategy="Test", version="1.0", direction="LONG",
               stage="PAPER_TRADING", status="SL" if result < 0 else "TP1", result_r=result, state="CLOSED",
               conditions="overextended_entry", tags="false_breakout",
               signal_time_utc=t.strftime("%Y-%m-%d %H:%M"),
               closed_time_utc=(t + pd.Timedelta(minutes=30)).strftime("%Y-%m-%d %H:%M"))
    return dict(row, **changes)


def case(n=20):
    return [signal(i, -1 if i % 2 else 1, conditions="late_entry" if i % 2 else "overextended_entry")
            for i in range(n)]


def record(rows):
    return tr.build(pd.DataFrame(rows), NOW)


def paper(rows):
    return record(rows)["loss_review"]["stages"]["PAPER"]


class LossReview(unittest.TestCase):
    def test_one_market_move_does_not_become_many_learning_examples(self):
        rows = [signal(0, 0)] + [signal(1, id=f"v{i}", coin=("ETH", "BTC", "XRP")[i % 3],
                                         strategy=f"Test{i}") for i in range(18)] + [signal(3)]
        s = paper(rows)
        self.assertEqual((s["losses"], s["streak"], s["streak_times"], s["largest_count"]), (19, 19, 2, 18))
        self.assertEqual(s["outcomes"], {"false_breakout": 19})
        self.assertEqual(s["entry"], {"overextended_entry": 19})
        self.assertEqual(s["coins"], ["BTC", "ETH", "XRP"])
        self.assertEqual(s["patterns"], [])
        self.assertIn("shared exposure", lr.telegram(record(rows), "paper"))
        self.assertEqual(paper(rows + [signal(5, 0)])["streak"], 0)

    def test_replay_reports_pending_repeated_and_contradicted_patterns(self):
        rows = case()
        first = paper(rows[:10])["patterns"][0]
        self.assertEqual(first["status"], "collecting")
        p = paper(rows)["patterns"][0]
        self.assertEqual(p["tag"], "late_entry")
        self.assertEqual(p["status"], "repeated")
        self.assertEqual(p["cutoff"], rows[9]["closed_time_utc"])
        self.assertEqual(p["first"], first["first"])
        self.assertEqual(p["later"]["n_with"], 5)
        self.assertIn("Paper experiment only", lr.telegram(record(rows), "PAPER"))
        for row in rows[10:]:
            row["result_r"] *= -1
        self.assertEqual(paper(rows)["patterns"][0]["status"], "not repeated")
        self.assertNotIn("Paper experiment", lr.telegram(record(rows), "PAPER"))

    def test_holdout_starts_after_last_discovery_exit_and_excludes_overlap(self):
        rows = case()
        rows[9]["closed_time_utc"] = rows[10]["signal_time_utc"]
        p = paper(rows)["patterns"][0]
        self.assertEqual((p["later"]["n_without"], p["later"]["n_with"]), (4, 5))
        self.assertEqual(p["status"], "collecting")

    def test_time_weighting_and_conflicting_conditions(self):
        rows = case(10)
        rows.append(dict(rows[1], id="eth", coin="ETH", result_r=0))
        p = paper(rows)["patterns"][0]
        self.assertEqual(p["first"]["n_with"], 5)
        self.assertAlmostEqual(p["first"]["with_r"], -0.9)
        rows[-1]["conditions"] = "overextended_entry"
        self.assertEqual(paper(rows)["patterns"], [])

    def test_no_pooling_or_learning_from_outcomes_and_unknown_conditions(self):
        for field, value in [("direction", "SHORT"), ("strategy", "B"), ("version", "2.0"),
                             ("tf", "4h"), ("stage", "APPROVED"), ("conditions", None)]:
            rows = case(10)
            rows[-1][field] = value
            self.assertEqual(paper(rows)["patterns"], [], field)
        for row in rows:
            row["tags"] = row["conditions"]
            row["conditions"] = "false_breakout"
        self.assertEqual(paper(rows)["patterns"], [])

    def test_closed_rows_only_duplicate_conflict_and_time_checks(self):
        rows = [signal(0), signal(0), signal(1), signal(1, 2), signal(2, state="NO_TRADE"),
                signal(3, state="EXPIRED"), signal(4, state="POSITION_ACTIVE"), signal(5, stage="NEW"),
                signal(6, closed_time_utc="2027-01-01 00:00"), signal(7, closed_time_utc=""),
                signal(8, stage="TEST"), signal(9, stage="APPROVED"), signal(10, stage="VALIDATION")]
        review = record(rows)["loss_review"]
        self.assertEqual(review["excluded_times"], 2)
        self.assertTrue(all(stage["closed"] == 1 for stage in review["stages"].values()))
        json.dumps(review, allow_nan=False)

    def test_failure_isolated_from_drift_and_existing_accounting(self):
        df = pd.DataFrame([signal(i) for i in range(10)])
        before = df.copy()
        research = {"cells": {"Test@1.0|1h": {"evidence": {"by_coin": {"BTC": {"n": 100, "win_rate": 80}}}}}}
        expected = tr.build(df, NOW, research)
        self.assertTrue(expected["paused"])
        with patch.object(lr, "build", side_effect=RuntimeError("review failed")):
            other = tr.build(df, NOW, research)
        self.assertIsNone(other.pop("loss_review"))
        expected.pop("loss_review")
        self.assertEqual(other, expected)
        pd.testing.assert_frame_equal(df, before)
        self.assertIn("Loss review unavailable", "\n".join(tr.md_lines(other)))

    def test_telegram_and_markdown_with_older_reports_and_escaped_names(self):
        self.assertIn("No loss review", lr.telegram({}, ""))
        self.assertIn("Use /lessons", lr.telegram({}, "order"))
        w = watcher.Watcher.__new__(watcher.Watcher)
        w.track = record([dict(row, strategy="A&B") for row in case()])
        before = copy.deepcopy(w.track)
        self.assertIn("A&amp;B", w.command("lessons", "paper", 0))
        self.assertIn("Learning from losses", "\n".join(tr.md_lines(w.track)))
        self.assertIn("/lessons", watcher.lv.HELP)
        self.assertIn("engine/loss_review.py", watcher.CODE_FILES)
        self.assertEqual(before, w.track)
