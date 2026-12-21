"""Experimental scanner rankings. Freeze predictions before outcomes. Never alter trading decisions."""
from collections import Counter, defaultdict
from html import escape
from itertools import combinations
import math
from statistics import fmean

import numpy as np
import pandas as pd

from engine import signal_overlap, track_record

PATH = "reports/intelligence.json"
VERSION = 1
STAGES = track_record.REPORT_STAGES
MIN_TIMES, MIN_DAYS = 20, 10
TREE_TIMES, TREE_DAYS = 100, 25
WINDOW = pd.Timedelta(days=180)
USAGE = "Use /intelligence, /intelligence TEST, /intelligence check or /intelligence replay."


def _put(out, name, value):
    try:
        x = float(value)
        if math.isfinite(x):
            out[name] = round(max(-5., min(5., x)), 6)
    except (ValueError, TypeError, OverflowError):
        pass


def capture(df, feats, i, signal, costs):
    """Sample only the trigger and earlier candles. Derivatives and BTC were aligned by prepare_coin."""
    if df["close_time"].iloc[i] != signal["signal_time"]:
        return {}
    d = signal["dir"]
    f, bar = feats.iloc[i], df.iloc[i]
    out = {}
    for name in ("rel_vol", "atr_ratio", "range_atr", "body_pct", "momentum_persist"):
        _put(out, name, f.get(name))
    _put(out, "rejection", f.get("upper_wick_pct" if d == 1 else "lower_wick_pct"))
    _put(out, "rsi", d * (signal["rsi"] - 50) / 25)
    _put(out, "funding_bps", d * bar.get("_funding_rate", np.nan) * 10000)
    _put(out, "taker_ratio", bar.get("_taker_ratio"))
    if i >= 6:
        before = df.iloc[i - 6]
        if bar.get("_hsrc", 0) > 0 and bar["_hsrc"] == before["_hsrc"] and before["_oi"] > 0:
            _put(out, "oi_pct", 100 * (bar["_oi"] / before["_oi"] - 1))
        if before.get("_btc_close", 0) > 0:
            _put(out, "btc_pct", d * 100 * (bar["_btc_close"] / before["_btc_close"] - 1))
    # Approximate entry + stop exit costs in planned risk units. No realized fees or execution data.
    entry_cost = costs["maker"] if signal.get("limit_bars") else costs["taker"] + costs["slip"]
    if signal["R"] > 0:
        _put(out, "cost_r", signal["entry"] / signal["R"] * (entry_cost + costs["taker"] + costs["slip"]))
    return out


def _identity(r):
    return [str(r[k]) for k in ("stage", "strategy", "version", "tf", "coin", "direction", "signal_time_utc")]


def _features(r):
    """Allowlist trigger fields. Historical rows lack the richer candle snapshot."""
    x = dict(r.get("snapshot", {}))
    for name in list(x):
        x["known:" + name] = 1.
    phase = 2 * math.pi * (r["start"].hour + r["start"].minute / 60) / 24
    x.update(hour_sin=math.sin(phase), hour_cos=math.cos(phase), weekend=float(r["start"].weekday() >= 5))
    x[f"strategy={r['strategy']}@{r['version']}|{r['tf']}"] = 1.
    for key in ("coin", "direction", "tf", "regime_at_entry", "session", "entry_type", "structure_4h"):
        if isinstance(r.get(key), str) and r[key]:
            x[f"{key}={r[key]}"] = 1.
    for key in ("conditions", "market_context"):
        for term in str(r.get(key, "")).split(";"):
            if term and term != "nan":
                x[f"{key}={term}"] = 1.
    group = r.get("scan_group")
    if isinstance(group, str) and r["coin"] in group.split("+"):
        _put(x, "linked_coins", len(group.split("+")) - 1)
    entry, stop = r.get("planned_entry"), r.get("stop")
    try:
        entry, stop = float(entry), float(stop)
        if entry > 0 and stop > 0:
            _put(x, "stop_pct", 100 * abs(entry - stop) / entry)
    except (ValueError, TypeError, OverflowError):
        pass
    return x


def _weights(rows):
    counts = Counter(r["start"] for r in rows)
    return np.array([1 / counts[r["start"]] for r in rows])


