"""
📈 Live track record + 🚨 drift monitor (operator request 2026-10-13: "build track record ... perfectly safe way").

The drift sample covers every 🔵 TEST, 🟡 PAPER and 🟢 LIVE setup the hourly scan recorded (reports/signals_log.csv - entry at
the signal candle close, the same plan rules for every setup, results AFTER fees), per strategy / version /
timeframe / coin: trades, win %, average R, total R, worst drawdown, losing streaks, the equity curve - next to what
the 5-year backtest says for that coin (reports/research.json by_coin). One honest scorecard.

The drift monitor asks, for every strategy / timeframe / coin with live results: is this still inside what its own
backtest calls normal? Two checks, both on closed live setups only:
  * losing streak: the current run of losses L, with the backtest's loss rate q on that coin, has a chance of
    p = 1 - (1 - q^L)^(n - L + 1) to appear somewhere in n trades. p < streak_p (5%) -> DRIFT.
  * average: n >= avg_min_n live setups, the live average is below 0R and more than avg_z (2) standard errors below
    the backtest average (the live spread, at least sd_floor) -> DRIFT.
A DRIFT pauses that pair's Telegram alerts (TEST, PAPER and LIVE alike) - the SAFE direction only. GitHub keeps
recording its setups silently, so the same checks run every hour on the growing record and the pause ends by itself
once neither check fires any more (e.g. a win ended the streak and the average is back within range). The monitor
never promotes, never changes a rule, gate, size, cost or approval - better-than-expected results are only reported.
Pure functions only: no internet, no files.
"""
import math

import numpy as np
import pandas as pd

from engine import loss_review

DEFAULTS = dict(enabled=True, streak_p=0.05, min_streak=3, avg_min_n=15, avg_z=2.0, sd_floor=1.0, curve_points=60)
STAGES = {"TEST": "🔵 TEST", "PAPER_TRADING": "🟡 PAPER", "APPROVED": "🟢 LIVE"}


def settings(raw):
    s = dict(DEFAULTS)
    s.update({k: v for k, v in (raw or {}).items() if k in DEFAULTS})
    for k in ("streak_p", "avg_z", "sd_floor"):
        s[k] = float(s[k])
    for k in ("min_streak", "avg_min_n", "curve_points"):
        s[k] = int(s[k])
    s["enabled"] = bool(s["enabled"])
    return s


def streak_p(L, n, q):
    """Chance that a run of at least L losses appears somewhere in n trades with loss rate q (independent trades;
    a slightly generous approximation - it never says 'rare' too early)."""
    if L <= 0 or n < L or not 0 < q < 1:
        return 1.0
    return 1.0 - (1.0 - q ** L) ** (n - L + 1)


def _runs(r):
    """(current losing run, longest losing run) of a list of results (oldest first)."""
    cur = best = 0
    for x in r:
        cur = cur + 1 if x <= 0 else 0
        best = max(best, cur)
    return cur, best


def stats(r):
    """Trades, wins, win %, average, total, worst drawdown (R, from the running peak), losing runs, sample sd."""
    r = [float(x) for x in r]
    n = len(r)
    if not n:
        return dict(n=0, wins=0, win_rate=None, avg_r=None, total_r=0.0, max_dd_r=0.0, cur_loss_run=0, max_loss_run=0,
                    sd=None)
    eq = np.cumsum(r)
    dd = float(np.max(np.maximum.accumulate(np.r_[0.0, eq])[1:] - eq)) if n else 0.0
    cur, best = _runs(r)
    return dict(n=n, wins=int(sum(1 for x in r if x > 0)), win_rate=round(100.0 * sum(1 for x in r if x > 0) / n, 1),
                avg_r=round(float(np.mean(r)), 3), total_r=round(float(eq[-1]), 2), max_dd_r=round(max(dd, 0.0), 2),
                cur_loss_run=cur, max_loss_run=best, sd=round(float(np.std(r, ddof=1)), 3) if n > 1 else None)


REPORT_STAGES = {"APPROVED": "LIVE", "PAPER_TRADING": "PAPER", "VALIDATION": "VALIDATION", "TEST": "TEST"}
LEGACY_EXITS = {"SL", "TP1", "TP2", "TP3", "TP1+stop", "TP2+stop", "exit-rule", "time", "CLOSED"}


