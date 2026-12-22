"""Blind forward replay of the locked research rules, isolated from scanner signals and approvals.

Commit a checksum of each completed UTC exit day on the following day. A later replay
can verify a day but can never supply a missing receipt or replace a changed result.
"""
from collections import defaultdict
import hashlib
import json
import math

import pandas as pd

from engine.timeframes import TF_MS

DAY = 86_400_000


def _digest(value):
    data = json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":"))
    return hashlib.sha256(data.encode()).hexdigest()


def _midnight(date):
    return int(pd.Timestamp(date, tz="UTC").timestamp() * 1000) // DAY


def _daily(key, coins, per, offsets, confirmed, context, today, start, end, release):
    """Convert backtest indices using the same continuous UTC grid checked by robustness.window."""
    card, tf = key.rsplit("|", 1)
    sid, ver = card.rsplit("@", 1)
    trades = per.get((sid, ver, tf), {})
    fp = context["fingerprints"].get(card)
    if not fp or not coins or today - 120 > start:
        return None
    step = TF_MS[tf]
    sources, days = {}, defaultdict(list)
    for coin in coins:
        offset = offsets.get(tf, {}).get(coin)
        if offset is None or coin not in trades:
            return None
        frames = {tf, "5m"} if card in confirmed else {tf}
        for frame in frames:
            if coin not in offsets.get(frame, {}):
                return None
            source = context["sources"].get(frame, {}).get(coin, "Binance")
            sources[f"{coin}|{frame}"] = "OKX" if source.startswith("OKX") else "Binance"
        origin = (today - 120) * DAY - offset * step
        seen = set()
        for t in trades[coin]:
            signal = origin + (int(t["signal_idx"]) + 1) * step - 1
            close = origin + (int(t["exit_idx"]) + 1) * step - 1
            if not start <= signal // DAY < end or close // DAY >= min(release, today):
                continue
            if signal in seen or not signal < int(t["entry_time"]) <= close or t["dir"] not in (-1, 1):
                return None
            seen.add(signal)
            values = [float(t[k]) for k in ("r", "fees_r", "entry", "R")]
            if not all(map(math.isfinite, values)) or min(values[2:]) <= 0:
                return None
            days[close // DAY].append([coin, signal // 60000, int(t["entry_time"]), close,
                                       int(t["dir"]), *[round(v, 8) for v in values]])
    confirmation = context.get("confirmation") if card in confirmed else None
    rules = _digest([key, fp, sources, context["costs"], context["trade_plan"], card in confirmed, confirmation])
    return rules, days


def update(audit, run, per, offsets, confirmed, context, closing=False):
    """Prior locks from Priority 14 need no migration. Never show provisional outcomes."""
    start, end, release = [_midnight(audit[k]) for k in ("start", "end", "release")]
    today = _midnight(run)
    if end - start != 30 or release - end != 7:
        raise ValueError("invalid audit window")
    status, results = {}, []
    for key in audit["locked"]:
        prior = audit.get("shadow", {}).get(key, {})
        receipts = dict(prior.get("receipts", {}))
        tf = key.rsplit("|", 1)[1]
        coins = audit["panels"][tf]["coins"]
        try:
            replay = _daily(key, coins, per, offsets, confirmed, context, today, start, end, release)
        except (KeyError, TypeError, ValueError, OverflowError, AttributeError):
            replay = None  # A malformed trade cannot count as a verified empty day.
        rules = prior.get("rules")
        message = "waiting for complete data"
        verified = []
        if replay is not None:
            current, days = replay
            rules = rules or current
            if current != rules:
                message = "rules, costs or feed changed"
            else:
                message = "ready"
                yesterday = today - 1
                if start <= yesterday < release:
                    receipts.setdefault(str(yesterday), _digest(sorted(days[yesterday])))
                for day in range(start, min(today, release)):
                    if receipts.get(str(day)) == _digest(sorted(days[day])):
                        verified.append(day)
                if len(verified) < max(0, min(today, release) - start):
                    message = "missing or changed daily replay"
        status[key] = dict(rules=rules, receipts=receipts, verified=len(verified),
                           due=max(0, min(today, release) - start), state=message)
        if closing and today >= release:
            result = dict(key=key, verified=len(verified), state=message, avg_r=None, minutes=0, days=0, n=0)
            if len(verified) == release - start:
                by_minute = defaultdict(list)
                for day in verified:
                    for row in days[day]:
                        by_minute[row[1]].append(row[5])
                means = [math.fsum(rs) / len(rs) for rs in by_minute.values()]
                n_days = len({m // 1440 for m in by_minute})
                result.update(minutes=len(means), days=n_days, n=sum(map(len, by_minute.values())))
                if len(means) >= 10 and n_days >= 5:
                    result["avg_r"] = round(math.fsum(means) / len(means), 4)
            results.append(result)
    return status, results
