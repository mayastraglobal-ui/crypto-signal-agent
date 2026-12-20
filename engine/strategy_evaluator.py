"""Independent, read-only review of scanner evidence. Never produces decisions or orders."""
from html import escape
import math

import numpy as np
import pandas as pd

from engine import track_record

MINIMUM = {"TEST": (10, 5), "PAPER": (20, 10), "LIVE": (20, 10)}
EXTRA_COST_R = 0.05
STALE_HOURS = 3


def _number(value):
    try:
        v = float(value)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def _groups(logdf, now):
    _, d = track_record.accounting(logdf, with_closed=True)
    if d.empty or not {"strategy", "version", "tf", "coin"} <= set(d):
        return {}
    # An unknown timestamp must never inherit the accounting display fallback.
    start = pd.to_datetime(d["signal_time_utc"], utc=True, errors="coerce")
    end = pd.to_datetime(d["closed_time_utc"], utc=True, errors="coerce")
    valid = (start <= end) & (end <= pd.to_datetime(now, utc=True))
    for col in ("id", "strategy", "version", "tf", "coin"):
        valid &= d[col].fillna("").astype(str).str.strip().ne("")
    d = d.loc[valid].copy()
    d["minute"] = start.loc[valid].dt.floor("min")
    d["key"] = d["strategy"].astype(str) + "@" + d["version"].astype(str) + "|" + d["tf"].astype(str)
    # Weekly TEST proposals are coin specific. Registry decisions are per strategy cell.
    d["scope"] = d["coin"].where(d["stage"] == "TEST", "")
    return {key: group for key, group in d.groupby(["stage", "key", "scope"])}


def _lower_tail(days):
    """Bayesian bootstrap with one synthetic -1R day. Each day gets one unit of concentration."""
    values = np.append(days, -1.0)
    rng = np.random.default_rng(8)
    # Batch draws to keep memory bounded as the history grows.
    draws = [np.sum(rng.dirichlet(np.ones(len(values)), 128) * values, axis=1) for _ in range(16)]
    return float(np.quantile(np.concatenate(draws), 0.10))


def _review(stage, key, group, backtest, coin="", proposal=None):
    n_min, days_min = MINIMUM[stage]
    n = 0 if group is None else len(group)
    daily = np.array([])
    if n:
        minutes = group.groupby("minute")["result_r"].mean()
        daily = minutes.groupby(minutes.index.normalize()).mean().to_numpy()
    days = len(daily)
    enough = n >= n_min and days >= days_min
    checks = {
        "Net per close": float(group["result_r"].mean()) if n else None,
        "Mean across days": float(daily.mean()) if days else None,
        "Without best day": float(np.delete(daily, daily.argmax()).mean()) if days >= 2 else None,
        "Recent third": float(daily[-math.ceil(days / 3):].mean()) if days >= 3 else None,
        f"Extra {EXTRA_COST_R:.2f}R cost": float(daily.mean() - EXTRA_COST_R) if days else None,
        "Model 10th percentile": _lower_tail(daily) if enough else None,
    }
    history = {"Unseen backtest": _number(backtest.get("test_avg_r"))}
    if stage == "TEST":
        if (_number(backtest.get("test_n")) or 0) < 1:
            history["Unseen backtest"] = None
    else:
        history["Cost stress backtest"] = _number(backtest.get("stress_avg_r"))
    missing = []
    if not enough:
        missing.append(f"{n_min} closes across {days_min} UTC days required")
    if n and group["fees_r"].isna().any():
        missing.append("incomplete cost records")
    missing.extend(f"{k} missing" for k, v in history.items() if v is None)
    # With little forward evidence, describe the shortfall instead of judging a tiny sample.
    weak = [k for k, v in {**history, **(checks if enough else {})}.items() if v is not None and v <= 0]
    verdict = "Challenge" if weak else "Collecting" if missing else "Review only"
    return dict(stage=stage, key=key, coin=coin, proposal=proposal, n=n, days=days, verdict=verdict,
                reasons=[f"{k} at or below zero" for k in weak] + missing, checks={**checks, **history})


def build(now, logdf, cells, registry, proposals):
    """Use the proposal identities only. Confidence, order and promotion scores are never model inputs."""
    groups = _groups(logdf, now)
    items = []
    proposed = {(p["key"], p["coin"]): i for i, p in enumerate(proposals, 1)}
    others = sorted((k, c) for (stage, k, c), g in groups.items()
                    if stage == "TEST" and k in cells and (k, c) not in proposed and len(g) >= MINIMUM["TEST"][0])
    for k, coin in [*proposed, *others]:
        bt = ((cells.get(k) or {}).get("coins") or {}).get(coin) or {}
        items.append(_review("TEST", k, groups.get(("TEST", k, coin)), bt, coin, proposed.get((k, coin))))
    for k, cell in sorted((registry or {}).items()):
        status = cell.get("status")
        if status in ("PAPER_TRADING", "APPROVED"):
            stage = "LIVE" if status == "APPROVED" else "PAPER"
            items.append(_review(stage, k, groups.get((status, k, "")), cell))
    return dict(items=items)


