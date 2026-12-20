"""
The weekly review (Forward Test Program PR 3, operator plan 2026-10-09): what the 🔵 TEST and 🟡 PAPER strategies of
the program did on the live market, and which ones move up or down - with the operator's tap.

Inputs (all files the agent already writes):
  * reports/signals_log.csv - every TEST / PAPER setup the hourly scan recorded (stage, result after fees, fees_r,
    market_type); TEST rows have NO 5m check
  * reports/program.json   - the 5-year backtest per strategy / version / timeframe / coin
  * reports/journal_review.json - the live watcher's alerts (5m-confirmed) and the operator's taps (journal sync)
  * memory/strategy_registry.csv, reports/research_counts.json, the promotions (config.yaml + the operator's taps)

What it decides, by fixed rules (never a gate, cost or trials-bar change):
  * PROMOTE candidates: a TEST strategy / version / timeframe / coin with >= promote_min_trades closed live setups,
    an average above promote_min_avg_r AFTER fees, and a positive backtest on that coin - best evidence first,
    at most paper_max in paper together, one per strategy per coin. It only becomes 🟡 PAPER after the operator's tap
    (or a promotions line in config.yaml). PAPER is practice: 🟢 LIVE still needs the full pass bar, 20 good paper
    signals and the operator's approval line - nothing here lowers that.
  * DEMOTE: a promoted pair whose paper record has >= demote_min_trades closed signals averaging below
    demote_below_r goes back to 🔵 TEST by itself (the safer direction needs no tap).
  * honest confidence for every number (few trades = "too early"), results by market type, before / after fees,
    with vs without the 5m check, ideas for new versions (Claude's weekly research may turn one into a lab card),
    and a system check.
Pure functions only: no internet, no files.
"""
import datetime as dt
import math

import numpy as np
import pandas as pd

from engine import structure as stc

DEFAULTS = dict(promote_min_trades=10, promote_min_avg_r=0.0, paper_max=5, demote_min_trades=10,
                demote_below_r=0.0, idea_min_trades=10, idea_market_below_r=-0.20, idea_fee_gap_r=0.15,
                idea_5m_gap_r=0.20)
LIVE_STAGES = ("TEST", "PAPER_TRADING")
BJ = dt.timezone(dt.timedelta(hours=8))


def settings(section):
    s = dict(DEFAULTS)
    s.update({k: v for k, v in (section or {}).items() if k in DEFAULTS})
    for k in ("promote_min_trades", "paper_max", "demote_min_trades", "idea_min_trades"):
        s[k] = int(s[k])
    return s


def confidence(n, avg, sd=None):
    """Honest words for a live result (Idea 3)."""
    if n == 0:
        return "no live trade yet"
    head = f"{avg:+.2f}R over {n} trade{'s' if n != 1 else ''}"
    if n < 10:
        return f"{head}: too early to say anything"
    t = avg / (sd / math.sqrt(n)) if sd and sd > 0 else 0.0
    if avg <= 0:
        return f"{head}: not working so far"
    if t < 1:
        return f"{head}: still uncertain - could be luck"
    if t < 2:
        return f"{head}: promising, not proven"
    return f"{head}: strong so far (live results can still change)"


def _stats(r):
    r = np.asarray([x for x in r if x == x], dtype=float)
    if not len(r):
        return dict(n=0, win_rate=0.0, avg_r=0.0, total_r=0.0, sd=0.0)
    return dict(n=int(len(r)), win_rate=round(float((r > 0).mean()) * 100, 1), avg_r=round(float(r.mean()), 3),
                total_r=round(float(r.sum()), 2), sd=float(r.std(ddof=1)) if len(r) > 1 else 0.0)


def verdict_of(market_type):
    """'DOWN (1D WEAK_BULL, ...)' -> 'DOWN'."""
    return str(market_type or "").split(" ")[0] or "unknown"


def number_from_id(key):
    """'P07-SQUEEZE-RETEST-V1@1.0|4h' -> 7 (the program's naming), else None."""
    head = str(key).split("-")[0]
    return int(head[1:]) if head[:1] == "P" and head[1:].isdigit() else None


def cell_key(row):
    return f"{row['strategy']}@{row['version']}|{row['tf']}"


# ---------------------------------------------------------------- promotions
def parse_promotions(cfg_list, decisions=None):
    """The operator's promotions: config.yaml -> promotions (lines {strategy, version, tf, coin, date}) and the taps
    in Telegram (journal/decisions.csv rows with action promote / unpromote, read by journal_review.py).
    Returns [dict(key, coin, date, source)] - the newest decision per pair wins, an unpromote removes it."""
    out = {}
    for x in cfg_list or []:
        try:
            k = f"{x['strategy']}@{str(x.get('version', '1.0'))}|{x['tf']}"
            out[(k, str(x["coin"]))] = dict(key=k, coin=str(x["coin"]), date=str(x.get("date") or ""), source="config")
        except (KeyError, TypeError):
            continue
    for d in sorted(decisions or [], key=lambda d: str(d.get("time_utc") or "")):
        k, c = d.get("key"), d.get("coin")
        if not k or not c:
            continue
        if d.get("action") == "promote":
            out[(k, c)] = dict(key=k, coin=c, date=str(d.get("time_utc") or "")[:10], source="Telegram")
        elif d.get("action") == "unpromote":
            out.pop((k, c), None)
    return sorted(out.values(), key=lambda p: (p["date"], p["key"], p["coin"]))


