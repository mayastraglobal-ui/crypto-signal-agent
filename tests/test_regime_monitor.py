"""Synthetic, offline checks of context displayed by the watcher."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine import regime_monitor as rm  # noqa: E402

H = 3600000
NOW = 20000 * 24 * H + 9000
COIN = "BTC"
UP = "STRONG_BULL"
DOWN = "WEAK_BEAR"


def series(labels, tf):
    step = rm.TF_MS[tf]
    now = NOW // step * step
    return [now - i * step - 1 for i in reversed(range(len(labels)))], labels


def prepared(labels, day=UP, hour=UP):
    pc = dict(recs={}, rg_series={})
    quality = {}
    for tf, history in (("1d", [day]), ("4h", labels), ("1h", [hour])):
        key = COIN, tf
        pc["rg_series"][key] = series(history, tf)
        pc["recs"][tf] = dict(label=history[-1], confidence="moderate", states={"volatility": "normal"},
                              values={"atr_ratio": 1.05})
        quality[key] = {"state": "GOOD"}
    return pc, quality


def sample(labels, **kwargs):
    pc, quality = prepared(labels, **kwargs)
    return rm.snapshot(COIN, pc, quality, NOW)


class Context(unittest.TestCase):
    def test_shift_and_persistence_do_not_treat_strength_as_a_reversal(self):
        start = sample([DOWN, DOWN, UP])
        self.assertIn("downtrend → uptrend (first close)", rm.alert_note(start, 1, NOW))
        snap = sample([DOWN, "WEAK_BULL", UP])
        self.assertIn("uptrend · 2 closes", rm.alert_note(snap, 1, NOW))
        self.assertIn("1D/4H/1H aligned", rm.alert_note(snap, -1, NOW))
        self.assertIn("against 4H", rm.alert_note(snap, -1, NOW))
        self.assertIn("with 4H", rm.alert_note(snap, 1, NOW))
        self.assertEqual(snap["4h"].previous, "downtrend")

    def test_churn_and_conflicts_highlighted_without_rewriting_regime(self):
        pc, quality = prepared([DOWN, UP, DOWN, "RANGE", "WEAK_BULL", UP], hour=DOWN)
        pc["recs"]["4h"]["states"]["volatility"] = "high"
        before = copy.deepcopy(pc)
        snap = rm.snapshot(COIN, pc, quality, NOW)
        note = rm.alert_note(snap, -1, NOW)
        self.assertIn("unstable (4 changes in 6 bars)", note)
        self.assertIn("high volatility", note)
        self.assertIn("1H opposes 4H", note)
        self.assertEqual(before, pc)

    def test_gaps_unknowns_and_incomplete_history_cannot_imply_a_change(self):
        pc, quality = prepared([DOWN, UP, UP])
        pc["rg_series"][COIN, "4h"][0][0] -= 4 * H
        snap = rm.snapshot(COIN, pc, quality, NOW)
        self.assertEqual(snap["4h"].phase(), "uptrend · 2+ closes")
        self.assertIsNone(snap["4h"].changes)
        self.assertIsNone(sample([DOWN, "UNCLEAR", UP])["4h"].previous)
        self.assertEqual(sample(["UNCLEAR"])["4h"].phase(), "unclear")

    def test_expansion_is_separate_from_direction_and_range_has_no_bias(self):
        pc, quality = prepared(["COMPRESSION", "EXPANSION", "EXPANSION"])
        pc["recs"]["4h"]["expansion_dir"] = "down"
        snap = rm.snapshot(COIN, pc, quality, NOW)
        self.assertIn("expansion · 2 closes · latest down · against 4H", rm.alert_note(snap, 1, NOW))
        for label in ("RANGE", "HIGH_VOL_RANGE", "COMPRESSION", "TRANSITION", "UNCLEAR"):
            self.assertNotIn("against 4H", rm.alert_note(sample([label]), 1, NOW))

    def test_future_stale_unsafe_missing_and_separate_expiry(self):
        for offset in (-4 * H, 1, 4 * H):
            pc, quality = prepared([UP])
            pc["rg_series"][COIN, "4h"][0][-1] += offset
            self.assertNotIn("4h", rm.snapshot(COIN, pc, quality, NOW))
        pc, quality = prepared([UP])
        quality[COIN, "4h"]["state"] = "UNSAFE"
        quality[COIN, "1h"]["state"] = "DEGRADED"
        quality.pop((COIN, "1d"))
        self.assertFalse(rm.snapshot(COIN, pc, quality, NOW))
        snap = sample([UP])
        self.assertIn("partial data", rm.alert_note(snap, 1, NOW + H))
        self.assertEqual(rm.alert_note(snap, 1, NOW + 4 * H), "")
        self.assertIn("No fresh", rm.report({}, [COIN], [], {}, "", NOW))

    def test_live_history_exact_strategy_version_and_mapped_timeframe(self):
        watch = [({"id": "X", "version": "1"}, "4h", "LIVE"),
                 ({"id": "Y", "version": "2"}, "15m", "LIVE"),
                 ({"id": "Z", "version": "1"}, "1h", "PAPER")]
        fit = {"X@1|4h": {UP: [35, -0.2]}, "X@2|4h": {UP: [77, 8]},
               "Y@2|15m": {DOWN: [9, 0.15], UP: [33, -2]}}
        snap = sample([DOWN, UP, UP], hour=DOWN)
        text = rm.report({COIN: snap}, [COIN], watch, fit, "btcusdt", NOW)
        self.assertIn("existing regime filter blocks", text)
        self.assertIn("1H WEAK_BEAR · +0.15R avg (9 trades) · small sample", text)
        self.assertNotIn("Z v1", text)
        self.assertNotIn("77 trades", text)
        self.assertIn("ATR 1.05× normal", text)
        self.assertIn("Previous 4H condition · downtrend", text)
        self.assertIn("no matching data", rm.report({COIN: snap}, [COIN], watch, {}, COIN, NOW))
        self.assertIn("watched coin", rm.report({}, [COIN], [], {}, "unknown", NOW))
