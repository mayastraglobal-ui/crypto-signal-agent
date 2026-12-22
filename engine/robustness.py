"""Read-only selection audit. Keep the historical comparison fixed until its forward window settles."""
from collections import Counter, defaultdict
from html import escape
from itertools import combinations
import json
import math
import os
from statistics import NormalDist

import numpy as np
import pandas as pd

from engine import signal_overlap, track_record
from engine.timeframes import TF_MS

PATH = "reports/robustness.json"
DAY = 86_400_000
BLOCKS, BLOCK_DAYS = 8, 15
DAYS = BLOCKS * BLOCK_DAYS
NORMAL = NormalDist()
VERSION = 1


def window(df, tf, now_ms):
    """Index of the first full UTC day. Require 250 prior bars and a continuous common calendar."""
    step = TF_MS[tf]
    end = now_ms // DAY * DAY
    opens = df["open_time"].to_numpy()
    i = int(np.searchsorted(opens, end - DAYS * DAY))
    if i < 250 or not np.array_equal(opens[i:i + DAYS * DAY // step],
                                     np.arange(end - DAYS * DAY, end, step)):
        return None
    return i


def _daily(trades, offsets, tf):
    """Net R by exit day. Purge positions spanning blocks so no outcome belongs to both sides."""
    daily = np.zeros(DAYS)
    bars = DAY // TF_MS[tf]
    for coin, offset in offsets.items():
        if coin not in trades:
            return None
        for t in trades[coin]:
            exit_bar = int(t["exit_idx"]) - offset
            if not 0 <= exit_bar < DAYS * bars:
                continue
            signal = int(t["signal_idx"]) - offset
            if signal > exit_bar or not math.isfinite(t["r"]):
                return None
            if signal // (BLOCK_DAYS * bars) == exit_bar // (BLOCK_DAYS * bars):
                daily[exit_bar // bars] += t["r"]
    return daily / len(offsets) if offsets else None


def _sharpe(x):
    sd = x.std(axis=0, ddof=1)
    return np.divide(x.mean(axis=0), sd, out=np.full_like(sd, np.nan), where=sd > 1e-12)


def _threshold(ratios, trials):
    """Expected maximum under a zero-mean null. Use the lifetime trial count as an independence scenario."""
    spread = float(np.std(ratios, ddof=1))
    if trials < 2 or spread <= 1e-12:
        return None
    gamma = .5772156649
    return spread * ((1 - gamma) * NORMAL.inv_cdf(1 - 1 / trials)
                     + gamma * NORMAL.inv_cdf(1 - math.exp(-1) / trials))


def _evidence(x, sr, benchmark, trials):
    centered = x - x.mean()
    z = centered / x.std()
    variance = 1 - (z ** 3).mean() * sr + ((z ** 4).mean() - 1) * sr ** 2 / 4
    dsr = None
    if benchmark is not None and variance > 1e-12:
        dsr = NORMAL.cdf(float((sr - benchmark) * math.sqrt((len(x) - 1) / variance)))
    # Separate one-sided test for positive daily mean, with five Bartlett-weighted autocovariances.
    long_var = centered @ centered
    for lag in range(1, 6):
        long_var += 2 * (1 - lag / 6) * (centered[lag:] @ centered[:-lag])
    p = None if long_var <= 1e-12 else NORMAL.cdf(float(-x.sum() / math.sqrt(long_var)))
    return dict(sharpe=round(float(sr), 6), dsr=dsr, p=p,
                adjusted=None if p is None else min(1., trials * p))


def _splits(matrix):
    """Combinatorially symmetric cross-validation. Matrix rows are days and columns are candidates."""
    blocks = matrix.reshape(BLOCKS, BLOCK_DAYS, -1)
    wins = Counter()
    failures = 0
    for pick in combinations(range(BLOCKS), BLOCKS // 2):
        mask = np.zeros(BLOCKS, dtype=bool)
        mask[list(pick)] = True
        train, test = [_sharpe(blocks[m].reshape(-1, matrix.shape[1])) for m in (mask, ~mask)]
        if not (np.isfinite(train).all() and np.isfinite(test).all()):
            continue
        best = np.flatnonzero(np.isclose(train, train.max(), rtol=0, atol=1e-12))
        if len(best) != 1:
            continue
        i = int(best[0])
        wins[i] += 1
        tied = np.isclose(test, test[i], rtol=0, atol=1e-12)
        rank = np.count_nonzero((test < test[i]) & ~tied) + (1 + tied.sum()) / 2
        failures += int(rank / (len(test) + 1) <= .5)
    return wins, failures


def compare(series, trials):
    """Collapse identical paths for ranking only. Retain every tested identity for multiplicity."""
    paths, excluded = {}, {}
    for key, values in sorted(series.items()):
        if values is None or not np.isfinite(values).all():
            excluded[key] = "missing comparable candle or trade data"
            continue
        days = np.count_nonzero(values)
        blocks = np.count_nonzero(values.reshape(BLOCKS, -1).any(axis=1))
        if days < 20 or blocks < 5:
            excluded[key] = f"days with nonzero results {days} (need 20) · blocks {blocks} (need 5)"
            continue
        if values.std() < 1e-12:
            excluded[key] = "no return variation"
            continue
        paths.setdefault(tuple(values), []).append(key)
    groups = list(paths.values())
    out = dict(distinct=len(groups), excluded=excluded, eligible=sum(map(len, groups)), splits=0, pbo=None, rows=[], leader=None)
    if len(groups) < 3:
        for group in groups:
            for key in group:
                excluded[key] = f"distinct eligible paths {len(groups)} (need 3)"
        return out
    matrix = np.array(list(paths)).T
    ratios = _sharpe(matrix)
    threshold = _threshold(ratios, trials)
    wins, failures = _splits(matrix)
    n = sum(wins.values())
    reliable = n >= 35
    out.update(splits=n, failures=failures, pbo=failures / n if reliable else None, benchmark=threshold)
    for i in np.argsort(-ratios, kind="stable"):
        row = _evidence(matrix[:, i], ratios[i], threshold, trials)
        out["rows"].append(dict(row, keys=groups[i], wins=wins[i], stability=wins[i] / n if reliable else None))
    first = out["rows"][0]
    if reliable and len(first["keys"]) == 1 and first["sharpe"] > max(0, out["rows"][1]["sharpe"]):
        out["leader"] = first["keys"][0]
    return out


def select(per, offsets, confirmed, cells, trials):
    by_tf, skipped = defaultdict(dict), defaultdict(dict)
    for (sid, ver, tf), trades in per.items():
        key = f"{sid}@{ver}|{tf}"
        if key not in cells:
            continue
        if cells[key].get("bias"):
            skipped[tf][key] = "excluded by the existing bias check"
            continue
        coins = offsets.get(tf, {})
        if f"{sid}@{ver}" in confirmed and not coins.keys() <= offsets.get("5m", {}).keys():
            skipped[tf][key] = "incomplete 5m confirmation history"
            continue
        by_tf[tf][key] = _daily(trades, coins, tf)
    panels = {}
    for tf in sorted(by_tf.keys() | skipped.keys(), key=TF_MS.get):
        panel = compare(by_tf[tf], trials)
        panel["excluded"].update(skipped[tf])
        panel.update(coins=sorted(offsets.get(tf, {})), considered=len(by_tf[tf]) + len(skipped[tf]))
        panels[tf] = panel
    return panels


def _date(day):
    return str(day.date())


def _settle(audit, logdf):
    """Use only confirmed scanner closes. No access to the log before the release date."""
    _, closed = track_record.accounting(logdf, with_closed=True)
    rows = signal_overlap.eligible(closed, audit["release"])
    start, end = (pd.Timestamp(audit[k], tz="UTC") for k in ("start", "end"))
    rows = rows[(rows.start >= start) & (rows.start < end) & (rows.end < pd.Timestamp(audit["release"], tz="UTC"))
                & rows.status.isin(track_record.LEGACY_EXITS)]
    groups = defaultdict(lambda: defaultdict(list))
    for r in rows.to_dict("records"):
        key = f"{r['strategy']}@{r['version']}|{r['tf']}"
        if key in audit["locked"] and r["coin"] in audit["panels"][r["tf"]]["coins"]:
            groups[key, track_record.REPORT_STAGES[r["stage"]]][r["start"]].append(r["result_r"])
    results = []
    for (key, stage), minutes in sorted(groups.items()):
        days = len({t.date() for t in minutes})
        n = len(minutes)
        avg = float(np.mean([np.mean(rs) for rs in minutes.values()])) if days >= 5 and n >= 10 else None
        results.append(dict(key=key, stage=stage, minutes=n, days=days,
                            avg_r=round(avg, 4) if avg is not None else None))
    return dict(start=audit["start"], end=audit["end"], release=audit["release"],
                locked=audit["locked"], results=results)


def build(now, run, per, offsets, confirmed, cells, trials, alpha, logdf, previous=None, context=None):
    from engine import forward_audit
    stamp = pd.Timestamp(now, tz="UTC")
    if previous is not None:
        if previous["version"] != VERSION or pd.Timestamp(previous["utc"], tz="UTC") > stamp:
            raise ValueError("unexpected robustness report version or time")
        locked = sorted(p["leader"] for p in previous["panels"].values() if p["leader"])
        first_day = pd.Timestamp(previous["selected"], tz="UTC").normalize() + pd.Timedelta(days=1)
        dates = [_date(first_day + pd.Timedelta(days=n)) for n in (0, 30, 37)]
        if locked != previous["locked"] or dates != [previous[k] for k in ("start", "end", "release")]:
            raise ValueError("inconsistent locked selection or audit dates")
        if locked and pd.Timestamp(run, tz="UTC") < pd.Timestamp(previous["release"], tz="UTC"):
            current = dict(previous, utc=now)
            if context is not None:
                current["shadow"], _ = forward_audit.update(previous, run, per, offsets, confirmed, context)
            return current
    last = previous and previous.get("last")
    if previous and previous["locked"]:
        last = _settle(previous, logdf)
        if context is not None:
            _, last["shadow"] = forward_audit.update(previous, run, per, offsets, confirmed, context, closing=True)
    trials = max(trials, len(per), 1)
    panels = select(per, offsets, confirmed, cells, trials)
    start = stamp.normalize() + pd.Timedelta(days=1)
    cutoff = pd.Timestamp(run, tz="UTC").normalize()
    live = sorted(key for key, cell in cells.items() if cell["status"] == "APPROVED")
    locked = sorted(p["leader"] for p in panels.values() if p["leader"])
    result = dict(version=VERSION, utc=now, selected=now, trials=trials, alpha=alpha, panels=panels, live=live,
                history=_date(cutoff - pd.Timedelta(days=DAYS)), cutoff=_date(cutoff),
                start=_date(start), end=_date(start + pd.Timedelta(days=30)),
                release=_date(start + pd.Timedelta(days=37)), locked=locked, last=last)
    if locked and context is not None:
        result["shadow"], _ = forward_audit.update(result, run, per, offsets, confirmed, context)
    return result


def _pct(x):
    if x is None:
        return "insufficient"
    if 0 < x < .0005:
        return "<0.1%"
    if .9995 <= x < 1:
        return ">99.9%"
    return f"{x:.1%}"


def _detail(row, alpha):
    adj = row["adjusted"]
    flags = []
    if adj is None or adj > alpha:
        flags.append("weak after correction")
    if row["dsr"] is None or row["dsr"] < 1 - alpha:
        flags.append("weak deflated Sharpe")
    return [f"{row['keys'][0]}" + (f" + {len(row['keys']) - 1} identical" if len(row['keys']) > 1 else ""),
            f"Daily Sharpe {row['sharpe']:+.3f} · DSR {_pct(row['dsr'])} · adjusted p {_pct(adj)}",
            f"Selected {_pct(row['stability'])} of splits · " + (", ".join(flags) or "review forward evidence")]


def lines(r, view=""):
    out = [f"Overfitting audit · selected {r['selected']} UTC",
           f"{r['history']} to before {r['cutoff']} · {r['trials']} trials · alpha {r['alpha']:.1%}"]
    if view == "forward":
        if r["locked"]:
            out += [f"Locked from {r['start']} to before {r['end']} UTC · results due {r['release']}",
                    "No interim results. Seven extra days for closes."]
            for key in r["locked"]:
                out.append(key)
                check = r.get("shadow", {}).get(key)
                if check:
                    out.append(f"Shadow · verified UTC days {check['verified']}/{check['due']} due · {check['state']}")
                else:
                    out.append("Shadow coverage pending daily research.")
        else:
            out.append("No unique positive leader with enough splits to lock.")
        last = r["last"]
        if last:
            out.append(f"Completed · {last['start']} to before {last['end']} UTC")
            for key in last["locked"]:
                out.append(key)
                for x in last.get("shadow", []):
                    if x["key"] == key:
                        if x["verified"] < 37:
                            out.append(f"Shadow incomplete · verified days {x['verified']}/37 · {x['state']}")
                        else:
                            avg = "insufficient" if x["avg_r"] is None else f"{x['avg_r']:+.3f}R per minute"
                            out.append(f"Shadow · closes {x['n']} · minutes {x['minutes']} · days {x['days']} · {avg}")
                matches = [x for x in last["results"] if x["key"] == key]
                if not matches:
                    out.append("No eligible scanner closes.")
                for x in matches:
                    avg = "insufficient" if x["avg_r"] is None else f"{x['avg_r']:+.3f}R per trigger minute"
                    out.append(f"{x['stage']} · trigger minutes {x['minutes']} · days {x['days']} · {avg}")
        else:
            out.append("No completed forward period yet.")
        out.append("Shadow uses costed research simulations. Scanner stages are separate. Late closes excluded.")
    else:
        out.append("PBO = how often the split winner ranked at or below median on the other half. Lower is better.")
        for tf in sorted(r["panels"], key=TF_MS.get):
            p = r["panels"][tf]
            if view and tf != view:
                continue
            out.append(f"\n{tf} · coins {len(p['coins'])} · {p['eligible']}/{p['considered']} eligible · "
                       f"distinct paths {p['distinct']}")
            if not p["coins"]:
                out.append("No complete 120-day candle history with warm-up.")
                continue
            warning = " · unstable" if p["pbo"] is not None and p["pbo"] >= .5 else ""
            out.append(f"PBO {_pct(p['pbo'])} · {p['splits']}/70 usable splits" + warning)
            if p["rows"] and not p["leader"]:
                out.append("No unique positive leader with enough splits.")
            for row in p["rows"][:8 if view else 1]:
                out.extend(_detail(row, r["alpha"]))
        out += ["DSR estimates evidence above a chance benchmark. It is not a win rate.",
                "Backtests only. Related trials and overlapping splits limit precision.",
                "/robustness forward · /robustness 1h · /robustness live"]
    out.append("Review only. LIVE signals, approvals and risk limits are unchanged.")
    return out


def live_lines(r):
    out = [f"LIVE at selection · {r['selected']} UTC · historical simulations only"]
    for key in r["live"]:
        panel = r["panels"].get(key.split("|")[-1], {})
        row = next((row for row in panel.get("rows", []) if key in row["keys"]), None)
        if row:
            out.extend([key] + _detail(row, r["alpha"])[1:])
        else:
            why = panel.get("excluded", {}).get(key, "not retested at selection")
            out.append(f"{key} · {why}")
    return out + ["DSR is not a win rate. No change to LIVE signals or approvals."]


def telegram(report, arg, now_ms):
    if not report:
        return "Waiting for the daily research report and PC sync."
    stamp = pd.to_datetime(report.get("utc"), utc=True, errors="coerce")
    if pd.isna(stamp) or report.get("version") != VERSION:
        return "Robustness report unavailable. Check daily research and PC sync."
    age = now_ms - stamp.timestamp() * 1000
    if not 0 <= age <= 48 * 3600000:
        return "Robustness report stale or future-dated. Check daily research and PC sync."
    view = (arg or "").strip().lower()
    if view not in ("", "forward", "live") and view not in report["panels"]:
        return "Use /robustness, /robustness live, /robustness forward or an available timeframe."
    message = []
    for line in live_lines(report) if view == "live" else lines(report, view):
        safe = escape(line)
        if sum(map(len, message)) + len(message) + len(safe) > 3800:
            message.append("See reports/robustness.md for details.")
            break
        message.append(safe)
    return "\n".join(message)


def publish(folder, offline, *args, context=None):
    suffix = "_offline" if offline else ""
    path = os.path.join(folder, "robustness" + suffix)
    previous = None
    if os.path.exists(path + ".json"):
        with open(path + ".json", encoding="utf-8") as f:
            previous = json.load(f)
        if not isinstance(previous, dict):
            raise ValueError("invalid audit state")
    r = build(*args, previous=previous, context=context)
    sections = [lines(r), live_lines(r), lines(r, "forward")]
    body = "\n\n".join("## " + title + "\n\n" + "\n".join("- " + x.strip() for x in rest)
                        for title, *rest in sections)
    for ext, data in [(".json", json.dumps(r, allow_nan=False, sort_keys=True)), (".md", body)]:
        with open(path + ext + ".tmp", "w", encoding="utf-8") as f:
            f.write(data + "\n")
        os.replace(path + ext + ".tmp", path + ext)
    return r
