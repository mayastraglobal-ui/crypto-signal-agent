"""Experimental, read-only ranking of watcher plans. No trading or approval decisions."""
import datetime as dt
import html
import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

import numpy as np

from engine import journal

STAGES = ("LIVE", "PAPER", "TEST")
MIN_TIMES = 5
PENALTY = 10.0
CLIP_R = 3.0
LOOKBACK = dt.timedelta(days=180)


@dataclass(frozen=True)
class Signal:
    stage: str
    strategy: str
    version: str
    tf: str
    coin: str
    side: str
    minute: dt.datetime

    def group(self):
        return self.stage, self.strategy, self.version, self.tf


@dataclass(frozen=True)
class Outcome:
    signal: Signal
    closed: dt.datetime
    result: float


@dataclass
class Record:
    signal: Signal
    start: int
    outcome: Outcome | None = None
    finish: int | None = None


@dataclass(frozen=True)
class Estimate:
    times: int
    score: float | None = None
    baseline: float | None = None

    def note(self):
        if self.score is None:
            return f"Learning · {self.times}/{MIN_TIMES} distinct alert times"
        return f"{self.score:+.2f}R · {self.times} distinct alert times"


def _minute(ms):
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).replace(tzinfo=None, second=0, microsecond=0)


def _time(row):
    return dt.datetime.strptime(row["time_utc"], "%Y-%m-%d %H:%M")


def read_history(path):
    """Pair the first valid plan with its original alert. Preserve file order for late reports."""
    path = Path(path)
    if not path.exists():
        return {}
    rows = journal.read(path.read_text(encoding="utf-8-sig"))
    alerts, ended = {}, set()
    for index, row in enumerate(rows):
        aid = row["alert_id"]
        try:
            if row["event"] == "alert" and aid not in alerts:
                fields = [row[k] for k in ("label", "strategy", "version", "tf", "coin", "side")]
                if all(fields) and fields[0] in STAGES and fields[-1] in ("LONG", "SHORT"):
                    alerts[aid] = Record(Signal(*fields, _time(row)), index)
            elif aid in alerts and aid not in ended and row["event"] in ("plan", "plan not filled"):
                record = alerts[aid]
                if row["event"] == "plan not filled":
                    ended.add(aid)
                    continue
                when, result = _time(row), float(row["result_r"])
                if when >= record.signal.minute and math.isfinite(result):
                    record.outcome = Outcome(record.signal, when, result)
                    record.finish = index
                    ended.add(aid)
        except (ValueError, TypeError, KeyError):
            continue
    return alerts


def _estimate(signal, outcomes):
    """Ridge regression on intercept, coin and side. Each entry minute has unit total weight."""
    examples = [x for x in outcomes if x.signal.group() == signal.group()
                and signal.minute - LOOKBACK <= x.signal.minute <= x.closed < signal.minute]
    counts = Counter(x.signal.minute for x in examples)
    if len(counts) < MIN_TIMES:
        return Estimate(len(counts))
    coins = sorted({x.signal.coin for x in examples})

    def features(s):
        return [1., float(s.side == "LONG"), float(s.side == "SHORT")] + [float(s.coin == c) for c in coins]

    X = np.array([features(x.signal) for x in examples])
    y = np.clip([x.result for x in examples], -CLIP_R, CLIP_R)
    weights = np.array([1 / counts[x.signal.minute] for x in examples])
    weighted = X.T * weights
    coeff = np.linalg.solve(weighted @ X + PENALTY * np.eye(X.shape[1]), weighted @ y)
    return Estimate(len(counts), float(features(signal) @ coeff), float(np.average(y, weights=weights)))


def alert_note(history, alert):
    signal = Signal(alert["label"], alert["strategy"], str(alert["version"]), alert["tf"],
                    alert["coin"], "LONG" if alert["d"] == 1 else "SHORT", _minute(alert["sent_ms"]))
    estimate = _estimate(signal, (r.outcome for r in history.values() if r.outcome))
    return f"Experimental rank · {estimate.note()} · pre-fee plans · /rank"


def _ordering(rows):
    """Only compare contemporaneous, scored alerts within the same stage. Omit ties."""
    groups = defaultdict(list)
    for s, e, result in rows:
        if e.score is not None:
            groups[s.minute].append((round(e.score, 2), result))
    correct = total = 0
    for group in groups.values():
        for (a, x), (b, y) in combinations(group, 2):
            if a != b and x != y:
                total += 1
                correct += int((a > b) == (x > y))
    return f"{correct}/{total} same-minute pairs ordered correctly" if total else "No comparable same-minute pairs"


def report(history, arg, now_ms):
    """Replay each alert with only outcomes recorded before that alert was sent."""
    mode = (arg or "").strip().lower()
    if mode not in ("", "check"):
        return "Use /rank for recent signals or /rank check for historical errors."
    now = _minute(now_ms)
    check = mode == "check"
    since = now - (LOOKBACK if check else dt.timedelta(days=7))
    by_stage = defaultdict(list)
    outcomes = [r for r in history.values() if r.outcome]
    for record in history.values():
        signal, end = record.signal, record.outcome
        if not since <= signal.minute <= now:
            continue
        if check and (not end or end.closed > now):
            continue
        estimate = _estimate(signal, (r.outcome for r in outcomes if r.finish < record.start))
        by_stage[signal.stage].append((signal, estimate, end.result if check else None))

    if check:
        lines = ["Rank check · 180-day historical replay · pre-fee plans",
                 "Mean absolute error vs prior group average. Lower is better."]
        for stage in STAGES:
            rows = by_stage[stage]
            pairs = [(e, r) for _, e, r in rows if e.score is not None]
            label = f"{stage} · {len(pairs)}/{len(rows)} finished plans scored"
            if pairs:
                model = np.mean([abs(e.score - r) for e, r in pairs])
                base = np.mean([abs(e.baseline - r) for e, r in pairs])
                label += f" · model {model:.2f}R vs average {base:.2f}R"
            lines.extend([label, _ordering(rows)])
        lines.append("Small samples and overlapping signals can mislead. This does not measure account profit.")
        return "\n".join(lines)

    lines = ["Experimental rank · 7-day journal replay · UTC",
             "Historical alerts only. Check the original alert for timing and risk.",
             "Higher scores mean stronger modeled pre-fee plans. Learning = too little history."]
    for stage in STAGES:
        rows = sorted(by_stage[stage], key=lambda row: row[0].minute, reverse=True)[:5]
        lines.append(f"\n{stage} · {len(rows)} most recent")
        rows.sort(key=lambda row: -row[1].score if row[1].score is not None else math.inf)
        for s, e, _ in rows:
            name = " ".join(f"{s.coin} {s.side} {s.tf} {s.strategy}@{s.version}".split())[:72]
            name = html.escape(name, quote=False)
            if len(name) > 140:
                name = "Unusual journal name omitted"
            lines.append(f"{s.minute:%m-%d %H:%M} · {name}\n{e.note()}")
    lines.append("\n/rank check compares model errors with a simple average.")
    return "\n".join(lines)
