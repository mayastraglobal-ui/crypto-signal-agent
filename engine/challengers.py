"""Prospective comparisons only. No access to the position book, approvals or notification APIs."""
from collections import defaultdict
from html import escape
from math import isfinite
from statistics import fmean

import pandas as pd

from engine import approval, regime_monitor, strategy_spec, track_record

PATH = "reports/challengers.json"
MIN_FILLS, MIN_DAYS = 20, 10
PAPER = "PAPER_TRADING"
LIVE = "APPROVED"
SHADOW = "SHADOW"
METRICS = ("avg_r", "test_avg_r", "stress_avg_r", "max_dd_r")


def _pairs(cards, cells):
    """A variant links versions. A result-only reference links one specific timeframe."""
    for key, card in sorted(cards.items()):
        if card.get("twin_of"):
            continue
        parent = card.get("variant_of")
        ref = strategy_spec.parse_parent(card.get("parent"))
        frame = None
        if ref and ref[0] in ("card", "result"):
            parts = ref[1].split()
            if not parts or (parent and parent != parts[0]):
                continue
            if not parent and ref[0] == "result":
                if len(parts) != 2:
                    continue
                frame = parts[1]
            parent = parts[0]
        if not parent or parent == key or parent not in cards or cards[parent].get("twin_of"):
            continue
        for tf in card["timeframes"]:
            if (frame and tf != frame) or tf not in cards[parent]["timeframes"]:
                continue
            a, b = f"{parent}|{tf}", f"{key}|{tf}"
            if cells.get(a, {}).get("status") not in (LIVE, PAPER):
                continue
            if cells.get(b, {}).get("status") == PAPER:
                yield a, b


def _number(x):
    try:
        v = float(x)
        return v if isfinite(v) else None
    except (ValueError, TypeError, OverflowError):
        return None


def _history(cell):
    return {k: _number(cell.get(k)) for k in METRICS + ("trades",)} | {
        "run": cell.get("last_checked_utc"), "from": cell.get("history_from"), "bias": bool(cell.get("bias"))}


def _historical_check(a, b, now):
    run = pd.to_datetime(a["run"], utc=True, errors="coerce")
    if (pd.isna(run) or a["run"] != b["run"] or not pd.Timedelta(0) <= now - run <= pd.Timedelta(hours=48)
            or any(s["bias"] or not s["trades"] or s["trades"] < 1 or s["trades"] % 1
                   or any(s[k] is None for k in METRICS) or s["max_dd_r"] < 0 for s in (a, b))):
        return "Missing, stale, mismatched or flagged research"
    failed = [name for k, name in zip(METRICS, ("net return", "held-out return", "cost stress"))
              if b[k] <= max(0, a[k])]
    if b["max_dd_r"] > a["max_dd_r"]:
        failed.append("drawdown")
    if failed:
        return "Historical shortfall in " + ", ".join(failed)
    return None


def _index(frame, stage, now):
    """One result per strategy, instrument, direction and trigger minute. Preserve unresolved entries."""
    groups = defaultdict(dict)
    if frame is None or frame.empty:
        return groups
    data = frame[frame["stage"] == stage].copy()
    data["start"] = pd.to_datetime(data["signal_time_utc"], utc=True, errors="coerce").dt.floor("min")
    data["end"] = pd.to_datetime(data["closed_time_utc"], utc=True, errors="coerce")
    data["conflict"] = data["id"].duplicated(keep=False)
    for r in data.to_dict("records"):
        t, end = r["start"], r["end"]
        if pd.isna(t) or t > now or r["direction"] not in ("LONG", "SHORT"):
            continue
        if not all(isinstance(r[k], str) and r[k].strip() for k in ("coin", "tf", "strategy", "version")):
            continue
        key = f"{r['strategy']}@{r['version']}|{r['tf']}"
        obs = groups[key]
        match = t, r["coin"], r["direction"]
        invalid = (match in obs or r["conflict"] or not isinstance(r["id"], str) or not r["id"].strip()
                   or pd.isna(end) or not t <= end <= now)
        result, fee = _number(r["result_r"]), _number(r["fees_r"])
        label = regime_monitor.family_name(r.get("regime_at_entry"))
        obs[match] = None
        if invalid:
            continue
        if r["state"] == "CLOSED" and r["status"] in track_record.LEGACY_EXITS:
            if result is not None and fee is not None:
                obs[match] = (result, fee, True, label)
        elif r["state"] in ("EXPIRED", "INVALIDATED") and r["status"] == r["state"] and pd.isna(r["result_r"]):
            obs[match] = (0., 0., False, label)
    return groups


