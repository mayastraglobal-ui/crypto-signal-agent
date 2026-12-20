"""Offline tests for append-only learning and the watcher. No real files are changed."""
import csv
import datetime as dt
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import brain_pack
import live_watcher as watcher
from engine import brain, learning_memory as lm, memory, research_loop as loop

NOW = dt.datetime(2026, 12, 20, 2, tzinfo=dt.timezone.utc)
MS = int(NOW.timestamp() * 1000)
RUN = "2026-12-20 01:16"
CARD = dict(id="Child", version="1.0", timeframes=["4h"], hypothesis="Test A < B & C", parent="result: Base@1.0 4h")
ROW = dict(id="Child", version="1.0", tf="4h", status="VALIDATION", trades="100", since_utc=RUN,
           last_checked_utc=RUN, avg_r="0.3", test_avg_r="0.1", stress_avg_r="0.04", bias="")
BASE = dict(ROW, id="Base", avg_r="0.2", test_avg_r="0.15")


def signal(i, **changes):
    return dict(dict(id=str(i), strategy="Child", version="1.0", coin="BTC", tf="4h", stage="PAPER_TRADING",
                     signal_time_utc="2026-12-20 03:00", closed_time_utc="2026-12-20 08:00",
                     status="TP2", state="CLOSED", result_r=1., fees_r=.05), **changes)


