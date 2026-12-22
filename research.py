#!/usr/bin/env python3
"""
Daily research run (AGENT_PROMPT.md sections 11 and 12) - Phase 8.

For every strategy version x timeframe, on the research coins of the last hourly scan:
  Layer B   - the longest history available (develop = first 70%, validate = last 30% of each coin)
  Layer C   - walk-forward: the history cut into equal time windows, judged one after the other
  costs     - cost viability (stop >= 4x the round-trip cost) and a stress test with costs +50%
  +-20%     - every parameter moved down and up, one at a time
  coins     - edge on >= 3 coins; overfitting flag; control-twin comparison
  5m check  - strategies with confirm_5m (section 8) are backtested through the 5-minute protocol; their
              control twin is the SAME strategy without the check, run over the same period on the same
              5m bars (a fair comparison - Phase 10)
  family    Phase 19 A: every cell is also judged by the family table (engine/family_gates.py) - shadow mode shows old
            and new verdict side by side (memory/family_gates_shadow.csv); costs +100% is shown, never a gate
Then every version x timeframe moves along its lifecycle (BACKTESTING / VALIDATION / FAILED /
PAPER_TRADING / RETIRED). APPROVED is never set by the engine - it needs the operator's yes.

It uses exactly the same engine as the hourly scan (scanner.prepare_coin / strategy_signals / backtest).
It never places trades.

Run:  python research.py            (live data; long history cached in data/history)
      python research.py --offline  (synthetic data, for testing the code)
"""
import argparse
import copy
import datetime as dt
import json
import os
import sys
import time

import numpy as np
import pandas as pd
import yaml

import pine_export
import scanner as sc
from engine import approval as ap
from engine import attribution as att
from engine import cleanup as cln
from engine import confirm5m as c5m
from engine import data_quality as dq
from engine import dupes
from engine import failure_lab as flab
from engine import bias
from engine import btcharts as btc_mod
from engine import debate
from engine import family_gates as fgt
from engine import history
from engine import okx_history
from engine import flow_history
from engine import ideas
from engine import lifecycle as lc
from engine import playbook as pbk
from engine import program as prog
from engine import weekly_review as wrv
from engine import regime as rg
from engine import memory as mem
from engine import research as rs
from engine import strategy_spec as sspec
from engine import regime_fit as rfit
from engine import trials as trl

CACHE = os.path.join(sc.ROOT, "data", "history")
TRIALS = os.path.join(sc.MEMORY, "trials.csv")
SHADOW = os.path.join(sc.MEMORY, "family_gates_shadow.csv")
OKX_HOLE_SHARE = 0.005     # OKX frame missing more than 0.5% of its candles = a real hole: Binance spot fills it
log = sc.log


def load_json(path):
    """A JSON file, or None when it is missing or unreadable."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def stressed(cfg, x):
    """The config with fees, slippage and funding multiplied by x (costs +50% = 1.5)."""
    c = copy.deepcopy(cfg)
    for side in ("long", "short"):
        for k in ("taker_fee_pct", "maker_fee_pct", "slippage_pct", "funding_pct_per_8h", "funding_real_x"):
            if k in c["costs"][side]:
                c["costs"][side][k] *= x
    return c


def playbook_bar(V, s, cfg):
    """The pass bar of one card: the agent's own, and for the operator's playbook strategies (gate: playbook) also the
    playbook's healthy ranges (section 9.2) - each number the STRICTER of the two (never lower than the agent's)."""
    if s.get("gate") != "playbook":
        return V
    pv = (cfg.get("playbook") or {}).get("validation") or {}
    out = dict(V)
    for k in ("min_expectancy_r", "min_profit_factor", "min_trades"):
        if k in pv:
            out[k] = max(out[k], pv[k])
    return out


def research_coins(offline, limit, pinned=()):
    """Signal + research-only coins chosen by the newest hourly scan (reports/universe.json), then the operator's
    pinned coins (config.yaml -> universe.research_pinned) that the scan left out - backtested every night even when a
    quiet weekend pushes them under the volume rules (SUI on 2026-10-10). Pinning never makes a coin a signal coin."""
    path = os.path.join(sc.REPORTS, "universe.json")
    coins = []
    if os.path.exists(path):
        u = json.load(open(path))
        coins = list(u.get("signal", [])) + list(u.get("research_only", []))
    if not coins and offline:
        coins = ["BTC", "ETH", "SOL", "BNB"]
    if not coins:
        sys.exit("No coins: reports/universe.json is missing - the hourly scan must run first.")
    if not offline:
        coins += [c for c in pinned if c not in coins]
    return coins[:limit] if limit else coins


def load_registry(offline):
    path = os.path.join(sc.REPORTS, "strategy_registry_offline.csv") if offline else sc.REGISTRY
    src = path if os.path.exists(path) else sc.REGISTRY
    reg = (lc.registry_from_frame(pd.read_csv(src, dtype={"version": str}))
           if os.path.exists(src) else lc.empty_registry())
    return reg, path


def update_trials(registry, tested, now_txt, offline):
    """Phase 17: memory/trials.csv gets one row per strategy version x timeframe the first time it is tested (the
    file only grows). Created from the registry the first time. Offline runs write reports/trials_offline.csv.
    tested: [(id, version, tf, origin)]. Returns (all rows, rows added this run)."""
    path = os.path.join(sc.REPORTS, "trials_offline.csv") if offline else TRIALS
    src = path if os.path.exists(path) else TRIALS
    text = ""
    if os.path.exists(src):
        with open(src) as f:
            text = f.read()
    rows = trl.parse(text)
    head = not rows
    if not rows:
        rows = trl.number(trl.backfill(registry), 0)
    new = trl.additions(rows, tested, now_txt)
    if head or new or src != path:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if head or src != path:
            with open(path, "w") as f:
                f.write(trl.to_csv(rows + new, True))
        else:
            with open(path, "a") as f:
                f.write(("" if text.endswith("\n") else "\n") + trl.to_csv(new, False))
    return rows + new, new


SHADOW_COLS = ["run_utc", "strategy", "version", "tf", "family", "group", "old_verdict", "new_verdict", "changed",
               "trades", "recovery", "mc_dd95_per_100_r", "dd_days", "dd_share", "streak", "streak95", "new_reasons"]


def write_shadow(cells, now_txt, offline):
    """Phase 19 A: one line per strategy version x timeframe per research run - old verdict vs family-table verdict
    (memory/family_gates_shadow.csv, append-only; the record the operator reads at the end of the shadow period)."""
    path = os.path.join(sc.REPORTS, "family_gates_shadow_offline.csv") if offline else SHADOW
    rows = []
    for ck, c in sorted(cells.items()):
        f = c.get("family_gate")
        if not f:
            continue
        m = f["metrics"]
        w, d, cl = m.get("window") or {}, m.get("duration") or {}, m.get("clustering") or {}
        rows.append(dict(run_utc=now_txt, strategy=c["strategy"], version=c["version"], tf=c["tf"], family=f["family"],
                         group=f["group"], old_verdict=f["old"], new_verdict=f["new"], changed=f["changed"],
                         trades=m["n"], recovery=m.get("recovery"), mc_dd95_per_100_r=w.get("dd95_r"),
                         dd_days=d.get("days"), dd_share=d.get("share"), streak=cl.get("streak"),
                         streak95=cl.get("streak95"), new_reasons="; ".join(f["new_reasons"])))
    if rows:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        pd.DataFrame(rows, columns=SHADOW_COLS).to_csv(path, mode="a", header=not os.path.exists(path), index=False)
    return len(rows)


class _NoAliases(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


def append_lab(path, cards):
    """Append the engine's variant cards at the END of strategies_lab.yaml (append-only, like every lab addition)."""
    text = yaml.dump(cards, Dumper=_NoAliases, sort_keys=False, allow_unicode=True, width=110)
    with open(path) as f:
        ends = f.read().endswith("\n")
    with open(path, "a") as f:
        f.write(("" if ends else "\n") + text)


def paper_results(logdf):
    """Closed PAPER signals per (strategy, version, tf), oldest first - followed by its live (APPROVED) signals,
    so the retirement limits keep watching a version after the operator's yes (section 12)."""
    out = {}
    if logdf.empty:
        return out
    d = logdf[logdf["stage"].isin(["PAPER_TRADING", "APPROVED"]) & (logdf["status"] != "OPEN")].dropna(subset=["result_r"]).copy()
    d["version"] = d["version"].fillna("1.0").astype(str)
    for (s, v, tf), g in d.sort_values("closed_time_utc").groupby(["strategy", "version", "tf"]):
        out[(s, v, tf)] = g["result_r"].astype(float).tolist()
    return out


