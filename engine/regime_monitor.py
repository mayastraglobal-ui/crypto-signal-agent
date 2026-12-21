"""Read-only closed-candle context for the watcher. Never grants or revokes a trade."""
import datetime as dt
import html
import math
from dataclasses import dataclass

from engine import data_quality, lifecycle, regime, regime_fit
from engine.timeframes import TF_MS

FRAMES = ("1d", "4h", "1h")
WINDOW = 6


def family_name(label):
    if label in regime.BULL:
        return "uptrend"
    if label in regime.BEAR:
        return "downtrend"
    return {"HIGH_VOL_RANGE": "volatile range", "RANGE": "range", "COMPRESSION": "compression",
            "EXPANSION": "expansion", "TRANSITION": "transition"}.get(label, "unclear")


@dataclass(frozen=True)
class Reading:
    close_ms: int
    label: str
    direction: int
    confidence: str
    volatility: str
    atr_ratio: float | None
    count: int
    previous: str | None
    changes: int | None
    events: tuple = ()

    def overlays(self):
        vol = (self.volatility + " volatility",) if self.volatility in ("high", "normal", "low") else ()
        return vol + self.events

    def phase(self):
        # Historical labels have no expansion direction. Count the expansion, not its direction.
        name = family_name(self.label)
        if name == "unclear":
            return name
        if self.previous and self.count == 1:
            return f"{self.previous} → {name} (first close)"
        bars = str(self.count) + ("" if self.previous else "+")
        return f"{name} · {bars} closes"


def _events(features):
    """Only events already visible at this close. No outcome tags or order book assumptions."""
    if features is None or features.empty:
        return ()
    row = features.iloc[-1]
    events = []
    if (math.isfinite(row["range_atr"]) and row["range_atr"] >= 2
            and math.isfinite(row["rel_vol"]) and row["rel_vol"] >= 2):
        events.append("liquidity shock proxy")
    if features[["failed_breakout_up", "failed_breakout_down"]].tail(3).any().any():
        events.append("failed breakout")
    return tuple(events)


def _reading(times, labels, rec, tf, now_ms, features=None):
    step = TF_MS[tf]
    closed = now_ms // step * step - 1
    if not len(times) or len(times) != len(labels) or times[-1] != closed or labels[-1] != rec["label"]:
        return None
    history = []
    for i, label in enumerate(reversed(labels)):
        family = family_name(label)
        if times[-1-i] != closed - step * i or family == "unclear":
            break
        history.append(family)
    count = next((i for i, name in enumerate(history) if name != history[0]), len(history))
    previous = history[count] if count < len(history) else None
    changes = None
    if len(history) >= WINDOW:
        changes = sum(a != b for a, b in zip(history[:WINDOW-1], history[1:WINDOW]))
    atr = rec.get("values", {}).get("atr_ratio")
    try:
        events = _events(features)
    except (KeyError, TypeError, ValueError, OverflowError):
        events = ()
    return Reading(closed, rec["label"], regime.direction(rec["label"], rec.get("expansion_dir")),
                   rec.get("confidence", "unknown"), rec.get("states", {}).get("volatility", "unknown"),
                   atr if atr is not None and math.isfinite(atr) else None, count, previous, changes, events)


def snapshot(coin, pc, quality, now_ms):
    """Use the prepared scanner series. Only accept the newest expected closed UTC candle."""
    result = {}
    for tf in FRAMES:
        key = coin, tf
        series = pc["rg_series"].get(key)
        rec = pc["recs"].get(tf)
        if not series or not rec or quality.get(key, {}).get("state") != data_quality.GOOD:
            continue
        reading = _reading(*series, rec, tf, now_ms, pc.get("context_features", {}).get(tf))
        if reading:
            result[tf] = reading
    return result


def signal_context(snapshot, tf, signal_ms, label):
    """Require the exact regime candle that was available at the signal, even for a delayed scan."""
    frame = lifecycle.regime_tf(tf)
    reading = snapshot.get(frame)
    expected = (signal_ms + 1) // TF_MS[frame] * TF_MS[frame] - 1
    if not reading or reading.close_ms != expected or reading.label != label:
        return ""
    return ";".join(reading.overlays())