class Learning(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "memory").mkdir()
        self.history = self.root / "memory/experiments.md"
        self.history.write_bytes(b"# History\r\n| EXP-0011 | unchanged |\r\n")
        self.original = self.history.read_bytes()
        (self.root / "strategies.yaml").write_text("[]")
        self.lab = self.root / "strategies_lab.yaml"
        self.lab.write_text(yaml.safe_dump([CARD]))
        self.registry = self.root / "memory/strategy_registry.csv"
        self.rows(ROW, BASE)

    def rows(self, *rows):
        with self.registry.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(ROW))
            w.writeheader()
            w.writerows(rows)

    def refresh(self, signals=(), now=NOW, run=RUN):
        return lm.refresh(self.root, now, pd.DataFrame(signals), run=run)

    def report(self):
        return json.loads((self.root / lm.PATH).read_text())

    def test_append_preserves_bytes_and_all_inputs_and_matches_existing_guards(self):
        before = [p.read_bytes() for p in (self.registry, self.lab)]
        self.assertEqual(self.refresh(), (1, 0))
        content = self.history.read_bytes()
        self.assertTrue(content.startswith(self.original))
        new = content[len(self.original):].decode()
        self.assertFalse(brain.check_records(new, "memory/experiments.md"))
        self.assertFalse(loop.feedback_problems(new))
        self.assertFalse(memory.append_only_problems(self.original.decode(), content.decode()))
        self.assertEqual(loop.feedback_due(*loop.load(self.root)), [])
        self.assertIn("overall +0.100R, held-out -0.050R", new)
        self.assertIn("did not beat the parent", new)
        self.assertEqual(self.refresh(), (0, 0))
        self.assertEqual(self.history.read_bytes(), content)
        self.assertEqual(before, [p.read_bytes() for p in (self.registry, self.lab)])

    def test_fresh_status_review_captures_prior_window_once(self):
        self.refresh()
        old = self.history.read_bytes()
        run = "2026-12-21 01:00"
        self.rows(dict(ROW, status="FAILED", since_utc=run, last_checked_utc=run))
        now = NOW + dt.timedelta(days=1)
        self.assertEqual(self.refresh([signal(1)], now, run), (1, 0))
        self.assertTrue(self.history.read_bytes().startswith(old))
        item = self.report()["items"][0]
        self.assertEqual((item["reviews"], item["next"], item["forward"]), (2, loop.STOP, []))
        self.assertIn("PAPER 4h 1 signal minute on 1 day", item["result"])
        self.assertEqual(self.refresh([signal(1)], now, run), (0, 0))

    def test_manual_feedback_remains_authoritative(self):
        fields = [f"- {k}: manual 15 trades" for k in loop.FEEDBACK_KEYS]
        manual = memory.record("Feedback: Child@1.0", fields, timestamp=RUN + " UTC", source="operator")
        self.history.write_bytes(self.original + manual.encode())
        self.assertEqual(self.refresh(), (0, 0))
        self.assertEqual(self.report()["items"][0]["teaches"], "manual 15 trades")
        self.assertEqual(self.history.read_bytes(), self.original + manual.encode())

    def test_block_partial_stale_duplicate_or_nonfinite_evidence(self):
        for cases in [[ROW, ROW], [dict(ROW, avg_r="nan")], [dict(ROW, test_avg_r="inf")],
                      [dict(ROW, stress_avg_r="")], [dict(ROW, since_utc="bad")], [dict(ROW, trades="0")],
                      [dict(ROW, last_checked_utc="2026-12-19 15:00")], [dict(ROW, since_utc="2026-12-21 11:00")]]:
            self.rows(*cases)
            self.assertEqual(self.refresh(), (0, 1))
        self.lab.write_text(yaml.safe_dump([dict(CARD, timeframes=["4h", "1h"])]))
        self.rows(ROW)
        self.assertEqual(self.refresh(), (0, 1))
        self.assertEqual(self.history.read_bytes(), self.original)
        self.rows(ROW, dict(ROW, tf="1h", stress_avg_r="-0.1"))
        self.assertEqual(self.refresh(), (1, 0))
        self.assertIn("1h nonpositive cost stress", self.report()["items"][0]["teaches"])

    def test_wrong_parent_run_and_twins(self):
        self.lab.write_text(yaml.safe_dump([CARD, dict(CARD, id="Twin", twin_of="Child"), dict(CARD, id="New")]))
        self.rows(ROW, dict(ROW, id="Twin"), dict(BASE, last_checked_utc="2026-12-19 01:16"))
        self.assertEqual(self.refresh(), (1, 0))
        self.assertNotIn("vs parent", self.report()["items"][0]["result"])

    def test_bias_stops_line_even_with_positive_averages(self):
        self.rows(dict(ROW, bias="lookahead"), BASE)
        self.refresh()
        item = self.report()["items"][0]
        self.assertEqual(item["next"], loop.STOP)
        self.assertIn("bias flag", item["teaches"])
        self.assertNotIn("vs parent", item["result"])

    def test_forward_only_deduplicated_by_stage_time_and_version(self):
        self.refresh()
        data = [signal(0), signal(0), signal(1, coin="ETH", result_r=-1.),
                signal(2, signal_time_utc="2026-12-20 03:01"), signal(3, stage="APPROVED"),
                signal(4, version="1.1"), signal(5, fees_r=None), signal(6, status="OPEN"),
                signal(7, signal_time_utc="2026-12-20 02:00"), signal(8, closed_time_utc="2026-12-22 10:00"),
                signal(9, closed_time_utc="bad"), signal(10, id=""), signal(11), signal(11, result_r=-8.)]
        self.assertEqual(self.refresh(data, NOW + dt.timedelta(days=1)), (0, 0))
        f = self.report()["items"][0]["forward"]
        self.assertEqual([(x["stage"], x["closes"], x["minutes"], x["mean_r"]) for x in f],
                         [("LIVE", 1, 1, 1.), ("PAPER", 3, 2, .5)])

    def test_future_run_and_failed_validation_never_append(self):
        with self.assertRaises(ValueError):
            self.refresh(run="2027-01-01 00:00")
        with patch.object(loop, "feedback_problems", return_value=["bad"]), self.assertRaises(ValueError):
            self.refresh()
        self.assertEqual(self.history.read_bytes(), self.original)
        self.assertFalse((self.root / lm.PATH).exists())

    def test_stopped_lines_go_to_both_fact_sheets(self):
        self.rows(dict(ROW, status="FAILED"))
        self.refresh()
        with patch.object(brain_pack, "ROOT", self.root):
            for kind in ("daily", "weekly"):
                lines = brain_pack.research_loop_lines(kind)
                self.assertIn("## Research lines marked to stop", lines)
                self.assertIn("Child@1.0", lines)

    def test_report_failure_rebuilds_from_history_without_duplicate(self):
        with patch.object(Path, "write_text", side_effect=OSError("full")), self.assertRaises(OSError):
            self.refresh()
        self.assertEqual(self.refresh(), (0, 0))
        self.assertEqual(self.report()["records"], 1)
        self.assertFalse(list(self.root.rglob("*.tmp")))

    def test_watcher_summary_search_detail_and_clock(self):
        self.refresh()
        w = Mock()
        w._json.return_value = report = self.report()
        self.assertIn(("main", lm.PATH), watcher.SYNC_FILES)
        self.assertIn("/memory", watcher.lv.HELP)
        for query in ("", "chiLD"):
            self.assertIn("1. Child@1.0", watcher.Watcher.command(w, "memory", query, MS))
        detail = watcher.Watcher.command(w, "memory", "1", MS)
        w._json.assert_called_with(lm.PATH)
        self.assertIn("Test A &lt; B &amp; C", detail)
        self.assertIn("No eligible closes", detail)
        self.assertIn("Old snapshot", lm.telegram(report, "", MS + 49*3600000))
        self.assertEqual(lm.telegram(report, "", MS-3600000), lm.WAIT)
        self.assertEqual(lm.telegram(None, "", MS), lm.WAIT)
        for q in ("0", "2", "1"*5000):
            self.assertIn("Use /memory", lm.telegram(report, q, MS))
        self.assertIn("No matching", lm.telegram(report, "unknown", MS))
        report["items"] *= 200
        self.assertLess(len(lm.telegram(report, "", MS)), 3900)


if __name__ == "__main__":
    unittest.main()