def move_findings(moves, s, tf, fr, detail, L, S, cols, cfg, A, found):
    """Section 17.4: what this strategy on this timeframe did around each strong move of the coin."""
    df, n = fr["df"], fr["n"]
    ct, o, c, atr = (df["close_time"].to_numpy(), df["open"].to_numpy(), df["close"].to_numpy(),
                     df["_atr"].to_numpy())
    for m in moves:
        a = m["start_ms"] - int(A["signal_window_bars"]) * 3_600_000
        idx = np.flatnonzero((ct >= a) & (ct < m["start_ms"] + 3_600_000))
        fin_l, fin_s = L.copy(), S.copy()
        for t in idx:                    # a gated signal only counts if it had a valid stop and target
            for d, arr in ((1, fin_l), (-1, fin_s)):
                if arr[t] and sc.plan_trade(s, t, d, o[t + 1] if t + 1 < n else c[t], atr[t], cols, cfg) is None:
                    arr[t] = False
        found.setdefault(m["key"], {})[f"{s['id']} v{s['version']} {tf}"] = att.check_move(
            m, ct, detail["raw_l"], detail["raw_s"], detail["reg_ok"], detail["perm_l"], detail["perm_s"],
            fin_l, fin_s, A)


def fmt_day(ms):
    return pd.to_datetime(int(ms), unit="ms").strftime("%Y-%m-%d")


def write_missed(missed, when, A, days=7):
    """memory/missed_trades.md (section 17.4): strong moves of the last day and whether they were
    identifiable beforehand - one section 22 record per move. Append-only; nothing on a day without strong moves."""
    for m in missed:
        mem.append(sc.MEMORY, "missed_trades.md", mem.record(
            f"{m['coin']} {m['direction']} {m['pct']:+.1f}% ({m['size_atr']}x ATR), {m['start_utc']} -> {m['end_utc']}",
            [f"- verdict: {m['verdict']}" + ("" if m["signal_coin"] else " (research-only coin)")]
            + [f"- {k}: {v}" for k, v in m["findings"].items()],
            timestamp=when.strftime("%Y-%m-%d %H:%M UTC"), source="engine: daily research run",
            evidence=f"FACT: move of {m['size_atr']}x the 1H ATR within {A['strong_move_bars']} hours; "
                     f"{m['strategies_checked']} strategy / timeframe tests checked",
            confidence="measured on closed candles", strategy="all", asset=m["coin"], timeframe="1h",
            regime=m.get("regime") or "-", review=mem.plus_days(when, days)))


def write_sources(strategies, when, days=90):
    """memory/research_sources.md (section 18): one record per strategy version, the first time it is tested
    (older versions are back-filled once). Only what the card says - a URL only if the card has `source_url`."""
    path = os.path.join(sc.MEMORY, "research_sources.md")
    have = ""
    if os.path.exists(path):
        with open(path) as f:
            have = f.read()
    for s in strategies:
        key = f"{s['id']}@{s['version']}"
        if f"### {key} " in have:
            continue
        # SMC / ICT ideas (and their -5M versions) are CLAIMs from that material; the older indicator strategies
        # and the control twins are our own HYPOTHESES (operator decision, Phase 13)
        cls = s.get("evidence_class") or ("CLAIM" if s["family"] == "smc" and not s.get("twin_of") else "HYPOTHESIS")
        text = mem.record(
            f"{key} - {s.get('description') or s['id']}",
            [f"- title / source: {s.get('source') or '-'}", f"- URL: {s.get('source_url') or 'none recorded'}",
             f"- claim: {s['hypothesis']}",
             f"- derived hypothesis (tested): {key} makes money after fees in regimes {', '.join(s['regimes'])} on "
             f"{', '.join(s['timeframes'])}" + (f", and beats its control twin {s['control_twin']}"
                                                  if s.get("control_twin") else ""),
             f"- limitations: {s.get('known_weaknesses') or '-'}",
             "- test results: `memory/strategy_registry.csv` / report section 3"],
            timestamp=when.strftime("%Y-%m-%d %H:%M UTC"),
            source=f"{sspec.LAB_FILE if s.get('lab') else sspec.LIBRARY_FILE} card {key}",
            evidence=cls + (": control twin - a benchmark, not an idea" if s.get("twin_of") else ": not tested when recorded"),
            confidence="untested idea", strategy=f"{s['id']} v{s['version']}", asset="research coins",
            timeframe=", ".join(s["timeframes"]), regime=", ".join(s["regimes"]), review=mem.plus_days(when, days))
        mem.append(sc.MEMORY, "research_sources.md", text)
        have += text


def approval_step(ck, status, note, rec, ev, approvals, AP, warnings, eligible_cells, lab=False):
    """Section 12: after the automatic lifecycle move, the operator's approvals list (config.yaml) is applied.
    Collects the cells that meet the numbers (for the packs) and the approvals that could not be applied.
    lab: a strategies_lab.yaml card - never APPROVED (Phase 17)."""
    ok, why_not = ap.eligible(status, rec, ev["validate"]["avg_r"] if ev["validate"]["n"] else None, AP)
    new_status, ap_note, warn = ap.decide(status, approvals.get(ck), ok, why_not, lab)
    if warn:
        warnings.append(f"{ck}: {warn}")
    if ok and new_status == "PAPER_TRADING":
        eligible_cells.append(ck)
    return (new_status, ap_note) if new_status != status else (status, note)


def export_approved(cells, per, by_key, cfg, now_txt, folder):
    """Phase 15: every APPROVED version x timeframe as a TradingView Pine script, with the engine's research
    trades embedded. A failed export is reported, never fatal."""
    out = []
    for ck, c in sorted(cells.items()):
        if c["status"] != "APPROVED":
            continue
        k3 = (c["strategy"], c["version"], c["tf"])
        try:
            path, info = pine_export.write(by_key[f"{k3[0]}@{k3[1]}"], k3[2], cfg, per.get(k3, {}), now_txt, folder,
                                           "research history of " + ", ".join(sorted(per.get(k3, {}))))
            out.append(dict(key=ck, file=os.path.relpath(path, sc.ROOT), mode=info["mode"]))
        except Exception as e:
            log(f"Pine export of {ck} failed: {e}")
            out.append(dict(key=ck, error=str(e)))
    return out


def hourly_report(offline):
    """reports/latest.json of the newest hourly scan (the risk manager's conditions, Phase 18 A). It lives on the
    live-reports branch, so a live run fetches it first. None when it cannot be had (the risk manager then vetoes)."""
    path = os.path.join(sc.REPORTS, "latest.json")
    if not offline and not os.path.exists(path):
        try:
            import publish_live
            publish_live.restore(files=["reports/latest.json"])
        except Exception as e:
            log(f"could not fetch reports/latest.json for the risk manager: {e}")
    if offline or not os.path.exists(path):
        return None
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def write_packs(cells, eligible_cells, by_key, registry, AP, now_txt, offline, rep=None, now=None, base_url=None,
                pine_for=None):
    """Section 21: one approval pack per PAPER_TRADING version x timeframe that meets the section 12 numbers
    (reports/approval/). Packs of cells that are no longer eligible are removed (the report, not memory).
    rep = the newest hourly report: the pack's risk manager checks today's conditions on it (Phase 18 A)."""
    folder = os.path.join(sc.REPORTS, "approval_offline" if offline else "approval")
    os.makedirs(folder, exist_ok=True)
    bpath = os.path.join(sc.REPORTS, "strategy_scoreboard.csv")
    board = pd.read_csv(bpath, dtype={"version": str}) if os.path.exists(bpath) else pd.DataFrame()
    out, keep = [], set()
    for ck in sorted(eligible_cells):
        c = cells[ck]
        spec = by_key[f"{c['strategy']}@{c['version']}"]
        lineage = [(v["version"], str(v.get("first_tested_utc") or "-")[:10],
                    (registry["cells"].get(f"{k}|{c['tf']}") or {}).get("status") or "not on this timeframe")
                   for k, v in sorted(registry["versions"].items(), key=lambda x: x[1]["experiment"])
                   if v["id"] == c["strategy"]]
        row = {}
        if not board.empty:
            m = board[(board["strategy"] == c["strategy"]) & (board["version"] == c["version"]) & (board["tf"] == c["tf"])]
            row = {k: (None if pd.isna(v) else v) for k, v in m.iloc[0].items()} if len(m) else {}
        name = ap.filename(c["strategy"], c["version"], c["tf"])
        rm = debate.risk_manager(rep, now or dt.datetime.now(dt.timezone.utc), regimes=spec.get("regimes"), tf=c["tf"])
        pine_path = pine_for(ck) if pine_for else None
        links = dict(chart=btc_mod.page_url(base_url, c["strategy"], c["version"], c["tf"]) if base_url else None,
                     pine=(f"https://github.com/{os.environ.get('GITHUB_REPOSITORY') or 'mayastraglobal-ui/crypto-signal-agent'}"
                           f"/blob/main/{pine_path}") if pine_path else None, pine_path=pine_path)
        with open(os.path.join(folder, name), "w") as f:
            f.write("\n".join(ap.pack(c, spec, lineage, row, AP, now_txt, rm, links)) + "\n")
        keep.add(name)
        out.append(dict(key=ck, strategy=c["strategy"], version=c["version"], tf=c["tf"],
                        pack=f"reports/{os.path.basename(folder)}/{name}", paper_signals=c["paper"]["n"],
                        paper_avg_r=c["paper"]["avg_r"], backtest_validate_avg_r=c["evidence"]["validate"]["avg_r"],
                        risk=debate.risk_line(rm), chart=links["chart"], pine=pine_path))
    for old in os.listdir(folder):
        if old.endswith(".md") and old not in keep:
            os.remove(os.path.join(folder, old))
    return out


