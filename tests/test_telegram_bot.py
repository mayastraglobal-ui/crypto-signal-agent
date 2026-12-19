"""Telegram commands, alert buttons and the trade follow-up (roadmap step 4, operator request 2026-10-06).
Offline: Telegram is mocked, prices are made up."""
import copy
import os
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import live_watcher as LW  # noqa: E402
import scanner as sc  # noqa: E402
from engine import follow as fl  # noqa: E402
from engine import live as lv  # noqa: E402

M5 = 300_000
T0 = 1_791_158_400_000                                              # 2026-10-05 00:00 UTC
TP_CFG = dict(move_stop_to_breakeven_after_tp1=True, move_stop_to_tp1_after_tp2=True)


def alert(d=1, entry=100.0, R=1.0, tps=(102.0, 103.0), split=(0.5, 0.5), tf="5m", max_hold=12, label="PAPER"):
    return dict(label=label, coin="SOL", inst="SOL-USDT-SWAP", d=d, tf=tf, strategy="S", version="1.0", entry=entry,
                R=R, tps=list(tps), split=list(split), max_hold=max_hold, close_ms=T0 - 1, sent_ms=T0 + 9000)


def bars(rows, start=T0):
    """rows = [(open, high, low, close)] -> 5m candles from start."""
    return [dict(open_time=start + i * M5, open=o, high=h, low=lo, close=c, close_time=start + (i + 1) * M5 - 1)
            for i, (o, h, lo, c) in enumerate(rows)]


