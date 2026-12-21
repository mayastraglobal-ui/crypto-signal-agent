"""Priority 14. Selection diagnostics never change scanner or watcher decisions."""
import copy
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import live_watcher as lw
from engine import robustness as rb

NOW = "2026-10-01 01:00"
MS = int(pd.Timestamp(NOW, tz="UTC").timestamp() * 1000)
RELEASE = "2026-11-08 00:00"
LEADER = "A@1.0|1h"


def series():
    noise = np.tile(np.arange(-7, 8) / 7, 8)
    return dict(A=noise + .2, B=noise, C=noise - .2)


def data():
    per, cells = {}, {}
    for key, path in series().items():
        trades = [dict(signal_idx=i*24, exit_idx=i*24 + 1, r=float(r)) for i, r in enumerate(path)]
        per[key, "1.0", "1h"] = {"BTC": trades}
        cells[key + "@1.0|1h"] = dict(status="APPROVED" if key == "A" else "VALIDATION")
    return per, {"1h": {"BTC": 0}}, set(), cells, 100, .05


def audit(previous=None, now=NOW, rows=()):
    return rb.build(now, now, *data(), pd.DataFrame(rows), previous)


def fill(i, **kw):
    t = pd.Timestamp("2026-10-02") + pd.Timedelta(days=i)
    return dict(dict(id=str(i), strategy="A", version="1.0", tf="1h", coin="BTC", direction="LONG",
                     stage="TEST", status="TP1", state="CLOSED", fees_r=.1, result_r=1.,
                     signal_time_utc=str(t)[:16], closed_time_utc=str(t + pd.Timedelta(hours=1))[:16]), **kw)


class Statistics(unittest.TestCase):
    def test_stable_vs_reversing_winners(self):
        result = rb.compare(series(), 100)
        self.assertEqual((result["pbo"], result["splits"], result["leader"]), (0, 70, "A"))
        self.assertEqual(result["rows"][0]["stability"], 1)
        base = series()["B"]
        shift = np.repeat([1., 1., 1., 1., -1., -1., -1., -1.], 15)
        # 36 balanced splits tie for first. An uninformative set must not claim stability.
        sparse = rb.compare(dict(A=base+shift, B=base-shift, C=base), 100)
        self.assertEqual(sparse["splits"], 34)
        self.assertIsNone(sparse["pbo"])
        self.assertIsNone(sparse["leader"])
        shift[:15] += .1
        shift[-15:] -= .1
        mixed = rb.compare(dict(A=base+shift, B=base-shift, C=base), 100)
        self.assertEqual(mixed["pbo"], 1.)
        self.assertEqual(mixed["rows"][0]["stability"], .5)

    def test_deflation_and_multiple_testing(self):
        result = rb.compare(series(), 10)
        more = rb.compare(series(), 1000)
        self.assertGreater(more["benchmark"], result["benchmark"])
        row = result["rows"][0]
        self.assertLess(more["rows"][0]["dsr"], row["dsr"])
        self.assertAlmostEqual(row["adjusted"], min(1., row["p"]*10))
        self.assertAlmostEqual(rb._threshold([-.1, 0., .1], 100), .25307, places=4)
        x = np.tile([-1., 1.], 60)
        self.assertAlmostEqual(rb._evidence(x, 0., 0., 5)["dsr"], .5)
        self.assertAlmostEqual(rb._evidence(x, 0., .1, 5)["dsr"], .5*math.erfc(.1*math.sqrt(119/2)))
        self.assertIsNone(rb._threshold([.1]*3, 100))

    def test_duplicate_paths_sparse_bad_data_and_equal_top(self):
        s = series()
        result = rb.compare(dict(s, D=s["A"], E=np.zeros(120), F=None, G=np.full(120, np.nan),
                                 H=np.r_[np.arange(30), np.zeros(90)]), 100)
        self.assertEqual((result["distinct"], result["eligible"]), (3, 4))
        self.assertEqual(result["rows"][0]["keys"], ["A", "D"])
        self.assertIsNone(result["leader"])
        self.assertIsNone(rb.compare(dict(A=s["A"], B=s["B"]), 10)["pbo"])

    def test_grid_warmup_gaps_and_partial_day(self):
        step = rb.TF_MS["1h"]
        df = pd.DataFrame({"open_time": np.arange(0, 135*rb.DAY + 2*step, step)})
        now = 135*rb.DAY + 2*step
        self.assertEqual(rb.window(df, "1h", now), 360)
        for bad in (df.drop(401), df.iloc[111:], df.iloc[:-3]):
            self.assertIsNone(rb.window(bad, "1h", now))

    def test_cross_block_trade_and_future_excluded(self):
        trades = [dict(signal_idx=s, exit_idx=e, r=r) for s, e, r in
                  [(-1, 0, 99), (0, 24, 2), (359, 360, 100), (2879, 2880, 100)]]
        offsets = dict(BTC=0, ETH=0)
        self.assertIsNone(rb._daily(dict(BTC=trades), offsets, "1h"))
        result = rb._daily(dict(BTC=trades, ETH=[]), offsets, "1h")
        self.assertEqual(result.sum(), 1.)
        self.assertEqual(result[1], 1.)

    def test_bias_confirmation_and_no_input_changes(self):
        per, offsets, confirmed, cells, n, alpha = data()
        before = copy.deepcopy(per)
        confirmed.add("C@1.0")
        result = rb.select(per, offsets, confirmed, cells, n)
        self.assertIsNone(result["1h"]["pbo"])
        offsets["5m"] = {"BTC": 3}
        self.assertEqual(rb.select(per, offsets, confirmed, cells, n)["1h"]["leader"], LEADER)
        cells[LEADER]["bias"] = "lookahead"
        self.assertIsNone(rb.select(per, offsets, confirmed, cells, n)["1h"]["leader"])
        r = rb.build(NOW, NOW, per, offsets, confirmed, cells, n, alpha, None)
        self.assertIn("bias check", rb.telegram(r, "live", MS))
        self.assertEqual(per, before)