COUNTS_KEEP = 60                             # days of research counts kept (the weekly email sums the last 7)


def run_counts(started, runs_per_coin, tested, per, lab_cards, cells):
    """What this research run did, for the daily and weekly emails: backtests (strategy x timeframe x coin runs),
    runs per coin, strategies applied, strategy x timeframe tests, coins tested, and the lab cards dated today."""
    today = started.strftime("%Y-%m-%d")
    new_cards = []
    for c in lab_cards:
        if not isinstance(c, dict) or str(c.get("added") or "") != today:
            continue
        st = [x["status"] for x in cells.values() if x["strategy"] == c.get("id") and str(x["version"]) == str(c.get("version"))]
        new_cards.append(dict(id=c.get("id"), version=str(c.get("version")), timeframes=list(c.get("timeframes") or []),
                              factory=c.get("factory"), source=str(c.get("source") or "")[:200],
                              what=str(c.get("description") or c.get("hypothesis") or "")[:200], statuses=st))
    return dict(date=today, run_utc=started.strftime("%Y-%m-%d %H:%M"), backtests=int(sum(runs_per_coin.values())),
                per_coin=dict(sorted(runs_per_coin.items())), strategies=len(tested), tests=len(per),
                tests_per_coin=max(runs_per_coin.values()) if runs_per_coin else 0, coins=len(runs_per_coin),
                new_cards=new_cards)


def learning_numbers(cells, lab_total, sources_text, min_trades):
    """The learning-loop numbers of this run, kept per day in research_counts.json for the "vs yesterday / vs last
    week" lines and the dashboard's progress chart: the best average R of a cell with enough trades (not BIASED),
    cells testing / failed (the email's buckets), lab cards and research sources recorded so far."""
    from engine import mailfacts as mf
    good = [(c["evidence"]["all"]["avg_r"], ck) for ck, c in cells.items()
            if c["evidence"]["all"]["n"] >= min_trades and not c.get("bias")]
    best = max(good, default=None)
    pc = mf.progress_counts(cells)
    return dict(best_avg_r=round(float(best[0]), 3) if best else None, best_cell=dupes.label(best[1]) if best else None,
                cells_testing=pc["TESTING"], cells_failed=pc["FAILED"], cells_paper=pc["PAPER"], lab_cards=int(lab_total),
                sources=mf.source_count(sources_text))


def save_counts(counts, offline):
    """reports/research_counts.json: one entry per research day (the newest run of a day wins), last COUNTS_KEEP days."""
    path = os.path.join(sc.REPORTS, "research_counts_offline.json" if offline else "research_counts.json")
    old = []
    if os.path.exists(path):
        try:
            with open(path) as f:
                old = json.load(f)
        except ValueError:
            old = []
    keep = [x for x in old if isinstance(x, dict) and x.get("date") != counts["date"]] + [
        {k: v for k, v in counts.items() if k != "new_cards"} | dict(new_cards=len(counts["new_cards"]))]
    keep = sorted(keep, key=lambda x: x["date"])[-COUNTS_KEEP:]
    with open(path, "w") as f:
        json.dump(keep, f, indent=1)