def _score(rows):
    if not rows:
        return dict(fills=0, avg_r=None, stress=None, dd=None, total=None, days=0)
    total = peak = dd = 0.
    filled_days = set()
    for time, value, _, fill in rows:
        total += value
        peak = max(peak, total)
        dd = max(dd, peak - total)
        if fill:
            filled_days.add(time.date())
    return dict(fills=sum(r[3] for r in rows), days=len(filled_days), avg_r=round(total / len(rows), 4),
                stress=round(fmean(v - .5 * max(0, cost) for _, v, cost, _ in rows), 4),
                dd=round(dd, 4), total=round(total, 4))


def _compare(left, right, start):
    """Count same-minute matches as one budget. Never infer a zero return from a missing signal."""
    a, b = ({k for k in g if k[0] > start} for g in (left, right))
    batches = defaultdict(list)
    for key in sorted(a & b):
        batches[key[0]].append((left[key], right[key]))
    sides = [[], []]
    daily = defaultdict(list)
    regimes = defaultdict(list)
    pending = 0
    for t, pairs in batches.items():
        if any(x is None or y is None or x[3] != y[3] for x, y in pairs):
            pending += 1
            continue
        for i, side in enumerate(sides):
            side.append((t, fmean(p[i][0] for p in pairs), fmean(p[i][1] for p in pairs),
                         any(p[i][2] for p in pairs)))
        delta = sides[1][-1][1] - sides[0][-1][1]
        daily[t.date()].append(delta)
        labels = {x[3] for x, _ in pairs}
        regimes[next(iter(labels)) if len(labels) == 1 else "mixed"].append(delta)
    day_means = [fmean(v) for v in daily.values()]
    return dict(minutes=len(sides[0]), days=len(daily), pending=pending, matches=len(a & b),
                only_a=len(a - b), only_b=len(b - a), a=_score(sides[0]), b=_score(sides[1]),
                last=str(sides[0][-1][0])[:16] if sides[0] else None,
                without_best=round(fmean(sorted(day_means)[:-1]), 4) if len(day_means) > 1 else None,
                regimes={k: dict(n=len(v), delta=round(fmean(v), 4)) for k, v in sorted(regimes.items())})


def _verdict(problem, stats, now):
    if problem:
        return "Evidence gap", problem
    a, b = stats["a"], stats["b"]
    if any(s["fills"] < MIN_FILLS or s["days"] < MIN_DAYS for s in (a, b)):
        return "Collecting", f"Each side needs {MIN_FILLS} filled signal minutes over {MIN_DAYS} UTC days"
    if stats["pending"] or now - pd.Timestamp(stats["last"], tz="UTC") > pd.Timedelta(days=30):
        return "Evidence gap", "Unresolved matches or stale evidence"
    if (b["avg_r"] <= max(0, a["avg_r"]) or b["stress"] <= max(0, a["stress"])
            or b["dd"] > a["dd"] or stats["without_best"] <= 0):
        return "Evidence gap", "No robust forward advantage after costs, drawdown and best-day checks"
    known = [s for name, s in stats["regimes"].items() if name not in ("mixed", "unclear") and s["n"] >= 5]
    if not known or any(s["delta"] < 0 for s in known):
        return "Evidence gap", "Missing or adverse regime evidence"
    return "Review only", "Matched evidence supports manual review. All normal approval checks still apply"


def build(now_utc, cards, cells, paper_log, shadow_log, previous=None, rules=None):
    now = pd.Timestamp(now_utc, tz="UTC")
    shadow, paper = _index(shadow_log, SHADOW, now), _index(paper_log, PAPER, now)
    old = {(p["champion"], p["challenger"]): p for p in (previous or {}).get("pairs", [])}
    pairs = []
    for a, b in _pairs(cards, cells):
        left, right = cells[a], cells[b]
        live = left["status"] == LIVE
        # A stage change or loss of the prior registration starts a new prospective test.
        prior = old.get((a, b), {})
        epoch = [left["status"], left.get("since_utc"), right.get("since_utc")]
        start = pd.to_datetime(prior.get("start"), utc=True, errors="coerce")
        if prior.get("epoch") != epoch or pd.isna(start) or start > now:
            start = now
        ha, hb = _history(left), _history(right)
        problem = _historical_check(ha, hb, now)
        stats = _compare((shadow if live else paper)[a], paper[b], start)
        # Include every completed PAPER fill, even if the incumbent skipped that signal.
        fills = [r[0] for _, r in sorted(paper[b].items()) if r is not None and r[2]]
        paper_record = dict(n=len(fills), avg_r=fmean(fills) if fills else None)
        ok, reasons = approval.eligible(PAPER, paper_record, hb["test_avg_r"], approval.settings(rules))
        verdict, why = _verdict(problem, stats, now)
        if verdict == "Review only" and not ok:
            verdict, why = "Evidence gap", " / ".join(reasons)
        pairs.append(dict(champion=a, challenger=b, stage="LIVE" if live else "PAPER",
                          epoch=epoch, start=str(start)[:16], history_a=ha, history_b=hb, stats=stats,
                          verdict=verdict, reason=why, paper=paper_record))
    pairs.sort(key=lambda p: (p["stage"], p["champion"], p["challenger"]))
    covered = {p["champion"] for p in pairs}
    unmatched = sorted(k for k, c in cells.items() if c["status"] == LIVE and k not in covered)
    return dict(utc=now_utc, pairs=pairs, unmatched=unmatched)