def _label(item):
    return (item["key"] + " " + item["coin"]).strip()


def _sample(item):
    n, days = item["n"], item["days"]
    return f"{n} close{'s' if n != 1 else ''} across {days} UTC signal day{'s' if days != 1 else ''}"


def _value(v):
    return "unavailable" if v is None else f"{v:+.3f}R"


def markdown(report):
    lines = ["", "## Independent strategy review", "",
             "Closed scanner outcomes after modeled costs. Advisory only. LIVE is monitoring only.",
             "TEST proposals match the numbered buttons. Other TEST rows are research.",
             "See docs/WINDOWS_WATCHER.md for the day weighting, cost shock and bootstrap assumptions.", ""]
    if not report:
        return lines + ["Review unavailable. Strategy rules are unchanged."]
    for item in report["items"]:
        label = _label(item).replace("|", " / ")
        tag = f" · proposal {item['proposal']}" if item["proposal"] else ""
        lines += [f"### {item['stage']} · {label}{tag}", "",
                  f"**{item['verdict']}** · {_sample(item)}.",
                  " · ".join(item["reasons"]), "",
                  " · ".join(f"{k} {_value(v)}" for k, v in item["checks"].items()), ""]
    return lines


def telegram(rv, arg, now_ms):
    """Render one synced snapshot. Do not show old or future-dated verdicts."""
    unavailable = "Independent review unavailable. Wait for the next hourly scan and PC refresh."
    if not isinstance(rv, dict) or not rv.get("evaluation"):
        return unavailable
    stamp = pd.to_datetime(rv.get("utc"), utc=True, errors="coerce")
    if pd.isna(stamp):
        return unavailable
    age = now_ms - stamp.timestamp() * 1000
    if not -300_000 <= age <= STALE_HOURS * 3_600_000:
        return f"Check the PC clock and refresh the review. Scan time {stamp:%Y-%m-%d %H:%M} UTC. Verdicts hidden."
    items = rv["evaluation"]["items"]
    lines = [f"<b>Independent review</b> · {stamp:%Y-%m-%d %H:%M} UTC",
             "Scanner results after modeled costs. Advisory only. LIVE stays unchanged."]
    args = (arg or "").upper().split()
    usage = "Use /evaluate TEST, /evaluate PAPER or /evaluate LIVE. Add a row number for details."
    if not args:
        proposals = [x for x in items if x["proposal"]]
        lines.append(f"{len(proposals)} TEST → PAPER proposals")
        for x in proposals[:5]:
            lines.append(f"#{x['proposal']} · {escape(_label(x)[:90])} · {x['verdict']}")
        for stage in MINIMUM:
            subset = [x for x in items if x["stage"] == stage]
            lines.append(f"{stage} · {len(subset)} reviewed · "
                         f"{sum(x['verdict'] == 'Challenge' for x in subset)} challenged · "
                         f"{sum(x['verdict'] == 'Collecting' for x in subset)} collecting · "
                         f"{sum(x['verdict'] == 'Review only' for x in subset)} review only")
        lines += ["TEST also includes research pairs with 10+ closes.", usage]
    elif args[0] not in MINIMUM or len(args) > 2:
        return usage
    else:
        stage = args[0]
        rows = [x for x in items if x["stage"] == stage]
        lines.append(f"<b>{stage}</b> · {len(rows)} reviewed")
        if len(args) == 1:
            for i, x in enumerate(rows, 1):
                tag = " · proposal" if x["proposal"] else ""
                line = (f"{i}. {escape(_label(x)[:90])}{tag} · {x['verdict']} · "
                        f"{_sample(x)}")
                if sum(map(len, lines)) + len(line) + len(lines) > 3600:
                    lines.append("See reports/weekly_review.md for the full list.")
                    break
                lines.append(line)
            if rows:
                lines.append(f"Details with /evaluate {stage} 1. Check the strategy name after each refresh.")
        else:
            if not args[1].isdecimal() or len(args[1]) > 6 or not 1 <= int(args[1]) <= len(rows):
                return usage
            x = rows[int(args[1]) - 1]
            lines += [f"{escape(_label(x)[:100])} · <b>{x['verdict']}</b>",
                      _sample(x), *x["reasons"]]
            lines += [f"{k} · {_value(v)}" for k, v in x["checks"].items()]
            lines.append("Day checks weight signal minutes equally, then days equally. Model adds one −1R day.")
            if x["verdict"] == "Review only":
                lines.append("No weakness detected by these checks. No approval or profit forecast.")
    return "\n".join(lines)