class Holdout(unittest.TestCase):
    def test_frozen_selection_no_early_peek_and_immutable_result(self):
        first = audit()
        snapshot = json.loads(json.dumps(first, allow_nan=False))
        self.assertEqual(first["locked"], [LEADER])
        self.assertEqual(first["release"], RELEASE[:10])
        with patch.object(rb, "select", side_effect=AssertionError), patch.object(rb, "_settle", side_effect=AssertionError):
            later = audit(first, "2026-11-07 23:59", [fill(1)])
        self.assertEqual(later, dict(first, utc="2026-11-07 23:59"))
        complete = audit(later, RELEASE, [fill(i) for i in range(10)])
        self.assertEqual(complete["last"]["results"][0]["avg_r"], 1.)
        again = audit(complete, "2026-11-10 00:00", [fill(1, result_r=-50)])
        self.assertEqual(again["last"], complete["last"])
        self.assertEqual(first, snapshot)

    def test_window_boundaries_identity_stage_costs_and_conflicts(self):
        invalid = [fill(-1), fill(30), fill(11, fees_r=None), fill(12, status="NO_TRADE"),
                   fill(13, version="1.1"), fill(14, strategy="B"), fill(15, tf="5m"), fill(16, coin="ETH"),
                   fill(17, closed_time_utc=RELEASE), fill(18, state="EXPIRED"), fill(19), fill(19, result_r=4.)]
        rows = [fill(i) for i in range(10)] + [fill(10, stage="APPROVED")] + invalid
        last = audit(audit(), RELEASE, rows)["last"]
        self.assertEqual(len(last["results"]), 2)
        live, test = last["results"]
        self.assertEqual((live["stage"], live["minutes"], live["avg_r"]), ("LIVE", 1, None))
        self.assertEqual((test["stage"], test["minutes"], test["avg_r"]), ("TEST", 10, 1.))
        self.assertEqual(audit(audit(), RELEASE)["last"]["results"], [])

    def test_damaged_lock_cannot_be_replaced_or_released_early(self):
        for change in (dict(locked=[]), dict(release="2026-10-05"), dict(start="2026-09-30")):
            with self.assertRaises(ValueError):
                audit(dict(audit(), **change), "2026-10-06 00:00")

    def test_same_minute_shared_weight(self):
        first = audit()
        first["panels"]["1h"]["coins"].append("ETH")
        rows = [fill(i) for i in range(10)] + [fill(0, coin="ETH", id="other", result_r=-1.)]
        result = audit(first, RELEASE, rows)["last"]["results"][0]
        self.assertEqual((result["minutes"], result["avg_r"]), (10, .9))

    def test_report_storage_offline_isolation_invalid_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = (tmp, True, NOW, NOW, *data(), None)
            report = rb.publish(*args)
            self.assertEqual(rb.publish(*args), report)
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir()), ["robustness_offline.json", "robustness_offline.md"])
            path = Path(tmp, "robustness_offline.json")
            path.write_text('{"version":99}')
            with self.assertRaises(ValueError):
                rb.publish(*args)
            self.assertEqual(path.read_text(), '{"version":99}')
        with self.assertRaises(ValueError):
            audit(audit(), "2026-09-30 23:59")


class Watcher(unittest.TestCase):
    def test_freshness_html_and_summary(self):
        r = audit()
        self.assertIn("PBO 0.0%", rb.telegram(r, "", MS))
        self.assertIn("DSR", rb.telegram(r, "1H", MS))
        self.assertIn(LEADER, rb.telegram(r, "live", MS))
        self.assertIn("No interim", rb.telegram(r, "forward", MS))
        r["live"] = ["<a&b>"]*400
        text = rb.telegram(r, "live", MS)
        self.assertIn("&lt;a&amp;b&gt;", text)
        self.assertLess(len(text), 4000)
        self.assertIn("Use /robustness", rb.telegram(r, "approve", MS))
        self.assertIn("Waiting", rb.telegram(None, "", MS))
        for t in (MS - 1, MS + 48*3600000 + 1):
            self.assertIn("stale", rb.telegram(r, "", t))

    def test_configured_chat_read_only_and_safe_failure(self):
        w = lw.Watcher.__new__(lw.Watcher)
        w.state = {"alerts": {}, "trades": {}}
        w.say = Mock()
        w._json = Mock(return_value=audit())
        with patch.dict(lw.os.environ, TELEGRAM_CHAT_ID="42"), patch.object(lw, "log"):
            for chat in (50, 42):
                w.on_update(dict(message=dict(chat=dict(id=chat), date=MS // 1000, text="/robustness live")), MS)
            w.say.assert_called_once()
            self.assertIn(LEADER, w.say.call_args.args[0])
            w._json.side_effect = ValueError
            self.assertIn("unavailable", w.command("robustness", "", MS))
        self.assertEqual(w.state, {"alerts": {}, "trades": {}})
        self.assertIn(("main", rb.PATH), lw.SYNC_FILES)
        self.assertIn("engine/robustness.py", lw.CODE_FILES)
        self.assertIn("/robustness", lw.lv.HELP)
