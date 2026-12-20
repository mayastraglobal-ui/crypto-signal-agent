"""Nightly, evidence-only lab feedback. No strategy, approval or order writes."""
from collections import defaultdict
import datetime as dt
from html import escape
import json
import math
from pathlib import Path

from engine import lifecycle, memory, research_loop as loop, strategy_spec, track_record

STAMP = "%Y-%m-%d %H:%M"
SOURCE = "engine automatic review"
PATH = "reports/learning_memory.json"
WAIT = "Learning memory unavailable. Wait for nightly research and the next PC refresh."


def _time(value):
    stamp = dt.datetime.strptime(value, STAMP)
    if stamp.strftime(STAMP) != value:
        raise ValueError("invalid UTC minute")
    return stamp


def _metrics(row):
    n = int(row["trades"])
    vals = [float(row[k]) for k in ("avg_r", "test_avg_r", "stress_avg_r")]
    if n <= 0 or not all(map(math.isfinite, vals)):
        raise ValueError("missing backtest evidence")
    return n, *vals


def _comparison(parent, index, row, avg, test):
    """Compare only the named parent version, timeframe and research run."""
    parsed = strategy_spec.parse_parent(parent)
    if not parsed or parsed[0] not in ("result", "card"):
        return None
    parts = parsed[1].split()
    if not parts or (parsed[0] == "result" and parts[1:2] != [row["tf"]]):
        return None
    peers = index.get((parts[0], row["tf"]), [])
    if len(peers) != 1 or peers[0].get("last_checked_utc") != row["last_checked_utc"] or peers[0].get("bias"):
        return None
    try:
        _, base, unseen, _ = _metrics(peers[0])
    except (KeyError, TypeError, ValueError, OverflowError):
        return None
    return f" (vs parent, overall {avg-base:+.3f}R, held-out {test-unseen:+.3f}R)", avg > base and test > unseen


def _sample(f):
    minutes, days = f["minutes"], f["days"]
    return f"{minutes} signal minute{'s' if minutes != 1 else ''} on {days} day{'s' if days != 1 else ''}"


def _review(due, card, cells, index, now, run, previous):
    """An incomplete card stays due. Never advance its timestamp on partial evidence."""
    key = due["key"]
    if not loop.KEY_RE.fullmatch(key) or not due["hypothesis"] or due["parent"] == "-":
        raise ValueError("missing identity, parent or hypothesis")
    frames = [r["tf"] for r in cells]
    if len(set(frames)) != len(frames) or set(frames) != set(card["timeframes"]):
        raise ValueError("missing or duplicate timeframe")
    evidence, weak, candidates, comparisons = [], [], [], []
    for r in cells:
        if r["last_checked_utc"] != run or _time(r["since_utc"]) > _time(run):
            raise ValueError("incomplete research run")
        tf, status = r["tf"], r["status"]
        if not tf or status not in lifecycle.ENGINE_STATUSES:
            raise ValueError("missing timeframe or status")
        n, avg, test, stress = _metrics(r)
        line = f"{tf} {status}, {n} trades, mean {avg:+.3f}R, held-out {test:+.3f}R, cost stress {stress:+.3f}R"
        comparison = None if r.get("bias") else _comparison(due["parent"], index, r, avg, test)
        if comparison:
            line += comparison[0]
            comparisons.append(f"{tf} exceeded the parent on both averages" if comparison[1]
                               else f"{tf} did not beat the parent on both averages")
        evidence.append(line)
        reasons = [label for label, v in (("mean", avg), ("held-out", test), ("cost stress", stress)) if v <= 0]
        if r.get("bias"):
            weak.append(f"{tf} bias flag")
        elif reasons:
            weak.append(f"{tf} nonpositive {' and '.join(reasons)}")
        elif status in ("FAILED", "RETIRED"):
            weak.append(f"{tf} {status.lower()} despite positive averages")
        else:
            candidates.append(tf)
    if due["last_feedback"]:
        prior = [f"{f['stage']} {f['tf']} {_sample(f)}, {f['mean_r']:+.3f}R"
                 for f in previous]
        evidence.append(f"Scanner after {due['last_feedback']} UTC, net mean per minute: " +
                        (", ".join(prior) if prior else "no eligible closes"))
    lessons = comparisons + weak
    if candidates:
        lessons.append(f"Positive across all three historical checks on {', '.join(candidates)}")
    if all(r["status"] in ("FAILED", "RETIRED") or r.get("bias") for r in cells):
        follow = loop.STOP
    elif candidates:
        follow = (f"Test for positive net R on later signal days for {', '.join(candidates)}. "
                  "Separate market regimes and count simultaneous signals once.")
    elif any(float(r["stress_avg_r"]) <= 0 < float(r["test_avg_r"]) for r in cells):
        follow = "Test if a fee cap improves held-out net R after higher costs. Count missed entries too."
    else:
        follow = "Test a single entry filter against the unchanged rules on later data with identical costs."
    body = dict(parent=due["parent"], hypothesis=due["hypothesis"], result=" / ".join(evidence),
                teaches=". ".join(lessons) + ". Historical comparisons only.", next=follow)
    return memory.record(f"Feedback: {key}", [f"- {k}: {' '.join(v.split())}" for k, v in body.items()],
                         timestamp=now.strftime(STAMP) + " UTC", source=SOURCE,
                         evidence=f"BACKTEST_EVIDENCE: registry {run} UTC, {len(cells)} timeframe(s)",
                         confidence="descriptive", strategy=key, timeframe=", ".join(frames),
                         review=memory.plus_days(now, 7))