def accounting(logdf, *, with_closed=False):
    """Classify each model at signal time. Optionally return the same closed rows for loss review."""
    d = pd.DataFrame() if logdf is None else logdf.copy().reset_index(drop=True)
    for col in ("id", "stage", "status", "state", "signal_time_utc", "closed_time_utc", "fees_r", "result_r"):
        if col not in d:
            d[col] = None
    # Older records without an ID remain distinct. Exclude conflicting copies rather than choosing one.
    identified = d["id"].fillna("").astype(str).str.strip().ne("")
    duplicate = identified & d.duplicated()
    d = d[~duplicate].copy()
    conflict = identified.loc[d.index] & d["id"].duplicated(keep=False)
    unknown = ~d["stage"].isin(REPORT_STAGES) & ~conflict
    d = d[~(conflict | unknown)].copy()
    for col in ("result_r", "fees_r"):
        d[col] = pd.to_numeric(d[col], errors="coerce").replace([np.inf, -np.inf], np.nan)
    state, status = (d[c].fillna("").astype(str) for c in ("state", "status"))
    d["_bucket"] = np.select([
        state.eq("NO_TRADE") | status.eq("NO_TRADE"),
        state.isin(["EXPIRED", "INVALIDATED"]) | status.isin(["EXPIRED", "INVALIDATED"]),
        state.isin(["AWAITING_5M", "AWAITING_FILL"]) | status.isin(["AWAITING_5M", "AWAITING_FILL"]),
        state.isin(["POSITION_ACTIVE", "ENTRY_TRIGGERED", "TP1_HIT"]) | status.eq("OPEN"),
        (state.eq("CLOSED") | (state.eq("") & status.isin(LEGACY_EXITS))) & d["result_r"].notna()
    ], ["blocked", "unfilled", "pending", "open", "closed"], default="unresolved")
    closed = d[d["_bucket"] == "closed"].copy()
    closed["_time"] = pd.to_datetime(closed["closed_time_utc"].replace("", None).fillna(closed["signal_time_utc"]),
                                     utc=True, errors="coerce")
    closed = closed.sort_values("_time", kind="stable")
    stages = {}
    for stage, label in REPORT_STAGES.items():
        g = closed[closed["stage"] == stage]
        counts = d.loc[d["stage"] == stage, "_bucket"].value_counts()
        other = {k: int(counts.get(k, 0)) for k in ("blocked", "unfilled", "pending", "open", "unresolved")}
        stages[stage] = dict(label=label, logged=int(counts.sum()), **other, **stats(g["result_r"]),
                             fees_known=int(g["fees_r"].count()),
                             fees_r=round(float(g["fees_r"].sum()), 3) if g["fees_r"].notna().any() else None)
    approved = closed[closed["stage"] == "APPROVED"].copy()
    cells = {}
    if len(approved) and {"strategy", "tf"} <= set(approved):
        approved["version"] = approved["version"].fillna("1.0").astype(str) if "version" in approved else "1.0"
        for (sid, v, tf), g in approved.groupby(["strategy", "version", "tf"]):
            cells[f"{sid}@{v}|{tf}"] = dict(n=len(g), avg_r=round(float(g["result_r"].mean()), 3))
    perf = dict(by_stage=stages, approved_cells=cells, rows=len(logdf) if logdf is not None else 0,
                duplicates=int(duplicate.sum()), conflicts=int(conflict.sum()), unknown=int(unknown.sum()),
                closed=len(closed))
    return (perf, closed) if with_closed else perf


def approved_board(board, perf):
    """Populate the outgoing report without editing any strategy inputs."""
    cells = (perf or {}).get("approved_cells", {})
    out = []
    for row in board:
        cell = cells.get(f"{row['strategy']}@{row['version']}|{row['tf']}", {})
        out.append(dict(row, live_signals=cell.get("n", 0) if perf else None, live_avg_r=cell.get("avg_r")))
    return out