class Follow(unittest.TestCase):
    def test_channel_only_closes_remainder_after_tp1_and_stop_still_wins(self):
        trade = fl.open_trade(dict(alert(), chan_n=10), "a", T0)
        fl.step(trade, bars([(100, 102, 99.5, 101)]))
        self.assertEqual(trade["remaining"], 0.5)
        stopped = copy.deepcopy(trade)
        bar = bars([(101, 101.2, 100.2, 100.5)], start=T0 + M5)[0]
        events = fl.step(trade, [dict(bar, chan_exit=True)])
        self.assertEqual(events[0]["kind"], "channel")
        self.assertAlmostEqual(events[0]["result_r"], 1.25)
        events = fl.step(stopped, [dict(bar, low=99.9, chan_exit=True)])
        self.assertEqual(events[0]["kind"], "stop")

    def test_channel_break_before_limit_fill_does_not_close_trade(self):
        trade = fl.open_trade(dict(alert(), chan_n=2, limit_bars=5), "a", T0)
        prior = bars([(102, 103, 101.5, 102)] * 2, start=T0 - 2*M5)
        series = prior + bars([(102, 102, 100.5, 101), (101, 101, 99.8, 100),
                               (100, 101, 100, 100.5), (100.5, 101, 99.5, 99.6)])
        df = pd.DataFrame(series)
        marked = df.assign(**LW.channel_on_5m(df, df, 2, 1, T0)).to_dict("records")
        self.assertEqual([ev["kind"] for ev in fl.step(trade, marked[:-1])], ["fill", "line"])
        self.assertFalse(trade["closed"])
        self.assertEqual(fl.step(trade, marked[-1:])[0]["kind"], "channel")

    def test_tp1_moves_the_stop_to_entry_then_stopped_at_entry(self):
        t = fl.open_trade(alert(), "a1", T0, TP_CFG)
        ev = fl.step(t, bars([(100, 101, 99.5, 100.5), (100.5, 102.2, 100.4, 101.5), (101.5, 101.6, 99.9, 100.2)]))
        self.assertEqual([e["kind"] for e in ev], ["tp", "stop"])
        self.assertEqual(ev[0]["stop"], 100.0)                                 # break-even after TP1
        self.assertAlmostEqual(ev[1]["result_r"], 0.5 * 2.0)                   # half closed at 2R, rest at entry
        self.assertTrue(t["closed"])
        self.assertIn("Move the stop-loss to <b>entry 100.00</b>", fl.text(t, ev[0]))
        self.assertIn("Stopped at entry", fl.text(t, ev[1]))
        self.assertIn("+1.0R", fl.text(t, ev[1]))

    def test_stop_first_when_stop_and_target_touch_in_one_candle(self):
        t = fl.open_trade(alert(d=-1, tps=(98.0, 97.0)), "a1", T0, TP_CFG)
        ev = fl.step(t, bars([(100, 101.5, 97.5, 99)]))                        # both the stop and TP1 touched
        self.assertEqual([e["kind"] for e in ev], ["stop"])
        self.assertAlmostEqual(ev[0]["result_r"], -1.0)
        self.assertIn("Stop-loss hit", fl.text(t, ev[0]))

    def test_time_stop_and_candles_are_never_counted_twice(self):
        t = fl.open_trade(alert(max_hold=3), "a1", T0, TP_CFG)
        b = bars([(100, 100.5, 99.5, 100.2)] * 3)
        self.assertEqual(fl.step(t, b[:2]), [])
        self.assertEqual(fl.step(t, b[:2]), [])                                # same candles again: nothing new
        ev = fl.step(t, b)
        self.assertEqual([e["kind"] for e in ev], ["time"])
        self.assertAlmostEqual(ev[0]["result_r"], 0.2)
        self.assertIn("Time stop", fl.text(t, ev[0]))

    def test_follows_from_when_the_operator_took_it(self):
        t = fl.open_trade(alert(), "a1", T0 + 2 * M5 + 60_000, TP_CFG)          # pressed during the 3rd candle
        ev = fl.step(t, bars([(100, 100, 98, 99)] + [(100, 100.5, 99.5, 100)] * 3))   # the stop before: not counted
        self.assertEqual(ev, [])

    def test_same_result_as_the_backtest_rules(self):
        """The follow-up must manage a trade exactly like scanner.simulate_trade (costs set to 0)."""
        cfg = copy.deepcopy(sc.load_config() if hasattr(sc, "load_config") else LW.yaml.safe_load(
            open(os.path.join(ROOT, "config.yaml"))))
        for side in ("long", "short"):
            cfg["costs"][side].update(taker_fee_pct=0, maker_fee_pct=0, slippage_pct=0, funding_pct_per_8h=0)
        cfg["costs"]["short"]["funding_real_x"] = 1.0
        rng = np.random.default_rng(3)
        checked = 0
        for k in range(300):
            d = 1 if k % 2 else -1
            c = 100 * np.exp(np.cumsum(rng.normal(0, 0.004, 60)))
            o = np.r_[100.0, c[:-1]]
            h = np.maximum(o, c) * (1 + rng.uniform(0, 0.003, 60))
            lo = np.minimum(o, c) * (1 - rng.uniform(0, 0.003, 60))
            R, entry = 0.6, 100.0
            tps = [entry + d * r * R for r in (1.0, 2.0, 3.0)]
            sim = sc.simulate_trade(o, h, lo, c, 0, d, entry, R, cfg, 40, 1 / 12, tps=tps, split=[0.4, 0.3, 0.3])
            t = fl.open_trade(alert(d=d, R=R, tps=tps, split=(0.4, 0.3, 0.3), max_hold=40), "x", T0, TP_CFG)
            ev = fl.step(t, bars(list(zip(o, h, lo, c))))
            if sim is None:
                self.assertFalse(t["closed"])
                continue
            checked += 1
            self.assertTrue(t["closed"])
            self.assertAlmostEqual(ev[-1]["result_r"], sim["r"], places=9)
            self.assertEqual(ev[-1]["at_ms"], T0 + (sim["exit_idx"] + 1) * M5)
        self.assertGreater(checked, 200)


