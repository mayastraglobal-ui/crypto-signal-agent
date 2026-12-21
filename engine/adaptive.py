"""Read-only forward checks of scanner results under conditions known at signal time."""
from collections import defaultdict
from datetime import datetime, timezone
from html import escape
from statistics import fmean

import pandas as pd

from engine import lifecycle, regime_monitor, signal_overlap

MIN_MINUTES, MIN_DAYS = 10, 5
OVERLAYS = {"high volatility", "normal volatility", "low volatility", "liquidity shock proxy", "failed breakout"}
USAGE = "Try /adaptive or /adaptive BTC with an optional stage (LIVE, PAPER or TEST)."


def _conditions(row):
    family = regime_monitor.family_name(row.get("regime_at_entry"))
    if family != "unclear":
        yield family
    # Never use market_type (can be later than the trigger), or post-trade tags.
    yield from sorted(OVERLAYS.intersection(str(row.get("market_context")).split(";")))


def _sample(minutes):
    """One equal-weight result per UTC signal minute, even if several coins fired."""
    times = sorted(minutes)
    values = [fmean(minutes[t]) for t in times]
    by_day = defaultdict(list)
    for t, value in zip(times, values):
        by_day[t.date()].append(value)
    if not values:
        return dict(n=0, days=0, avg_r=None, sign=0, recent_r=None, last_utc=None)
    avg = fmean(values)
    sign = 0
    if len(values) >= MIN_MINUTES and len(by_day) >= MIN_DAYS:
        # Require the sign to survive removal of the most influential day in its direction.
        direction = 1 if avg > 0 else -1
        daily = [direction * sum(v) for v in by_day.values()]
        if abs(avg) >= 0.1 and sum(daily) - max(daily) > 0:
            sign = direction
    return dict(n=len(values), days=len(by_day), avg_r=round(avg, 4), sign=sign,
                recent_r=round(fmean(values[-5:]), 4), last_utc=str(max(minutes))[:16])


def _check(minutes, prior, now):
    """Freeze a directional observation at its first qualifying scan, never retrospectively."""
    cutoff = pd.to_datetime(prior.get("frozen_utc"), utc=True, errors="coerce")
    if pd.isna(cutoff) or cutoff > now:
        base = _sample(minutes)
        freeze = bool(base["sign"])
        return dict(base=base, frozen_utc=str(now)[:16] if freeze else None,
                    forward=_sample({}), status="checking" if freeze else "collecting")
    base = prior["base"]
    later = _sample({t: v for t, v in minutes.items() if t > cutoff})
    status = "checking"
    if later["n"] >= MIN_MINUTES and later["days"] >= MIN_DAYS:
        sign = base["sign"]
        if now - pd.Timestamp(later["last_utc"], tz="UTC") > pd.Timedelta(days=30):
            status = "stale"
        elif sign * later["avg_r"] <= 0 or sign * later["recent_r"] <= 0:
            status = "weakened" if sign > 0 else "loss pattern faded"
        elif sign == later["sign"]:
            status = "positive repeated" if sign > 0 else "negative repeated"
        else:
            status = "mixed"
    return dict(base=base.copy(), frozen_utc=prior["frozen_utc"], forward=later, status=status)


def build(closed, now_utc, labels, previous=None):
    """Separate each stage, card version, timeframe and condition. Pool coins and sides."""
    now = pd.Timestamp(now_utc, tz="UTC")
    groups = defaultdict(lambda: defaultdict(list))
    for row in signal_overlap.eligible(closed, now_utc).to_dict("records"):
        key = f"{row['strategy']}@{row['version']}|{row['tf']}"
        for condition in _conditions(row):
            groups[labels[row["stage"]], key, condition][row["start"]].append(row["result_r"])
    result = {label: {} for label in labels.values()}
    for (stage, key, condition), minutes in sorted(groups.items()):
        prior = (previous or {}).get(stage, {}).get(key, {}).get(condition, {})
        result[stage].setdefault(key, {})[condition] = _check(minutes, prior, now)
    return result


