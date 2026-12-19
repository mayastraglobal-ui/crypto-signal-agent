"""Read-only learning from forward scanner results. No order, gate or approval changes."""
import html
from collections import Counter, defaultdict
from statistics import fmean

import pandas as pd

from engine import attribution

MIN_TIMES = 5
MIN_GAP_R = 0.20
CHECKS = {
    "late_entry": "compare earlier triggers against the original entry",
    "overextended_entry": "compare a pullback entry with the original signal",
    "no_displacement": "test requiring a strong candle in the signal direction",
    "low_relative_volume": "test a minimum relative volume",
    "range_market": "compare results with and without a range filter",
    "htf_conflict": "test higher-timeframe alignment",
    "wrong_session": "compare sessions with the same costs",
}


def _tags(value, allowed):
    return {s.strip() for s in str(value).split(";") if s.strip() in allowed}


def _summary(rows):
    """One vote per distinct signal minute, even if many coins triggered together."""
    with_tag = [r for _, _, present, r in rows if present]
    without = [r for _, _, present, r in rows if not present]

    def avg(group):
        return fmean(group) if group else None

    return dict(n_with=len(with_tag), n_without=len(without), with_r=avg(with_tag), without_r=avg(without))


def _weak(s):
    return s["with_r"] < 0 and s["without_r"] - s["with_r"] >= MIN_GAP_R - 1e-9


def _trial(minutes, tag):
    # Discard minutes where coins disagree on the condition. Exits and later tags are never predictors.
    rows = []
    for start, records in minutes.items():
        flags = {tag in tags for _, tags, _ in records}
        if len(flags) == 1:
            rows.append((start, max(end for end, _, _ in records), flags.pop(),
                         fmean(result for _, _, result in records)))
    groups = [sorted(end for _, end, flag, _ in rows if flag == side) for side in (True, False)]
    if min(map(len, groups)) < MIN_TIMES:
        return None
    # First possible discovery date. Later signals cannot enter the discovery sample.
    cutoff = max(group[MIN_TIMES - 1] for group in groups)
    first = _summary([row for row in rows if row[1] <= cutoff])
    if not _weak(first):
        return None
    later = _summary([row for row in rows if row[0] > cutoff])
    status = "collecting"
    if min(later["n_with"], later["n_without"]) >= MIN_TIMES:
        status = "repeated" if _weak(later) else "not repeated"
    return dict(tag=tag, cutoff=cutoff, first=first, later=later, status=status)


def _patterns(rows):
    groups = defaultdict(lambda: defaultdict(list))
    for row in rows:
        key = tuple(row.get(k) for k in ("strategy", "version", "tf", "direction"))
        tags = _tags(row.get("conditions"), attribution.CONDITIONS)
        if not tags or not all(pd.notna(v) and str(v).strip() for v in key):
            continue
        groups[tuple(map(str, key))][row["start"]].append((row["end"], tags, row["result_r"]))
    patterns = []
    for (strategy, version, tf, side), minutes in sorted(groups.items()):
        if len(minutes) < 2 * MIN_TIMES:
            continue
        for tag in CHECKS:
            trial = _trial(minutes, tag)
            if trial:
                patterns.append(dict(strategy=strategy, version=version, tf=tf, side=side, **trial))
    return sorted(patterns, key=lambda t: (t["status"] == "collecting",
                                            t["first"]["with_r"] - t["first"]["without_r"]))


def _stage(rows):
    losses = [r for r in rows if r["result_r"] < 0]
    run = []
    for row in reversed(rows):
        if row["result_r"] >= 0:  # flat is not a loss
            break
        run.append(row)
    times = Counter(r["start"] for r in run)
    biggest, count = times.most_common(1)[0] if times else (None, 0)
    coins = sorted({str(r["coin"]) for r in run if r["start"] == biggest and pd.notna(r.get("coin"))})
    observed = Counter()
    at_entry = Counter()
    for r in run:
        observed.update(sorted(_tags(r.get("tags"), attribution.PATH_TAGS + attribution.LOSER_TAGS)))
        at_entry.update(sorted(_tags(r.get("conditions"), attribution.CONDITIONS)))
    return dict(closed=len(rows), losses=len(losses), times=len({r["start"] for r in rows}),
                streak=len(run), streak_times=len(times), largest_utc=biggest, largest_count=count, coins=coins,
                entry=dict(at_entry.most_common(3)), outcomes=dict(observed.most_common(3)), patterns=_patterns(rows))