def _linear(x, y, w, test):
    """Ridge for clipped net R and L2 logistic regression for a positive result."""
    ridge = np.eye(x.shape[1]) * 10.
    ridge[0, 0] = 0.
    xtw = x.T * w
    beta = np.linalg.solve(xtw @ x + ridge, xtw @ y)
    binary = (y > 0).astype(float)
    coef = np.zeros(x.shape[1])
    for _ in range(20):
        p = _sigmoid(x @ coef)
        h = (xtw * (p * (1 - p))) @ x + ridge
        step = np.linalg.solve(h, xtw @ (binary - p) - ridge @ coef)
        coef += step
        if np.max(np.abs(step)) < 1e-7:
            break
    return np.column_stack((test @ beta, _sigmoid(test @ coef)))


def _sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -30, 30)))


def _trees(x, y, w, test):
    """Small fixed LightGBM challengers. No parameter selection on the evaluation window."""
    import lightgbm as lgb
    outputs = []
    for objective, target in (("regression", y), ("binary", (y > 0).astype(float))):
        data = lgb.Dataset(x[:, 1:], label=target, weight=w)
        params = dict(objective=objective, verbosity=-1, num_threads=1, num_leaves=5, max_depth=3,
                      learning_rate=.05, min_data_in_leaf=15, lambda_l2=10, deterministic=True,
                      seed=13, force_col_wise=True)
        model = lgb.train(params, data, num_boost_round=40)
        outputs.append(model.predict(test[:, 1:], num_threads=1))
    return np.column_stack(outputs)


def _predict(history, batch, cutoff):
    """One stage, one training cutoff. Fit the feature vocabulary only on earlier outcomes."""
    rows = [r for r in history if cutoff - WINDOW <= r["start"] <= r["end"] < cutoff]
    times = {r["start"] for r in rows}
    days = {t.date() for t in times}
    enough = len(times) >= MIN_TIMES and len(days) >= MIN_DAYS and all(
        len({r["start"] for r in rows if (r["result_r"] > 0) == win}) >= 5 for win in (True, False))
    tree_ready = enough and len(times) >= TREE_TIMES and len(days) >= TREE_DAYS
    info = dict(minutes=len(times), days=len(days), ready=enough, tree="eligible" if tree_ready else "learning")
    if not enough or not batch:
        return info, [{} for _ in batch]
    train = [_features(r) for r in rows]
    keys = sorted(set().union(*train))
    def matrix(vectors):
        return np.asarray([[1.] + [v.get(k, 0.) for k in keys] for v in vectors], dtype=float)
    x, test = matrix(train), matrix(map(_features, batch))
    y = np.clip([r["result_r"] for r in rows], -3., 3.)
    w = _weights(rows)
    naive = np.average(np.column_stack((y, y > 0)), weights=w, axis=0)
    linear = _linear(x, y, w, test)
    models = {"average": np.tile(naive, (len(batch), 1)), "linear": linear}
    if tree_ready:
        try:
            tree = _trees(x, y, w, test)
            if tree.shape != linear.shape or not np.isfinite(tree).all():
                raise ValueError("invalid tree output")
            models.update(tree=tree, blend=(linear + tree) / 2)
            info["tree"] = "shadow"
        except Exception:
            info["tree"] = "unavailable"
    scores = [{k: [round(float(np.clip(v[i, 0], -3, 3)), 5), round(float(np.clip(v[i, 1], 0, 1)), 5)]
               for k, v in models.items()} for i in range(len(batch))]
    return info, scores


def _metrics(rows, model):
    """Minute-weighted forecast errors, probability calibration and ordering within a minute."""
    w = _weights(rows)
    y = np.array([r["result_r"] for r in rows])
    score, prob = np.array([r["scores"][model] for r in rows]).T
    bins = []
    for low, high in ((0, .33), (.33, .67), (.67, 1.01)):
        mask = (prob >= low) & (prob < high)
        if mask.any():
            bins.append(dict(n=int(mask.sum()), predicted=round(float(np.average(prob[mask], weights=w[mask])), 4),
                             observed=round(float(np.average(y[mask] > 0, weights=w[mask])), 4)))
    groups = defaultdict(list)
    for r, pred, actual in zip(rows, score, y):
        groups[r["start"]].append((round(float(pred), 2), actual))
    accuracy = []
    for group in groups.values():
        pairs = [int((a > b) == (u > v)) for (a, u), (b, v) in combinations(group, 2) if a != b and u != v]
        if pairs:
            accuracy.append(fmean(pairs))
    return dict(mae=round(float(np.average(abs(score - y), weights=w)), 4),
                brier=round(float(np.average((prob - (y > 0)) ** 2, weights=w)), 4),
                calibration=bins, ranked_minutes=len(accuracy),
                ordering=round(fmean(accuracy), 4) if accuracy else None)