class Helpers(unittest.TestCase):
    def test_status_separates_strategy_timeframes(self):
        info = dict(feed="offline", started_ms=T0, now_ms=T0, coins=[], open_trades=0, alerts_today=0,
                    tests_on=False, watch=[("A", "4h", "LIVE"), ("B", "1h", "PAPER"),
                                           ("B", "4h", "PAPER"), ("C", "1h", "TEST"), ("D", "1h", "CHECK")])
        status = lv.status_text(info)
        self.assertIn("🟡 <b>PAPER: 2</b>\n• B 1h\n• B 4h\n🟢 <b>LIVE: 1</b>\n• A 4h\n🔵 <b>TEST: 1</b>", status)
        self.assertIn("CHECK: 1</b>\n• D 1h", status)
        self.assertIn("TEST alerts: OFF", status)
        empty = lv.status_text(dict(info, watch=[]))
        for stage in ("PAPER", "LIVE", "TEST"):
            self.assertIn(f"<b>{stage}: 0</b>", empty)

    def test_commands_and_durations(self):
        self.assertEqual(lv.parse_command("/Pause@my_bot 2h"), ("pause", "2h"))
        self.assertEqual(lv.parse_command("/status"), ("status", ""))
        self.assertEqual(lv.parse_command("hello"), (None, "hello"))
        self.assertIsNone(lv.parse_duration(""))
        self.assertEqual(lv.parse_duration("2"), 2 * 3_600_000)
        self.assertEqual(lv.parse_duration("90m"), 90 * 60_000)
        for bad in ("abc", "-1", "9d", "200h"):
            with self.assertRaises(ValueError):
                lv.parse_duration(bad)

    def test_buttons(self):
        first = lv.choice_buttons("a1")["inline_keyboard"]
        self.assertEqual([b["callback_data"] for b in first[0]], ["took|a1", "skip|a1"])
        took = lv.choice_buttons("a1", "took")["inline_keyboard"]
        self.assertIn("✓", took[0][0]["text"])
        self.assertEqual(took[1][0]["callback_data"], "closed|a1")
        self.assertEqual(len(lv.choice_buttons("a1", "done")["inline_keyboard"][0]), 1)
        for row in took:
            for b in row:
                self.assertLessEqual(len(b["callback_data"].encode()), 64)      # Telegram's limit


