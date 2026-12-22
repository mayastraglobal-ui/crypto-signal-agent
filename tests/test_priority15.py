"""Priority 15. Offline fixtures only. Never use a real journal or a network."""
import csv
import datetime as dt
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import journal_review as review
import live_watcher as lw
from engine import fill_journal, forward_audit as shadow, journal, reconciliation as rec, robustness, track_record


class Forward(unittest.TestCase):
    def setUp(self):
        self.key = "S@1.0|1h"
        self.start = dt.date(2026, 12, 23)
        self.audit = dict(locked=[self.key], panels={"1h": dict(coins=["BTC", "ETH"], leader=self.key)},
                          start="2026-12-23", end="2027-01-22", release="2027-01-29",
                          selected="2026-12-22 01:00", utc="2026-12-22 01:00", version=robustness.VERSION, last=None)
        self.context = dict(costs={"fee": 1}, sources={}, trade_plan={}, fingerprints={"S@1.0": "fixed"})
        self.trades = [self.trade(day, hour) for day in range(5) for hour in (1, 4)]
        self.per = {("S", "1.0", "1h"): {"BTC": self.trades, "ETH": [self.trade(0, 1, -1)]}}

    def trade(self, day, hour, r=1):
        start = shadow._midnight(self.audit["start"]) * shadow.DAY
        bar = 120 * 24 + 300 + 24 * day + hour
        return dict(signal_idx=bar, exit_idx=bar + 1, entry_time=start + (day * 24 + hour + 1) * 3600000,
                    dir=1, entry=100, R=5, fees_r=0.02, r=r)

    def advance(self, day, closing=False):
        run = str(self.start + dt.timedelta(days=day))
        offsets = {"1h": dict.fromkeys(("BTC", "ETH"), 300 + 24 * day)}
        status, result = shadow.update(self.audit, run, self.per, offsets, set(), self.context, closing)
        self.audit["shadow"] = status
        return result

    def test_existing_lock_migrates_without_scanner_or_new_selection(self):
        current = robustness.build("2026-12-23 01:00", "2026-12-23", self.per, {"1h": {"BTC": 300, "ETH": 300}},
                                   set(), {}, 1, .05, None, self.audit, self.context)
        self.assertEqual(current["locked"], [self.key])
        self.assertEqual(current["shadow"][self.key]["state"], "ready")
        self.assertNotIn("shadow", self.audit)
        self.assertNotIn("avg_r", json.dumps(current["shadow"]))

    def test_release_only_shared_minutes_and_cutoffs(self):
        self.trades += [self.trade(-1, 23, 99), self.trade(30, 0, 99),
                        dict(self.trade(29, 22, 99), exit_idx=300 + 157 * 24)]
        for day in range(37):
            self.assertEqual(self.advance(day, closing=True), [])
        done = self.advance(37, closing=True)[0]
        self.assertEqual((done["verified"], done["n"], done["minutes"], done["days"]), (37, 11, 10, 5))
        self.assertAlmostEqual(done["avg_r"], .9)

    def test_missing_day_and_revised_trade_are_never_backfilled(self):
        self.advance(1)
        self.trades[0]["r"] = 2
        self.advance(1)
        for day in range(3, 37):
            self.advance(day)
        done = self.advance(37, closing=True)[0]
        self.assertEqual(done["verified"], 35)
        self.assertIsNone(done["avg_r"])

    def test_changed_costs_incomplete_coins_and_bad_trade(self):
        self.advance(0)
        self.context["costs"]["fee"] = 2
        self.advance(1)
        self.assertIn("changed", self.audit["shadow"][self.key]["state"])
        self.context["costs"]["fee"] = 1
        self.trades[0].pop("fees_r")
        self.advance(1)
        self.assertEqual(self.audit["shadow"][self.key]["receipts"], {})
        del self.per[("S", "1.0", "1h")]["ETH"]
        self.advance(2)
        self.assertEqual(self.audit["shadow"][self.key]["verified"], 0)