def scheduled_duplicate(started):
    """The watcher may have finished the UTC day's research before GitHub starts its delayed cron."""
    if os.environ.get("GITHUB_EVENT_NAME") != "schedule":
        return False
    # The workflow restores live-reports after acquiring the shared scan lock. A queued checkout
    # can predate the recovery commit, so also consult the restored, published run timestamp.
    previous = sc.read_json("research") or {}
    stamp = previous.get("run_utc") if isinstance(previous, dict) else None
    try:
        run = dt.datetime.strptime(stamp, "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc)
    except (TypeError, ValueError):
        return False
    return run.date() == started.date() and run <= started


def main():
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("--offline", action="store_true", help="use synthetic data (code test)")
    ap_.add_argument("--coins", type=int, default=None, help="only the first N research coins (test runs)")
    ap_.add_argument("--cleanup", action="store_true", help="run the monthly clean-up now (it runs on the 1st anyway)")
    ap_.add_argument("--program", default="auto", help="Forward Test Program strategies to test: auto (tonight's "
                     "batch, the default), all, none, or numbers like 1,4")
    args = ap_.parse_args()

    started = dt.datetime.now(dt.timezone.utc)
    if not args.offline and scheduled_duplicate(started):
        log(f"Daily research already published for {started:%Y-%m-%d} UTC. Skipping delayed schedule.")
        return
    t_start = time.time()
    cfg = yaml.safe_load(open(os.path.join(sc.ROOT, "config.yaml")))
    R, V = cfg["research"], cfg["validation"]
    V_all = V
    A = att.settings(cfg.get("attribution"))
    now_ms = int(started.timestamp() * 1000)
    now_txt = started.strftime("%Y-%m-%d %H:%M")
    dq_cfg = dq.settings(cfg.get("data_quality"))
    tfs = [tf for tf in sc.TF_ORDER if tf in cfg["timeframes"]]

    strategies, problems, _, moved = sc.load_cards()          # strategies.yaml + strategies_lab.yaml (Phase 17)
    registry, reg_path = load_registry(args.offline)
    fps = {sspec.key(x): sspec.fingerprint(x) for x in strategies}
    for x in list(strategies):
        msg = lc.immutable_problem(registry, x, fps[sspec.key(x)])
        if msg:
            problems.setdefault(x["id"], []).append(msg)
            strategies.remove(x)
    # the Forward Test Program (strategies_program.yaml): tonight's batch only - the rest keep their status and
    # their last results are carried into tonight's reports (engine/program.py)
    PG = prog.settings(cfg.get("program"))
    program_cards = [x for x in strategies if prog.is_program(x)]
    program_chosen, program_why = prog.batch(program_cards, registry["cells"], PG["strategies_per_night"],
                                             args.program)
    strategies, program_skipped = prog.select(strategies, program_chosen)
    if program_cards:
        log(f"Forward Test Program: strategies {program_chosen or 'none'} tonight ("
            + "; ".join(f"{k}: {v}" for k, v in program_why.items()) + f"), {len(program_skipped)} card(s) carried")
    by_key = {sspec.key(x): x for x in strategies}
    variants = {k: sspec.variants(x, R["perturb_pct"]) for k, x in by_key.items()}
    drops = {k: sspec.rule_drops(x) for k, x in by_key.items()}      # Phase 18 B: one entry rule removed at a time
    BS = bias.settings(R.get("bias_check"))
    FG = fgt.settings(cfg.get("family_gates"))                 # Phase 19 A: family table (shadow until operator yes)
    fg_mode, fg_why = fgt.mode(FG, started.date())
    budget_s = float(R.get("time_budget_min", 90)) * 60
    bias_out, rules_skipped = None, []
    try:                                              # Phase 18 D: the backtest chart page's data (never fatal)
        charts_w = btc_mod.Writer(os.path.join(sc.REPORTS, "backtest_charts_offline" if args.offline else "backtest_charts"))
    except OSError as e:
        log(f"backtest chart data: {e}")
        charts_w = None

    feed = sc.Synthetic() if args.offline else sc.Binance()     # long history only from the main exchange
    cache = None if args.offline else CACHE
    # roadmap step 2: the scalping timeframes are backtested on OKX USDT-perpetual candles (what the operator trades)
    okx_tfs = [] if args.offline else [tf for tf in (R.get("okx_timeframes") or []) if tf in tfs]
    okx = okx_history.History(cache) if okx_tfs else None
    flow_h = None if args.offline or "5m" not in tfs else flow_history.History(cache)   # step 3: CVD (playbook)
    bars = {tf: (min(int(R["history_bars"][tf]), int(R["offline_history_bars"])) if args.offline
                 else int(R["history_bars"][tf])) for tf in ["1w", "1d"] + tfs}
    cfg_stress = stressed(cfg, R["cost_stress_x"])
    cfg_stress2 = stressed(cfg, float(FG["cost_report_x"]))   # Phase 19 A: costs +100%, report only
    coins = research_coins(args.offline, args.coins, (cfg.get("universe") or {}).get("research_pinned") or [])
    coins = sorted(coins, key=lambda c: c != "BTC")          # BTC first: the others read its closes (btc_ret)
    derivs_by_coin = sc.load_derivs(args.offline, coins, now_ms)
    btc_by_tf, lead_lag = {}, {}
    log(f"Research run: {len(coins)} coins ({', '.join(coins)}), {len(strategies)} strategy versions, "
        f"{sum(len(v) for v in variants.values())} ±{R['perturb_pct']}% variants")

    per, stress, var = {}, {}, {}            # (id, version, tf) -> {coin: trades} (var: -> {label: {coin: ...}})
    stress2 = {}                              # costs +100% (report only)
    dropped = {}                              # (id, version, tf) -> {label: (rule, {coin: (trades, total R)})}
    plain5 = {}                               # 5m-confirmed cells: the same signals WITHOUT the 5m check
    S5 = c5m.settings(cfg.get("confirm_5m"))
    spans, hist, skipped, rule_errors = {}, {}, {}, {}
    audit_offsets = {}
    sources = {}                              # tf -> {coin: where its candles came from} (OKX timeframes only)
    runs_per_coin = {}                        # email redesign: backtests (strategy x timeframe) run per coin today
    moves_all, move_found = [], {}           # missed-move learning (section 17.4)
    signal_coins = set(json.load(open(os.path.join(sc.REPORTS, "universe.json"))).get("signal", [])) \
        if os.path.exists(os.path.join(sc.REPORTS, "universe.json")) else set(coins)
    program_cut = None                        # the coin at which tonight's program batch was dropped (time)

    def fetch(base, tf_list, quiet=False):
        """One coin's candles + data checks: OKX perpetual where it has the history, else Binance spot (cached)."""
        sym = base + cfg["market"]["quote"]
        data, quality, okx_frames = {}, {}, {}
        want = [tf for tf in okx_tfs if tf in tf_list]
        if okx is not None and want:
            try:
                okx_frames, okx_note = okx.coin(base, {tf: bars[tf] for tf in want}, now_ms)
                if not quiet:
                    log(f"{base} OKX perpetual candles: {okx_note}")
            except Exception as e:                   # never fatal: Binance spot as before
                log(f"{base} OKX perpetual candles failed ({e}) - Binance spot used")
        for tf in tf_list:
            ok_df = okx_frames.get(tf)
            if ok_df is not None and len(ok_df) and int(ok_df["open_time"].min()) <= now_ms - (bars[tf] - 1) * sc.TF_MS[tf] \
                    and okx_history.missing(ok_df, tf, bars[tf], now_ms) <= OKX_HOLE_SHARE * bars[tf]:
                raw, how = ok_df, "OKX perpetual"
            else:                                    # no OKX history (yet), a younger listing or a relisting hole
                raw, how = history.update(feed, sym, tf, bars[tf], now_ms, cache)
                if ok_df is not None and len(ok_df):
                    raw, how = okx_history.stitch(ok_df, raw, bars[tf], tf)
            if tf in okx_tfs and not quiet:
                sources.setdefault(tf, {})[base] = how if how.startswith("OKX") else "Binance spot"
            df, rep = dq.check_candles(raw, sc.TF_MS[tf], now_ms, dq_cfg)
            data[(sym, tf)], quality[(base, tf)] = df, rep
            if not quiet:
                log(f"{sym} {tf}: {len(df)} candles ({how}), data {rep['state']}"
                    + (f" - {'; '.join(rep['problems'])}" if rep["problems"] else ""))
        return data, quality

    # strategies 11 / 12: the market-wide break counts (mkt_up / mkt_dn) and the leader ranks (lead_rank) need every
    # own coin's candles before the first coin is tested - only when a card tonight uses them (the same candles the
    # coin loop reads; cached downloads)
    breadth_by_tf = {}
    if any(sspec.uses_breadth(x) for x in strategies):
        btf = [tf for tf in sc.MARKET_TFS if tf in tfs]
        fb = {}
        for base in sc.breadth_coins(cfg):
            try:
                d_, q_ = fetch(base, btf, quiet=True)
            except Exception as e:
                log(f"market-wide breaks: {base} not loaded ({e}) - counted without it")
                continue
            fb[base] = {tf: d_[(base + cfg["market"]["quote"], tf)] for tf in btf
                        if q_[(base, tf)]["state"] != dq.UNSAFE}
        breadth_by_tf = sc.market_frames(fb, btf)
        log(f"market-wide breaks + leader ranks (strategies 11 / 12): {len(fb)} coins on {', '.join(btf) or '-'}")
    for base in coins:
        sym = base + cfg["market"]["quote"]
        data, quality = {}, {}
        if program_cut is None and any(prog.is_program(x) for x in strategies) and \
                time.time() - t_start > float(PG["skip_after_min"]) * 60:
            program_cut = base                    # never half-tested: the whole batch waits for the next night
            strategies = [x for x in strategies if not prog.is_program(x)]
            log(f"Forward Test Program: {round((time.time() - t_start) / 60)} min gone before {base} - tonight's "
                f"batch is dropped (tested again first next night)")
        try:
            data, quality = fetch(base, ["1w", "1d"] + tfs)
        except Exception as e:
            log(f"skip {sym}: {e}")
            skipped[base] = f"download failed: {e}"
            continue
        if base == "BTC":
            btc_by_tf = sc.btc_frames(data, cfg["market"]["quote"], tfs, breadth_by_tf)
        flow = None
        if flow_h is not None:
            try:
                flow = flow_h.coin(base, bars["5m"], now_ms)
                log(f"{base} order flow (CVD): {len(flow)} 5m candles")
            except Exception as e:                   # never fatal: the CVD cards just see 'unknown'
                log(f"{base} order flow failed ({e}) - CVD unknown")
        pc = sc.prepare_coin(sym, base, data, quality, tfs, cfg, derivs_by_coin.get(base), btc_by_tf, flow)
        if bias_out is None:                        # Phase 18 B: lookahead + recursive check on the first coin (BTC)
            try:
                bias_out = bias.check_coin(sym, base, data, quality, tfs, cfg, derivs_by_coin.get(base), btc_by_tf, pc,
                                           strategies, lambda *a: sc.prepare_coin(*a, flow=flow),   # same CVD input
                                           sc.eval_rules, sc.level_array,
                                           sspec.columns_needed, BS)
                log(f"Bias check on {base}: {len(bias_out['checked'])} cards checked, "
                    f"{len(bias_out['findings'])} BIASED, {bias_out['seconds']} s")
            except Exception as e:
                log(f"Bias check on {base} failed: {e}")
                bias_out = dict(coin=base, error=str(e), cuts=[], findings={}, checked={}, seconds=0)
        run_drops = time.time() - t_start < 0.6 * budget_s     # the rule test is the first to go when time runs out
        if not run_drops:
            rules_skipped.append(base)
        if base != "BTC" and "1h" in pc["frames"]:
            lead_lag[base] = ideas.lead_lag(pc["frames"]["1h"]["df"])
        m5 = sc.m5_arrays(pc["frames"])
        moves = []
        if "1h" in pc["frames"]:
            f1 = pc["frames"]["1h"]
            moves = att.strong_moves(f1["df"], f1["df"]["_atr"].to_numpy(), now_ms, A)
            for m in moves:
                i0 = int(np.searchsorted(f1["df"]["close_time"].to_numpy(), m["start_ms"], side="right")) - 1
                m.update(coin=base, signal_coin=base in signal_coins, key=f"{base}|{m['start_ms']}|{m['dir']}",
                         regime=sc.regime_at(f1["reg"], "1h", i0) if i0 >= 0 else None)   # known before the move
            moves_all += moves
        for tf in tfs:
            if tf not in pc["frames"]:
                skipped.setdefault(base, "")
                skipped[base] += f"{tf} not researched (data {quality[(base, tf)]['state']}); "
        for tf, fr in pc["frames"].items():
            df, n = fr["df"], fr["n"]
            ctx = att.context(df, fr["feats"], fr["reg"], sc.TF_MS[tf])
            try:
                from engine import robustness
                offset = robustness.window(df, tf, now_ms)
                if offset is not None and (tf != "5m" or m5 is not None):
                    audit_offsets.setdefault(tf, {})[base] = offset
            except Exception as exc:
                log(f"Robustness calendar unavailable for {base} {tf} ({type(exc).__name__})")
            hist.setdefault(tf, {})[base] = (int(df["open_time"].iloc[0]), int(df["close_time"].iloc[-1]), n)
            spans.setdefault(tf, []).append((int(df["open_time"].iloc[min(250, n - 1)]), int(df["close_time"].iloc[-1])))
            for s in strategies:
                if tf not in s["timeframes"]:
                    continue
                k3 = (s["id"], s["version"], tf)
                detail = {}
                try:
                    L, S, XL, XS, cols = sc.strategy_signals(s, tf, fr, cfg, detail=detail)
                except Exception as e:
                    log(f"RULE ERROR in {s['id']} {tf}: {e}")
                    rule_errors.setdefault(sspec.key(s), set()).add(f"{tf}: {e}")
                    continue
                runs_per_coin[base] = runs_per_coin.get(base, 0) + 1
                for cf, store in ((cfg, per), (cfg_stress, stress), (cfg_stress2, stress2)):
                    tr = sc.run_backtest(df, L, S, XL, XS, s, cf, tf, cols, None, m5, S5)
                    sc.mark_oos_for(s, tr, n, cfg, m5)
                    store.setdefault(k3, {})[base] = tr
                if s.get("confirm_5m"):
                    tr = sc.backtest_5m(df, L, S, XL, XS, s, cfg, tf, cols, m5, False, None, S5)
                    sc.mark_oos_for(s, tr, n, cfg, m5)
                    plain5.setdefault(k3, {})[base] = tr
                for t in per[k3][base]:                    # section 17: why did each trade win or lose?
                    att.tag_trade(ctx, t, s, lc.regime_tf(tf), A)
                if moves:
                    move_findings(moves, s, tf, fr, detail, L, S, cols, cfg, A, move_found)
                for label, v, rules_changed in variants[sspec.key(s)]:
                    sig = (L, S, XL, XS, cols)
                    if rules_changed:
                        try:
                            sig = sc.strategy_signals(v, tf, fr, cfg)
                        except Exception as e:
                            rule_errors.setdefault(sspec.key(s), set()).add(f"{tf} variant {label}: {e}")
                            sig = (np.zeros(n, bool), np.zeros(n, bool), None, None, cols)
                    tv = sc.run_backtest(df, *sig[:4], v, cfg, tf, sig[4], None, m5, S5)
                    # only the count and the total R are kept (all trades of 160+ variants would not fit in memory)
                    var.setdefault(k3, {}).setdefault(label, {})[base] = (len(tv), float(sum(t["r"] for t in tv)))
                for label, v, _, rule in (drops[sspec.key(s)] if run_drops else []):
                    try:
                        sig = sc.strategy_signals(v, tf, fr, cfg)
                    except Exception as e:
                        rule_errors.setdefault(sspec.key(s), set()).add(f"{tf} {label}: {e}")
                        continue
                    tv = sc.run_backtest(df, *sig[:4], v, cfg, tf, sig[4], None, m5, S5)
                    dropped.setdefault(k3, {}).setdefault(label, (rule, {}))[1][base] = (len(tv),
                                                                                        float(sum(t["r"] for t in tv)))
        if charts_w is not None:                      # Phase 18 D: data of the backtest chart page
            try:
                for tf, fr in pc["frames"].items():
                    charts_w.candles(base, tf, fr["df"])
                    for k3 in [k for k in per if k[2] == tf and base in per[k]]:
                        charts_w.trades(k3[0], k3[1], tf, base, per[k3][base], fr["df"]["open_time"].to_numpy(),
                                        btc_mod.FIVE_MIN if by_key[f"{k3[0]}@{k3[1]}"].get("confirm_5m") else None)
            except Exception as e:
                log(f"backtest chart data for {base} failed: {e}")
                charts_w = None
        log(f"researched {sym}")
        del pc, data, m5
    if program_cut is not None:                   # drop every program result of the coins done before the cut
        cut = {sspec.key(x) for x in program_cards if prog.number(x) in program_chosen}
        for store in (per, stress, stress2, var, dropped, plain5):
            for k3 in [k for k in store if f"{k[0]}@{k[1]}" in cut]:
                del store[k3]
        program_skipped += [x for x in program_cards if sspec.key(x) in cut]
        program_why = {k: f"dropped tonight: the run was too long before {program_cut}" for k in program_chosen}
        program_chosen = []

    # ---------- evidence per strategy version x timeframe ----------
    wins = {tf: rs.windows(min(a for a, _ in sp), max(b for _, b in sp), int(R["walk_forward_windows"]))
            for tf, sp in spans.items()}
    confirm_keys = {sspec.key(x) for x in strategies if x.get("confirm_5m")}

    def wins_for(k3):               # 5m-confirmed cells: walk-forward windows over the 5m period (their only data)
        return wins.get("5m", wins[k3[2]]) if f"{k3[0]}@{k3[1]}" in confirm_keys else wins[k3[2]]
    evals = {k3: rs.evaluate(per[k3], stress.get(k3, {}), var.get(k3, {}), wins_for(k3), R, V["min_coin_trades"])
             for k3 in per}
    mc_runs = int(R.get("monte_carlo_runs", 1000))
    mc_limit = min(float(R.get("monte_carlo_max_dd_r", cfg["risk"]["strategy_max_dd_r"])),
                   float(cfg["risk"]["strategy_max_dd_r"]))           # never looser than the risk engine's limit
    for k3, ev in evals.items():                     # Phase 18 B: trade-order shuffling + rule significance
        ev["monte_carlo"] = rs.monte_carlo([t["r"] for tr in per[k3].values() for t in tr], mc_runs)
        ev["rules"] = rs.rule_significance(ev["all"], dropped.get(k3, {}), V["min_trades"])
        ev["stress_2x"] = rs.short(rs.stats([t for tr in stress2.get(k3, {}).values() for t in tr]))
    bias_found = {k: v for k, v in (bias_out or {}).get("findings", {}).items()}
    logdf = sc.load_log()
    # PR 3: the operator's promotions (taps under the weekly review / config.yaml -> promotions); the cells that were
    # PAPER only because of a promotion until now (reports/promotions_state.json)
    WR = wrv.settings(cfg.get("weekly_review"))
    promo_state_path = os.path.join(sc.REPORTS, "promotions_state_offline.json" if args.offline
                                    else "promotions_state.json")
    prev_via = set((load_json(promo_state_path) or {}).get("via_promotion") or [])
    fwd = sc.forward_stats(logdf)
    paper = paper_results(logdf)
    AP = ap.settings(cfg.get("approval"))
    approvals, approval_problems = ap.parse_approvals(cfg.get("approvals"))
    approval_warnings, eligible_cells = [], []
    reeval = fgt.REEVAL_ORIGIN.format(v=FG["rules_version"])   # Phase 19 A: every cell judged again by the family
    tested_now = [(k[0], k[1], k[2], "lab" if by_key[f"{k[0]}@{k[1]}"].get("lab") else "library") for k in sorted(per)]
    trial_rows, trial_new = update_trials(registry, tested_now + [(k[0], k[1], k[2], reeval) for k in sorted(per)],
                                          now_txt, args.offline)
    alpha = float(R.get("trials_alpha", 0.05))
    trial_bar = (trl.need_t(len(trial_rows), alpha), len(trial_rows))
    log(f"Trials counter: {len(trial_rows)} strategy / version / timeframe tests ({len(trial_new)} new) - "
        f"PAPER_TRADING needs t >= {trial_bar[0]:.2f}")

    # ---------- lifecycle ----------
    results, cells = {}, {}
    for k3, ev in evals.items():
        sid, ver, tf = k3
        s = by_key[f"{sid}@{ver}"]
        raw = ev.pop("_raw")
        V = playbook_bar(V_all, s, cfg)            # step 3: the playbook's stricter bar for its own strategies
        base_status, reasons, need = lc.judge(raw["st"], raw["dev"], raw["val"], fwd.get(k3), V,
                                              lc.retune_penalty(registry, s, V["retune_penalty_r"]),
                                              ev["median_cost_r"])
        twin = None
        if s.get("confirm_5m"):               # the fair twin: same signals, no 5m check, same period, same 5m bars
            twin = rs.evaluate(plain5.get(k3, {}), {}, {}, wins_for(k3), R, V["min_coin_trades"]) if k3 in plain5 else None
            if twin:
                twin.pop("_raw")
        elif s.get("control_twin"):
            twin = next((e for k, e in evals.items() if k[0] == s["control_twin"] and k[2] == tf), None)
        checked = f"{sid}@{ver}" in (bias_out or {}).get("checked", {})
        paper_ok, paper_reasons = lc.paper_gate(base_status, ev, twin, R, trial_bar, mc_limit, bias_checked=checked)
        if s.get("control_twin") and twin is None:
            paper_ok, paper_reasons = False, paper_reasons + ["control twin was not tested"]
        # Phase 19 A: the same cell judged by the family table - shown side by side; it decides only when active
        group = fgt.group_of(s["family"], FG)
        fm = fgt.measure([t for tr in per[k3].values() for t in tr], FG)
        new_base, new_reasons, _ = lc.judge(raw["st"], raw["dev"], raw["val"], fwd.get(k3), V,
                                            lc.retune_penalty(registry, s, V["retune_penalty_r"]), ev["median_cost_r"],
                                            dd_checks=fgt.dd_reasons(fm, group, FG, V))
        new_ok, new_paper = lc.paper_gate(new_base, ev, twin, R, trial_bar,
                                          mc_limit if fgt.uses_whole_history_mc(group, FG) else None, bias_checked=checked)
        if s.get("control_twin") and twin is None:
            new_ok, new_paper = False, new_paper + ["control twin was not tested"]
        limits = fgt.live_limit(fm, group, FG, cfg["risk"]["strategy_max_dd_r"], R["paper_max_dd_r"])
        fam_gate = dict(group=group, family=s["family"], old=fgt.verdict(base_status, paper_ok),
                        new=fgt.verdict(new_base, new_ok), metrics=fm, limits=limits, mode=fg_mode,
                        new_reasons=new_reasons + (new_paper if new_base == "VALIDATION" else []))
        R_cell = R
        if fg_mode == "active":
            base_status, reasons, paper_ok, paper_reasons = new_base, new_reasons, new_ok, new_paper
            R_cell = dict(R, paper_max_dd_r=limits["paper_r"])
        ck = f"{sid}@{ver}|{tf}"
        prev = registry["cells"].get(ck, {})
        rec = lc.paper_record(paper.get(k3, []))
        status, note, failed = lc.next_status(prev.get("status"), base_status, paper_ok, rec,
                                              int(prev.get("failed_runs") or 0), R_cell)
        AP_c = dict(AP, min_paper_signals=max(AP["min_paper_signals"], int(((cfg.get("playbook") or {}).get(
            "validation") or {}).get("min_paper_signals", 0)))) if s.get("gate") == "playbook" else AP
        if ck in prev_via and not (base_status == "VALIDATION" and paper_ok):
            # PAPER by the operator's promotion only: LIVE also needs the full pass bar - never eligible from here
            if approvals.get(ck):
                approval_warnings.append(f"{ck}: approval listed, but this cell is PAPER only through a promotion - "
                                         "LIVE also needs the full backtest pass bar")
        else:
            status, note = approval_step(ck, status, note, rec, ev, approvals, AP_c, approval_warnings, eligible_cells,
                                         bool(s.get("lab")))
        bias_txt = bias.tag("; ".join(bias.summary(bias_found.get(f"{sid}@{ver}", []))[:3])) or next(
            (c["bias"] for k2, c in registry["cells"].items() if k2.split("|")[0] == f"{sid}@{ver}"
             and bias.sticky(c.get("bias"))), "")
        if bias_txt:                                  # sticky: a BIASED version never passes again
            status, note = lc.biased_status(status, bias_txt)
            if ck in eligible_cells:
                eligible_cells.remove(ck)
            reasons = [note] + reasons
            fam_gate.update(old="FAILED", new="FAILED")
        fam_gate["changed"] = fam_gate["old"] != fam_gate["new"]
        results[k3] = status
        cells[ck] = dict(strategy=sid, version=ver, tf=tf, status=status, base_status=base_status, lab=bool(s.get("lab")),
                         t_stat=ev["t_stat"], need_t=round(trial_bar[0], 3),
                         reasons=reasons, paper_gate_failed=paper_reasons if base_status == "VALIDATION" else [],
                         note=note, failed_runs=failed, required_avg_r=round(need, 3),
                         beats_twin=lc.twin_compare(ev, twin, R) if twin else None,
                         twin_same_window=dict(all=twin["all"], validate=twin["validate"])
                         if twin and s.get("confirm_5m") else None,
                         history_from=fmt_day(min(t["entry_time"] for tr in per[k3].values() for t in tr))
                         if any(per[k3].values()) else None,
                         paper=rec, evidence=ev, bias=bias_txt or None,
                         rules_adding_nothing=[r for r in ev["rules"] if r["adds"] is False],
                         family_gate=fam_gate)

    # ---------- failure attribution per strategy version x timeframe (section 17) ----------
    for ck, cell in cells.items():
        k3 = (cell["strategy"], cell["version"], cell["tf"])
        a = att.summarize([t for tr in per[k3].values() for t in tr], A)
        dev, val = cell["evidence"]["develop"], cell["evidence"]["validate"]
        a["strategy_level"] = (["structural_change: profitable in the develop part, losing in the validate part"]
                               if min(dev["n"], val["n"]) >= 10 and dev["avg_r"] > 0 > val["avg_r"] else [])
        cell["attribution"] = a
    for ck, cell in cells.items():
        others = {c["tf"]: c["evidence"]["all"]["avg_r"] for c in cells.values()
                  if c["strategy"] == cell["strategy"] and c["version"] == cell["version"] and c["tf"] != cell["tf"]
                  and c["evidence"]["all"]["n"] >= V["min_trades"]}
        stops = [v for v in cell["evidence"]["perturbation"]["variants"] if v["change"].startswith("stop")]
        cell["attribution"]["diagnosis"] = att.diagnose(cell["attribution"], others, A, stops)
    lessons = {}
    for ck, cell in cells.items():
        for tag in cell["attribution"]["systematic"]:
            lessons.setdefault(tag, []).append(ck)
    candidate_lessons = [dict(tag=t, cells=v, evidence=f"systematic in {len(v)} strategy/timeframe tests")
                         for t, v in sorted(lessons.items(), key=lambda x: -len(x[1])) if len(v) >= 2]
    missed = []
    for m in moves_all:
        found = move_found.get(m["key"], {})
        missed.append(dict(coin=m["coin"], signal_coin=m["signal_coin"], regime=m.get("regime"), direction="up" if m["dir"] == 1 else "down",
                           size_atr=m["size_atr"], pct=m["pct"],
                           start_utc=pd.to_datetime(m["start_ms"], unit="ms").strftime("%Y-%m-%d %H:%M"),
                           end_utc=pd.to_datetime(m["end_ms"], unit="ms").strftime("%Y-%m-%d %H:%M"),
                           verdict=att.move_verdict(found),
                           findings={k: v for k, v in sorted(found.items()) if v not in ("no setup", "no candles")},
                           strategies_checked=len(found)))

    # ---------- PR 3: promotions to PAPER (the operator's tap) and demotions (by the paper record) ----------
    jrv = load_json(os.path.join(sc.REPORTS, "journal_review.json")) or {}
    number_of = wrv.strategy_numbers({sspec.key(c): prog.number(c) for c in program_cards}, by_key)
    promos, promo_unknown = wrv.known_promotions(wrv.parse_promotions(cfg.get("promotions"), jrv.get("decisions")),
                                                 number_of)            # every card of this run (program, library, lab)
    promo_active, promo_demoted, promo_refused = wrv.active_promotions(promos, logdf, number_of, WR)
    promo_refused += promo_unknown

    def status_of(ck):
        sid, rest = ck.split("@", 1)
        k3 = (sid, rest.split("|")[0], rest.split("|")[1])
        return results.get(k3) or (registry["cells"].get(ck) or {}).get("status")
    biased = {ck for ck, c in registry["cells"].items() if bias.sticky(c.get("bias"))} | \
        {ck for ck, c in cells.items() if c.get("bias")}
    to_paper, release, via = wrv.promotion_moves(promo_active, prev_via, status_of, biased)
    promo_changes = []
    for ck in to_paper + release:
        sid, rest = ck.split("@", 1)
        ver, tf = rest.split("|")
        new = "PAPER_TRADING" if ck in to_paper else (cells[ck]["base_status"] if ck in cells else "BACKTESTING")
        why = ("promoted to PAPER by the operator (weekly review): PAPER only on " + ", ".join(promo_active[ck])
               if ck in to_paper else "promotion ended (demoted by its paper record, or taken back) - back to testing")
        if (sid, ver, tf) in results:
            results[(sid, ver, tf)] = new
            cells[ck].update(status=new, note=why)
        elif ck in registry["cells"]:
            old = registry["cells"][ck].get("status")
            registry["cells"][ck].update(status=new, since_utc=now_txt)
            promo_changes.append(dict(key=f"{sid}@{ver}", tf=tf, old=old, new=new, why=why))
    log(f"Promotions: {len(promo_active)} cell(s) in force ({len(to_paper)} new, {len(release)} released), "
        f"{len(promo_demoted)} demoted, {len(promo_refused)} not applied")
    with open(promo_state_path, "w") as f:              # read by the hourly scan and the live watcher
        json.dump(dict(updated_utc=now_txt, active={k: promo_active[k] for k in via}, via_promotion=via,
                       demoted=promo_demoted, refused=promo_refused), f, indent=1)

    tested = [x for x in strategies if any(k[0] == x["id"] and k[1] == x["version"] for k in per)]
    registry, new_exp, changes = lc.update(registry, tested, fps, results, now_txt)
    for c in changes:
        cell = cells[f"{c['key']}|{c['tf']}"]
        c["why"] = cell["note"] or "; ".join(cell["reasons"] + cell["paper_gate_failed"])
    changes += promo_changes
    for ck, c in cells.items():
        ev, wf = c["evidence"], c["evidence"]["walk_forward"]
        registry["cells"][ck].update(
            trades=ev["all"]["n"], avg_r=ev["all"]["avg_r"], profit_factor=ev["all"]["pf"],
            max_dd_r=ev["all"]["max_dd_r"], train_avg_r=ev["develop"]["avg_r"], test_avg_r=ev["validate"]["avg_r"],
            required_avg_r=c["required_avg_r"], beats_twin=c["beats_twin"],
            gates_failed="; ".join(c["reasons"]), history_from=c["history_from"],
            walk_forward=f"{wf['positive']}/{wf['judged']}", stress_avg_r=ev["stress"]["avg_r"],
            perturb_worst=(f"{ev['perturbation']['worst']['change']}: {ev['perturbation']['worst']['avg_r']:+.3f}R"
                           if ev["perturbation"]["worst"] else None),
            positive_coins=len(ev["positive_coins"]), median_cost_r=ev["median_cost_r"],
            overfit="; ".join(ev["overfit"]) or None, paper_gate_failed="; ".join(c["paper_gate_failed"]) or None,
            paper_signals=c["paper"]["n"], failed_runs=c["failed_runs"], bias=c["bias"],
            mc_dd95_r=(ev.get("monte_carlo") or {}).get("dd95_r"), mc_streak95=(ev.get("monte_carlo") or {}).get("streak95"),
            rules_adding_nothing="; ".join(f"{r['label']} ({r['rule']})" for r in c["rules_adding_nothing"]) or None,
            stress2_avg_r=(ev.get("stress_2x") or {}).get("avg_r"), family_group=c["family_gate"]["group"],
            family_verdict=c["family_gate"]["new"],
            mc_dd95_per_100_r=(c["family_gate"]["metrics"].get("window") or {}).get("dd95_r"))
    os.makedirs(os.path.dirname(reg_path), exist_ok=True)
    lc.registry_to_frame(registry).to_csv(reg_path, index=False)

    # ---------- Forward Test Program: carried cells + the per-coin results file (engine/program.py) ----------
    prev_research = sc.load_research(args.offline) or {}
    carried = prog.carry(prev_research.get("cells"), program_skipped, registry["cells"], prev_research.get("run_utc"))
    all_cells = dict(carried, **cells)          # tonight's cells + the program cells not tested tonight
    program_out = None
    if program_cards:
        p_next, _ = prog.batch(program_cards, registry["cells"], PG["strategies_per_night"])
        p_path = os.path.join(sc.REPORTS, "program_offline.json" if args.offline else "program.json")
        p_prev = None
        if os.path.exists(p_path):
            try:
                with open(p_path) as f:
                    p_prev = json.load(f)
            except ValueError:
                pass
        program_out = prog.table(p_prev, program_cards, {k: c for k, c in cells.items()
                                                         if prog.is_program(by_key[f"{c['strategy']}@{c['version']}"])},
                                 per, V_all["min_coin_trades"], now_txt, program_chosen, program_why, p_next)
        with open(p_path, "w") as f:
            json.dump(program_out, f, indent=1, default=float)
        with open(p_path[:-5] + ".md", "w") as f:
            f.write(prog.render(program_out))
        log(f"Forward Test Program: {len(program_out['cells'])} cell(s) in {os.path.relpath(p_path, sc.ROOT)}, "
            f"{len(carried)} carried from {prev_research.get('run_utc') or '-'}; next night: {p_next}")
    if charts_w is not None:
        try:
            charts_w.finish(cells, now_txt)
        except Exception as e:
            log(f"backtest chart index failed: {e}")
    base_url = btc_mod.pages_base(cfg)
    pine_dir = os.path.join(sc.REPORTS, "pine_offline" if args.offline else "pine")

    def pine_for(ck):                                  # Phase 18 D: every approval pack links its Pine script
        c = cells[ck]
        try:
            path, _ = pine_export.write(by_key[f"{c['strategy']}@{c['version']}"], c["tf"], cfg,
                                        per.get((c["strategy"], c["version"], c["tf"]), {}), now_txt, pine_dir,
                                        "research history (approval pack)")
            return os.path.relpath(path, sc.ROOT)
        except Exception as e:
            log(f"Pine export for the pack of {ck} failed: {e}")
            return None
    packs = write_packs(cells, eligible_cells, by_key, registry, AP, now_txt, args.offline,
                        hourly_report(args.offline) if eligible_cells else None, started, base_url, pine_for)
    approval_out = dict(eligible=packs, approved=sorted(ck for ck, c in cells.items() if c["status"] == "APPROVED"),
                        listed=sorted(approvals), warnings=approval_warnings + approval_problems
                        + [f"{k}: approval listed but this strategy version / timeframe was not researched this run"
                           for k in sorted(set(approvals) - set(cells))], settings=AP)
    pine_out = export_approved(cells, per, by_key, cfg, now_txt,
                               os.path.join(sc.REPORTS, "pine_offline" if args.offline else "pine"))
    approval_out["pine"] = pine_out
    try:
        shadow_rows = write_shadow(cells, now_txt, args.offline)
    except OSError as e:
        log(f"family gates shadow log not written: {e}")
        shadow_rows = 0
    if not args.offline:
        sc.write_experiments(new_exp, registry)
        sc.write_lifecycle_log(changes, started)
        write_missed(missed, started, A, mem.review_days(cfg.get("memory"), "missed_trades"))
        write_sources(tested, started, mem.review_days(cfg.get("memory"), "research_sources"))

    # ---------- regime playbook (Phase 17 B): measured results per regime -> memory/playbook.md (weekly) ----------
    fam_of = {k: x["family"] for k, x in by_key.items()}
    fam_of.update({f"{x['id']}@{x['version']}": x["family"] for x in program_skipped})
    playbook, pb_matrix = pbk.build(all_cells, fam_of, rg.LABELS), pbk.matrix(all_cells, fam_of)
    pb_path = os.path.join(sc.REPORTS, "playbook_offline.md") if args.offline else os.path.join(sc.MEMORY, "playbook.md")
    if args.offline or started.weekday() == 6 or not os.path.exists(pb_path):       # Sundays (and the first time)
        os.makedirs(os.path.dirname(pb_path), exist_ok=True)
        with open(pb_path, "w") as f:
            f.write(pbk.render(playbook, now_txt, rg.LABELS, pb_matrix) + "\n")

    # ---------- monthly clean-up (Phase 17 D): add only - retire dead cards, list duplicate / old lessons ----------
    cleanup_out = None
    if started.day == 1 or args.cleanup:
        def _text(p):
            if not os.path.exists(p):
                return ""
            with open(p) as f:
                return f.read()
        ret_path = os.path.join(sc.MEMORY, "retired_cards.csv")
        cleanup_out = cln.run(registry, _text(ret_path), _text(os.path.join(sc.MEMORY, "lessons.md")),
                              dict(cells=cells), started)
        if args.offline:
            with open(os.path.join(sc.REPORTS, "cleanup_offline.json"), "w") as f:
                json.dump(cleanup_out, f, indent=1)
        else:
            os.makedirs(sc.MEMORY, exist_ok=True)
            if cleanup_out["dead"]:
                with open(ret_path, "a") as f:
                    f.write(cln.retired_rows(cleanup_out, not os.path.exists(ret_path)))
            log_path = os.path.join(sc.MEMORY, "cleanup_log.md")
            with open(log_path, "a") as f:
                f.write(("" if os.path.exists(log_path) and os.path.getsize(log_path) else
                         "# Monthly clean-up log\n\nAppend-only (Phase 17 D). What the monthly clean-up retired and "
                         "which lessons it asks the daily review to merge or re-check. Nothing is ever deleted.\n")
                        + cln.log_text(cleanup_out))
        log(f"Monthly clean-up: {len(cleanup_out['dead'])} dead card(s) retired, "
            f"{len(cleanup_out['duplicates'])} possible duplicate lesson pair(s), {len(cleanup_out['rechecks'])} re-check(s)")

    # ---------- idea factories (Phase 17 C): pass rate per factory, the engine's variant search ----------
    factories = ideas.factory_stats(cells, by_key)
    lab_now = []
    lab_path = os.path.join(sc.ROOT, sspec.LAB_FILE)
    if os.path.exists(lab_path):
        try:
            with open(lab_path) as f:
                lab_now = [c for c in (yaml.safe_load(f) or []) if isinstance(c, dict)]
        except yaml.YAMLError:
            lab_now = None                                     # unreadable: no variants this run
    quota = dict(sspec.DEFAULT_QUOTA, **((cfg.get("lab") or {}).get("factory_quota") or {}))
    week = [c for c in lab_now or [] if c.get("factory") == "variant_search"
            and str(c.get("added") or "") >= (started - dt.timedelta(days=6)).strftime("%Y-%m-%d")]
    left = 0 if lab_now is None else max(0, int(quota["variant_search"]) - len(week))
    simpler, not_queued = ideas.simpler_cards(cells, by_key, started.date(), left, rg.LABELS, sc.TF_ORDER,  # 18 B
                                              lab_now or [])
    new_variants = simpler + ideas.variant_cards(cells, by_key, started.date(), left - len(simpler), rg.LABELS,
                                                 sc.TF_ORDER, (lab_now or []) + simpler)
    if new_variants and not args.offline:
        append_lab(lab_path, new_variants)
    log(f"Variant search: {len(new_variants)} new lab card(s) ({left} allowed this week)"
        + (" - offline: not written" if args.offline and new_variants else ""))

    # ---------- Failure Lab (2026-10-10): repairs for the loss tags, learning which repairs work ----------
    FL = flab.settings(cfg.get("failure_lab"))
    fl_path = os.path.join(sc.REPORTS, "failure_lab_offline.json" if args.offline else "failure_lab.json")
    fl_rows, fl_pending = flab.results(cells, by_key, (load_json(fl_path) or {}).get("results"), now_txt)
    week_f = [c for c in lab_now or [] if c.get("factory") == "failure"
              and str(c.get("added") or "") >= (started - dt.timedelta(days=6)).strftime("%Y-%m-%d")]
    left_f = 0 if lab_now is None or not FL["enabled"] else \
        min(int(FL["per_run"]), max(0, int(quota["failure"]) - len(week_f)))
    repairs, fl_considered = flab.cards_for(cells, by_key, started.date(), left_f, rg.LABELS, sc.TF_ORDER,
                                            flab.scoreboard(fl_rows)[0], FL, (lab_now or []) + new_variants)
    if repairs and not args.offline:
        append_lab(lab_path, repairs)
    new_variants += repairs                                    # counted with the other new lab cards below
    failure_lab = flab.summary(fl_rows, repairs, fl_pending, fl_considered, left_f, FL)
    try:
        with open(fl_path, "w", encoding="utf-8") as f:
            json.dump(failure_lab, f, indent=1)
    except OSError as e:
        log(f"failure lab file not saved: {e}")
    log(f"Failure Lab: {len(repairs)} repair card(s) ({left_f} allowed tonight, {fl_considered} loss tag(s) worth a "
        f"repair), {len(fl_rows)} repair(s) judged, {len(fl_pending)} waiting"
        + (" - offline: not written" if args.offline and repairs else ""))

    # ---------- near-duplicates (Phase 20 lite 4): >= 70% of trades shared on a timeframe = one idea ----------
    ND = dupes.settings(R.get("near_duplicates"))
    near_dupes = dupes.find(per, dupes.age_order(registry["versions"], by_key), ND,
                            skip={k for k, x in by_key.items() if x.get("twin_of")})
    for ck, x in near_dupes.items():
        if ck in cells:
            cells[ck]["near_duplicate"] = x
        log(f"near-duplicate: {dupes.label(ck)} = {dupes.label(x['of'])} ({round(100 * x['overlap'])}% of "
            f"{x['trades']} trades shared)")

    # ---------- counts for the daily and weekly emails (email redesign) ----------
    counts = run_counts(started, runs_per_coin, tested, per, (lab_now or []) + new_variants, cells)
    src_path = os.path.join(sc.MEMORY, "research_sources.md")
    counts.update(learning_numbers(all_cells, len((lab_now or []) + new_variants),
                                   open(src_path, encoding="utf-8").read() if os.path.exists(src_path) else "",
                                   V["min_trades"]),
                  near_duplicates=len(near_dupes),
                  ideas=dupes.ideas({sspec.key(x): [k[2] for k in per if k[0] == x["id"] and k[1] == x["version"]]
                                     for x in tested}, near_dupes))
    try:
        save_counts(counts, args.offline)
    except OSError as e:
        log(f"research counts not saved: {e}")

    # ---------- report ----------
    history_out = {}
    for tf, h in hist.items():
        a, b = min(x[0] for x in h.values()), max(x[1] for x in h.values())
        years = (b - a) / (365 * rs.DAY_MS)
        history_out[tf] = dict(coins=len(h), **{"from": fmt_day(a), "to": fmt_day(b)},
                               bars=max(x[2] for x in h.values()),
                               note="" if years >= 1.99 else f"only {years:.1f} years - may miss a full bull/bear cycle")
        if sources.get(tf):
            history_out[tf]["source"] = "; ".join(f"{c}: {w}" for c, w in sorted(sources[tf].items())
                                                  if not w.startswith("OKX perpetual") or "Binance" in w) \
                or "OKX perpetual (all coins)"
    source = feed.name + (f" + OKX USDT perpetuals ({', '.join(okx_tfs)})" if okx_tfs else "")
    out = dict(run_utc=now_txt, duration_s=round(time.time() - t_start), data_source=source, coins=coins,
               skipped=skipped, history=history_out, settings=R, changes=changes,
               not_run={k: v for k, v in problems.items()}, rule_errors={k: sorted(v) for k, v in rule_errors.items()},
               walk_forward_windows={tf: [dict(start=fmt_day(a), end=fmt_day(b)) for a, b in w] for tf, w in wins.items()},
               attribution_settings=A, candidate_lessons=candidate_lessons, missed_moves=missed,
               approval=approval_out, cells=all_cells, playbook=playbook, playbook_matrix=pb_matrix,
               factories=factories, lead_lag=lead_lag, cleanup=cleanup_out, counts=counts,
               near_duplicates=near_dupes, near_duplicate_settings=ND,
               robustness=dict(bias=bias_out, monte_carlo=dict(runs=mc_runs, limit_r=mc_limit),
                               rules_skipped_coins=rules_skipped, time_budget_min=round(budget_s / 60),
                               simpler_queued=[dict(id=c["id"], variant_of=c["variant_of"], evidence=c["factory_evidence"])
                                               for c in simpler], simpler_not_queued=not_queued,
                               rules_adding_nothing={ck: c["rules_adding_nothing"] for ck, c in cells.items()
                                                     if c["rules_adding_nothing"]}),
               variant_search=dict(allowed=left, quota=quota["variant_search"],
                                   new=[dict(id=c["id"], variant_of=c["variant_of"], evidence=c["factory_evidence"])
                                        for c in new_variants if c.get("factory") == "variant_search"]),
               failure_lab=failure_lab,
               trials=dict(trl.summary(trial_rows, alpha), added_this_run=len(trial_new),
                           file=os.path.relpath(TRIALS, sc.ROOT)),
               family_gates=dict(rules_version=FG["rules_version"], mode=fg_mode, mode_text=fg_why,
                                 settings={k: (str(v) if isinstance(v, dt.date) else v) for k, v in FG.items()}, shadow_rows=shadow_rows,
                                 shadow_file=os.path.relpath(SHADOW, sc.ROOT),
                                 changed=sorted(ck for ck, c in cells.items() if c["family_gate"]["changed"]),
                                 live_limits={ck: c["family_gate"]["limits"] for ck, c in cells.items()}),
               lab=dict(file=sspec.LAB_FILE, cards=sorted(k for k, x in by_key.items() if x.get("lab")
                                                          and not prog.is_program(x)),
                        moved_to_library=moved),
               program=dict(file=sspec.PROGRAM_FILE, report="reports/program.md", tested_tonight=program_chosen,
                            why={str(k): v for k, v in program_why.items()},
                            next_night=(program_out or {}).get("next_night"), carried=sorted(carried),
                            cards=len(program_cards), settings=PG))
    path = os.path.join(sc.REPORTS, "research_offline.json" if args.offline else "research.json")
    json.dump(out, open(path, "w"), indent=1, default=float)
    if not args.offline:                   # roadmap step 5: per cell, the backtest result in each market regime
        with open(os.path.join(sc.REPORTS, "regime_fit.json"), "w") as f:     # (the live watcher downloads it)
            json.dump(rfit.table(all_cells), f, indent=0, sort_keys=True)
        # Feedback is derived after every decision, never consumed by the trading gates.
        try:
            from engine import learning_memory
            added, pending = learning_memory.refresh(sc.ROOT, dt.datetime.now(dt.timezone.utc), logdf, run=now_txt)
            log(f"Learning memory: {added} new reviews, {pending} pending")
        except Exception as exc:
            log(f"Learning memory refresh failed ({type(exc).__name__}). Check /memory and the research log.")
    # Diagnostic only, after all lifecycle decisions. Use a separate clock for prospective selection.
    try:
        from engine import robustness
        selected = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
        audit = robustness.publish(sc.REPORTS, args.offline, selected, now_txt, per, audit_offsets,
                                   confirm_keys, all_cells, len(trial_rows), alpha, logdf,
                                   context=dict(fingerprints=fps, sources=sources, costs=cfg["costs"],
                                                trade_plan=cfg["trade_plan"], confirmation=cfg.get("confirm_5m")))
        log(f"Robustness audit: {len(audit['locked'])} selections locked for forward review")
    except Exception as exc:
        log(f"Robustness report unavailable ({type(exc).__name__}: {exc})")
    n_status = pd.Series(list(results.values())).value_counts().to_dict() if results else {}
    log(f"Research done in {out['duration_s']} s: {len(cells)} strategy/timeframe cells - {n_status}")


if __name__ == "__main__":
    main()