def fresh(snapshot, now_ms):
    # Expire each timeframe independently while a refresh is pending or failed.
    return {tf: r for tf, r in snapshot.items() if r.close_ms == now_ms // TF_MS[tf] * TF_MS[tf] - 1}


def _context(current):
    main = current["4h"]
    notes = []
    if main.changes is not None and main.changes >= 3:
        notes.append(f"unstable ({main.changes} changes in {WINDOW} bars)")
    if main.volatility == "high":
        notes.append("high volatility")
    if main.direction:
        others = [tf for tf in ("1d", "1h") if tf in current]
        opposed = [tf.upper() for tf in others if current[tf].direction == -main.direction]
        if opposed:
            notes.append(" + ".join(opposed) + (" opposes 4H" if len(opposed) == 1 else " oppose 4H"))
        elif len(others) == 2 and all(current[tf].direction == main.direction for tf in others):
            notes.append("1D/4H/1H aligned")
        elif len(others) < 2:
            notes.append("partial data")
        else:
            notes.append("mixed direction")
    return notes


def summary(current, side=None):
    if "4h" not in current:
        return "4H unavailable or stale"
    main = current["4h"]
    parts = ["4H " + main.phase()]
    if main.label == "EXPANSION" and main.direction:
        parts.append("latest up" if main.direction > 0 else "latest down")
    if side and main.direction:
        parts.append("with 4H" if side == main.direction else "against 4H")
    return " · ".join(parts + _context(current))


def alert_note(snapshot, side, now_ms):
    current = fresh(snapshot, now_ms)
    return "At delivery · " + summary(current, side) if "4h" in current else ""


def _strategy_lines(current, watch, fit):
    lines = []
    for card, tf, stage in watch:
        if stage != "LIVE":
            continue
        frame = lifecycle.regime_tf(tf)
        reading = current.get(frame)
        key = f"{card['id']}@{card['version']}|{tf}"
        row = (fit.get(key) or {}).get(reading.label) if reading and reading.label != "UNCLEAR" else None
        name = html.escape(f"{card['id']} v{card['version']} {tf}"[:80])
        if not row:
            lines.append(f"{name} · no matching data")
            continue
        n, avg = row
        if not math.isfinite(avg) or n <= 0:
            lines.append(f"{name} · invalid history")
            continue
        warning = ""
        if n < regime_fit.MIN_N:
            warning = " · small sample"
        elif regime_fit.blocked(fit, key, reading.label):
            warning = " · existing regime filter blocks"
        lines.append(f"{name} · {frame.upper()} {reading.label} · {avg:+.2f}R avg ({n} trades){warning}")
    return lines


def report(snapshots, coins, watch, fit, arg, now_ms):
    coin = (arg or "").strip().upper().removesuffix("-USDT-SWAP").removesuffix("USDT")
    if coin and coin not in coins:
        return "Use /regime or /regime followed by a watched coin, for example /regime BTC."
    current = {c: fresh(snapshots.get(c, {}), now_ms) for c in coins}
    if not any(current.values()):
        return "No fresh closed candles yet. Try /regime again after the next watcher scan."
    if not coin:
        lines = ["Market regimes · closed candles"]
        for c, readings in current.items():
            lines.append(f"{html.escape(c)} · {summary(readings)}")
        lines.append("/regime BTC for details. Context only. Signal rules are unchanged.")
        return "\n".join(lines)

    readings = current[coin]
    lines = [f"{html.escape(coin)} · {summary(readings)}", "Last completed candles · UTC"]
    for tf in FRAMES:
        r = readings.get(tf)
        if not r:
            lines.append(f"{tf.upper()} · unavailable or stale")
            continue
        stamp = dt.datetime.fromtimestamp((r.close_ms + 1) / 1000, dt.timezone.utc)
        direction = (" up" if r.direction > 0 else " down") if r.label == "EXPANSION" and r.direction else ""
        lines.append(f"{tf.upper()} · {stamp:%m-%d %H:%M} · {r.label}{direction} · {r.confidence} confidence")
    if "4h" in readings:
        r = readings["4h"]
        if r.atr_ratio is not None:
            lines.append(f"4H volatility {r.volatility} · ATR {r.atr_ratio:.2f}× normal")
        if r.changes is not None:
            lines.append(f"4H regime changes in the last {WINDOW} closes · {r.changes}")
        if r.previous and r.count > 1:
            lines.append(f"Previous 4H condition · {r.previous}")
    strategies = _strategy_lines(readings, watch, fit) if readings else []
    if strategies:
        lines += ["", "LIVE strategies · pooled backtests across coins in this regime, after fees", *strategies]
    lines.append("Context only. These figures do not measure your account or authorize a trade.")
    return "\n".join(lines)