class Bot(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        patches = [mock.patch.object(LW, "STATE", os.path.join(self.tmp.name, "state.json")),
                   mock.patch.object(LW, "JOURNAL", os.path.join(self.tmp.name, "journal", "my_trades.csv")),
                   mock.patch.dict(os.environ, {"TELEGRAM_BOT_TOKEN": "1:x", "TELEGRAM_CHAT_ID": "42"}),
                   mock.patch.object(LW, "log")]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        self.now = T0 + 9000
        self.w = LW.Watcher(LW.SyntheticSwap(), send=True, git=False, now_fn=lambda: self.now)
        self.sent, self.api = [], []
        p1 = mock.patch.object(LW, "telegram_message",
                               side_effect=lambda text, *a, **k: self.sent.append((text, k.get("buttons"))) or (True, "", 77))
        p2 = mock.patch.object(LW, "tg_api", side_effect=lambda method, payload, *a, **k: self.api.append(
            (method, payload)) or (True, {}))
        for p in (p1, p2):
            p.start()
            self.addCleanup(p.stop)

    def tearDown(self):
        self.tmp.cleanup()

    def msg(self, text, chat=42, age_s=0):
        return dict(update_id=1, message=dict(chat=dict(id=chat), date=(self.now // 1000) - age_s, text=text))

    def press(self, data):
        return dict(update_id=2, callback_query=dict(id="q", data=data, message=dict(chat=dict(id=42), message_id=77)))

    def test_status_help_and_unknown(self):
        self.w.on_update(self.msg("/status"), self.now)
        self.assertIn("Live watcher running", self.sent[-1][0])
        self.assertRegex(self.sent[-1][0], r"Watching|LIVE / PAPER: none yet")   # wording depends on reports/program.json
        self.w.on_update(self.msg("/help"), self.now)
        self.assertIn("/pause", self.sent[-1][0])
        self.w.on_update(self.msg("/nonsense"), self.now)
        self.assertIn("/help", self.sent[-1][0])

    def test_failed_regime_update_drops_old_context_and_still_produces_signals(self):
        self.w.coins, self.w.extra, self.w.watch = ["BTC"], [], []
        self.w.regime_snapshots = {"BTC": {"4h": object()}}
        with mock.patch.object(self.w, "update"), mock.patch.object(self.w, "coin_data", return_value=("BTCUSDT", {}, {})), \
                mock.patch.object(sc, "load_derivs", return_value={}), mock.patch.object(sc, "btc_frames"), \
                mock.patch.object(sc, "market_breadth"), mock.patch.object(sc, "prepare_coin", return_value={}), \
                mock.patch.object(self.w, "keep_structure"), mock.patch.object(self.w, "confirmations", return_value=[]), \
                mock.patch.object(self.w, "signals", return_value=[alert(label="LIVE")]), \
                mock.patch.object(LW.regime_monitor, "snapshot", side_effect=ValueError()):
            alerts = self.w.scan(self.now, T0, ["1h"], ["1h"])
        self.assertEqual(alerts, [alert(label="LIVE")])
        self.assertEqual(self.w.regime_snapshots, {})

    def test_regime_report_uses_cached_scan_and_respects_chat(self):
        self.w.coins = ["BTC"]
        self.w.on_update(self.msg("/regime", chat=99), self.now)
        self.assertEqual(self.sent, [])
        self.w.on_update(self.msg("/regime"), self.now)
        self.assertIn("No fresh", self.sent[-1][0])
        self.assertIn("/regime", lv.HELP)
        self.assertIn("engine/regime_monitor.py", LW.CODE_FILES)
        reading = LW.regime_monitor.Reading(T0 - 1, "STRONG_BULL", 1, "strong", "high", 1.5, 2, "range", 1)
        self.w.regime_snapshots = {"BTC": {"4h": reading}}
        before = copy.deepcopy(self.w.state)
        with mock.patch.object(self.w.feed, "candles") as fetch:
            self.w.on_update(self.msg("/regime btc"), self.now)
            self.assertIn("4H uptrend", self.sent[-1][0])
            self.assertIn("ATR 1.50", self.sent[-1][0])
            fetch.assert_not_called()
        self.assertEqual(before, self.w.state)

    def test_regime_note_cannot_change_delivery_buttons_or_push_out_risk_text(self):
        a = dict(alert(), size={}, risk_pct=0.5, zone_r=0.2, regimes={}, warnings=["original warning"])
        old = copy.deepcopy(a)
        with mock.patch.object(LW.regime_monitor, "alert_note", side_effect=["Context", OSError(), "x" * 4000]), \
                mock.patch.object(LW.signal_rank, "alert_note", return_value="Rank"):
            self.w.deliver([a, dict(a, coin="ETH"), dict(a, coin="BTC")], self.now)
        self.assertEqual(len(self.sent), 3)
        self.assertIn("Context", self.sent[0][0])
        for (text, buttons), aid in zip(self.sent, self.w.state["alerts"]):
            self.assertIn("Rank", text)
            self.assertIn("original warning", text)
            self.assertIn("You place the order yourself", text)
            self.assertLessEqual(len(text), 4000)
            self.assertEqual(buttons, lv.choice_buttons(aid))
        self.assertEqual(a, old)

    def test_rank_annotations_are_optional_and_keep_buttons_and_delivery_order(self):
        a = dict(alert(), size={}, risk_pct=0.5, zone_r=0.2, regimes={}, warnings=[])
        b = dict(a, coin="ETH")
        with mock.patch.object(LW.signal_rank, "alert_note", side_effect=["Rank sample", OSError()]):
            self.w.deliver([a, b], self.now)
        self.assertIn("Rank sample", self.sent[0][0])
        self.assertIn("LONG SOL", self.sent[0][0])
        self.assertEqual(self.sent[1][0], lv.message(b))
        for (_, buttons), aid in zip(self.sent, self.w.state["alerts"]):
            self.assertEqual(buttons, lv.choice_buttons(aid))
        self.assertEqual(len(self.w.state["shadow"]), 2)
        self.assertNotIn("rank", a)

    def test_rank_respects_chat_and_cannot_truncate_original_or_score_blocked_live(self):
        a = dict(alert(label="LIVE"), levels=[101], size={}, risk_pct=0.5, zone_r=0.2, regimes={}, warnings=[])
        with mock.patch.object(self.w, "_json", return_value={}), mock.patch.object(
                LW.signal_rank, "alert_note", return_value="x" * 4000) as score:
            self.w.deliver([a, dict(a, levels=[])], self.now)
        score.assert_called_once()
        self.assertFalse(self.sent[0][1])
        self.assertEqual(self.sent[1][0], lv.message(dict(a, levels=[])))
        self.assertTrue(self.sent[1][1])
        before = copy.deepcopy(self.w.state)
        self.w.on_update(self.msg("/rank", chat=99), self.now)
        self.assertEqual(len(self.sent), 2)
        self.w.on_update(self.msg("/rank"), self.now)
        self.assertIn("Learning", self.sent[-1][0])
        self.w.on_update(self.msg("/rank check"), self.now)
        self.assertIn("historical replay", self.sent[-1][0])
        self.assertIn("/rank", lv.HELP)
        self.assertEqual(self.w.state, before)

    def test_execution_private_chat_only_and_no_state_changes(self):
        before = copy.deepcopy(self.w.state)
        self.w.on_update(self.msg("/execution", chat=99), self.now)
        self.assertEqual(self.sent, [])
        msg = self.msg("/execution@my_bot 30d")
        msg["message"]["chat"]["type"] = "group"
        self.w.on_update(msg, self.now)
        self.assertIn("private chat", self.sent[-1][0])
        msg["message"]["chat"]["type"] = "private"
        self.w.on_update(msg, self.now)
        self.assertIn("last 30d", self.sent[-1][0])
        self.assertIn("/execution", lv.HELP)
        self.assertEqual(self.w.state, before)

    def test_only_the_operators_chat_and_no_old_messages(self):
        self.w.on_update(self.msg("/status", chat=99), self.now)
        self.w.on_update(self.msg("/status", age_s=3600), self.now)
        self.w.on_update(dict(update_id=3, callback_query=dict(id="q", data="took|x",
                                                               message=dict(chat=dict(id=99), message_id=1))), self.now)
        self.assertEqual(self.sent, [])
        self.assertEqual(self.w.state["trades"], {})

    def test_pause_holds_new_alerts_but_not_followups(self):
        self.w.on_update(self.msg("/pause 2h"), self.now)
        self.assertIn("paused until", self.sent[-1][0])
        self.assertTrue(self.w.paused(self.now))
        n = len(self.sent)
        self.w.deliver([dict(alert(), size={}, risk_pct=0.5, zone_r=0.2, regimes={}, warnings=[])], self.now)
        self.assertEqual(len(self.sent), n)                                     # held back
        self.w.pause_check(self.now + 3 * 3_600_000)                            # the pause ends by itself
        self.assertFalse(self.w.paused(self.now + 3 * 3_600_000))
        self.assertIn("pause is over", self.sent[-1][0])
        self.w.on_update(self.msg("/pause"), self.now)
        self.assertEqual(self.w.state["paused_until"], -1)
        self.w.on_update(self.msg("/resume"), self.now)
        self.assertFalse(self.w.paused(self.now))

    def test_live_batch_reserves_only_successful_alerts(self):
        groups = dict.fromkeys(["BTC", "ETH", "SOL", "XRP"], "group")
        snapshot = dict(updated_utc="2026-10-05 00:00", groups=groups)
        live = dict(alert(label="LIVE"), size={}, risk_pct=0.5, zone_r=0.2, regimes={}, warnings=[])
        with mock.patch.object(self.w, "_json", return_value=snapshot):
            self.w.deliver([dict(live, coin=c) for c in groups] + [dict(live, label="PAPER")], self.now)
            self.assertEqual([bool(b) for _, b in self.sent], [True, False, False, False, True])
            self.assertIn("correlated", self.sent[1][0])
            self.assertEqual(len(self.w.state["alerts"]), 2)
            with mock.patch.object(self.w, "say", side_effect=[(False, "error", None), (True, "", 8)]) as send:
                self.w.deliver([live, dict(live, coin="XRP")], self.now)
                self.assertTrue(send.call_args.args[1])
                self.assertEqual(len(self.w.state["alerts"]), 3)

    def test_live_path_uses_signal_candle_and_scanner_margin(self):
        feats = pd.DataFrame(dict(support=[99, 80], smc_liq_below=[np.nan, 70],
                                  resistance=[np.nan, 120], smc_liq_above=[101, 130]))
        with mock.patch.object(self.w, "_json", return_value={}):
            for d in (-1, 1):
                a = alert(d=d, label="LIVE", tps=[100 + 2*d])
                a["levels"] = LW.rk.path_levels(feats, 0, d)
                self.assertEqual(a["levels"], [100 + d])
                self.assertEqual(self.w.live_blocks(a, self.now), [LW.rk.STEPS["path"]])
                for label in ("PAPER", "TEST"):
                    self.assertFalse(self.w.live_blocks(dict(a, label=label), self.now))
                self.assertFalse(self.w.live_blocks(dict(a, gate="playbook"), self.now))
                clear = dict(a, levels=[100 - d, 100, 100 + 1.96*d, 100 + 2*d, 100 + 3*d])
                self.assertFalse(self.w.live_blocks(clear, self.now))
                with mock.patch.dict(self.w.RK, path_margin_r=0.01):
                    self.assertIn(LW.rk.STEPS["path"], self.w.live_blocks(clear, self.now))
        self.assertEqual(LW.rk.path_levels(pd.DataFrame({"support": [np.nan]}), 0, -1), [])

    def test_blocked_live_notice_has_no_buttons_journal_or_reservation(self):
        a = dict(alert(label="LIVE", d=-1, tps=[98, 97]), levels=[99], size={}, risk_pct=0.5,
                 zone_r=0.2, regimes={}, warnings=[])
        with mock.patch.object(self.w, "_json", return_value={}), mock.patch.object(self.w, "journal") as journal:
            self.w.deliver([a, dict(a, levels=[95])], self.now)
            self.assertEqual(len(self.sent), 2)
            self.assertIn(LW.rk.STEPS["path"], self.sent[0][0])
            self.assertFalse(self.sent[0][1])
            self.assertTrue(self.sent[1][1])
            self.assertEqual(len(self.w.state["alerts"]), 1)
            self.assertEqual(len(self.w.state["shadow"]), 1)
            journal.assert_called_once()
            saved = next(iter(self.w.state["alerts"].values()))
            self.assertEqual(saved["levels"], [95])
            self.assertFalse(self.w.live_blocks(saved, self.now))
            self.assertFalse(self.w.live_blocks(alert(label="LIVE"), self.now))  # pre-upgrade alert

    def test_merge_prefers_an_unblocked_variant_and_keeps_all_blocked_notice(self):
        a = dict(alert(label="LIVE"), levels=[101])
        b = dict(a, strategy="other", levels=[104])
        self.w.cell_avg = {"S@1.0|5m": 1.0}
        best, = self.w.merge_same([a, b])
        self.assertEqual((best["strategy"], best["same"]), ("other", []))
        blocked = self.w.merge_same([a, dict(b, levels=[101])])
        self.w.deliver(blocked, self.now)
        self.assertEqual(len(self.sent), 1)
        self.assertIn(LW.rk.STEPS["path"], self.sent[0][0])
        self.assertFalse(self.sent[0][1])
        paper, = self.w.merge_same([dict(x, label="PAPER") for x in (a, b)])
        self.assertEqual(paper["strategy"], "S")

    def test_live_portfolio_limits_and_stale_groups(self):
        live = alert(label="LIVE")
        self.w.state["trades"] = {"1": dict(live, coin="BTC"), "2": alert(label="TEST")}
        with mock.patch.object(self.w, "_json", return_value={"groups": {"BTC": "a", "SOL": "b"}}):
            self.assertIn("current correlation data unavailable", self.w.live_blocks(live, self.now))
            self.assertFalse(self.w.live_blocks(alert(d=-1, tps=[98], label="LIVE"), self.now))
            self.assertTrue(self.w.live_blocks(dict(live, coin="BTC"), self.now))
            self.assertFalse(self.w.live_blocks(alert(label="PAPER"), self.now))
            self.w.state["trades"].update({"3": dict(live, coin="ETH"), "4": dict(live, coin="XRP")})
            self.assertIn(LW.rk.STEPS["heat"], self.w.live_blocks(live, self.now))
        with mock.patch.object(self.w, "_json", return_value={"halts": ["day_halt"], "suspended": ["S@1.0|5m"]}):
            reasons = self.w.live_blocks(dict(live, tps=[101]), self.now)
            self.assertIn("scanner loss limit active", reasons)
            self.assertIn("strategy suspended", reasons)
            self.assertIn("TP1 below 2R", reasons)

    def test_took_it_follows_the_trade_to_the_end_and_records_it(self):
        self.w.deliver([dict(alert(), size={}, risk_pct=0.5, zone_r=0.2, regimes={}, warnings=[])], self.now)
        text, buttons = self.sent[-1]
        self.assertIn("PAPER · LONG SOL", text)
        aid = buttons["inline_keyboard"][0][0]["callback_data"].split("|")[1]
        self.w.on_update(self.press(f"took|{aid}"), self.now)
        self.assertIn(aid, self.w.state["trades"])
        self.assertIn("Following your LONG SOL", self.sent[-1][0])
        edit = [p for m, p in self.api if m == "editMessageReplyMarkup"][-1]
        self.assertEqual(edit["reply_markup"]["inline_keyboard"][1][0]["callback_data"], f"closed|{aid}")
        df = pd.DataFrame(bars([(100, 101, 99.5, 100.5), (100.5, 102.2, 100.4, 101.5), (101.5, 103.5, 101.4, 103)]))
        self.now = T0 + 3 * M5 + 9000
        with mock.patch.object(LW.Watcher, "update", return_value=df):
            self.w.follow(self.now)
        texts = [t for t, _ in self.sent]
        self.assertTrue(any("TP1 hit" in t for t in texts))
        self.assertTrue(any("TP2 hit" in t and "+2.5R" in t for t in texts))
        self.assertEqual(self.w.state["trades"], {})
        self.assertEqual(self.w.state["alerts"][aid]["choice"], "done")
        self.assertAlmostEqual(self.w.state["results"][-1]["r"], 2.5)
        self.w.on_update(self.msg("/trades"), self.now)
        self.assertIn("+2.5R", self.sent[-1][0])
        with open(LW.JOURNAL) as f:
            rows = f.read().splitlines()
        self.assertEqual(rows[0].split(",")[:3], ["time_utc", "alert_id", "event"])
        self.assertEqual([r.split(",")[2] for r in rows[1:]], ["alert", "took", "tp1", "tp2", "plan"])
        self.assertEqual(rows[-1].split(",")[-1], "2.5")                         # the silent plan follow-up agrees
        self.assertEqual(self.w.state["shadow"], {})
        self.w.on_update(self.press(f"skip|{aid}"), self.now)                  # finished: the choice is final
        self.assertEqual(self.w.state["alerts"][aid]["choice"], "done")

    def test_channel_exit_from_live_alert_to_telegram_and_journal(self):
        h4 = 48 * M5
        end = T0 + h4
        for name in ("donchian_breakout", "donchian_breakout-VEXIT", "donchian_breakout-VEXIT-FDISP"):
            for d in (1, -1):
                with self.subTest(strategy=name, direction=d):
                    card = self.w.cards[f"{name}@1.0"]
                    n = fl.channel_exit(card, d)
                    self.assertEqual(n, 10)
                    live = dict(alert(d=d, tf="4h", label="LIVE", tps=[100 + 2 * d, 100 + 3 * d]),
                                strategy=name, chan_n=n, size={}, risk_pct=0.5, zone_r=0.2, regimes={}, warnings=[])
                    self.w.deliver([live], self.now)
                    aid = self.sent[-1][1]["inline_keyboard"][0][0]["callback_data"].split("|")[1]
                    self.w.on_update(self.press(f"took|{aid}"), self.now)
                    self.assertEqual(self.w.state["trades"][aid]["chan_n"], n)
                    self.assertEqual(self.w.state["shadow"][aid]["chan_n"], n)
                    # Ten previous bars span 99.8 to 100.2. Cross the channel without hitting the stop.
                    close = 100 - d * 0.5
                    higher = pd.DataFrame(dict(close_time=[end - i * h4 - 1 for i in range(n, -1, -1)],
                                               low=[99.8] * n + [min(99.8, close)],
                                               high=[100.2] * n + [max(100.2, close)], close=[100] * n + [close]))
                    lower = pd.DataFrame(bars([(100, 100.6, 99.4, close)] * 2, start=end - 2 * M5))
                    frames = {"5m": lower, "4h": higher}
                    with mock.patch.object(self.w, "update", side_effect=lambda coin, tf, now: frames[tf]):
                        self.w.follow(end - M5)
                        self.assertIn(aid, self.w.state["trades"])
                        self.w.follow(end)
                        self.w.follow(end + M5)
                    self.assertNotIn(aid, self.w.state["trades"])
                    self.assertNotIn(aid, self.w.state["shadow"])
                    self.assertIn("Trend exit", self.sent[-1][0])
                    self.assertEqual(self.w.state["results"][-1]["r"], -0.5)
                    with open(LW.JOURNAL) as f:
                        rows = [r for r in LW.jr.read(f.read()) if r["alert_id"] == aid]
                    self.assertEqual([r["event"] for r in rows], ["alert", "took", "channel", "plan"])
                    self.assertEqual(LW.jr.trades(rows)[0]["follow_r"], -0.5)

    def test_restore_channel_for_pre_upgrade_trades_on_restart(self):
        old = dict(alert(tf="4h", label="LIVE"), strategy="donchian_breakout-VEXIT")
        aid = self.w._remember(old)
        self.w.state["alerts"][aid].pop("chan_n", None)
        trade = fl.open_trade(old, aid, self.now)
        trade.update(checked_ms=T0 + 48 * M5, hit=1, remaining=0.5, stop=100)
        self.w.state["trades"][aid] = trade
        self.w.state["shadow"][aid] = dict(trade)
        self.w.state["shadow"]["other"] = dict(trade, version="9.9")
        self.w.state["shadow"]["saved"] = dict(trade, chan_n=20)
        self.w._save_state()
        restored = LW.Watcher(LW.SyntheticSwap(), send=True, git=False, now_fn=lambda: self.now)
        self.assertEqual(restored.state["alerts"][aid]["chan_n"], 10)
        for group in ("trades", "shadow"):
            self.assertEqual(restored.state[group][aid], dict(trade, chan_n=10, chan_from=trade["checked_ms"]))
        self.assertIsNone(restored.state["shadow"]["other"]["chan_n"])
        self.assertEqual(restored.state["shadow"]["saved"]["chan_n"], 20)
        sid = restored.twin_5m(dict(old, chan_n=10), self.now)
        self.assertEqual(restored.state["shadow"][sid]["chan_n"], 10)

    def test_skip_and_closed_it(self):
        self.w.deliver([dict(alert(), size={}, risk_pct=0.5, zone_r=0.2, regimes={}, warnings=[])], self.now)
        aid = self.sent[-1][1]["inline_keyboard"][0][0]["callback_data"].split("|")[1]
        self.w.on_update(self.press(f"took|{aid}"), self.now)
        self.w.on_update(self.press(f"skip|{aid}"), self.now)                  # changed their mind
        self.assertEqual(self.w.state["trades"], {})
        self.w.on_update(self.press(f"took|{aid}"), self.now)
        self.w.on_update(self.press(f"closed|{aid}"), self.now)
        self.assertEqual(self.w.state["trades"], {})
        self.assertEqual(self.w.state["alerts"][aid]["choice"], "closed")
        self.assertEqual(self.w.state["results"][-1]["how"], "closed by you")
        self.assertIn("too old", self.w.on_button(dict(id="q", data="took|nope"), self.now))

    def test_poll_reads_each_update_once(self):
        LW.tg_api.side_effect = lambda method, payload, *a, **k: self.api.append((method, payload)) or (
            True, [self.msg("/status") | dict(update_id=10)] if method == "getUpdates" else {})
        self.w.poll(5)
        self.assertEqual(self.w.state["tg_offset"], 11)
        self.assertIn("Live watcher running", self.sent[-1][0])
        self.w.poll(5)
        self.assertEqual([p.get("offset") for m, p in self.api if m == "getUpdates"], [None, 11])
        with mock.patch.dict(os.environ, {"TELEGRAM_CHAT_ID": ""}):
            self.assertFalse(self.w.commands_on())                               # no chat id: no polling

    def test_failing_commands_are_reported(self):
        # 2026-11-18: commands unanswered for hours, nothing said - after 15 minutes of failing reads one note
        LW.tg_api.side_effect = lambda method, payload, *a, **k: (
            False, "HTTP 409: Conflict: terminated by other getUpdates request")
        with mock.patch.object(LW.time, "sleep"):
            self.w.poll(5)
            self.assertEqual(self.sent, [])
            self.assertIn("failing: HTTP 409", self.w.commands_health(self.now))
            self.now += 16 * 60_000
            self.w.poll(5)
            self.w.poll(5)
        self.assertEqual(len(self.sent), 1)                                    # said once
        self.assertIn("not reaching the watcher", self.sent[0][0])
        self.assertIn("Only ONE watcher may use this bot token", self.sent[0][0])
        LW.tg_api.side_effect = lambda method, payload, *a, **k: (True, [])
        self.w.poll(5)
        self.assertIn("work again", self.sent[-1][0])
        self.assertEqual(self.w.commands_health(self.now), "read 0 min ago")
        src = open(os.path.join(ROOT, "live_watcher.py"), encoding="utf-8").read()
        self.assertIn("commands=self.commands_health(now_ms)", src)               # in the GitHub heartbeat

    def test_state_survives_a_restart(self):
        self.w.on_update(self.msg("/pause"), self.now)
        w2 = LW.Watcher(LW.SyntheticSwap(), send=True, git=False, now_fn=lambda: self.now)
        self.assertTrue(w2.paused(self.now))


if __name__ == "__main__":
    unittest.main()