def paper_record(logdf, key, coin):
    """Closed PAPER_TRADING results (after fees) of one cell on one coin, oldest first."""
    if logdf is None or logdf.empty:
        return []
    d = logdf[(logdf["stage"] == "PAPER_TRADING") & (logdf["status"] != "OPEN") & (logdf["coin"] == coin)]
    d = d.dropna(subset=["result_r"])
    d = d[d.apply(lambda r: cell_key(dict(strategy=r["strategy"], version=str(r["version"] or "1.0"),
                                           tf=r["tf"])) == key, axis=1)] if len(d) else d
    return d.sort_values("closed_time_utc")["result_r"].astype(float).tolist() if len(d) else []


def strategy_numbers(program, card_keys):
    """{'id@ver': strategy number} for the promotion rules: a program card's number (program = {'id@ver': n}); any
    other card of the run (library / lab - their 🔵 TEST alerts are offered here too) its own id, so the
    one-per-strategy-per-coin rule treats it as a strategy of its own. 2026-11-18: TRD-H4-BREAKOUT-S3 (a library
    card) on BTC was tapped on 15 Nov and the research run dropped it without a word - it only knew program cards."""
    out = {k: k.split("@")[0] for k in card_keys}
    out.update(program)
    return out


def known_promotions(promos, numbers):
    """(the promotions of cards this run has, the others as refused dicts with a why) - nothing is dropped silently."""
    known = [p for p in promos if p["key"].split("|")[0] in numbers]
    unknown = [dict(p, why="no such strategy card in this run (check the id, version and timeframe)")
               for p in promos if p["key"].split("|")[0] not in numbers]
    return known, unknown


def active_promotions(promos, logdf, number_of, S):
    """Which promotions are in force: oldest first, at most paper_max pairs, one per program strategy per coin, and
    never a pair whose paper record failed (demoted). number_of: {'id@ver': program strategy number}.
    Returns (active {key: [coins]}, demoted [dict], refused [dict(why)])."""
    active, demoted, refused, used = {}, [], [], set()
    for p in promos:
        rec = paper_record(logdf, p["key"], p["coin"])
        if len(rec) >= S["demote_min_trades"] and float(np.mean(rec[-S["demote_min_trades"]:])) < S["demote_below_r"]:
            demoted.append(dict(p, n=len(rec), avg_r=round(float(np.mean(rec[-S["demote_min_trades"]:])), 3)))
            continue
        num = number_of.get(p["key"].split("|")[0])
        if (num, p["coin"]) in used:
            refused.append(dict(p, why=f"strategy {num} already in paper on {p['coin']} (one per strategy per coin)"))
            continue
        if sum(len(v) for v in active.values()) >= S["paper_max"]:
            refused.append(dict(p, why=f"paper is full ({S['paper_max']} pairs)"))
            continue
        used.add((num, p["coin"]))
        active.setdefault(p["key"], []).append(p["coin"])
    return active, demoted, refused


def promotion_moves(active, prev_via, status_of, blocked=()):
    """What the research run does with the promotions tonight. active: {key: coins} in force; prev_via: the keys that
    were PAPER because of a promotion until now; status_of(key): the cell's status after tonight's lifecycle;
    blocked: keys that may never be promoted (BIASED). Returns (to_paper, release, via):
      to_paper - set the cell to PAPER_TRADING (promoted, not there yet);
      release  - PAPER only because of a promotion that is no longer in force (demoted / unpromoted): back to testing;
      via      - the keys that are PAPER because of a promotion after tonight (PAPER only on their promoted coins).
    A cell that reached PAPER through the pass bar itself is left alone (PAPER on every coin); APPROVED / RETIRED too."""
    to_paper, release, via = [], [], []
    for k in sorted(active):
        st = status_of(k)
        if k in blocked or st in ("APPROVED", "RETIRED") or (st == "PAPER_TRADING" and k not in prev_via):
            continue
        via.append(k)
        if st != "PAPER_TRADING":
            to_paper.append(k)
    for k in sorted(prev_via or []):
        if k not in via and status_of(k) == "PAPER_TRADING":
            release.append(k)
    return to_paper, release, via