def _metric(sample):
    return f"{sample['avg_r']:+.2f}R ({sample['n']})" if sample["n"] else "—"


def markdown(data):
    lines = ["## Adaptive market intelligence", "",
             "Closed scanner models after costs, pooled across coins and directions. "
             "Each signal minute counts once. Conditions overlap. Counts are minutes.",
             f"A baseline freezes after at least {MIN_MINUTES} distinct signal minutes over {MIN_DAYS} UTC days "
             "and a stable sign. "
             "Only signals after that scan can confirm it. Research only.", "",
             "| Stage | Strategy | Condition | Baseline | Frozen UTC | Forward | Evidence |",
             "|---|---|---|---:|---|---:|---|"]
    for stage, cells in data.items():
        for key, conditions in cells.items():
            for name, row in conditions.items():
                lines.append(f"| {stage} | {key.replace('|', ' ')} | {name} | {_metric(row['base'])} | "
                             f"{row['frozen_utc'] or '—'} | {_metric(row['forward'])} | {row['status']} |")
    return lines + [""]


def _detail(name, row):
    if not row:
        return name + " · collecting (0)"
    detail = f"{name} · {row['status']} · {_metric(row['base'])}"
    if row["frozen_utc"]:
        detail += " → " + _metric(row["forward"])
    return detail


def telegram(track, snapshots, coins, watch, arg, now_ms, tests, promoted):
    args = (arg or "").upper().split()
    coin = args[0].removesuffix("-USDT-SWAP").removesuffix("USDT") if args else ""
    stage = args[1] if len(args) > 1 else "LIVE"
    if len(args) > 2 or (args and coin not in coins) or stage not in ("LIVE", "PAPER", "TEST"):
        return USAGE
    if not track or not track.get("adaptive"):
        return "Waiting for the next hourly adaptive report and PC refresh."
    stamp = datetime.strptime(track["utc"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
    if not 0 <= now_ms - stamp.timestamp() * 1000 <= 3 * 3600_000:
        return "Adaptive history is stale or dated in the future. Check PC sync and the hourly scan."
    history = track["adaptive"][stage]
    lines = [f"<b>Adaptive · {stage}</b> · {track['utc']} UTC",
             "Scanner averages after costs across coins and sides. Baseline → later signals (minutes).",
             "Research only. No trade or rule changes."]
    if not coin:
        lines.append("Current conditions by coin. /adaptive BTC for strategy details.")
    targets = [coin] if coin else coins
    for c in targets:
        current = regime_monitor.fresh(snapshots.get(c, {}), now_ms)
        block = []
        for card, tf, label in watch:
            if label != stage:
                continue
            key = f"{card['id']}@{card['version']}|{tf}"
            if stage == "TEST" and c not in tests.get(key, {}):
                continue
            if stage == "PAPER" and key in promoted and c not in promoted[key]:
                continue
            frame = lifecycle.regime_tf(tf)
            reading = current.get(frame)
            title = escape(key.replace("|", " ")[:72])
            if not reading:
                block.append(f"{title} · {frame.upper()} unavailable or stale")
                continue
            family = regime_monitor.family_name(reading.label)
            evidence = history.get(key, {})
            if coin:
                block.append(f"<b>{title}</b> · {frame.upper()} {reading.label}")
                names = [family, *reading.overlays()]
                block.extend(_detail(name, evidence.get(name)) for name in names if name != "unclear")
            else:
                status = evidence.get(family, {}).get("status", "collecting") if family != "unclear" else "unknown"
                block.append(f"{title} · {family} · {status}")
        lines.append("\n<b>" + escape(c) + "</b>")
        for line in block or ["No watched strategies in this stage."]:
            if sum(map(len, lines)) + len(lines) + len(line) > 3750:
                return "\n".join(lines + ["More in reports/track_record.md. " + USAGE])
            lines.append(line)
    lines.append("Conditions are assessed separately. /adaptive BTC PAPER or /adaptive BTC TEST.")
    return "\n".join(lines)