def _r(value):
    return "—" if value is None else f"{value:+.3f}R"


def _loss(v):
    return "—" if v is None else f"{v:.2f}R"


def _details(p):
    s = p["stats"]
    lines = [f"{p['stage']} champion · {p['champion']}", f"PAPER challenger · {p['challenger']}",
             f"{p['verdict']} · {p['reason']}", "Champion → challenger", "Historical results after costs",
             f"History from {p['history_a']['from'] or '?'} → {p['history_b']['from'] or '?'}"]
    for k, label in zip(METRICS, ("Net per trade", "Held out", "Cost stress", "Max drawdown (loss)")):
        fmt = _loss if k == "max_dd_r" else _r
        lines.append(f"{label} · {fmt(p['history_a'][k])} → {fmt(p['history_b'][k])}")
    lines.append(f"All costed challenger PAPER fills · {_r(p['paper']['avg_r'])} average ({p['paper']['n']})")
    lines += [f"Parallel simulation after {p['start']} UTC",
              f"{s['minutes']} settled minutes across {s['days']} days · {s['pending']} unresolved minutes",
              f"Unmatched triggers excluded · {s['only_a']} → {s['only_b']}",
              f"Filled minutes · {s['a']['fills']} → {s['b']['fills']}"]
    for k, label in (("avg_r", "Net per minute"), ("total", "Sum"), ("stress", "Fees +50%"),
                     ("dd", "Drawdown in signal order")):
        fmt = _loss if k == "dd" else _r
        lines.append(f"{label} · {fmt(s['a'][k])} → {fmt(s['b'][k])}")
    lines.append(f"Daily difference without best day · {_r(s['without_best'])}")
    for name, r in s["regimes"].items():
        lines.append(f"{name} · challenger difference {_r(r['delta'])} ({r['n']} minutes)")
    return lines


NOTE = ("Research only. LIVE simulations include blocked plans. Forward comparisons use matched triggers. "
        "No replacement or trade is authorized.")


def markdown(report):
    lines = ["# Champion and challenger tests", "", f"Updated {report['utc']} UTC. {NOTE}", ""]
    for name in report["unmatched"]:
        lines += [f"LIVE · {name} has no direct PAPER challenger.", ""]
    for i, pair in enumerate(report["pairs"], 1):
        lines += [f"## {i}. {pair['verdict']}", ""] + ["- " + line for line in _details(pair)] + [""]
    return "\n".join(lines)


def telegram(report, arg, now_ms):
    if not report:
        return "Waiting for the hourly challenger report and PC sync."
    stamp = pd.to_datetime(report["utc"], utc=True, errors="coerce")
    if pd.isna(stamp) or not 0 <= now_ms - stamp.timestamp() * 1000 <= 3 * 3600_000:
        return "Challenger report stale or dated in the future. Check the scan and PC sync."
    pairs = report["pairs"]
    lines = [f"Champion → PAPER challenger · {report['utc']} UTC", NOTE]
    arg = (arg or "").strip()
    if arg:
        if not arg.isascii() or not arg.isdigit() or len(arg) > 5 or not 1 <= int(arg) <= len(pairs):
            return "Use /challengers and then /challengers 1 with a listed number."
        lines += _details(pairs[int(arg) - 1])
    else:
        lines.append("Use /challengers 1 for details.")
        for i, p in enumerate(pairs, 1):
            lines.append(f"{i}. {p['stage']} {p['champion']} → {p['challenger']} · "
                         f"{p['verdict']} · {p['stats']['minutes']} matched minutes")
        lines.extend(f"LIVE {k} · no direct PAPER challenger" for k in report["unmatched"])
        if not pairs:
            lines.append("No eligible pairs yet.")
    out = []
    for line in lines:
        line = escape(line)
        if sum(map(len, out)) + len(out) + len(line) > 3800:
            out.append("Full list in reports/challengers.md")
            break
        out.append(line)
    return "\n".join(out)