# ---------------------------------------------------------------- the review
def live_table(logdf, now, keys=None):
    """{(key, coin): dict(stage, all, week, gross, by_market)} from the signals log (TEST and PAPER rows of the
    program cells). keys: the program cell keys (None = every cell)."""
    out = {}
    if logdf is None or logdf.empty:
        return out
    d = logdf[logdf["stage"].isin(LIVE_STAGES) & (logdf["status"] != "OPEN")].dropna(subset=["result_r"]).copy()
    if d.empty:
        return out
    d["version"] = d["version"].fillna("1.0").astype(str)
    d["key"] = d["strategy"] + "@" + d["version"] + "|" + d["tf"]
    if keys is not None:
        d = d[d["key"].isin(set(keys))]
    week0 = pd.Timestamp(now.replace(tzinfo=None) - dt.timedelta(days=7))
    closed = pd.to_datetime(d["closed_time_utc"], errors="coerce")
    fees = pd.to_numeric(d["fees_r"], errors="coerce") if "fees_r" in d else pd.Series(np.nan, index=d.index)
    for (k, coin, stage), g in d.groupby(["key", "coin", "stage"]):
        r = g["result_r"].astype(float)
        f = fees.loc[g.index]
        wk = closed.loc[g.index] >= week0
        bym = {}
        for v, gg in g.groupby(g["market_type"].map(verdict_of) if "market_type" in g else pd.Series("unknown",
                                                                                                  index=g.index)):
            bym[v] = _stats(gg["result_r"].astype(float))
        out[(k, coin, stage)] = dict(all=_stats(r), week=_stats(r[wk.to_numpy()]),
                                     gross=_stats((r + f).dropna()) if f.notna().any() else None, by_market=bym)
    return out


def build(now, logdf, program, reg_cells, promos_active, demoted, refused, journal=None, research_runs=None,
          scan_utc=None, S=None, failure_lab=None, watcher=None, shocks=None, track=None, alerts=None):
    """The weekly review dict (reports/weekly_review.json). now: UTC datetime. promos_active: {key: [coins]}.
    failure_lab: reports/failure_lab.json (the research run's repairs and their record); watcher: reports/
    watcher_health.json (the live watcher's hourly heartbeat, journal_review.py); shocks: reports/shocks_review.json
    (the ⚡ shock alarm's week, journal_review.py); alerts: {(cell key, coin)} whose TEST setups reach Telegram
    (signal_center.alert_pairs; 2026-10-18: totals and table show the operator's alerts apart from the silent research
    records; None = unknown)."""
    S = S or settings(None)
    cells = (program or {}).get("cells") or {}
    live = live_table(logdf, now, list(cells))
    rows, cands = [], []
    in_paper = {(k, c) for k, cs in (promos_active or {}).items() for c in cs}
    nums = {(k, c): (cells.get(k) or {}).get("strategy") or number_from_id(k)
            for k, cs in (promos_active or {}).items() for c in cs}
    for (k, coin, stage), x in sorted(live.items()):
        c = cells.get(k) or {}
        bt = (c.get("coins") or {}).get(coin) or {}
        a = x["all"]
        row = dict(key=k, coin=coin, stage="PAPER" if stage == "PAPER_TRADING" else "TEST", strategy=c.get("strategy"),
                   name=c.get("name"), version=c.get("version"), tf=k.split("|")[1], live=a, week=x["week"],
                   gross=x["gross"], by_market=x["by_market"],
                   backtest=dict(n=bt.get("n"), avg_r=bt.get("avg_r"), win_rate=bt.get("win_rate")) if bt else None,
                   confidence=confidence(a["n"], a["avg_r"], a["sd"]),
                   sent=None if alerts is None else (stage != "TEST" or (k, coin) in alerts))
        rows.append(row)
        if row["stage"] == "TEST" and (k, coin) not in in_paper and a["n"] >= S["promote_min_trades"] and \
                a["avg_r"] > S["promote_min_avg_r"] and bt and float(bt.get("avg_r") or 0) > 0:
            cands.append(dict(row, score=round(a["avg_r"] * math.sqrt(a["n"]), 3)))
    # promotion candidates: the best evidence first, room in paper, one per strategy per coin
    room = max(0, S["paper_max"] - len(in_paper))
    used = {(nums[p], p[1]) for p in in_paper}
    promote = []
    for cd in sorted(cands, key=lambda r: -r["score"]):
        if len(promote) >= room:
            break
        if (cd["strategy"], cd["coin"]) in used:
            continue
        used.add((cd["strategy"], cd["coin"]))
        promote.append(dict(key=cd["key"], coin=cd["coin"], strategy=cd["strategy"], name=cd["name"],
                            version=cd["version"], tf=cd["tf"], live=cd["live"], backtest=cd["backtest"],
                            confidence=cd["confidence"],
                            why=f"{cd['live']['n']} live TEST setups, {cd['live']['avg_r']:+.2f}R a trade after fees "
                                f"({cd['live']['win_rate']:.0f}% won); 5-year backtest on {cd['coin']} "
                                f"{float(cd['backtest']['avg_r']):+.2f}R over {cd['backtest']['n']} trades"))
    tk = None
    if track:                                         # 📈 2026-10-13: the live track record in one line
        same_scan = track.get("utc") == now.strftime("%Y-%m-%d %H:%M")
        tk = dict(by_stage=(track.get("performance") or {}).get("by_stage") if same_scan else None,
                  total=track.get("total"), yours=track.get("yours"), silent=track.get("silent"),
                  alerts_known=track.get("alerts_known"), paused=[f"{p['key'].split('@')[0]} {p['key'].split('|')[1]} {p['coin']}"
                                                    for p in track.get("paused") or []])
    rv = dict(track=tk, week=f"{now.isocalendar()[0]}-W{now.isocalendar()[1]:02d}", utc=now.strftime("%Y-%m-%d %H:%M"),
                final=now.weekday() == 6 and now.hour >= 4, rows=rows, promote=promote,
                paper=[dict(key=k, coins=cs) for k, cs in sorted((promos_active or {}).items())],
                demoted=demoted or [], refused=refused or [], ideas=ideas(rows, journal, S),
                five_min=five_min(rows, journal), system=system_check(now, research_runs, scan_utc, program, journal,
                                                                      rows, watcher),
                totals=totals(rows), failure_lab=failure_part(failure_lab), shocks=shocks or None,
                location=location_part(logdf), settings=S)
    try:
        from engine import strategy_evaluator
        rv["evaluation"] = strategy_evaluator.build(now, logdf, cells, reg_cells, promote)
    except Exception as exc:
        rv["evaluation"] = None
        print(f"Independent review unavailable ({type(exc).__name__})")
    return rv


