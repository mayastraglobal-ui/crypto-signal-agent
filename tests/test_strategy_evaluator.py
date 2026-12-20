"""Offline checks for the independent strategy review."""
import datetime as dt
import json
import os
import sys
import unittest
from unittest.mock import Mock, patch

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import live_watcher as watcher  # noqa: E402
from engine import strategy_evaluator as ev, weekly_review as weekly  # noqa: E402

NOW = dt.datetime(2026, 12, 18, 12, tzinfo=dt.timezone.utc)
MS = int(NOW.timestamp() * 1000)
KEY = "P01-A@1.0|4h"
BT = dict(avg_r=0.2, n=80, test_avg_r=0.15, test_n=20)
CELLS = {KEY: dict(name="Example", strategy=1, version="V1", coins={"BTC": BT, "ETH": BT})}
PROPOSAL = dict(key=KEY, coin="BTC")


def row(i, result=1., **kw):
    t = NOW - dt.timedelta(days=30-i)
    r = dict(id=str(i), strategy="P01-A", version="1.0", tf="4h", stage="TEST", coin="BTC",
             status="SL" if result < 0 else "TP2", state="CLOSED", fees_r=.1, result_r=result,
             signal_time_utc=t.strftime("%Y-%m-%d %H:%M"),
             closed_time_utc=(t + dt.timedelta(hours=4)).strftime("%Y-%m-%d %H:%M"))
    return dict(r, **kw)


def review(rows, cells=CELLS):
    return ev.build(NOW, pd.DataFrame(rows), cells, {}, [PROPOSAL])["items"][0]


class Evaluator(unittest.TestCase):
    def test_reproducible_and_net_costs_only_once(self):
        rows = [row(i) for i in range(10)]
        item = review(rows)
        self.assertEqual(item, review(rows[::-1]))
        self.assertEqual(item["verdict"], "Review only")
        self.assertAlmostEqual(item["checks"]["Extra 0.05R cost"], .95)
        self.assertTrue(0 < item["checks"]["Model 10th percentile"] < 1)
        json.dumps(item, allow_nan=False)

    def test_stage_version_coin_tf_and_bad_closes(self):
        rows = [row(0), row(0), row(1), row(1, -9), row(2, status="OPEN"),
                row(3, stage="PAPER_TRADING"), row(4, stage="APPROVED"), row(5, version="1.1"),
                row(6, tf="1h"), row(7, coin="ETH"), row(8, state="NO_TRADE"),
                row(9, state="EXPIRED"), row(10, state="AWAITING_FILL"), row(11, id=""),
                row(12, closed_time_utc=""), row(13, signal_time_utc="bad"),
                row(14, closed_time_utc="2026-01-01 01:00"), row(30), row(31), row(15, float("inf"))]
        item = review(rows)
        self.assertEqual((item["n"], item["days"], item["verdict"]), (1, 1, "Collecting"))
        self.assertIsNone(item["checks"]["Model 10th percentile"])
        self.assertEqual(review([])["n"], 0)

    def test_overlapping_closes_do_not_dominate_days(self):
        rows = [row(1, id=str(i)) for i in range(30)]
        rows += [row(1, -1, id="b", signal_time_utc="2026-11-19 12:01"), row(2, -1, id="c")]
        item = review(rows)
        self.assertEqual(item["days"], 2)
        self.assertAlmostEqual(item["checks"]["Mean across days"], -.5)
        self.assertEqual(item["verdict"], "Collecting")

    def test_positive_mean_can_hide_a_single_winner_or_recent_losses(self):
        item = review([row(0, 10)] + [row(i, -.2) for i in range(1, 10)])
        self.assertGreater(item["checks"]["Net per close"], 0)
        self.assertIn("Without best day at or below zero", item["reasons"])
        self.assertIn("Recent third at or below zero", item["reasons"])
        self.assertEqual(item["verdict"], "Challenge")
        thin = review([row(i, .04) for i in range(10)])
        self.assertIn("Extra 0.05R cost at or below zero", thin["reasons"])

    def test_missing_history_and_fees_block_favorable_reading(self):
        rows = [row(i) for i in range(10)]
        self.assertEqual(review(rows, {})["verdict"], "Collecting")
        cells = {KEY: dict(coins={"BTC": dict(BT, test_n=0)})}
        self.assertEqual(review(rows, cells)["verdict"], "Collecting")
        rows[0]["fees_r"] = None
        self.assertIn("incomplete cost records", review(rows)["reasons"])

    def test_registry_monitors_separate_stages_and_empty_cells(self):
        rows = [row(i, stage="PAPER_TRADING") for i in range(20)] + [row(21, stage="APPROVED")]
        cell = dict(test_avg_r=.2, stress_avg_r=-.02, status="PAPER_TRADING")
        result = ev.build(NOW, pd.DataFrame(rows), {}, {KEY: cell}, [])["items"][0]
        self.assertEqual((result["stage"], result["n"], result["verdict"]), ("PAPER", 20, "Challenge"))
        live = dict(cell, stress_avg_r=.1, status="APPROVED")
        items = ev.build(NOW, pd.DataFrame(rows), {}, {KEY: live, KEY+"x": live}, [])["items"]
        self.assertEqual([(r["stage"], r["n"], r["verdict"]) for r in items],
                         [("LIVE", 1, "Collecting"), ("LIVE", 0, "Collecting")])

    def test_proposals_keep_order_and_buttons_even_on_failure(self):
        data = pd.DataFrame([row(i, coin=c, id=f"{i}-{c}", result=r) for i in range(10)
                             for c, r in [("BTC", .04), ("ETH", 1.)]])
        original = data.copy()
        args = (NOW, data, {"cells": CELLS}, {}, {}, [], [])
        rv = weekly.build(*args)
        self.assertEqual([(x["coin"], x["proposal"]) for x in rv["evaluation"]["items"]],
                         [("ETH", 1), ("BTC", 2)])
        self.assertIn("/evaluate TEST", weekly.telegram(rv))
        self.assertIn("Without best day", weekly.render(rv))
        with patch.object(ev, "build", side_effect=ValueError("broken")):
            fallback = weekly.build(*args)
        self.assertIsNone(fallback["evaluation"])
        self.assertEqual(rv["promote"], fallback["promote"])
        self.assertEqual(rv["totals"], fallback["totals"])
        self.assertIn("Ready for", weekly.telegram(fallback))
        pd.testing.assert_frame_equal(data, original)

    def test_watcher_old_future_missing_and_html(self):
        item = review([row(i) for i in range(10)])
        item["key"] = "<mock&>"
        rv = dict(utc="2026-12-18 12:00", evaluation=dict(items=[item]))
        pc = Mock()
        pc._json.return_value = rv
        msg = watcher.Watcher.command(pc, "evaluate", "test 1", MS)
        pc._json.assert_called_once_with("reports/weekly_review.json")
        self.assertIn("&lt;mock&amp;&gt;", msg)
        self.assertIn("Model 10th percentile", msg)
        self.assertIn("proposal", ev.telegram(rv, "", MS))
        for time in [MS+3*3600000+1, MS-3600000]:
            self.assertIn("Verdicts hidden", ev.telegram(rv, "test 1", time))
        for arg in ["test 0", "test 2", "test -1", "nonsense", "test 1 2"]:
            self.assertIn("Use /evaluate", ev.telegram(rv, arg, MS))
        self.assertIn("unavailable", ev.telegram({}, "", MS))
        rv["evaluation"]["items"] *= 200
        self.assertLess(len(ev.telegram(rv, "test", MS)), 3900)


if __name__ == "__main__":
    unittest.main()