class Private(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.path = root / "journal" / "my_trades.csv"
        self.path.parent.mkdir()
        self.log = root / "reports" / "signals_log.csv"
        self.log.parent.mkdir()
        self.now = int(pd.Timestamp("2026-12-22 03:00", tz="UTC").timestamp() * 1000)
        self.a = dict(alert_id="A", label="LIVE", coin="BTC", strategy="X", version="1.0", tf="1h",
                      time_utc="2026-12-20 01:00", event="alert", side="LONG", entry="100", stop="90")
        self.scan = dict(id="z", stage="APPROVED", coin="BTC", strategy="X", version="1.0", tf="1h",
                         signal_time_utc="2026-12-20 00:59", direction="LONG", closed_time_utc="2026-12-20 02:00",
                         state="CLOSED", status="TP1", fees_r=".02", result_r=".98")
        self.track = dict(utc="2026-12-22 02:00")
        self.scans([self.scan])

    def scans(self, data):
        df = pd.DataFrame(data)
        df.to_csv(self.log, index=False)
        self.track["performance"] = track_record.accounting(df)

    def record(self, *alerts):
        with self.path.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=journal.COLS)
            writer.writeheader()
            for a in alerts:
                writer.writerows([a, dict(a, event="took"), dict(a, event="plan", result_r="1.2"),
                                  dict(a, event="your result", result_r="88")])

    def report(self, cmd, arg=""):
        return rec.command(cmd, arg, self.now, self.path, self.track)

    def test_no_fill_no_account_profit_or_new_database(self):
        self.record(self.a)
        self.assertIn("Net unavailable", self.report("profit"))
        self.assertFalse(self.path.with_name("actual_fills.sqlite3").exists())
        self.assertIn("Modeled total +0.980R", self.report("profitability"))
        self.assertIn("estimate +88.000R", self.report("reconcile", "A"))

    def test_net_from_fills_only_and_best_day(self):
        self.record(self.a, dict(self.a, alert_id="B", coin="ETH"),
                    dict(self.a, alert_id="C", time_utc="2026-12-21 01:00"))
        for aid, day, price in [("A", 20, 113), ("B", 20, 113), ("C", 21, 93)]:
            arg = f"{aid} 2026-12-{day} 01:01 102 {price} 1 2 -1"
            self.assertIn("Saved", fill_journal.command("fill", arg, self.now, self.path))
        report = self.report("profit")
        self.assertIn("Net +10.0000 USDT · +1.000R", report)
        self.assertIn("2 UTC minutes on 2 dates · equal minute mean +0.000R", report)
        self.assertIn("remaining total -1.000R", report)
        self.assertIn("Manual fill net +10.0000 USDT", self.report("reconcile", "A"))
        self.assertIn("Scanner modeled net +0.980R", self.report("reconcile", "A"))

    def test_ambiguous_and_blocked_never_infer_fill(self):
        self.record(self.a)
        self.scans([dict(self.scan, status="NO_TRADE", risk_blocks="a<b", fees_r="")])
        message = self.report("reconcile", "A")
        self.assertIn("blocked by scanner", message)
        self.assertIn("a&lt;b", message)
        self.assertIn("net unavailable", message)
        self.assertIn("No usable manual fill", message)
        self.assertEqual(rec.reconcile([self.a, self.a], [self.scan])[0]["match"], "ambiguous")
        self.assertEqual(rec.reconcile([self.a], [self.scan, self.scan])[0]["match"], "ambiguous")

    def test_stale_or_inconsistent_scanner_does_not_erase_local_report(self):
        self.track["performance"]["rows"] += 1
        self.assertIn("inconsistent", self.report("reconcile"))
        self.track["utc"] = "2026-12-21 02:00"
        self.assertIn("stale", self.report("profitability"))
        self.assertNotIn("Scanner", self.report("profit"))

    def test_private_chat_only_and_commands_registered(self):
        w = Mock()
        with patch.dict(os.environ, TELEGRAM_CHAT_ID="12"):
            for cmd in ("profit", "profitability", "reconcile", "forward", "fill", "fills", "result", "execution"):
                lw.Watcher.on_update(w, dict(message=dict(chat=dict(id=12, type="group"), date=self.now // 1000,
                                                          text="/" + cmd)), self.now)
                self.assertIn("private", w.say.call_args.args[0])
            w.command.assert_not_called()
        w.track = self.track
        with patch.object(lw, "JOURNAL", str(self.path)):
            self.assertIn("Net unavailable", lw.Watcher.command(w, "profit", "", self.now))
        w._json.return_value = None
        self.assertIn("Waiting", lw.Watcher.command(w, "forward", "", self.now))

    def test_token_setup_and_forced_sync_never_publish_personal_records(self):
        self.record(self.a)
        http = Mock(return_value=Mock(status_code=200, json=lambda: {"permissions": {"push": True}}))
        with patch.dict(os.environ, JOURNAL_GITHUB_TOKEN="test"):
            for remote in (None, "journal/my_trades.csv", "journal/decisions.csv", "journal/shocks.csv"):
                probe = lw.JournalSync(str(self.path), remote=remote, http=http)
                self.assertFalse(probe.push(self.now, force=True)[0])
            http.assert_not_called()
            self.assertTrue(probe.check()[0])
            self.assertEqual(http.call_args.args[0], "GET")

    def test_hourly_scan_reads_operational_files_only(self):
        def fetch(path, **kw):
            self.assertIn(path, (review.HB_FILE, review.SHOCKS, review.DECISIONS))
            if path == review.DECISIONS:
                return "time_utc,week,action,key,coin\n1,W1,promote,S,BTC\n"
        with patch.object(review, "fetch", side_effect=fetch), patch.object(review, "write_health"), \
                patch.object(review, "write") as write, patch.object(sys, "argv", ["journal_review.py"]):
            self.assertEqual(review.main(), 0)
            rv = write.call_args.args[0]
            self.assertTrue(rv["local_only"])
            self.assertEqual(rv["decisions"][0]["key"], "S")
            self.assertNotIn("live_comparison", rv)


if __name__ == "__main__":
    unittest.main()