def _forward(logdf, now, reviews):
    """Only subsequent closed scanner results. One vote per minute within stage and timeframe."""
    import pandas as pd
    _, closed = track_record.accounting(logdf, with_closed=True)
    if closed.empty:
        return {}
    start = pd.to_datetime(closed["signal_time_utc"], utc=True, errors="coerce")
    end = pd.to_datetime(closed["closed_time_utc"], utc=True, errors="coerce")
    keys = closed["strategy"].astype(str) + "@" + closed["version"].astype(str)
    cutoff = pd.to_datetime(keys.map({k: v["timestamp"] for k, v in reviews.items()}), utc=True, errors="coerce")
    minute = start.dt.floor("min")
    valid = (minute > cutoff) & (start <= end) & (end <= now) & closed["fees_r"].notna()
    for col in ("id", "tf", "coin"):
        valid &= closed[col].fillna("").astype(str).str.strip().ne("")
    data = closed.assign(key=keys, minute=minute).loc[valid]
    out = defaultdict(list)
    for (key, stage, tf), group in data.groupby(["key", "stage", "tf"]):
        means = group.groupby("minute").result_r.mean()
        out[key].append(dict(stage=track_record.REPORT_STAGES[stage], tf=tf, closes=len(group),
                             minutes=len(means), days=len(means.index.normalize().unique()),
                             mean_r=round(float(means.mean()), 4)))
    return out


def refresh(root, now, logdf, run=None):
    """Use the registry run time for evidence and the later review time for the forward cutoff."""
    root = Path(root)
    if now.tzinfo is None:
        raise ValueError("provide a timezone-aware review time")
    now = now.astimezone(dt.timezone.utc).replace(second=0, microsecond=0)
    stamp = now.strftime(STAMP)
    run = run or stamp
    if _time(run) > _time(stamp):
        raise ValueError("research snapshot is in the future")
    history = root / "memory/experiments.md"
    original = history.read_bytes()
    cards, rows, fb = loop.load(root)
    if not rows or not any(c.get("lab") for c in cards.values()):
        raise ValueError("missing lab or registry")
    index = defaultdict(list)
    for r in rows:
        index[(f"{r['id']}@{r['version']}", r["tf"])].append(r)
    latest = {k: max(records, key=lambda r: r.get("timestamp") or "") for k, records in fb.items()}
    later = _forward(logdf, now, latest) if latest else {}
    additions, pending = [], []
    for due in loop.feedback_due(cards, rows, fb):
        key = due["key"]
        cells = sorted(loop._cells(rows, key), key=lambda r: r["tf"])
        try:
            additions.append(_review(due, cards[key], cells, index, now, run, later.get(key, [])))
        except (KeyError, TypeError, ValueError, OverflowError):
            pending.append(key)
    extra = "".join(additions)
    if loop.feedback_problems(extra) or len(memory.parse(extra)) != len(additions):
        raise ValueError("invalid automatic feedback")
    for key, records in loop.feedback_records(extra).items():
        fb.setdefault(key, []).extend(records)
        latest[key] = records[-1]
        later.pop(key, None)
    items = [dict(rec, key=k, reviews=len(fb[k]), forward=later.get(k, [])) for k, rec in latest.items()]
    items.sort(key=lambda x: x["key"])
    items.sort(key=lambda x: x["timestamp"] or "", reverse=True)
    report = dict(utc=stamp, registry_utc=run, pending=pending, records=sum(map(len, fb.values())), items=items)
    payload = json.dumps(report, ensure_ascii=False, allow_nan=False, indent=1) + "\n"
    # Prepare both files before publishing. A retry rebuilds the report from committed history.
    if history.read_bytes() != original:
        raise RuntimeError("experiment history changed during review")
    if extra:
        tmp = history.with_suffix(".md.tmp")
        try:
            tmp.write_bytes(original + extra.encode("utf-8"))
            tmp.replace(history)
        finally:
            tmp.unlink(missing_ok=True)
    target = root / PATH
    target.parent.mkdir(exist_ok=True)
    tmp = target.with_suffix(".json.tmp")
    try:
        tmp.write_text(payload, encoding="utf-8")
        tmp.replace(target)
    finally:
        tmp.unlink(missing_ok=True)
    return len(additions), len(pending)


