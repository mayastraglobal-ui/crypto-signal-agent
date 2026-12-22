"""Prospective research only. No order, signal, registry or configuration writes."""
from collections import defaultdict
from datetime import date, timedelta
from math import isfinite
from statistics import fmean

import pandas as pd

from engine import intelligence, regime, signal_overlap, track_record

STAGES = {"PAPER_TRADING": "PAPER", "TEST": "TEST"}
FILTERS = ("expansion", "trend", "weekend", "high volatility", "below baseline forecast")
WINDOW, GRACE = 30, 7


def observations(log, forecasts, stamp):
    """Costed closes by original stage. Feature flags may only depend on trigger data."""
    _, closed = track_record.accounting(log, with_closed=True)
    groups = defaultdict(list)
    for r in signal_overlap.eligible(closed, stamp).to_dict("records"):
        if r["stage"] not in STAGES or r["status"] not in track_record.LEGACY_EXITS:
            continue
        flags = {"weekend": r["start"].weekday() >= 5}
        name = r.get("regime_at_entry")
        if name in regime.LABELS and name != "UNCLEAR":
            flags.update(expansion=name == "EXPANSION", trend=name in regime.BEAR | regime.BULL)
        contexts = set(str(r.get("market_context", "")).split(";"))
        if contexts.intersection({"high volatility", "low volatility", "normal volatility"}):
            flags["high volatility"] = "high volatility" in contexts
        prediction = forecasts.get(r["id"])
        if prediction and prediction.get("identity") == intelligence._identity(r):
            made = pd.to_datetime(prediction.get("made"), utc=True, errors="coerce")
            scores = prediction.get("scores", {})
            if (r["start"] <= made < r["end"] and "linear" in scores and "average" in scores
                    and all(isfinite(scores[k][0]) for k in ("linear", "average"))):
                flags["below baseline forecast"] = scores["linear"][0] < scores["average"][0]
        groups[STAGES[r["stage"]]].append((r["start"], r["end"], float(r["result_r"]), flags))
    return groups


def compare(rows, condition, exclude, minimum, dates):
    """Removing a setup leaves its risk unit idle (0R). Never resize the remaining trades."""
    minutes = defaultdict(list)
    affected, retained = set(), set()
    for start, _, net, flags in rows:
        if condition not in flags:
            continue
        skip = flags[condition] == exclude
        (affected if skip else retained).add(start)
        minutes[start].append((net, 0.0 if skip else net))
    if (min(len(affected), len(retained)) < minimum or
            min(len({m.date() for m in group}) for group in (affected, retained)) < dates):
        return None
    baseline, test, by_day = [], [], defaultdict(float)
    for stamp, pairs in sorted(minutes.items()):
        a, b = map(fmean, zip(*pairs))
        baseline.append(a)
        test.append(b)
        by_day[stamp.date()] += b - a
    gain = fmean(test) - fmean(baseline)
    rest = sum(by_day.values()) - max(by_day.values())
    return dict(minutes=len(minutes), days=len(by_day), affected=len(affected), retained=len(retained),
                baseline=round(fmean(baseline), 5), filtered=round(fmean(test), 5),
                difference=round(gain, 5), remaining_gain=round(rest, 5))


def advance(previous, groups, stamp):
    """One new question per seven days, never search the same filter twice in a stage."""
    today = date.fromisoformat(stamp[:10])
    trials = []
    seen = set()
    for original in previous:
        item = original.copy()
        stage, condition, excluded = (item[k] for k in ("stage", "filter", "exclude"))
        start = date.fromisoformat(item["start"])
        end, release = start + timedelta(days=WINDOW), start + timedelta(days=WINDOW + GRACE)
        if (stage not in STAGES.values() or condition not in FILTERS or type(excluded) is not bool
                or (stage, condition) in seen or item["release"] != str(release)
                or start != date.fromisoformat(item["registered"][:10]) + timedelta(days=1)
                or item["registered"] > stamp or item["end"] != str(end)):
            raise ValueError("Invalid trial history")
        seen.add((stage, condition))
        if today >= release and item["status"] == "waiting":
            rows = [x for x in groups.get(stage, ()) if start <= x[0].date() < end and x[1].date() < release]
            result = item["result"] = compare(rows, condition, excluded, 10, 5)
            item["status"] = "insufficient"
            if result:
                improved = min(result["difference"], result["filtered"], result["remaining_gain"]) > 0
                item["status"] = "review only" if improved else "not repeated"
        trials.append(item)
    if any(today - date.fromisoformat(t["registered"][:10]) < timedelta(days=7) for t in trials):
        return trials
    candidates = []
    screened = 0
    for stage in STAGES.values():
        history = [x for x in groups.get(stage, ()) if today - timedelta(days=90) <= x[0].date()
                   and x[1].date() < today]
        for condition in FILTERS:
            if (stage, condition) in seen:
                continue
            for exclude in (True, False):
                screened += 1
                test = compare(history, condition, exclude, 5, 3)
                if test and test["difference"] >= .1 and min(test["remaining_gain"], test["filtered"]) > 0:
                    candidates.append((test["difference"], stage, condition, exclude, test))
    if candidates:
        _, stage, condition, exclude, test = max(candidates, key=lambda c: c[:4])
        start = today + timedelta(days=1)
        trials.append(dict(stage=stage, filter=condition, exclude=exclude, registered=stamp,
                           start=str(start), end=str(start + timedelta(days=WINDOW)),
                           release=str(start + timedelta(days=WINDOW + GRACE)),
                           historical=test, screened=screened, status="waiting"))
    return trials


def describe(item):
    where = "skip" if item["exclude"] else "keep only"
    text = f"{item['stage']} · {where} {item['filter']} · {item['status']}"
    result = item.get("result")
    if result:
        return (text + f" · {result['minutes']} minutes · {result['baseline']:+.3f}R to "
                f"{result['filtered']:+.3f}R/min · change without best day {result['remaining_gain']:+.3f}R total")
    return text + f" · {item['start']} to before {item['end']} UTC · review {item['release']}"
