"""Offline checks of research isolation, recovery, reporting and the draft-only review path."""
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import live_watcher as lw
import maintenance as recovery
import proposal_guard as guard
from engine import autonomy as monitor, field_trials as lab, intelligence

NOW = monitor.utc("2026-12-22 09:00")
MS = int(NOW.timestamp() * 1000)


def run(minutes, status="completed", conclusion="success", event="schedule"):
    stamp = (NOW - dt.timedelta(minutes=minutes)).isoformat()
    return dict(created_at=stamp, updated_at=stamp, status=status, conclusion=conclusion, event=event)


class Recovery(unittest.TestCase):
    def test_busy_shared_queue_and_research_priority(self):
        history = {wf: [run(1500)] for wf in recovery.WORKFLOWS}
        self.assertEqual(recovery.choose(history, NOW), "research.yml")
        history["scan.yml"] = [run(1, "queued")]
        self.assertEqual(recovery.choose(history, NOW), "brain.yml")
        history["brain.yml"] = [run(5)]
        self.assertIsNone(recovery.choose(history, NOW))

    def test_daily_cooldown_unknown_and_hard_cap(self):
        failed = run(45, conclusion="failure")
        self.assertTrue(recovery.due("research.yml", [failed], NOW))
        for history in ([], [run(44, conclusion="failure")], [failed, failed], [run(100)],
                        [dict(failed, conclusion="skipped")], [run(-1)]):
            self.assertFalse(recovery.due("research.yml", history, NOW))
        self.assertFalse(recovery.due("other.yml", [run(1500)], NOW))

    def test_hourly_cancelled_slots_and_retry_limit(self):
        name = "scan.yml"
        self.assertTrue(recovery.due(name, [run(4, conclusion="cancelled"), run(140)], NOW))
        self.assertFalse(recovery.due(name, [run(119)], NOW))
        self.assertFalse(recovery.due(name, [run(35, conclusion="failure")], NOW))
        self.assertFalse(recovery.due(name, [run(150, event="workflow_dispatch"),
                                             run(350, event="workflow_dispatch")], NOW))

    @patch.object(recovery, "github")
    def test_manual_preview_and_recheck_before_dispatch(self, api):
        api.return_value = [run(1700)]
        recovery.run(NOW)
        self.assertEqual(api.call_count, 3)
        with patch.dict(os.environ, GITHUB_REF="refs/heads/other"):
            with self.assertRaises(ValueError):
                recovery.run(NOW, True)
        env = dict(GITHUB_REPOSITORY=recovery.REPO, GITHUB_EVENT_NAME="schedule", GITHUB_REF="refs/heads/main",
                   GITHUB_WORKFLOW_REF=recovery.REPO + "/.github/workflows/recovery.yml@refs/heads/main")
        with patch.dict(os.environ, env):
            api.side_effect = [[run(1500)]] * 3 + [[run(1, "in_progress")], [run(1500)]]
            recovery.run(NOW, True)
            self.assertFalse(any(c.kwargs.get("dispatch") for c in api.call_args_list))
            api.side_effect = None
            recovery.run(NOW, True)
            api.assert_called_with("research.yml", dispatch=True)
            self.assertEqual(sum(bool(c.kwargs.get("dispatch")) for c in api.call_args_list), 1)


