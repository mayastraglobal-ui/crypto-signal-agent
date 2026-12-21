"""Read-only overlap diagnostics. The watcher and scanner make their decisions independently."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from html import escape
from itertools import combinations
import math

import pandas as pd

from engine import live

STAGES = ("LIVE", "PAPER", "TEST", "VALIDATION")
SCOPES = {"coin": "Same coin", "market": "All coins (stress)", "observed": "Recorded group"}
MIN_PRIOR = 5


def current_groups(snapshot, now_ms):
    """Only use complete, consistent component names from a recent risk snapshot."""
    try:
        stamp = datetime.strptime(snapshot["updated_utc"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
        if not 0 <= now_ms - stamp.timestamp() * 1000 <= 7_200_000:
            return {}
        groups = snapshot["groups"]
        if not isinstance(groups, dict):
            return {}
        return {c: g for c, g in groups.items() if isinstance(g, str) and c and c in g.split("+")
                and all(k and groups.get(k) == g for k in g.split("+"))}
    except (KeyError, TypeError, ValueError):
        return {}


def _key(a, groups):
    return a["label"], a["d"], groups.get(a["coin"], a["coin"])


def _risk(values):
    known = sum(x for x in values if x is not None)
    missing = values.count(None)
    if missing == len(values):
        return "unknown"
    return f"{known:.2f}%" + (f" known + {missing} unknown" if missing else "")


def _coins(rows):
    return escape(", ".join(sorted({r["coin"] for r in rows}))[:90])


def alert_note(a, candidates, groups, equity):
    """What if every candidate in this pass were taken? A merged setup uses one allocation."""
    cluster = [r for r in candidates if _key(r, groups) == _key(a, groups)]
    variants = sum(len(r.get("same") or []) for r in cluster)
    if len(cluster) < 2 and not variants:
        return ""
    risks = []
    for row in cluster:
        try:
            pct = 100 * float(row["size"]["risk_usdt"]) / float(equity)
            risks.append(pct if math.isfinite(pct) and pct >= 0 and equity > 0 else None)
        except (KeyError, TypeError, ValueError, ZeroDivisionError):
            risks.append(None)
    merged = f" · extra variants merged {variants}" if variants else ""
    return (f"🔗 {_coins(cluster)} · same-side {a['label']} candidates {len(cluster)}{merged}. "
            f"If all pass and fill, planned stop risk {_risk(risks)} before costs and gaps. /overlap")


def _positions(groups, trades, alerts):
    lines = ["🔗 <b>LIVE overlap</b> · tracked on this PC"]
    positions = defaultdict(list)
    for t in trades.values():
        if t.get("label") == "LIVE" and not t.get("closed"):
            positions[_key(t, groups)].append(t)
    if not groups:
        lines.append("Missing or stale correlation data. Same coin only.")
    else:
        linked = sorted({g for g in groups.values() if "+" in g})
        lines.append("Current groups · " + escape(", ".join(linked)[:180] or "no linked pairs"))
    if not positions:
        lines.append("No open or pending LIVE plans.")
    for (_, d, group), rows in sorted(positions.items())[:10]:
        risk = _risk([live.stop_risk_pct(t, alerts) for t in rows])
        pending = sum(not r.get("filled", True) for r in rows)
        warning = "⚠ Shared risk · " if len(rows) > 1 else ""
        unknown = " · group unknown" if group not in groups.values() else ""
        lines.append(f"{warning}{'LONG' if d == 1 else 'SHORT'} {_coins(rows)} · plans {len(rows)} "
                     f"({pending} pending) · {risk}{unknown}")
    if positions:
        lines.append("Remaining planned stop risk by direction and group, before costs and gaps.")
    return lines


def _drawdown(changes):
    """Peak-to-trough drop on realized R. Simultaneous closes settle together."""
    equity = high = worst = 0.0
    for _, change in sorted(changes.items()):
        equity += change
        high = max(high, equity)
        worst = max(worst, high - equity)
    return round(worst, 3)


def _summary(batches):
    """Compare the same batches under three budgets. Singletons don't change any policy."""
    overlaps = [b for b in batches if len(b) > 1]
    out = dict(batches=len(overlaps), models=sum(map(len, overlaps)), ranked=0)
    if not overlaps:
        return out
    totals, split, selected = [], [], []
    full, shared, picked = (defaultdict(float) for _ in range(3))
    for batch in overlaps:
        total = math.fsum(r["result_r"] for r in batch)
        totals.append(total)
        split.append(total / len(batch))
        scores = [r["prior"] for r in batch]
        leader = None
        if None not in scores and scores.count(max(scores)) == 1:
            out["ranked"] += 1
            leader = batch[scores.index(max(scores))]
            selected.append(leader["result_r"])
        else:
            selected.append(split[-1])
        for r in batch:
            end, result = r["end"], r["result_r"]
            full[end] += result
            shared[end] += result / len(batch)
            if leader is None:
                picked[end] += result / len(batch)
            elif leader is r:
                picked[end] += result
    worst = overlaps[totals.index(min(totals))]
    out.update(all_dd=_drawdown(full), split_dd=_drawdown(shared), pick_dd=_drawdown(picked),
               all_r=round(math.fsum(totals), 3), split_r=round(math.fsum(split), 3),
               pick_r=round(math.fsum(selected), 3), worst_r=round(min(totals), 3),
               worst_utc=str(worst[0]["start"])[:16], side=worst[0]["direction"],
               coins=sorted({r["coin"] for r in worst}), count=len(worst))
    return out