def performance_lines(perf):
    """Common table for the scanner and track record."""
    lines = ["**Scanner models · all history**. LIVE counts approved signals at entry. "
             "These results do not establish account profit. See the journal for Telegram records and /fills on your PC.",
             "", "| Stage | Logged | Open | Pending | Blocked | Unfilled | Unresolved | Closed | Win % | Avg R | Net R | Max DD |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for s in perf["by_stage"].values():
        results = (f"{s['win_rate']:.1f}% | {_r(s['avg_r'])} | {_r(s['total_r'])} | {s['max_dd_r']:.2f}R"
                   if s["n"] else "— | — | — | —")
        lines.append(f"| {s['label']} | {s['logged']} | {s['open']} | {s['pending']} | {s['blocked']} | "
                     f"{s['unfilled']} | {s['unresolved']} | {s['n']} | {results} |")
    lines += ["", f"{perf['rows']} raw rows · {perf['closed']} closed across stages · "
              f"{perf['duplicates']} duplicate rows · {perf['conflicts']} conflicting rows · "
              f"{perf['unknown']} unknown stage rows. The last three groups are excluded.",
              "Only closed results count. Net R includes modeled costs. Drawdown uses close order within each stage."]
    return lines


def drift(live, bt, S):
    """(verdict, reasons): 'drift' (pause), 'watch' (a warning sign, no pause) or 'ok'. live: stats(); bt: the
    backtest on this coin {n, avg_r, win_rate} or None (no backtest = never paused, only reported)."""
    if not live["n"] or not bt or not bt.get("n"):
        return "ok", []
    why, warn = [], []
    wr = bt.get("win_rate")
    q = 1.0 - float(wr) / 100.0 if wr is not None else None
    L = live["cur_loss_run"]
    if q is not None and L >= S["min_streak"]:
        p = streak_p(L, live["n"], q)
        txt = (f"{L} losses in a row - in its backtest ({wr:.0f}% won) a run that long shows up in "
               f"{p * 100:.0f}% of {live['n']}-trade periods")
        (why if p < S["streak_p"] else warn).append(txt)
    if live["n"] >= S["avg_min_n"] and bt.get("avg_r") is not None:
        se = max(float(live["sd"] or 0), S["sd_floor"]) / math.sqrt(live["n"])
        z = (live["avg_r"] - float(bt["avg_r"])) / se
        txt = (f"live {live['avg_r']:+.2f}R over {live['n']} vs backtest {float(bt['avg_r']):+.2f}R "
               f"({z:+.1f} standard errors)")
        if live["avg_r"] < 0 and z < -S["avg_z"]:
            why.append(txt)
        elif z < -S["avg_z"] / 2:
            warn.append(txt)
    if why:
        return "drift", why
    return ("watch", warn) if warn else ("ok", [])


def backtests(research, program=None):
    """{(key, coin): {n, avg_r, win_rate}} from research.json's by_coin (every cell), program.json's coins as a
    fallback (program cells on a night research.json missed)."""
    out = {}
    for ck, row in ((program or {}).get("cells") or {}).items():
        for coin, x in (row.get("coins") or {}).items():
            out[(ck, coin)] = dict(n=x.get("n"), avg_r=x.get("avg_r"), win_rate=x.get("win_rate"))
    for ck, c in ((research or {}).get("cells") or {}).items():
        for coin, x in (((c.get("evidence") or {}).get("by_coin")) or {}).items():
            out[(ck, coin)] = dict(n=x.get("n"), avg_r=x.get("avg_r"), win_rate=x.get("win_rate"))
    return out


def build(logdf, now_utc, research=None, program=None, prev=None, S=None, alerts=None):
    """The track record dict (reports/track_record.json). logdf: the signals log; prev: the last file (the drift
    pauses' start times are kept). now_utc: 'YYYY-MM-DD HH:MM'. alerts: {(cell key, coin)} whose TEST setups reach
    Telegram (signal_center.alert_pairs; None = unknown) - 2026-10-18 (operator: "fix the track report"): the headline
    is YOUR alerts (those pairs + every PAPER / LIVE signal); the other TEST pairs are silent research records GitHub
    keeps for the weekly review, shown apart, and the drift monitor pauses only pairs that can reach you."""
    S = S or settings(None)
    bts = backtests(research, program)
    prev_paused = {(p["key"], p["coin"]): p for p in (prev or {}).get("paused") or []}
    pairs, paused, curve_rows = [], [], []
    d = None
    if logdf is not None and len(logdf):
        d = logdf[logdf["stage"].isin(list(STAGES)) & (logdf["status"].astype(str) != "OPEN")].copy()
        d["result_r"] = pd.to_numeric(d["result_r"], errors="coerce")
        d = d.dropna(subset=["result_r"])
        d["version"] = d["version"].fillna("1.0").astype(str)
        d["key"] = d["strategy"].astype(str) + "@" + d["version"] + "|" + d["tf"].astype(str)
        d["_t"] = pd.to_datetime(d["closed_time_utc"].fillna(d["signal_time_utc"]), errors="coerce")
        d = d.sort_values("_t", kind="stable")
    if d is not None and len(d):
        for (k, coin), g in d.groupby(["key", "coin"], sort=True):
            st = stats(g["result_r"].tolist())
            stage = g["stage"].iloc[-1]
            bt = bts.get((k, coin))
            verdict, why = drift(st, bt, S) if S["enabled"] else ("ok", [])
            sent = None if alerts is None else (stage != "TEST" or (k, coin) in alerts)
            row = dict(key=k, coin=coin, stage=stage, label=STAGES.get(stage, stage), live=st, backtest=bt,
                       verdict=verdict, why=why, last_utc=str(g["closed_time_utc"].iloc[-1] or ""), sent=sent)
            pairs.append(row)
            if verdict == "drift" and sent is not False:     # a silent pair never alerts: nothing to pause
                since = (prev_paused.get((k, coin)) or {}).get("since_utc") or now_utc
                paused.append(dict(key=k, coin=coin, label=row["label"], since_utc=since, why=why))
        eq = np.cumsum(d["result_r"].to_numpy(dtype=float))
        step = max(1, len(eq) // S["curve_points"])
        curve_rows = [dict(t=str(t)[:16], r=round(float(e), 2)) for t, e in zip(d["_t"].iloc[::step], eq[::step])]
        if curve_rows and curve_rows[-1]["r"] != round(float(eq[-1]), 2):
            curve_rows.append(dict(t=str(d["_t"].iloc[-1])[:16], r=round(float(eq[-1]), 2)))
    by_stage = {}
    for stage, label in STAGES.items():
        r = d[d["stage"] == stage]["result_r"].tolist() if d is not None and len(d) else []
        by_stage[stage] = dict(label=label, **stats(r))
    total = stats(d["result_r"].tolist() if d is not None and len(d) else [])
    if alerts is None or d is None or not len(d):
        yours, silent = total, stats([])
    else:
        mine = (d["stage"] != "TEST") | pd.Series([(k, c) in alerts for k, c in zip(d["key"], d["coin"])], index=d.index)
        # versions of one setup (same coin, direction and candle) are ONE merged Telegram alert: counted once
        same = [c for c in ("coin", "direction", "signal_time_utc") if c in d.columns]
        y = d[mine].drop_duplicates(subset=same, keep="first") if len(same) == 3 else d[mine]
        yours, silent = stats(y["result_r"].tolist()), stats(d.loc[~mine, "result_r"].tolist())
    pairs.sort(key=lambda p: ({"drift": 0, "watch": 1, "ok": 2}[p["verdict"]], -p["live"]["n"]))
    resumed = [dict(key=k, coin=c) for (k, c) in prev_paused if (k, c) not in {(p["key"], p["coin"]) for p in paused}]
    # Reporting errors must not suppress drift pauses.
    try:
        performance, closed = accounting(logdf, with_closed=True)
    except (ValueError, TypeError, KeyError, OverflowError):
        performance = None
    try:
        review = loss_review.build(closed, now_utc, REPORT_STAGES) if performance is not None else None
    except Exception:  # Optional analysis must not suppress the existing drift report.
        review = None
    try:
        from engine import signal_overlap
        overlap = signal_overlap.build(closed, now_utc, REPORT_STAGES) if performance is not None else None
    except Exception:  # Optional analysis is independent of pauses and loss review.
        overlap = None
    try:
        from engine import adaptive
        history = (prev or {}).get("adaptive")
        analysis = adaptive.build(closed, now_utc, REPORT_STAGES, history) if performance is not None else None
    except Exception:  # Never let optional research change the drift monitor.
        analysis = None
    return dict(utc=now_utc, performance=performance, loss_review=review, overlap=overlap, adaptive=analysis,
                settings=S, total=total,
                yours=yours, silent=silent,
                alerts_known=alerts is not None,
                by_stage=by_stage, pairs=pairs, paused=paused, resumed=resumed, curve=curve_rows,
                note="The drift monitor covers TEST, PAPER and LIVE. VALIDATION is tracked separately. "
                     "'Your alerts' = the setups that could reach your Telegram (versions of one setup counted once); "
                     "the silent research records are the other positive program pairs GitHub keeps for the research. "
                     "The alerts actually sent and your ✅ / ❌ are in the journal review.")


def _r(x):
    return "-" if x is None else f"{x:+.2f}R"


def md_lines(tr):
    """reports/track_record.md."""
    t = tr["total"]
    L = ["# 📈 Signal performance", "", f"Updated {tr['utc']} UTC by the hourly scan.", ""]
    if tr.get("performance"):
        L += performance_lines(tr["performance"]) + [""]
    else:
        L += ["Stage accounting unavailable. Drift results are shown separately.", ""]
    if tr.get("loss_review"):
        try:
            L += loss_review.markdown(tr["loss_review"])
        except Exception:
            L += ["Loss review unavailable.", ""]
    else:
        L += ["Loss review unavailable.", ""]
    if tr.get("overlap"):
        try:
            from engine import signal_overlap
            L += signal_overlap.markdown(tr["overlap"])
        except Exception:
            L += ["Signal overlap unavailable.", ""]
    if tr.get("adaptive") is not None:
        try:
            from engine import adaptive
            L += adaptive.markdown(tr["adaptive"])
        except Exception:
            L += ["Adaptive analysis unavailable.", ""]
    L += ["## Drift monitor coverage", "", tr["note"], "",
          "| Scope | Closed | Win % | Average | Total | Worst drawdown | Longest losing run |",
          "|---|---:|---:|---:|---:|---:|---:|"]
    rows = [dict(t, label="Monitor universe (excludes VALIDATION)")]
    if tr.get("alerts_known"):                     # 2026-10-18: your alerts first, the silent records apart
        rows = [dict(tr["yours"], label="**Your alerts** (could reach your Telegram)"),
                dict(tr["silent"], label="Silent research records (never sent to you)")] + rows
    for s in rows:
        wr = "-" if s["win_rate"] is None else f"{s['win_rate']:.0f}"
        L.append(f"| {s['label']} | {s['n']} | {wr} | {_r(s['avg_r'])} | {s['total_r']:+.2f}R | {s['max_dd_r']:.2f}R | "
                 f"{s['max_loss_run']} |")
    L += ["", "## 🚨 Drift monitor", ""]
    if tr["paused"]:
        L.append("Alerts **paused** (outside what the backtest calls normal - GitHub keeps recording, the pause ends by "
                 "itself when the checks clear):")
        L += [f"- {p['label']} {p['key'].replace('|', ' ')} on {p['coin']} since {p['since_utc']} UTC: "
              + "; ".join(p["why"]) for p in tr["paused"]]
    else:
        L.append("- nothing paused: every strategy's live results are inside what its backtest calls normal.")
    watch = [p for p in tr["pairs"] if p["verdict"] == "watch"]
    if watch:
        L += ["", "Warning signs (no pause yet):"] + [f"- {p['key'].replace('|', ' ')} on {p['coin']}: "
                                                      + "; ".join(p["why"]) for p in watch]
    L += ["", "## Per strategy and coin (pooled drift sample vs 5-year backtest)", "",
          "| Strategy | TF | Coin | Latest stage | Eligible | Closed | Win % | Model avg | Backtest avg | Total | Worst DD | Check |",
          "|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for p in sorted(tr["pairs"], key=lambda p: p.get("sent") is False):
        lv, bt = p["live"], p["backtest"] or {}
        sent = {True: "✅ yes", False: "silent", None: "-"}[p.get("sent")]
        L.append(f"| {p['key'].split('@')[0]} | {p['key'].split('|')[1]} | {p['coin']} | {p['label']} | {sent} | "
                 f"{lv['n']} | {lv['win_rate']:.0f} | {_r(lv['avg_r'])} | {_r(bt.get('avg_r'))} | {lv['total_r']:+.2f}R | "
                 f"{lv['max_dd_r']:.2f}R | {dict(drift='🚨 paused', watch='⚠️ watch', ok='✅')[p['verdict']]} |")
    if not tr["pairs"]:
        L.append("| - | - | - | - | - | 0 | - | - | - | - | - | no closed live setup yet |")
    if tr["curve"]:
        L += ["", "## Monitor sample (excludes VALIDATION, modeled R)", "", "| Closed | Running total |", "|---|---:|"]
        L += [f"| {c['t']} | {c['r']:+.2f}R |" for c in tr["curve"][-20:]]
    return L


def telegram(tr, limit=8):
    """/track: the scorecard in a few lines."""
    t = tr["total"]
    L = [f"📈 <b>Live track record</b> · {tr['utc']} UTC"]
    if tr.get("performance"):
        L.append("<b>Scanner models after costs</b> · closed only")
        for row in tr["performance"]["by_stage"].values():
            result = (f"{row['n']} closed · {row['win_rate']:.1f}% won · {_r(row['total_r'])} · "
                      f"DD {row['max_dd_r']:.2f}R" if row["n"] else "no closed results")
            L.append(f"<b>{row['label']}</b> · {result}")
        L.append("LIVE = approved signals. Personal fills on your PC → /fills")
    else:
        L.append("Stage accounting unavailable.")
    L.append("Alert eligibility across stages (overlaps merged)" if tr.get("alerts_known") else
             "Drift sample excluding VALIDATION")
    if tr.get("alerts_known"):                     # 2026-10-18: your alerts are the headline
        y, s0 = tr["yours"], tr["silent"]
        L.append(f"<b>Your alerts</b>: {y['n']} closed · {_r(y['avg_r'])} a trade · total {y['total_r']:+.2f}R · "
                 f"worst drawdown {y['max_dd_r']:.2f}R (after fees)" if y["n"] else
                 "<b>Your alerts</b>: no closed setup yet")
        if s0["n"]:
            L.append(f"Silent research records (strategies NOT sent to you): {s0['n']} · {_r(s0['avg_r'])} a trade · "
                     f"{s0['total_r']:+.2f}R - GitHub keeps them to check the research")
    else:
        L.append(f"All: {t['n']} closed · {_r(t['avg_r'])} a trade · total {t['total_r']:+.2f}R · worst drawdown "
                 f"{t['max_dd_r']:.2f}R (after fees)")
        for s in ([] if tr.get("performance") else tr["by_stage"].values()):
            if s["n"]:
                L.append(f"{s['label']}: {s['n']} · {s['win_rate']:.0f}% won · {_r(s['avg_r'])} · {s['total_r']:+.2f}R")
    if tr["paused"]:
        L += ["", "🚨 <b>Paused by the drift monitor</b>:"]
        L += [f"• {p['key'].split('@')[0]} {p['key'].split('|')[1]} {p['coin']}: {p['why'][0]}" for p in tr["paused"]]
    top = [p for p in tr["pairs"] if p["live"]["n"] and p.get("sent") is not False][:limit]
    if top:
        L += ["", "Drift sample vs backtest (stages pooled)"]
        L += [f"{dict(drift='🚨', watch='⚠️', ok='✅')[p['verdict']]} {p['key'].split('@')[0]} {p['key'].split('|')[1]} "
              f"{p['coin']}: {p['live']['n']} · {_r(p['live']['avg_r'])} (backtest {_r((p['backtest'] or {}).get('avg_r'))})"
              for p in top]
    if not t["n"]:
        L.append("No closed live setup yet - the record grows with every TEST / PAPER setup.")
    L.append("<i>The full table: reports/track_record.md on GitHub.</i>")
    return "\n".join(L)


def change_notes(tr, known):
    """Telegram notes for pauses that are new and pauses that ended since the watcher last looked. known: the set of
    'key|coin' strings the watcher already told the operator about. Returns (notes, the new known set)."""
    now = {f"{p['key']}|{p['coin']}" for p in tr.get("paused") or []}
    notes = []
    for p in tr.get("paused") or []:
        if f"{p['key']}|{p['coin']}" not in known:
            notes.append(f"🚨 <b>Drift monitor: alerts paused</b> · {p['label']} {p['key'].split('@')[0]} "
                         f"{p['key'].split('|')[1]} on {p['coin']}\n" + "\n".join(f"• {w}" for w in p["why"])
                         + "\nIts live results are outside what its 5-year backtest calls normal. GitHub keeps "
                           "recording it; alerts come back by themselves when the checks clear. Nothing else changed.")
    for k in sorted(set(known) - now):
        sid, _, rest = k.partition("@")
        notes.append(f"✅ <b>Drift monitor: alerts back on</b> · {sid} {rest.split('|')[1]} on {rest.split('|')[2]} - its "
                     "live results are back inside the normal range.")
    return notes, now