def location_part(logdf):
    """🧭 Closed TEST / PAPER setups by their 4H location at the entry (structure_4h, engine/structure.py) - is a
    setup at a fitting zone better than one in the middle of the range? Information for later, never a rule."""
    if logdf is None or logdf.empty or "structure_4h" not in logdf:
        return []
    d = logdf[logdf["stage"].isin(LIVE_STAGES) & (logdf["status"] != "OPEN")].dropna(subset=["result_r"])
    return stc.review(d[["structure_4h", "result_r"]].to_dict("records"))


def failure_part(fl):
    """The Failure Lab's part of the review: counts and plain-English lines."""
    if not fl:
        return None
    from engine import failure_lab as flab                     # here, not at the top: the watcher imports scanner
    res = fl.get("results") or []
    return dict(judged=len(res), helped=sum(bool(r.get("helped")) for r in res),
                passed=sum(bool(r.get("passed")) for r in res), pending=len(fl.get("pending") or []),
                new=len(fl.get("new") or []), retired=fl.get("retired") or [], lines=flab.lines(fl))


def totals(rows):
    out = {}
    for st, pick in (("TEST", lambda r: r["stage"] == "TEST"), ("PAPER", lambda r: r["stage"] == "PAPER"),
                     ("YOURS", lambda r: r.get("sent") is True), ("SILENT", lambda r: r.get("sent") is False)):
        n = sum(r["live"]["n"] for r in rows if pick(r))
        tot = sum(r["live"]["total_r"] for r in rows if pick(r))
        wn = sum(r["week"]["n"] for r in rows if pick(r))
        wt = sum(r["week"]["total_r"] for r in rows if pick(r))
        out[st] = dict(n=n, total_r=round(tot, 2), avg_r=round(tot / n, 3) if n else None, week_n=wn,
                       week_total_r=round(wt, 2))
    out["known"] = any(r.get("sent") is not None for r in rows)
    return out


