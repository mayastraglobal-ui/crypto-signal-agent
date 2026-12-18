"""Offline checks against an isolated watcher journal and SQLite database."""
import csv
import datetime as dt
import sqlite3
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine import fill_journal, journal  # noqa: E402


class Execution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "test #1.csv"
        self.db = self.path.with_name("actual_fills.sqlite3")
        self.now = int(dt.datetime(2026, 12, 18, 12, tzinfo=dt.timezone.utc).timestamp() * 1000)

    def add(self, aid, plan=None, side="LONG", label="LIVE", strategy="Breakout", coin="BTC",
            time="2026-12-18 11:00", choice="took"):
        events = [("alert", ""), (choice, "")]
        if plan is not None:
            events.append(("plan", plan))
        with self.path.open("a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=journal.COLS)
            if not f.tell():
                writer.writeheader()
            for event, result in events:
                writer.writerow(dict(time_utc=time, alert_id=aid, event=event, label=label, coin=coin,
                                     side=side, strategy=strategy, version="1", entry=100,
                                     stop=98 if side == "LONG" else 102, result_r=result))

    def command(self, cmd="execution", arg=""):
        return fill_journal.command(cmd, arg, self.now, self.path)

    def save(self, aid, values, entered="2026-12-18 11:04"):
        self.assertIn("Saved on this PC", self.command("fill", f"{aid} {entered} {values}"))

    def test_empty_and_invalid_windows_do_not_create_files(self):
        self.assertIn("No matching fills", self.command())
        self.assertIn("Use /execution", self.command(arg="30d all"))
        self.assertFalse(self.db.exists())
        self.assertFalse(self.path.exists())

    def test_long_costs_and_rebate_no_double_counting(self):
        self.add("a", 2)
        self.save("a", "101 105 2 0.6 -0.2")
        csv_before, db_before = self.path.read_bytes(), self.db.read_bytes()
        report = self.command()
        self.assertIn("Net +7.6000 USDT · +1.90R", report)
        self.assertIn("Gross +8.0000 USDT", report)
        self.assertIn("+100.0 bps avg", report)
        self.assertIn("median delay 4 min", report)
        self.assertIn("gap -0.100R", report)
        self.assertIn("entry -0.500R · fees -0.150R · funding +0.050R · exits/other +0.500R", report)
        self.assertIn("Too few matched", report)
        self.assertIn("gap -0.10R", self.command("fills", "a"))
        self.assertEqual((csv_before, db_before), (self.path.read_bytes(), self.db.read_bytes()))

    def test_short_pending_plan_and_corrected_record(self):
        self.add("short", 0, side="SHORT", coin="ETH", strategy="A&B")
        self.save("short", "99 105 1 2 0")
        self.save("short", "101 102 1 -0.1 0.3")
        self.add("pending")
        self.save("pending", "100 104 2 0 0")
        self.add("missing")
        report = self.command()
        self.assertIn("2 in view · 1 taken alerts without fills", report)
        self.assertIn("Net +6.8000 USDT · +1.40R · +0.70R avg · 1/2 wins", report)
        self.assertIn("1/2 matched", report)
        self.assertIn("plan before fees +0.000R · net -0.600R · gap -0.600R", report)
        self.assertIn("entry +0.500R · fees +0.050R · funding -0.150R · exits/other -1.000R", report)
        self.assertIn("ETH · 1 · -0.60R avg · -100.0 bps", report)
        self.assertIn("A&amp;B@1", report)

    def test_entry_windows_and_ineligible_alerts(self):
        for aid, date in [("a", "12-11 12:00"), ("b", "12-11 11:59"), ("c", "10-01 10:00")]:
            self.add(aid, time="2026-09-01 00:00")
            self.save(aid, "100 101 1 0 0", "2026-" + date)
        for label, choice in [("TEST", "took"), ("PAPER", "took"), ("LIVE", "skipped")]:
            self.add(label, label=label, choice=choice)
            self.assertIn("Choose a LIVE", self.command("fill", label + " 2026-12-18 11:00 100 103 1 0 0"))
        for window, n in [("7d", 1), ("30d", 2), ("90D", 3), ("all", 3)]:
            self.assertIn(f"{n} in view · 0 taken", self.command(arg=window))

    def test_bad_record_does_not_hide_valid_fills_and_message_is_bounded(self):
        for i in range(8):
            self.add(str(i), plan=1, strategy=str(i) + "&"*50, coin=str(i) + "<"*50)
            self.save(str(i), "100 102 1 0 0")
        with closing(sqlite3.connect(self.db)) as conn, conn:
            conn.execute("UPDATE fills SET quantity = -1 WHERE alert_id='0'")
        report = self.command()
        self.assertIn("Excluded 1 invalid", report)
        self.assertIn("7/7 matched", report)
        self.assertIn("2 more groups", report)
        self.assertLess(len(report), 4000)