def build(closed, now_utc, labels):
    """Use only already-deduplicated closed models. Never infer missing or future times."""
    now = pd.to_datetime(now_utc, utc=True)
    start = pd.to_datetime(closed["signal_time_utc"], errors="coerce", utc=True)
    end = pd.to_datetime(closed["closed_time_utc"], errors="coerce", utc=True)
    valid = (start <= end) & (end <= now)
    data = closed.loc[valid].copy()
    data["start"] = start[valid].dt.strftime("%Y-%m-%d %H:%M")
    data["end"] = end[valid].dt.strftime("%Y-%m-%d %H:%M")
    return dict(excluded_times=int((~valid).sum()), stages={
        label: _stage(data[data["stage"] == stage].to_dict("records")) for stage, label in labels.items()
    })


def _tags_text(tags):
    return ", ".join(f"{k.replace('_', ' ')} ({n})" for k, n in tags.items()) or "no tags recorded"


def _comparison(s):
    def show(n, avg):
        return f"{avg:+.2f}R ({n})" if n else "no data"
    return show(s["n_with"], s["with_r"]) + " vs " + show(s["n_without"], s["without_r"])


def _count(n, word):
    return f"{n} {word}" + ("" if n == 1 else ("es" if word == "loss" else "s"))


def _lines(label, s, detail=False):
    lines = [f"{label} · {_count(s['losses'], 'loss')} in {s['closed']} closed models across "
             f"{_count(s['times'], 'signal time')}"]
    n = s["streak"]
    if n:
        lines.append(f"Current run · {_count(n, 'loss')} from {_count(s['streak_times'], 'signal time')}")
        if s["largest_count"] > 1:
            coins = ", ".join(s["coins"][:6])[:60]
            lines.append(f"{s['largest_count']} share {s['largest_utc']} UTC · {coins}")
        lines.append("Known at entry · " + _tags_text(s["entry"]))
        lines.append("Observed afterward · " + _tags_text(s["outcomes"]))
    counts = Counter(p["status"] for p in s["patterns"])
    lines.append(f"Checks · {counts['repeated']} repeated · {counts['not repeated']} not repeated · "
                 f"{counts['collecting']} awaiting more data")
    if detail:
        if s["largest_count"] > 1 and s["largest_count"] * 2 >= n:
            lines.append("Review shared exposure before treating these as separate mistakes.")
        if not counts:
            lines.append("No entry condition meets the review criteria yet.")
        for p in s["patterns"][:4]:
            name = f"{p['strategy']} v{p['version']} {p['tf']} {p['side']}"[:90]
            lines += [f"{name} · {p['tag'].replace('_', ' ')} · {p['status']}",
                      f"Through {p['cutoff']} UTC · {_comparison(p['first'])}",
                      "Later · " + _comparison(p["later"])]
            if p["status"] == "repeated":
                lines.append("Paper experiment only · " + CHECKS[p["tag"]])
        if len(s["patterns"]) > 4:
            lines.append("More checks in track_record.json.")
    return lines


def lines(review, stage=""):
    out = ["Closed scanner models after costs. Account results are separate."]
    if review["excluded_times"]:
        out.append(f"Skipped {review['excluded_times']} rows with missing, inconsistent or future times.")
    for label, data in review["stages"].items():
        if not stage or label == stage:
            out += [""] + _lines(label, data, bool(stage))
    if stage == "TEST":
        out.append("TEST includes silent research.")
    if stage:
        out += ["", "Average R with vs without the entry condition. Counts are distinct signal minutes.",
                "Five or more per group in each period. A repeated pattern is a hypothesis only."]
    out.append("Signals can overlap. Tags describe observations and cannot establish the cause.")
    return out


def markdown(review):
    result = ["## Learning from losses", "", "Closed scanner models after costs. TEST includes silent research."]
    if review["excluded_times"]:
        result.append(f"Excluded {review['excluded_times']} records with unreliable times.")
    for label, data in review["stages"].items():
        result += [""] + ["- " + html.escape(line, quote=False) for line in _lines(label, data, True)]
    result += ["", "Averages compare signal minutes with vs without the entry condition. Each period needs at "
               "least five distinct times per group. Tags describe associations only.", ""]
    return result


def telegram(track, arg):
    stage = (arg or "").strip().upper()
    if stage not in ("", "LIVE", "PAPER", "VALIDATION", "TEST"):
        return "Use /lessons or /lessons LIVE, PAPER, VALIDATION or TEST."
    review = track.get("loss_review") if isinstance(track, dict) else None
    if not review:
        return "No loss review yet. Try /lessons after the next hourly scan and watcher refresh."
    try:
        text = [f"Loss review · {track['utc']} UTC"] + lines(review, stage)
    except (KeyError, ValueError, TypeError, AttributeError):
        return "Loss review unavailable. Check the next track record refresh."
    if not stage:
        text.append("/lessons PAPER or /lessons TEST for details. TEST includes silent research.")
    result = []
    for line in text:
        escaped = html.escape(line, quote=False)
        if sum(len(s) + 1 for s in result) + len(escaped) > 3900:
            result.append("More in the GitHub track record.")
            break
        result.append(escaped)
    return "\n".join(result)