def ideas(rows, journal, S):
    """Idea 2: plain suggestions for new versions (Claude's weekly research may turn one into a lab card - one change
    each, tested like every card; nothing changes by itself)."""
    out = []
    for r in rows:
        name = f"{r['key'].split('@')[0]} {r['tf']} on {r['coin']}"
        for v, x in (r["by_market"] or {}).items():
            if x["n"] >= S["idea_min_trades"] and x["avg_r"] <= S["idea_market_below_r"] and v not in ("unknown", ""):
                out.append(f"{name}: loses in {v} markets ({x['avg_r']:+.2f}R over {x['n']}) - test a version that "
                           f"stands down when the coin is {v}")
        g = r.get("gross")
        if g and g["n"] >= S["idea_min_trades"] and g["avg_r"] > 0 >= r["live"]["avg_r"] and \
                g["avg_r"] - r["live"]["avg_r"] >= S["idea_fee_gap_r"]:
            out.append(f"{name}: positive before fees ({g['avg_r']:+.2f}R) but not after ({r['live']['avg_r']:+.2f}R) - "
                       "test a limit-entry or fee-cap version")
    fm = five_min(rows, journal)
    for x in fm.get("by_strategy") or []:
        if x["confirmed_n"] >= S["idea_min_trades"] and x["all_n"] >= S["idea_min_trades"] and \
                x["all_gross_r"] - x["confirmed_r"] >= S["idea_5m_gap_r"]:
            out.append(f"{x['strategy']}: the 5m check made it worse ({x['confirmed_r']:+.2f}R confirmed vs "
                       f"{x['all_gross_r']:+.2f}R for every setup, before fees) - consider TEST alerts without it")
    for tf, c in (fm.get("side_by_side") or {}).items():
        p, r = c["twin_passed"], c["twin_rejected"]
        if p["n"] >= S["idea_min_trades"] and r["n"] >= S["idea_min_trades"]:
            if r["avg_r"] - p["avg_r"] >= S["idea_5m_gap_r"]:
                out.append(f"{tf}: the setups the 5m check REJECTED did better ({r['avg_r']:+.2f}R over {r['n']}) than "
                           f"the ones it passed ({p['avg_r']:+.2f}R over {p['n']}) - the 5m check hurts on {tf}; your "
                           "decision whether to switch it off there")
            elif p["avg_r"] - r["avg_r"] >= S["idea_5m_gap_r"]:
                out.append(f"{tf}: the 5m check helps - the setups it passed did {p['avg_r']:+.2f}R, the rejected "
                           f"{r['avg_r']:+.2f}R")
    return out[:8]


def five_min(rows, journal):
    """With vs without the 5m check: the watcher's TEST alerts (5m-confirmed, plan result before fees, from the
    journal) vs every TEST setup the hourly scan recorded (no 5m check, before fees = result_r + fees_r)."""
    tests = (journal or {}).get("tests") or {}
    by = {}
    for r in rows:
        if r["stage"] != "TEST" or not r.get("gross"):
            continue
        sid = r["key"].split("@")[0]
        x = by.setdefault(sid, dict(strategy=sid, all_n=0, all_sum=0.0))
        x["all_n"] += r["gross"]["n"]
        x["all_sum"] += r["gross"]["avg_r"] * r["gross"]["n"]
    out = []
    for sid, t in sorted(tests.items()):
        x = by.get(sid)
        if not x or not t.get("n"):
            continue
        out.append(dict(strategy=sid, confirmed_n=int(t["n"]), confirmed_r=round(float(t["avg_r"]), 3),
                        all_n=x["all_n"], all_gross_r=round(x["all_sum"] / x["all_n"], 3) if x["all_n"] else 0.0))
    conf_n = sum(int(t.get("n") or 0) for t in tests.values())
    conf_sum = sum(float(t.get("avg_r") or 0) * int(t.get("n") or 0) for t in tests.values())
    all_n = sum(x["all_n"] for x in by.values())
    all_sum = sum(x["all_sum"] for x in by.values())
    return dict(confirmed_n=conf_n, confirmed_r=round(conf_sum / conf_n, 3) if conf_n else None, all_n=all_n,
                all_gross_r=round(all_sum / all_n, 3) if all_n else None, by_strategy=out,
                side_by_side=(journal or {}).get("compare_5m") or {},
                note=None if journal else "the watcher's alerts reach GitHub only with journal sync "
                                          "(windows\\6_journal_sync.bat)")


def research_health(now, research_runs):
    """Count distinct UTC dates. A delayed run can still arrive later today."""
    today = now.date()
    expected = [(today - dt.timedelta(days=i)).isoformat() for i in range(7)]
    runs = {}
    for row in research_runs or []:
        if not isinstance(row, dict):
            continue
        day = row.get("date")
        if day in expected:
            runs[day] = max(runs.get(day, ""), str(row.get("run_utc") or ""))
    missing = [day for day in expected[1:] if day not in runs]
    text = f"nightly research ran on {len(runs)} of the last 7 days"
    if runs:
        last = max(runs)
        text += f" (last {runs[last] or last} UTC)"
    if missing:
        text += " · no record for " + ", ".join(reversed(missing))
    # The 00:40 UTC workflow has a two-hour grace period for queueing and research.
    deadline = now.replace(hour=2, minute=40, second=0, microsecond=0)
    if expected[0] not in runs:
        late = now >= deadline
        text += " · today overdue" if late else " · today pending"
        return (False if missing or late else None), text
    if runs[expected[0]] >= deadline.strftime("%Y-%m-%d %H:%M"):
        text += " · today's run started late"
    return not missing, text