def _evaluate(rows):
    result = {}
    for name in ("linear", "tree", "blend"):
        sample = [r for r in rows if name in r["scores"]]
        if not sample:
            continue
        ref = "average" if name == "linear" else "linear"
        result[name] = dict(n=len(sample), minutes=len({r["start"] for r in sample}), reference=ref,
                            model=_metrics(sample, name), baseline=_metrics(sample, ref))
    return result


def _replay(rows):
    """Diagnostic only. Reserve the last fifth of distinct trigger times, including all ties."""
    times = sorted({r["start"] for r in rows})
    if not times:
        return {}
    split = times[int(.8 * len(times))]
    held = [r for r in rows if r["start"] >= split]
    info, scores = _predict(rows, held, split)
    return dict(cutoff=str(split)[:16], training=info,
                metrics=_evaluate([dict(r, scores=s) for r, s in zip(held, scores)]))


def build(now_utc, logdf, new_ids, snapshots, previous=None):
    """Only newly logged, still-open models may receive a forecast. Old forecasts are never refit."""
    now = pd.Timestamp(now_utc, tz="UTC")
    if previous and previous.get("version") != VERSION:
        raise ValueError("unknown forecast ledger version")
    ledger = dict((previous or {}).get("forecasts", {}))
    _, closed = track_record.accounting(logdf, with_closed=True)
    eligible = signal_overlap.eligible(closed, now_utc)
    eligible = eligible[eligible["status"].isin(track_record.LEGACY_EXITS)]
    history, forward, pending = defaultdict(list), defaultdict(list), defaultdict(list)
    for row in eligible.sort_values(["start", "id"]).to_dict("records"):
        pred = ledger.get(row["id"])
        if pred:
            if pred["identity"] != _identity(row):
                continue
            row["snapshot"] = pred["snapshot"]
            made = pd.Timestamp(pred["made"], tz="UTC")
            if row["start"] <= made < row["end"] and pred["scores"]:
                forward[row["stage"]].append(dict(row, scores=pred["scores"]))
        history[row["stage"]].append(row)

    current = {}
    if logdf is not None and len(logdf):
        unique = logdf[~logdf["id"].duplicated(keep=False)]
        unique = unique.drop_duplicates(["stage", "signal_time_utc", "strategy", "version", "coin", "tf",
                                         "direction"], keep=False)
        for row in unique[unique["id"].isin(set(new_ids) | set(ledger))].to_dict("records"):
            sid, stage = row["id"], row["stage"]
            if not isinstance(sid, str) or not sid.strip() or stage not in STAGES:
                continue
            if any(pd.isna(row[k]) or not str(row[k]).strip()
                   for k in ("strategy", "version", "tf", "coin", "direction", "signal_time_utc")):
                continue
            current[sid] = row
            if sid in ledger or row["status"] != "OPEN" or row["state"] not in (
                    "AWAITING_FILL", "AWAITING_5M", "POSITION_ACTIVE", "ENTRY_TRIGGERED"):
                continue
            if any(pd.notna(row.get(k)) and str(row[k]).strip() for k in ("result_r", "closed_time_utc")):
                continue
            start = pd.to_datetime(row["signal_time_utc"], utc=True, errors="coerce")
            if pd.isna(start) or start > now or row["direction"] not in ("LONG", "SHORT"):
                continue
            row["start"], row["snapshot"] = start, snapshots.get(sid, {})
            pending[stage, start].append(row)
    for (stage, start), batch in pending.items():
        info, scores = _predict(history[stage], batch, start)
        for r, scores_i in zip(batch, scores):
            ledger[r["id"]] = dict(identity=_identity(r), snapshot=r["snapshot"], made=now_utc,
                                    training=info, scores=scores_i)
    replay = (previous or {}).get("replay")
    if replay is None:
        replay = {label: _replay(history[s]) for s, label in STAGES.items()}
    report = dict(utc=now_utc, replay_utc=(previous or {}).get("replay_utc", now_utc), stages={})
    for stage, label in STAGES.items():
        info, _ = _predict(history[stage], [], now)
        recent = []
        for sid, r in current.items():
            p = ledger.get(sid)
            if not p or r["stage"] != stage or p["identity"] != _identity(r):
                continue
            if not now - pd.Timedelta(days=7) <= pd.Timestamp(p["made"], tz="UTC") <= now:
                continue
            recent.append(dict(time=r["signal_time_utc"], name=f"{r['coin']} {r['direction']} "
                               f"{r['strategy']}@{r['version']} {r['tf']}", status=r["status"],
                               score=p["scores"].get("linear"), tree=p["training"]["tree"], minutes=p["training"]["minutes"]))
        recent.sort(key=lambda x: -(x["score"][0] if x["score"] else -10))
        recent.sort(key=lambda x: x["time"], reverse=True)
        report["stages"][label] = dict(training=info, recent=recent[:10], check=_evaluate(forward[stage]),
                                       replay=replay.get(label, {}))
    return dict(version=VERSION, forecasts=ledger, replay=replay, replay_utc=report["replay_utc"]), report


