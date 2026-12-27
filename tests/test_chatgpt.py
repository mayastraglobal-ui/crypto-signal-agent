"""Report-only handoff, including an append-only inbox on a disposable Git remote."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import brain_guard as guard
from engine import autonomy as monitor
import test_brain as fixtures


def report(kind, scan):
    folder = "briefings" if kind == "briefing" else kind
    debate = fixtures.DEBATE.replace("no veto (heat 0 of 3)", "[engine]") if kind == "briefing" else ""
    return f"# ChatGPT {kind}\nScan UTC: {scan}\n\nSummary of public evidence.\n" + debate + fixtures.EMAIL[folder]


class Contract(unittest.TestCase):
    def check(self, kind, stamp, risk="no veto", change=lambda text: text, clock=None, other=None):
        now = monitor.utc(clock or stamp)
        with patch.object(guard, "read", return_value=None):
            return guard.validate_report(kind, guard.report_path(kind, now), change(report(kind, stamp)), now,
                                         dict(scan=stamp, briefing_risk=risk), dict(utc=other or stamp))

    def test_slots_and_engine_risk(self):
        for kind, stamp in [("daily", "2026-12-22 15:33"), ("weekly", "2026-12-27 02:08"),
                            ("briefing", "2026-12-22 00:23")]:
            applied, problems, _ = self.check(kind, stamp, "VETO - heat")
            self.assertFalse(problems)
            self.assertEqual(len(applied), 1)
            if kind == "briefing":
                self.assertIn("Risk manager: VETO - heat", applied[0]["text"])
                self.assertNotIn("[engine]", applied[0]["text"])
        self.assertIsNone(guard.report_path("weekly", monitor.utc("2026-12-21 02:02")))
        self.assertIsNone(guard.report_path("daily", monitor.utc("2026-12-22 14:00")))

    def test_early_reports_keep_the_scheduled_date_and_filename(self):
        for kind, clock, path in (
            ("daily", "2026-12-22 15:28", "daily/2026-12-22.md"),
            ("briefing", "2026-12-23 00:17", "briefings/2026-12-23-0820.md"),
            ("briefing", "2026-12-25 00:18", "briefings/2026-12-25-0820.md"),
            ("weekly", "2026-12-27 01:55", "weekly/2026-12-27.md"),
        ):
            with self.subTest(kind=kind, clock=clock):
                applied, problems, _ = self.check(kind, clock)
                self.assertFalse(problems)
                self.assertEqual([a["path"] for a in applied], ["reports/claude/" + path])

    def test_delivery_window_boundaries_in_utc(self):
        for kind, before, first, last, after in (
            ("briefing", "00:14", "00:15", "03:20", "03:21"),
            ("daily", "15:24", "15:25", "18:30", "18:31"),
            ("weekly", "01:54", "01:55", "05:00", "05:01"),
        ):
            with self.subTest(kind=kind):
                for clock in (before, after):
                    self.assertIsNone(guard.report_path(kind, monitor.utc("2026-12-27 " + clock)))
                for clock in (first, last):
                    self.assertIsNotNone(guard.report_path(kind, monitor.utc("2026-12-27 " + clock)))
        self.assertIsNone(guard.report_path("weekly", monitor.utc("2026-12-26 01:55")))

    def test_early_delivery_does_not_move_the_scan_clock(self):
        for scan in ("2026-12-22 22:14", "2026-12-23 00:16"):
            _, problems, _ = self.check("briefing", scan, clock="2026-12-23 00:15")
            self.assertIn("Stale or inconsistent scanner evidence", problems)

    def test_stale_future_and_mismatched_evidence(self):
        for stamp in ("2026-12-21 22:00", "2026-12-22 00:30"):
            self.assertTrue(self.check("briefing", stamp, clock="2026-12-22 00:25")[1])
        self.assertTrue(self.check("daily", "2026-12-22 15:33", other="2026-12-21 15:33")[1])

    def test_bad_content_and_attempted_override(self):
        for key, value in [("[engine]", "no veto"), ("summary", "invalid"), ("[engine]", "[engine]\nRisk manager: no veto"),
                           ("Summary", "name@example.com"), ("Summary", "guaranteed reward"), ("Summary", "https://example.org")]:
            self.assertTrue(self.check("briefing", "2026-12-22 00:25", change=lambda t: t.replace(key, value))[1])

    def test_only_risk_codes_reach_monitor(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            stamp = "2026-12-22 00:21"
            now = monitor.utc(stamp)
            self.assertIn("VETO", monitor.briefing_risk(folder, now, stamp))
            info = dict(generated_utc=stamp, risk=dict(halts_text=["PRIVATE"]), data_quality=dict(system_state="GOOD"),
                        position_book=dict(heat=0, limits=dict(heat=2)))
            (folder / "latest.json").write_text(json.dumps(info))
            self.assertEqual(monitor.briefing_risk(folder, now, stamp), "VETO - limits")
            info["risk"] = dict(halts_text=[])
            (folder / "latest.json").write_text(json.dumps(info))
            self.assertEqual(monitor.briefing_risk(folder, now, stamp), "no veto")

    def test_only_the_three_new_branches_are_monitored(self):
        workflow = (ROOT / ".github/workflows/brain.yml").read_text()
        self.assertIn("python brain_guard.py --chatgpt", workflow)
        self.assertIn("ref: main", workflow)
        self.assertNotIn("claude/brain-", workflow)
        self.assertIn("CHATGPT_REPORT_V1", (ROOT / "tasks/chatgpt.md").read_text())
        for branch in monitor.BRANCHES:
            self.assertIn(branch, workflow)
        old = {"claude/brain-daily": dict(sha="old", status="applied")}
        self.assertIn("missing", monitor.deliveries(old, {}, monitor.utc("2026-12-22 17:00"))["daily"]["status"])


class Inbox(unittest.TestCase):
    setUp = fixtures.GuardOnGit.setUp
    write = fixtures.GuardOnGit.write

    def test_new_file_only_refusal_recovery_and_no_replay(self):
        branch = "chatgpt/brain-daily"
        fixtures.git(self.task, "checkout", "-qb", branch)
        fixtures.git(self.task, "push", "-q", "origin", branch)
        state = {}
        with patch.object(guard, "ROOT", self.main), patch.object(guard, "RUNS", str(Path(self.main) / "runs.csv")):
            self.assertIsNone(guard.handle(branch, state, "2026-12-22 15:31", "daily"))
            for day in (22, 23, 24):
                date = f"2026-12-{day}"
                stamp = date + " 15:31"
                path = f"reports/claude/daily/{date}.md"
                self.write(self.main, "reports/autonomy.json", json.dumps(dict(scan=stamp)))
                self.write(self.main, "reports/track_record.json", json.dumps(dict(utc=stamp)))
                self.write(self.task, path, report("daily", stamp))
                if day == 23:
                    self.write(self.task, "memory/lessons.md", "unauthorized", "a")
                fixtures.git(self.task, "add", "-A")
                fixtures.git(self.task, "commit", "-qm", "report")
                fixtures.git(self.task, "push", "-q", "origin", branch)
                result = guard.handle(branch, state, stamp, "daily")
                self.assertEqual(result["status"], "rejected" if day == 23 else "applied", result)
                self.assertEqual((Path(self.main) / path).exists(), day != 23)
                self.assertEqual(guard.read("memory/lessons.md"), fixtures.BASE)
                self.assertIsNone(guard.handle(branch, state, stamp, "daily"))