def system_check(now, research_runs, scan_utc, program, journal, rows, watcher=None):
    """Idea C part 2: did every part run this week? [(ok, text)]."""
    out = []
    out.append(research_health(now, research_runs))
    out.append((scan_utc is not None, f"hourly scan: last run {scan_utc or 'unknown'} UTC"))
    cells = (program or {}).get("cells") or {}
    if cells:
        fresh = sum(1 for c in cells.values() if str(c.get("tested_utc") or "") >=
                    (now - dt.timedelta(days=7)).strftime("%Y-%m-%d"))
        out.append((fresh == len(cells), f"program rotation: {fresh} of {len(cells)} strategy / timeframe tests "
                                         "re-tested in the last 7 days"))
    else:
        out.append((False, "program results: none yet (reports/program.json)"))
    if (watcher or {}).get("state") in ("OK", "SILENT"):        # the heartbeat says it best (2026-10-10)
        out.append((watcher["state"] == "OK", watcher.get("text") or f"live watcher: {watcher['state']}"))
    elif journal:
        last = journal.get("last_entry_utc")
        if not last:                     # journal sync works but nothing to record yet (no alert sent) - not a fault
            out.append((None, "live watcher journal: synced, no alert recorded yet"))
        else:
            out.append((str(last) >= (now - dt.timedelta(days=2)).strftime("%Y-%m-%d"),
                        f"live watcher journal: last entry {last} UTC"))
    else:
        out.append((None, "live watcher: journal sync off - GitHub cannot see the watcher (optional)"))
    n_week = sum(r["week"]["n"] for r in rows if r["stage"] == "TEST")
    out.append((True, f"TEST setups closed this week (GitHub record): {n_week}"))
    return [dict(ok=o, text=t) for o, t in out]


def _r(x):
    return "-" if x is None else f"{x:+.2f}R"