def _metrics_lines(metrics):
    if not metrics:
        return ["No scored outcomes yet."]
    lines = []
    for name, result in metrics.items():
        m, b = result["model"], result["baseline"]
        order = (f"{m['ordering']:.0%} over {m['ranked_minutes']} minutes" if m["ranked_minutes"]
                 else "no comparable pairs")
        lines += [f"{name} vs {result['reference']} · {result['n']} models / {result['minutes']} minutes",
                  f"MAE {m['mae']:.3f} vs {b['mae']:.3f}R · Brier {m['brier']:.3f} vs {b['brier']:.3f}",
                  f"Ordering · {order}",
                  "Predicted → observed · " + ", ".join(
                      f"{v['predicted']:.0%} → {v['observed']:.0%} ({v['n']})" for v in m["calibration"])]
    return lines


def _lines(report, mode, stage=None, limit=3):
    title = {"check": "Forward check", "replay": f"Historical replay · frozen {report['replay_utc']} UTC"}
    lines = [title.get(mode, "Scanner intelligence · 7 days") + f" · report {report['utc']} UTC"]
    if mode:
        lines += ["Lower errors are better. Calibration counts are filled models.",
                  "Linear = ridge and logistic. Tree and blend are research only."]
    else:
        lines += ["Experimental net R and chance of positive R if filled. Ranked within a trigger minute.",
                  "Research only. These are scanner models and may have expired or closed."]
    for label, data in report["stages"].items():
        if stage and label != stage:
            continue
        info = data["training"]
        state = "training minimum met" if info["ready"] else "learning"
        lines.append(f"\n{label} · {info['minutes']} training minutes / {info['days']} days · {state}")
        if mode == "replay" and data["replay"]:
            training = data["replay"]["training"]
            lines.append(f"Holdout from {data['replay']['cutoff']} UTC · tree {training['tree']}")
        if mode:
            metrics = data["check"] if mode == "check" else data["replay"].get("metrics")
            lines.extend(_metrics_lines(metrics))
            continue
        if not data["recent"]:
            lines.append("No new forecasts.")
        else:
            lines.append(f"Latest tree comparison · {data['recent'][0]['tree']}")
        for r in data["recent"][:limit]:
            score = r["score"]
            text = f"{score[0]:+.2f}R · {score[1]:.0%}" if score else f"learning ({r['minutes']} minutes)"
            lines.append(f"{r['time'][5:]} · {r['name'][:85]} · {text} · {r['status']}")
    lines.append("Small samples can mislead. No change to signals, orders or approvals.")
    if not mode:
        lines.append("/intelligence check · /intelligence replay")
    return lines


def markdown(report):
    lines = ["# Scanner intelligence", ""]
    for mode in ("", "check", "replay"):
        title, *body = _lines(report, mode, limit=10)
        lines.extend(["## " + title, ""] + [f"- {s.strip()}" for s in body] + [""])
    return "\n".join(lines)


def telegram(report, arg, now_ms):
    if not report:
        return "Waiting for the hourly intelligence report and PC sync."
    stamp = pd.to_datetime(report["utc"], utc=True, errors="coerce")
    if pd.isna(stamp) or not 0 <= now_ms - stamp.timestamp() * 1000 <= 10800000:
        return "Intelligence report stale or dated in the future. Check the hourly scan and PC sync."
    args = (arg or "").lower().split()
    mode = args.pop(0) if args and args[0] in ("check", "replay") else ""
    stage = args[0].upper() if args else None
    if len(args) > 1 or stage and stage not in STAGES.values():
        return USAGE
    lines = []
    for line in _lines(report, mode, stage, limit=10 if stage else 3):
        safe = escape(line)
        if sum(map(len, lines)) + len(lines) + len(safe) > 3800:
            lines.append("Use a stage for details, e.g. /intelligence check TEST.")
            break
        lines.append(safe)
    return "\n".join(lines)
