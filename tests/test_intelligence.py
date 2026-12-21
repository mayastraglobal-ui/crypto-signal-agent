"""Priority 13. Forward-only scoring, chronological replay and read-only delivery."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import live_watcher as lw
import scanner as sc
from engine import intelligence as ml

NOW = "2026-12-01 00:00"
LATER = "2026-12-01 02:00"
MS = int(pd.Timestamp(NOW, tz="UTC").timestamp() * 1000)


def row(i, **kw):
    t = pd.Timestamp(NOW) - pd.Timedelta(hours=i * 6)
    return dict(dict(id=str(i), coin="BTC", strategy="A", version="1.0", tf="1h", stage="TEST",
                     direction="LONG" if i % 2 else "SHORT", signal_time_utc=str(t)[:16],
                     planned_entry=100, stop=98, status="TP2" if i % 2 else "SL", state="CLOSED",
                     result_r=1.5 if i % 2 else -1, fees_r=.1,
                     closed_time_utc=str(t + pd.Timedelta(hours=1))[:16]), **kw)


def pending(**kw):
    return dict(row(0, status="OPEN", state="AWAITING_FILL", closed_time_utc="", result_r=np.nan), **kw)


def history(n=50):
    return [row(i) for i in range(1, n + 1)]


def run(rows, ids=("0",), previous=None, now=NOW):
    return ml.build(now, pd.DataFrame(rows), ids, {"0": {"rsi": .5}}, previous)


class Forecast(unittest.TestCase):
    def test_trigger_only_and_cost_in_r(self):
        df = pd.DataFrame(dict(close_time=range(8), _oi=[100] * 6 + [102, 300],
                               _hsrc=[1] * 8, _btc_close=[100] * 6 + [101, 900]))
        feats = pd.DataFrame(dict(rel_vol=[1.] * 7 + [5.], lower_wick_pct=[.4] * 8))
        signal = dict(signal_time=6, dir=-1, rsi=75, entry=100, R=2, limit_bars=3)
        costs = dict(taker=.001, maker=.0002, slip=.0002)
        snapshot = ml.capture(df, feats, 6, signal, costs)
        self.assertEqual(snapshot, dict(oi_pct=2, btc_pct=-1, rel_vol=1, rejection=.4, rsi=-1, cost_r=.07))
        df.loc[0, "_hsrc"] = 2
        self.assertNotIn("oi_pct", ml.capture(df, feats, 6, signal, costs))
        self.assertEqual(ml.capture(df, feats, 7, signal, costs), {})

    def test_no_label_fields_or_revised_execution_in_features(self):
        a = row(1, start=pd.Timestamp(NOW), scan_group="BTC+ETH")
        b = dict(a, status="SL", fees_r=4, result_r=-12, entry=130, current_stop=150, tags="failure")
        self.assertEqual(ml._features(a), ml._features(b))
        self.assertEqual(ml._features(a)["linked_coins"], 1)
        self.assertIn("strategy=A@1.0|1h", ml._features(a))

    def test_training_boundary_duplicates_stage_and_costs(self):
        base = history() + [pending()]
        bad = [row(51, closed_time_utc=NOW), row(52, closed_time_utc=LATER), row(53, fees_r=None),
               row(54, status="EXPIRED"), row(55, state="NO_TRADE"), row(56), row(56, id="copy"),
               row(57, stage="APPROVED"), row(58), row(58, result_r=44), row(59, result_r=np.inf),
               row(800), row(61, status="BROKEN")]
        a, _ = run(base)
        b, report = run(base + bad)
        self.assertEqual(a["forecasts"], b["forecasts"])
        self.assertEqual(b["forecasts"]["0"]["training"]["minutes"], 50)
        self.assertEqual(report["stages"]["LIVE"]["training"]["minutes"], 1)
        for h in (history(19), history(30), [dict(x, result_r=2) for x in history()],
                  [dict(x, stage="PAPER_TRADING") for x in history()]):
            self.assertEqual(run(h + [pending()])[0]["forecasts"]["0"]["scores"], {})

    def test_no_backfill_partial_duplicate_or_resolved_forecasts(self):
        for p in ([pending(result_r=0)], [pending(state="TP1_HIT")], [pending(closed_time_utc=NOW)],
                  [pending(version="")], [pending(signal_time_utc=LATER)], [row(0)],
                  [pending(), pending(id="dup")], [pending(), pending(coin="ETH")]):
            self.assertFalse(run(history() + p)[0]["forecasts"])
        self.assertFalse(run(history() + [pending()], ids=[])[0]["forecasts"])

    def test_freeze_forward_cutoff_and_identity(self):
        ledger, report = run(history() + [pending()])
        self.assertFalse(report["stages"]["TEST"]["check"])
        self.assertTrue(report["stages"]["TEST"]["replay"]["metrics"])
        original = json.loads(json.dumps(ledger, allow_nan=False))
        for p in (row(0, version="2.0"), row(0, closed_time_utc=NOW), row(0, stage="APPROVED"),
                  row(0, fees_r=np.nan), row(0, status="EXPIRED")):
            self.assertFalse(run(history() + [p], previous=ledger, now=LATER)[1]["stages"]["TEST"]["check"])
        again, report = run(history(63) + [row(0)], previous=ledger, now=LATER)
        self.assertEqual(again, original)
        self.assertEqual(ledger, original)
        self.assertEqual(report["stages"]["TEST"]["check"]["linear"]["n"], 1)

    def test_same_minute_order_and_holdout_ties(self):
        new = [pending(), pending(id="alt", coin="ETH", direction="LONG")]
        _, report = run(history() + [row(1, id="tie", coin="ETH")] + new, ["0", "alt"])
        test = report["stages"]["TEST"]
        self.assertEqual(test["replay"]["metrics"]["linear"]["n"], 11)
        self.assertEqual(test["replay"]["training"]["minutes"], 40)
        first, second = test["recent"]
        self.assertGreater(first["score"][0], second["score"][0])
        self.assertGreater(first["score"][1], second["score"][1])

    def test_equal_weight_per_minute_calibration_and_order(self):
        rows = [dict(start=t, scores={"linear": [pred, .5]}, result_r=y)
                for t, pred, y in [(0, 2, 2), (0, 1, 1), (1, 1, -1)]]
        metrics = ml._metrics(rows, "linear")
        self.assertEqual(metrics["mae"], 1.)
        self.assertEqual(metrics["brier"], .25)
        self.assertEqual(metrics["ordering"], 1.)
        self.assertEqual(metrics["calibration"], [dict(n=3, predicted=.5, observed=.5)])
        self.assertIsNone(ml._metrics(rows[:1], "linear")["ordering"])

    def test_challenger_and_fallback_preserve_linear_and_matched_baseline(self):
        with patch.object(ml, "_trees", return_value=np.array([[1., .5]])):
            f = run(history(120) + [pending()])[0]["forecasts"]["0"]
        with patch.object(ml, "_trees", side_effect=ImportError):
            g = run(history(120) + [pending()])[0]["forecasts"]["0"]
        self.assertEqual(g["training"]["tree"], "unavailable")
        self.assertEqual(f["scores"]["linear"], g["scores"]["linear"])
        self.assertAlmostEqual(f["scores"]["blend"][0], (1 + g["scores"]["linear"][0]) / 2, places=4)
        check = ml._evaluate([dict(start=i, result_r=1., scores=a["scores"]) for i, a in enumerate([f, g])])
        self.assertEqual(check["tree"]["n"], 1)
        self.assertEqual(check["linear"]["n"], 2)
        self.assertEqual(check["tree"]["reference"], "linear")

    @unittest.skipUnless(importlib.util.find_spec("lightgbm"), "native LightGBM on Linux CI")
    def test_native_lightgbm(self):
        ledger, _ = run(history(120) + [pending()])
        f = ledger["forecasts"]["0"]
        self.assertEqual(f["training"]["tree"], "shadow")
        self.assertEqual(set(f["scores"]), {"linear", "average", "tree", "blend"})
        self.assertLess(f["scores"]["tree"][1], .5)


class Delivery(unittest.TestCase):
    def test_offline_sidecars_and_safe_failure(self):
        df = pd.DataFrame(history() + [pending()])
        before = df.copy()
        with tempfile.TemporaryDirectory() as tmp, patch.object(sc, "REPORTS", tmp), patch.object(sc, "log"):
            def scan():
                return sc.intelligence_report(pd.Timestamp(NOW, tz="UTC"), df, [pending()], {}, True)
            report = scan()
            files = list(Path(tmp).iterdir())
            self.assertEqual(len(files), 3)
            self.assertTrue(all("_offline." in f.name for f in files))
            self.assertEqual(report, json.loads(Path(tmp, "intelligence_offline.json").read_text()))
            self.assertEqual(scan(), report)
            ledger = Path(tmp, "intelligence_ledger_offline.json")
            ledger.write_text("invalid")
            self.assertIsNone(scan())
            self.assertEqual(ledger.read_text(), "invalid")
        pd.testing.assert_frame_equal(before, df)

    def test_telegram_private_read_only(self):
        w = lw.Watcher.__new__(lw.Watcher)
        w.state = {"alerts": {}, "trades": {}}
        w.say = Mock()
        w._json = Mock(return_value=run(history() + [pending()])[1])
        with patch.dict(lw.os.environ, TELEGRAM_CHAT_ID="42"), patch.object(lw, "log"):
            for chat in (50, 42):
                w.on_update(dict(message=dict(chat=dict(id=chat), date=MS // 1000, text="/intelligence check")), MS)
        w.say.assert_called_once()
        self.assertIn("Forward check", w.say.call_args.args[0])
        self.assertEqual(w.state, {"alerts": {}, "trades": {}})
        self.assertIn(("main", ml.PATH), lw.SYNC_FILES)
        self.assertIn("engine/intelligence.py", lw.CODE_FILES)
        self.assertIn("/intelligence", lw.lv.HELP)
        self.assertIn("/rank", lw.lv.HELP)

    def test_telegram_freshness_and_escaping(self):
        _, r = run(history() + [pending(strategy="A<1>&")])
        self.assertIn("A&lt;1&gt;&amp;", ml.telegram(r, "TEST", MS))
        self.assertIn("Historical replay", ml.telegram(r, "replay test", MS))
        self.assertNotIn("PAPER", ml.telegram(r, "check test", MS))
        self.assertEqual(ml.telegram(r, "approve", MS), ml.USAGE)
        for t in (MS - 1, MS + 10800001):
            self.assertIn("stale", ml.telegram(r, "", t))
        self.assertIn("Waiting", ml.telegram(None, "", MS))
        r["stages"]["TEST"]["recent"] *= 500
        self.assertLess(len(ml.telegram(r, "TEST", MS)), 4000)