def render(rv):
    """reports/weekly_review.md."""
    t = rv["totals"]
    L = [f"# Weekly review · {rv['week']}", "",
         f"Made {rv['utc']} UTC by the hourly scan (engine/weekly_review.py). Forward Test Program only. Weekly totals cover 🔵 TEST setups (the "
         "GitHub record, no 5m check) and 🟡 PAPER signals, closed, after fees unless it says before fees. "
         "Promotion to PAPER needs the operator's tap; LIVE still needs the full pass bar and the approval line.", "",
         "## System check", ""]
    L += [f"- {'✅' if s['ok'] else '⚪' if s['ok'] is None else '⚠️'} {s['text']}" for s in rv["system"]]
    L += ["", "## Totals", ""]
    if t.get("known"):                               # 2026-10-18: your alerts first, the silent records apart
        y, s0 = t["YOURS"], t["SILENT"]
        L += [f"- **Your alerts** (setups that could reach your Telegram): {y['n']} closed since the start, "
              f"{_r(y['avg_r'])} a trade; this week {y['week_n']} ({y['week_total_r']:+.2f}R)",
              f"- Silent research records (strategies NOT sent to you, kept to check the research): {s0['n']} closed, "
              f"{_r(s0['avg_r'])} a trade; this week {s0['week_n']} ({s0['week_total_r']:+.2f}R)"]
    L += [f"- TEST: {t['TEST']['n']} closed setups since the start, {_r(t['TEST']['avg_r'])} a trade; this week "
          f"{t['TEST']['week_n']} ({t['TEST']['week_total_r']:+.2f}R)" + (" (both groups)" if t.get("known") else ""),
          f"- PAPER: {t['PAPER']['n']} closed signals, {_r(t['PAPER']['avg_r'])} a trade; this week "
          f"{t['PAPER']['week_n']} ({t['PAPER']['week_total_r']:+.2f}R)", "", "## Promote to 🟡 PAPER (your tap)", ""]
    L += [f"{i + 1}. {p['name'] or p['key']} {p['version']} {p['tf']} on {p['coin']} - {p['why']}. {p['confidence']}."
          for i, p in enumerate(rv["promote"])] or ["None this week (each needs 10+ closed live TEST setups, positive "
                                                    "after fees, and a positive backtest on that coin)."]
    L += ["", "## In paper"]
    L += [f"- {p['key'].replace('|', ' ')} on {', '.join(p['coins'])}" for p in rv["paper"]] or ["- none"]
    if rv["demoted"]:
        L += ["", "## Demoted (back to 🔵 TEST)"] + [f"- {d['key'].replace('|', ' ')} on {d['coin']}: paper "
                                                     f"{d['avg_r']:+.2f}R over its last trades" for d in rv["demoted"]]
    if rv["refused"]:
        L += ["", "## Promotions not applied"] + [f"- {d['key'].replace('|', ' ')} on {d['coin']}: {d['why']}"
                                                  for d in rv["refused"]]
    fm = rv["five_min"]
    L += ["", "## With vs without the 5m check (before fees)", "",
          f"- watcher alerts (5m-confirmed): {fm['confirmed_n']} plan results, {_r(fm['confirmed_r'])} a trade",
          f"- every TEST setup (GitHub, no 5m check - your alerts and the silent records): {fm['all_n']}, "
          f"{_r(fm['all_gross_r'])} a trade"]
    if fm.get("note"):
        L.append(f"- note: {fm['note']}")
    from engine import journal as jr                 # 2026-10-13: the same setups, with and without the check
    cl = jr.compare_lines(fm.get("side_by_side"))
    L += ["- the same setups side by side (live watcher twins, `confirm_5m.compare_tfs`):"] + \
        ([f"  - {x}" for x in cl] or ["  - none yet (each 4H setup that waits for its 5m candle adds one)"])
    tk = rv.get("track") or {}
    t2 = tk.get("total") or {}
    L += ["", "## 📈 Scanner models and drift monitor", ""]
    for s in (tk.get("by_stage") or {}).values():
        L.append(f"- {s['label']} · all history · {s['n']} closed · {_r(s['avg_r'])} average · "
                 f"{_r(s['total_r']) if s['n'] else '—'} net after modeled costs")
    L += ["", "Alert eligibility combines TEST, PAPER and LIVE with overlapping versions counted once.", ""]
    if tk.get("alerts_known"):
        y, s0 = tk.get("yours") or {}, tk.get("silent") or {}
        L += [(f"- **your alerts**: {y['n']} closed, {_r(y['avg_r'])} a trade, {y['total_r']:+.2f}R, worst drawdown "
               f"{y['max_dd_r']:.2f}R (after fees)" if y.get("n") else "- **your alerts**: no closed setup yet"),
              f"- silent research records: {s0.get('n', 0)} closed, {_r(s0.get('avg_r'))} a trade"]
    else:
        L.append(f"- drift sample: {t2['n']} closed, {_r(t2['avg_r'])} a trade, {t2['total_r']:+.2f}R, worst "
                 f"drawdown {t2['max_dd_r']:.2f}R (after fees)" if t2.get("n") else "- no closed live setup yet")
    L += ["- paused by the drift monitor: " + (", ".join(tk.get("paused") or []) or "nothing"),
          "- the full table: reports/track_record.md"]
    L += ["", "## Ideas for new versions", ""] + ([f"- {x}" for x in rv["ideas"]] or ["- none yet (each needs 10+ "
                                                                                   "live trades)"])
    fl = rv.get("failure_lab")
    L += ["", "## Failure Lab (repairs for the loss causes)", ""] + (
        [f"- {x}" for x in fl["lines"]] if fl and fl["lines"] else
        ["- no repair yet (the research run writes at most one a night, for a loss cause with 30+ losing trades)"])
    sv = rv.get("shocks")
    L += ["", "## ⚡ Shock alarm (sudden moves between candle closes, information only)", ""] + (
        [f"- {x}" for x in sv["lines"]] if sv and sv.get("lines") else
        ["- no shock log on GitHub yet (the live watcher writes journal/shocks.csv; it needs journal sync)"])
    loc = rv.get("location") or []
    L += ["", "## 🧭 Location at the entry (4H structure, information only)", ""] + (
        [f"- {x['text']}: {x['n']} setup(s), {x['avg_r']:+.2f}R a trade after fees, {x['wins']} won" for x in loc]
        + ["- a difference counts only with 30+ setups in a group; then it is tested on 5 years before any rule"]
        if loc else ["- no closed setup with a recorded location yet (recorded from 2026-10-12)"])
    L += ["", "## Every live strategy / version / coin", "",
          "| Strategy | TF | Coin | Stage | Sent to you | Live | Win % | After fees | Before fees | This week | Backtest | "
          "Confidence |",
          "|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for r in sorted(rv["rows"], key=lambda r: (r["stage"] != "PAPER", r.get("sent") is False, -r["live"]["n"])):
        bt = r["backtest"] or {}
        sent = {True: "✅ yes", False: "silent", None: "-"}[r.get("sent")]
        L.append(f"| {r['key'].split('@')[0]} | {r['tf']} | {r['coin']} | {r['stage']} | {sent} | {r['live']['n']} | "
                 f"{r['live']['win_rate']:.0f} | {_r(r['live']['avg_r'])} | "
                 f"{_r(r['gross']['avg_r']) if r.get('gross') else '-'} | {r['week']['n']} ({r['week']['total_r']:+.1f}R) | "
                 f"{_r(bt.get('avg_r'))} | {r['confidence']} |")
    if not rv["rows"]:
        L.append("| - | - | - | - | - | 0 | - | - | - | - | - | no closed live setup yet |")
    if "evaluation" in rv:
        try:
            from engine import strategy_evaluator
            L.extend(strategy_evaluator.markdown(rv["evaluation"]))
        except Exception:
            L.append("Independent review unavailable.")
    return "\n".join(L) + "\n"


def telegram(rv):
    """The weekly Telegram message (the watcher adds one ✅ Promote button per candidate)."""
    t = rv["totals"]
    L = [f"📊 <b>Weekly review · {rv['week']}</b>", "Forward Test Program only"]
    if t.get("known"):                               # 2026-10-18: your alerts are the headline
        y, s0 = t["YOURS"], t["SILENT"]
        L += [f"🔵 <b>Your TEST alerts</b>: {y['week_n']} closed this week ({y['week_total_r']:+.1f}R) · {y['n']} since "
              f"the start ({_r(y['avg_r'])} a trade, after fees)",
              f"Silent research records (not sent to you): {s0['week_n']} this week ({s0['week_total_r']:+.1f}R)"]
    else:
        L.append(f"🔵 TEST: {t['TEST']['week_n']} setups closed this week ({t['TEST']['week_total_r']:+.1f}R) · "
                 f"{t['TEST']['n']} since the start ({_r(t['TEST']['avg_r'])} a trade, after fees)")
    L += [
         f"🟡 PAPER: {t['PAPER']['week_n']} this week ({t['PAPER']['week_total_r']:+.1f}R)", ""]
    if rv["promote"]:
        L.append("<b>Ready for 🟡 PAPER</b> (tap to promote):")
        L += [f"{i + 1}. {p['name'] or p['key']} {p['version']} {p['tf']} · {p['coin']}\n   {p['confidence']}"
              for i, p in enumerate(rv["promote"])]
        if rv.get("evaluation"):
            L.append("Check /evaluate TEST before promoting. Proposal numbers match this scan.")
    else:
        L.append("Nothing ready for PAPER yet: each needs 10+ live TEST setups, positive after fees.")
    if rv["demoted"]:
        L += ["", "Back to 🔵 TEST (paper results below 0R): " + ", ".join(
            f"{d['key'].split('@')[0]} {d['key'].split('|')[1]} {d['coin']}" for d in rv["demoted"])]
    bad = [s["text"] for s in rv["system"] if s["ok"] is False]
    L += ["", "System check: " + ("✅ all parts ran" if not bad else "⚠️ " + "; ".join(bad))]
    if rv["ideas"]:
        L += ["", f"💡 {len(rv['ideas'])} idea(s) for new versions - in the weekly email and reports/weekly_review.md"]
    fl = rv.get("failure_lab")
    if fl and (fl["judged"] or fl["pending"]):
        L += ["", f"🔧 Failure Lab: {fl['judged']} repair(s) judged - {fl['helped']} beat their parent, "
                  f"{fl['passed']} reached VALIDATION; {fl['pending']} waiting for a test"
              + (f" · stopped: {', '.join(fl['retired'])}" if fl["retired"] else "")]
    sv = rv.get("shocks")
    if sv and sv.get("n"):
        L += ["", f"⚡ Shocks: {sv['n']} this week ({sv['sent']} sent)"
                  + (f" · 4h later {sv['kept']} kept going, {sv['reversed']} reversed" if sv.get("done") else "")
                  + f" · a strategy alert followed {sv['caught']}"]
    tk = rv.get("track")
    if (tk or {}).get("by_stage"):
        L += ["", "Scanner models · all history · closed after costs",
              " · ".join(f"{s['label']} {s['n']} ({_r(s['total_r']) if s['n'] else '—'})"
                         for s in tk["by_stage"].values())]
    if tk and tk.get("alerts_known") and (tk.get("yours") or {}).get("n"):
        t2 = tk["yours"]
        L += ["", f"📈 Track record (your alerts, after fees): {t2['n']} closed · {_r(t2['avg_r'])} a trade · "
                  f"{t2['total_r']:+.1f}R · worst drawdown {t2['max_dd_r']:.1f}R"
              + (f" · 🚨 paused: {', '.join(tk['paused'])}" if tk.get("paused") else "") + " (/track)"]
    elif tk and not tk.get("alerts_known") and tk.get("total") and tk["total"].get("n"):
        t2 = tk["total"]
        L += ["", f"📈 Track record (drift sample, after fees): {t2['n']} closed · {_r(t2['avg_r'])} a trade · "
                  f"{t2['total_r']:+.1f}R · worst drawdown {t2['max_dd_r']:.1f}R"
              + (f" · 🚨 paused: {', '.join(tk['paused'])}" if tk.get("paused") else "") + " (/track)"]
    for tf, c in ((rv.get("five_min") or {}).get("side_by_side") or {}).items():
        p, r = c["twin_passed"], c["twin_rejected"]
        if p["n"] or r["n"]:
            L += ["", f"🔬 {tf} with vs without the 5m check: passed {_r(p['avg_r'])} ({p['n']}) · rejected "
                      f"{_r(r['avg_r'])} ({r['n']}) - same setups, before fees"]
    loc = rv.get("location") or []
    if loc:
        L += ["", "🧭 By 4H location: " + " · ".join(f"{x['verdict']} {x['n']} ({x['avg_r']:+.2f}R)" for x in loc)]
    L.append("\n<i>PAPER is practice. Real-money (LIVE) signals still need 20 good paper signals and your approval.</i>")
    return "\n".join(L)