def _stage(rows):
    """Walk forward by signal minute. Only earlier closes can inform the next choice."""
    batches = {name: defaultdict(list) for name in SCOPES}
    closes = iter(sorted(rows, key=lambda r: (r["end"], r["id"])))
    next_close = next(closes, None)
    history = defaultdict(lambda: [0, 0.0])
    for r in sorted(rows, key=lambda r: (r["start"], r["id"])):
        while next_close and next_close["end"] < r["start"]:
            stats = history[next_close["cell"]]
            stats[0] += 1
            stats[1] += next_close["result_r"]
            next_close = next(closes, None)
        count, total = history[r["cell"]]
        r["prior"] = round(total / count, 10) if count >= MIN_PRIOR else None
        key = (r["start"], r["direction"])
        batches["coin"][key + (r["coin"],)].append(r)
        batches["market"][key].append(r)
        group = r.get("scan_group")
        if isinstance(group, str) and r["coin"] in group.split("+"):
            batches["observed"][key + (group,)].append(r)
    pairs = Counter()
    for batch in batches["coin"].values():
        names = sorted({f"{r['strategy']} v{r['version']} {r['tf']}" for r in batch})
        pairs.update(combinations(names, 2))
    repeat = None
    if pairs:
        pair, n = pairs.most_common(1)[0]
        if n >= 2:
            repeat = dict(pair=list(pair), batches=n)
    return dict(eligible=len(rows), repeated=repeat, recorded=sum(map(len, batches["observed"].values())),
                **{name: _summary(list(b.values())) for name, b in batches.items()})


def eligible(closed, now_utc):
    """Unique costed models with complete identity and chronology from track_record.accounting."""
    now = pd.to_datetime(now_utc, utc=True, errors="raise")
    d = closed.copy()
    start = pd.to_datetime(d["signal_time_utc"], utc=True, errors="coerce")
    d["start"] = start.dt.floor("min")
    d["end"] = pd.to_datetime(d["closed_time_utc"], utc=True, errors="coerce")
    valid = (start <= d["end"]) & (d["end"] <= now) & d["fees_r"].notna()
    for field in ("id", "coin", "strategy", "version", "tf", "direction"):
        d[field] = d.get(field, pd.Series(index=d.index, dtype=object)).fillna("").astype(str).str.strip()
        valid &= d[field].ne("")
    valid &= d["direction"].isin(["SHORT", "LONG"]) & ~d["id"].duplicated(keep=False)
    d = d[valid].copy()
    # One result per cell and minute. Ambiguous repeats cannot boost a cell's history.
    d["cell"] = list(zip(d["coin"], d["strategy"], d["version"], d["tf"], d["direction"]))
    return d[~d.duplicated(["stage", "start", "cell"], keep=False)]