def telegram(report, arg, now_ms):
    """Read-only summary, search or numbered detail. Never send the full journal."""
    if not isinstance(report, dict) or not isinstance(report.get("items"), list):
        return WAIT
    try:
        stamp = _time(report["utc"]).replace(tzinfo=dt.timezone.utc)
    except (KeyError, TypeError, ValueError):
        return WAIT
    hours = (now_ms / 1000 - stamp.timestamp()) / 3600
    if hours < -5 / 60:
        return WAIT
    lines = [f"<b>Learning memory</b> · {stamp:%Y-%m-%d %H:%M} UTC"]
    if hours > 48:
        lines.append("Old snapshot. Check nightly research and PC sync.")
    rows, query = report["items"], (arg or "").strip().lower()
    usage = "Use /memory 1 for details or /memory breakout to search."
    if query.isdecimal():
        if len(query) > 6 or not 1 <= int(query) <= len(rows):
            return usage
        item = rows[int(query) - 1]
        lines += [f"<b>{escape(item['key'][:100])}</b> · reviews {item['reviews']}",
                  f"Reviewed {escape(item['timestamp'])} UTC · research only"]
        for k, limit in [("parent", 160), ("hypothesis", 350), ("result", 1150), ("teaches", 400), ("next", 350)]:
            value = str(item[k])
            lines.append(f"<b>{k.capitalize()}</b> · {escape(value[:limit])}" + ("…" if len(value) > limit else ""))
        lines.append("Subsequent scanner results · mean net R per signal minute")
        for f in item["forward"][:8]:
            lines.append(f"{escape(f['stage'])} {escape(f['tf'])} · {f['closes']} closes · "
                         f"{_sample(f)} · {f['mean_r']:+.3f}R")
        if len(item["forward"]) > 8:
            lines.append("More results in reports/learning_memory.json.")
        if not item["forward"]:
            lines.append("No eligible closes since this review.")
    else:
        stopped = sum(x.get("next") == loop.STOP for x in rows)
        lines += [f"{report['records']} records · {len(rows)} versions · {len(report['pending'])} pending",
                  f"{sum(bool(x['forward']) for x in rows)} versions with later scanner results",
                  f"{stopped} lines marked for no further research. Trading settings unchanged."]
        if report["pending"]:
            lines.append("Waiting for complete data · " + escape(", ".join(report["pending"][:3])[:180]))
        matches = [(i, x) for i, x in enumerate(rows, 1) if query in x["key"].lower()]
        lines.extend(f"{i}. {escape(x['key'][:100])}" for i, x in matches[:10])
        if len(matches) > 10:
            lines.append(f"Showing 10 of {len(matches)}. Narrow the search or use a row number.")
        if not matches:
            lines.append("No matching version.")
        lines.append(usage)
    return "\n".join(lines)