class Trials(unittest.TestCase):
    @staticmethod
    def sample(begin, flip=False):
        rows = []
        for day in range(12):
            for hour in (1, 2):
                start = pd.Timestamp(begin, tz="UTC") + pd.Timedelta(days=day, hours=hour)
                net = 1.0 if (hour == 1) != flip else -1.0
                rows.append((start, start + pd.Timedelta(minutes=5), net, {"trend": hour == 1}))
        return rows

    def test_register_once_no_peeking_and_frozen_outcome(self):
        past = self.sample("2026-12-01")
        later = self.sample("2026-12-23")
        trial = lab.advance([], {"TEST": past}, "2026-12-22 07:00")
        self.assertEqual(len(trial), 1)
        self.assertFalse(trial[0]["exclude"])
        self.assertNotIn("result", trial[0])
        mid = lab.advance(trial, {"TEST": past + later}, "2027-01-28 23:59")
        self.assertEqual(mid, trial)
        end = lab.advance(mid, {"TEST": past + later}, "2027-01-29 00:00")
        self.assertEqual(end[0]["status"], "review only")
        self.assertEqual(end[0]["result"]["filtered"], .5)
        self.assertEqual(end[0]["result"]["minutes"], 24)
        self.assertEqual(lab.advance(end, {}, "2027-03-01 01:00"), end)
        self.assertEqual(trial[0]["status"], "waiting")

    def test_failed_sparse_and_late_results(self):
        trial = lab.advance([], {"PAPER": self.sample("2026-12-01")}, "2026-12-22 07:00")
        apply = lambda data: lab.advance(trial, {"PAPER": data}, "2027-01-29 01:00")[0]["status"]
        self.assertEqual(apply(self.sample("2026-12-23", True)), "not repeated")
        self.assertEqual(apply(self.sample("2027-01-22")), "insufficient")
        late = [(t, pd.Timestamp("2027-01-29", tz="UTC"), n, f) for t, _, n, f in self.sample("2026-12-23")]
        self.assertEqual(apply(late), "insufficient")
        with self.assertRaises(ValueError):
            apply_bad = [dict(trial[0], release="2026-12-26")]
            lab.advance(apply_bad, {}, "2026-12-27 00:00")

    def test_day_concentration_empty_flags_and_duplicate_minutes(self):
        samples = self.sample("2026-12-01")
        self.assertFalse(lab.compare(samples, "unknown", True, 1, 1))
        single = samples[:2] * 60
        self.assertFalse(lab.compare(single, "trend", True, 10, 5))
        self.assertEqual(lab.compare(samples * 3, "trend", False, 5, 3)["minutes"], 24)
        concentrated = [(t, e, n if t.day == 1 or n > 0 else 0., flags) for t, e, n, flags in samples]
        self.assertFalse(lab.advance([], {"TEST": concentrated}, "2026-12-22 07:00"))

    def test_excludes_live_non_costed_duplicates_and_post_close_forecasts(self):
        row = dict(id="Z", stage="TEST", strategy="X", version="1", coin="A", tf="1h", direction="LONG",
                   state="CLOSED", status="TP1", signal_time_utc="2026-12-01 12:00", closed_time_utc="2026-12-01 13:00",
                   fees_r=0.01, result_r=1., regime_at_entry="EXPANSION", tags="high volatility")
        pred = dict(identity=intelligence._identity(row), scores=dict(linear=[-.2], average=[0.]),
                    made="2026-12-01 13:00")
        df = pd.DataFrame([row, dict(row, id="L", stage="APPROVED"), dict(row, id="U", coin="B", fees_r=None),
                           dict(row, id="D", coin="C"), dict(row, id="D", coin="C", result_r=-1)])
        groups = lab.observations(df, {"Z": pred}, "2026-12-22 01:00")
        self.assertEqual(list(groups), ["TEST"])
        self.assertEqual(len(groups["TEST"]), 1)
        flags = groups["TEST"][0][-1]
        self.assertNotIn("high volatility", flags)
        self.assertNotIn("below baseline forecast", flags)
        pred["made"] = "2026-12-01 12:01"
        self.assertTrue(lab.observations(df, {"Z": pred}, "2026-12-22 01:00")["TEST"][0][-1]["below baseline forecast"])