def build(closed, now_utc, labels):
    d = eligible(closed, now_utc)
    return {label: _stage(d[d["stage"] == stage].to_dict("records")) for stage, label in labels.items()}


def _comparison(stage, data, detailed):
    lines = [f"{stage} · {data['eligible']} eligible closed models · {data['recorded']} with saved groups"]
    if not data["market"]["batches"]:
        return lines + ["No overlapping batches yet."]
    for name, scope in SCOPES.items():
        s = data[name]
        if not s["batches"]:
            if detailed:
                lines.append(f"{scope} · no comparable batches yet")
            continue
        lines.append(f"{scope} · {s['models']} models in {s['batches']} batches · "
                     f"all {s['all_r']:+.2f}R · split {s['split_r']:+.2f}R · "
                     f"pick {s['pick_r']:+.2f}R ({s['ranked']} ranked)")
        if detailed:
            lines.append(f"Realized drawdown · all {s['all_dd']:.2f}R · split {s['split_dd']:.2f}R · "
                         f"pick {s['pick_dd']:.2f}R")
            coins = ", ".join(s["coins"])[:90]
            lines.append(f"Lowest total · {s['worst_utc']} UTC · {s['side']} {coins} · "
                         f"{s['count']} models · {s['worst_r']:+.2f}R")
    if detailed and data.get("repeated"):
        pair = data["repeated"]
        names = " + ".join(n[:60] for n in pair["pair"])
        lines.append(f"Frequent same-coin pair · {names} · {pair['batches']} batches")
    return lines


LEGEND = ("Same UTC signal minute and direction. All = 1R per model. Split = 1R shared equally. "
          f"Pick uses the highest prior mean after {MIN_PRIOR} earlier closes per candidate, "
          "otherwise splits (also on ties). Overlapping models only. Scenarios are separate.")
LIMITS = ("Net scanner results, never actual fills. All-coins stress assumes a shared move. "
          "Only recorded groups use historical correlations. No changes to LIVE rules.")


def markdown(report):
    lines = ["## Correlated signals", "", LEGEND, "", LIMITS, ""]
    for stage in STAGES:
        lines += ["### " + stage, ""] + ["- " + escape(s) for s in _comparison(stage, report[stage], True)] + [""]
    return lines


def telegram(snapshot, trades, alerts, track, arg, now_ms):
    stage = (arg or "").strip().upper()
    if stage and stage not in STAGES:
        return "Try /overlap or /overlap LIVE, PAPER, TEST or VALIDATION."
    lines = [] if stage else _positions(current_groups(snapshot, now_ms), trades, alerts) + [""]
    try:
        report = track["overlap"]
        stamp = datetime.strptime(track["utc"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
        age = now_ms - stamp.timestamp() * 1000
        if age < 0:
            raise ValueError
        history = [f"<b>Scanner replay</b> · {track['utc']} UTC" + (" · stale" if age > 10_800_000 else "")]
        for label in ([stage] if stage else STAGES):
            history.extend(escape(s) for s in _comparison(label, report[label], bool(stage)))
        lines += history + ["", LEGEND, LIMITS]
        if not stage:
            lines.append("Details · /overlap PAPER or /overlap LIVE")
    except (KeyError, TypeError, ValueError, IndexError):
        lines.append("Replay unavailable. Check the next hourly scan and PC sync.")
    body = "\n".join(lines)
    if len(body) > 4000:
        return "Overlap details exceed Telegram’s limit. See reports/track_record.md."
    return body