class Monitor(unittest.TestCase):
    def test_branches_and_due_dates(self):
        self.assertEqual(monitor.due("weekly", NOW).date().isoformat(), "2026-12-20")
        self.assertEqual(monitor.due("daily", NOW).date().isoformat(), "2026-12-21")
        self.assertEqual(monitor.due("briefing", monitor.utc("2026-12-22 01:19")).day, 21)
        branch = "chatgpt/brain-briefing"
        heads = {branch: "x"}
        record = dict(sha="x", when="2026-12-22 00:22", status="applied",
                      applied=["reports/claude/briefings/2026-12-22-0820.md"])
        state = {branch: record}
        def status(refs):
            return monitor.deliveries(state, refs, NOW)["briefing"]["status"]
        self.assertEqual(status(heads), "current")
        self.assertIn("missing", status({}))
        self.assertIn("unavailable", status(None))
        self.assertIn("awaiting", status({branch: "new"}))
        record.update(status="refused")
        self.assertIn("refused", status(heads))
        record.update(status="applied", applied=[])
        self.assertIn("no current", status(heads))

    def test_public_report_does_not_include_private_health_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            info = dict(state="OK", last_utc="2026-12-22 08:00", heartbeat=dict(maintenance_version=1,
                        last_check_ok=True, commands="read", private="NEVER COPY ME"))
            (p / "watcher_health.json").write_text(json.dumps(info))
            data = monitor.snapshot(p, NOW, None, {})
            self.assertNotIn("NEVER COPY ME", json.dumps(data))
            self.assertNotIn("PC", data["issues"])
            later = monitor.snapshot(p, NOW + dt.timedelta(hours=3), None, data)
            self.assertIn("PC", later["issues"])
            self.assertIn("scanner", later["cases"])
            self.assertEqual(len(later["events"]), len(data["events"]) + 1)
            self.assertIn("stale", monitor.telegram(data, "", MS + 4 * 3600000))
            self.assertIn("stale", monitor.telegram(data, "", MS - 60000))
            self.assertIn("ChatGPT", monitor.telegram(data, "health", MS))
            with self.assertRaises(ValueError):
                monitor.snapshot(p, NOW, None, later)

    def test_history_survives_bad_scanner_and_previous_file_is_not_reset(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "reports"
            p.mkdir()
            (p / "track_record.json").write_text('{"utc":"2026-12-22 08:00"}')
            (p / "intelligence.json").write_text('{"utc":"2026-12-22 08:00"}')
            old = monitor.snapshot(p, NOW, {}, {})
            self.assertIn("experiments", old["issues"])
            old["trials"] = [{"registered": "earlier"}]
            current = monitor.snapshot(p, NOW, {}, old)
            self.assertEqual(current["trials"], old["trials"])
            target = p / "autonomy.json"
            target.write_text("{}")
            with self.assertRaises(ValueError):
                monitor.publish(tmp)
            self.assertEqual(target.read_text(), "{}")

    def test_counts_survive_source_rotation_and_expire_after_90_dates(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            path = folder / "research_counts.json"
            path.write_text(json.dumps([dict(run_utc="2026-10-10 02:20", new_cards=2)]))
            first = monitor.snapshot(folder, NOW, {}, {})
            path.write_text(json.dumps([dict(run_utc="2026-12-22 02:20", new_cards=1)]))
            second = monitor.snapshot(folder, NOW, {}, first)
            self.assertEqual((second["days"], second["new_cards"]), (2, 3))
            final = monitor.snapshot(folder, NOW + dt.timedelta(days=20), {}, second)
            self.assertEqual((final["days"], final["new_cards"]), (1, 1))

    def test_branch_query_has_no_checkout_and_is_bounded(self):
        data = "abc\trefs/heads/chatgpt/brain-daily\nxyz\trefs/heads/unrelated\n"
        with patch.object(subprocess, "run", return_value=Mock(stdout=data)) as process:
            self.assertEqual(monitor.tips(ROOT), {"chatgpt/brain-daily": "abc"})
            self.assertEqual(process.call_args.args[0][:2], ["git", "ls-remote"])
            self.assertEqual(process.call_args.kwargs["timeout"], 12)
        with patch.object(subprocess, "run", side_effect=OSError):
            self.assertIsNone(monitor.tips(ROOT))

    def test_private_bot_and_transition_dedup(self):
        watcher = Mock(state={}, now_fn=lambda: MS)
        watcher._json.return_value = None
        with patch.dict(os.environ, TELEGRAM_CHAT_ID="123"), patch.object(lw, "telegram", return_value=(True, "")) as send:
            for _ in range(2):
                lw.Watcher.monitor_note(watcher)
            self.assertEqual(send.call_count, 1)
            watcher._json.return_value = dict(utc="2026-12-22 08:45", version=1, issues={})
            lw.Watcher.monitor_note(watcher)
            self.assertEqual(send.call_count, 2)
            lw.Watcher.on_update(watcher, dict(message=dict(chat=dict(id=123, type="group"), date=MS // 1000,
                                                               text="/autonomy")), MS)
            watcher.command.assert_not_called()
            watcher._json.return_value = None
            self.assertIn("missing", lw.Watcher.command(watcher, "autonomy", "", MS))
        self.assertIn(("main", "reports/autonomy.json"), lw.SYNC_FILES)
        self.assertLess(len(lw.lv.HELP), 4000)

    def test_real_scan_hook_is_separate_from_local_file_review(self):
        text = (ROOT / "journal_review.py").read_text()
        self.assertIn("autonomy.publish(ROOT)", text)
        self.assertIn("len(sys.argv) == 1", text)
        self.assertIn("python journal_review.py", (ROOT / ".github/workflows/scan.yml").read_text())


class Guard(unittest.TestCase):
    def test_blocks_code_outside_scope_and_missing_regressions(self):
        repair = ("M", "engine/autonomy.py", "100644", "def x(): return 1")
        test = ("A", "tests/test_maintenance_case.py", "100644", "def test_regression(): assert True")
        guard.check_files([repair, test])
        for path in ("config.yaml", ".github/workflows/scan.yml", "engine/risk.py", "scanner.py",
                     "engine/approval.py", "tests/test_priority16.py", "live_watcher.py", "../engine/autonomy.py"):
            with self.assertRaises(ValueError):
                guard.check_files([("M", path, "100644", "pass"), test])
        for diff in ([repair], [repair, repair], [repair, ("A", test[1], "120000", test[3])],
                     [repair, ("A", test[1], "100644", "pass")]):
            with self.assertRaises(ValueError):
                guard.check_files(diff)

    def test_no_direct_branch_or_non_draft_publish(self):
        with self.assertRaises(ValueError):
            guard.inspect("main")
        with patch.object(guard, "inspect", return_value="abc"), patch.object(sys, "argv", ["guard", "ai-maintenance/test", "--draft"]), \
                patch.object(subprocess, "check_output", return_value="abc"), patch.object(subprocess, "run") as runner:
            guard.main()
            args = runner.call_args.args[0]
            self.assertIn("--draft", args)
            self.assertIn("main", args)
            self.assertNotIn("merge", args)
