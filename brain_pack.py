#!/usr/bin/env python3
"""
The fact sheet for Claude's scheduled tasks (Phase 14; tasks/*.md).

Claude explains and researches - it never computes prices, results or statistics itself (AGENT_PROMPT.md
section 1). This prints every number a task needs, taken from the engine's own files:

  python publish_live.py --refresh      (first: fetch the NEWEST large report files, e.g. latest.json, research.json)
  python brain_pack.py briefing         (position book, market, signals, risk, events)
  python brain_pack.py daily            (+ last 24 hours: closed signals, losses and tags, lifecycle, reviews due,
                                          the strategy lab and the trials counter)
  python brain_pack.py weekly           (+ last 7 days, missed moves, candidate lessons, approval packs, SMC twins,
                                          the lab, the event calendar)

Read-only: it writes nothing (it only fetches the live-reports branch to check that the local copies are the newest).
If they are not, the fact sheet starts with "!!! STALE ENGINE FILES".
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys

import pandas as pd

from engine import digest
from engine import memory as mem

ROOT = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(ROOT, "reports")
MEMORY = os.path.join(ROOT, "memory")


def load_json(name):
    p = os.path.join(REPORTS, name)
    if not os.path.exists(p):
        return None
    with open(p) as f:
        return json.load(f)


def read(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def recent_files(folder, n=3):
    d = os.path.join(REPORTS, "claude", folder)
    names = sorted(x for x in os.listdir(d) if x.endswith(".md")) if os.path.isdir(d) else []
    return [f"reports/claude/{folder}/{x}" for x in names[-n:]]


def fmt_r(x):
    return "-" if x is None or x != x else f"{float(x):+.2f}R"


def target(kind, now):
    """Where this run's output goes (the Brain guard only accepts these names).
    briefing: Beijing date + the nearest slot 0820 / 1420 / 2120; daily and weekly: the UTC date (the morning
    [DAILY] email reads yesterday's review, the Sunday [WEEKLY] email reads that Sunday's research)."""
    if kind == "briefing":
        bj = now + dt.timedelta(hours=8)
        mins = bj.hour * 60 + bj.minute
        slot = min(("0820", 500), ("1420", 860), ("2120", 1280), key=lambda s: abs(mins - s[1]))[0]
        return f"reports/claude/briefings/{bj:%Y-%m-%d}-{slot}.md"
    return f"reports/claude/{kind}/{now:%Y-%m-%d}.md"


def calendar_lines(now, days=90):
    """events.yaml as the weekly task needs it: what is listed for the next 90 days, how each date was checked,
    and which months have no NFP / CPI / PCE / FOMC entry yet."""
    from engine import risk as rk
    out = ["", f"## Event calendar (events.yaml) - next {days} days, and what looks missing"]
    try:
        items = rk.load_calendar(os.path.join(ROOT, rk.CALENDAR_FILE))
    except ValueError as e:
        return out + [f"- ! {e}"]
    t0, t1 = now.strftime("%Y-%m-%d"), (now + dt.timedelta(days=days)).strftime("%Y-%m-%d")
    listed = [e for e in items if t0 <= str(e.get("utc", ""))[:10] <= t1]
    out += [f"- {e.get('utc')} UTC {e.get('type')}: {e.get('name')} (check: {e.get('check', '-')})" for e in listed] \
        or ["- nothing listed"]
    months = sorted({(now + dt.timedelta(days=d)).strftime("%Y-%m") for d in range(0, days + 1, 7)}
                    - {now.strftime("%Y-%m")})             # the current month may already be past its releases
    for m in months:
        have = {e.get("type") for e in items if str(e.get("utc", "")).startswith(m)}
        miss = [t for t in ("NFP", "CPI", "PCE") if t not in have]
        if miss:
            out.append(f"- {m}: no {', '.join(miss)} entry yet (FOMC meets 8 times a year - check its calendar)")
    return out


def lab_lines(now, research):
    """Phase 17: where candidates go (strategies_lab.yaml), how many may still be added, what exists already, the
    trials counter, and how the lab cards are doing."""
    import yaml
    from engine import brain
    from engine import strategy_spec as sspec
    out = ["", "## Strategy lab (strategies_lab.yaml) - where your candidate cards go"]
    try:
        lab = brain._cards(read(os.path.join(ROOT, sspec.LAB_FILE)))
        lib = brain._cards(read(os.path.join(ROOT, sspec.LIBRARY_FILE)))
    except (yaml.YAMLError, ValueError) as e:
        return out + [f"- ! the lab or library file is not readable ({e}) - add no card, say so in your output"]
    days = [brain._day(c.get("added")) for c in lab if isinstance(c, dict)]
    today = now.date()
    n_day = sum(d == today for d in days)
    n_week = sum(d is not None and today - dt.timedelta(days=6) <= d <= today for d in days)
    left = max(0, min(brain.LAB_PER_DAY - n_day, brain.LAB_PER_WEEK - n_week))
    out += [f"- cards in the lab: {len(lab)} · added today: {n_day} of {brain.LAB_PER_DAY} · last 7 days: {n_week} of "
            f"{brain.LAB_PER_WEEK} · you may add at most {left} card(s) now (a control twin counts)",
            f"- write each card with added: \"{today}\", status: FORMALIZED, evidence_class, source, targets (first "
            f">= {sspec.MIN_TP1_R:g}R), a changelog line, and a control twin (twin_of) for an SMC / 5m ingredient"]
    latest = {}
    for c, where in [(c, "library") for c in lib] + [(c, "lab") for c in lab]:
        if isinstance(c, dict) and c.get("id"):
            old = latest.get(c["id"])
            try:
                if old is None or sspec._vkey(c.get("version")) > sspec._vkey(old[0]):
                    latest[c["id"]] = (str(c.get("version")), where)
            except ValueError:
                pass
    out += ["- existing ids (latest version): " + "; ".join(f"{k} v{v} ({w})" for k, (v, w) in sorted(latest.items()))]
    tr = (research or {}).get("trials")
    out += [f"- trials counter: {tr['total']} tests so far; PAPER_TRADING needs t >= {tr['need_t']:.2f} - every new "
            "card raises this bar for all" if tr else "- trials counter: not available yet (next research run)"]
    cells = [(k, c) for k, c in ((research or {}).get("cells") or {}).items() if c.get("lab")]
    out += [f"- lab cell {k}: {c['status']} · {c['evidence']['all']['n']} trades, {fmt_r(c['evidence']['all']['avg_r'])}"
            f" · t {c.get('t_stat') if c.get('t_stat') is not None else '-'}" for k, c in sorted(cells)[:30]] \
        or ["- no lab card has been researched yet"]
    return out


def feed_lines(now, kind):
    """reports/feeds.json (fetched hourly by GitHub Actions - this environment cannot open news sites)."""
    f = load_json("feeds.json")
    out = ["", "## Outside feeds (reports/feeds.json - fetched by GitHub Actions every hour)"]
    if f is None:
        return out + ["- not available yet (the hourly scan writes it) - say so; do not guess the news"]
    age = (now - pd.Timestamp(f["generated_utc"], tz="UTC").to_pydatetime()).total_seconds() / 3600
    out += [f"- fetched {f['generated_utc']} UTC ({age:.1f} hours ago)" + (" - STALE: say so" if age > 2.5 else ""),
            f"- ! {f.get('note')}"]
    out += [f"- source {k}: {v['status']}" + (f" ({v.get('error')})" if v.get("error") else "")
            for k, v in (f.get("sources") or {}).items() if v["status"] != "ok"]
    fg = f.get("fear_greed")
    out.append(f"- Fear & Greed: {fg['value']} ({fg['label']}), yesterday {fg.get('yesterday')}; last 7 days "
               + ", ".join(str(d["value"]) for d in fg.get("last_7_days") or []) if fg else "- Fear & Greed: not available")
    hours = 12 if kind == "briefing" else 24 if kind == "daily" else 24 * 7
    since = (now - dt.timedelta(hours=hours)).strftime("%Y-%m-%d %H:%M")
    news = [x for x in f.get("news") or [] if (x.get("utc") or "") >= since][:25 if kind != "weekly" else 40]
    out += [f"### Headlines, last {hours} hours (CLAIMs - quote with source and link, never as evidence)"]
    out += [f"- {x['utc']} {x['source']}: {x['title']}" + (f" [coins: {', '.join(x['coins'])}]" if x.get("coins") else "")
            + (f" - {x['link']}" if x.get("link") else "") for x in news] or ["- none in this period"]
    b = f.get("binance") or {}
    out += ["### Binance announcements (newest first)"]
    for k in ("listing", "delisting", "maintenance"):
        out += [f"- {k}: {x['utc']} {x['title']}" + (f" [coins: {', '.join(x['coins'])}]" if x.get("coins") else "")
                + (f" - {x['link']}" if x.get("link") else "") for x in (b.get(k) or [])[:5]]
    if not any(b.get(k) for k in ("listing", "delisting", "maintenance")):
        out.append("- none (or not available - see the sources above)")
    out += ["### Deribit options: next expiries (08:00 UTC; open interest in coins; max pain = the strike where "
            "option buyers would get the least)"]
    out += [f"- {x['currency']} {x['expiry_utc']} ({x['hours_left']:.0f} h): open interest {x['open_interest']:,} "
            f"(calls {x['calls']:,} / puts {x['puts']:,}, put/call {x['put_call']}), "
            + (f"~${x['notional_usd'] / 1e9:.2f}bn, " if x.get("notional_usd") else "") + f"max pain {x['max_pain']:,.0f}"
            for x in f.get("deribit") or []] or ["- not available"]
    return out


LIVE_FILES = ["reports/latest.json", "reports/research.json", "reports/smc.json", "reports/regime.json",
              "reports/features.json", "reports/data_quality.json", "reports/feature_evidence.json"]


def live_status(root=ROOT, remote="origin", branch="live-reports"):
    """The newest live-reports commit vs the local copies: dict(commit, differs=[paths], missing=[paths]),
    or None when the branch cannot be fetched."""
    def git(*a):
        return subprocess.run(["git", *a], cwd=root, capture_output=True, text=True)
    if git("fetch", "--quiet", "--depth=1", remote, branch).returncode != 0:
        return None
    out = dict(commit=git("log", "-1", "--format=%s", "FETCH_HEAD").stdout.strip(), differs=[], missing=[])
    for path in LIVE_FILES:
        remote_blob = git("rev-parse", "--verify", "--quiet", f"FETCH_HEAD:{path}").stdout.strip()
        if not remote_blob:
            continue
        if not os.path.exists(os.path.join(root, path)):
            out["missing"].append(path)
        elif git("hash-object", path).stdout.strip() != remote_blob:
            out["differs"].append(path)
    return out


def md_updated(text):
    """'2026-09-25 10:18' from the '**Updated:** ... (2026-09-25 10:18 UTC)' line of reports/latest.md."""
    m = re.search(r"\*\*Updated:\*\*.*?\((\d{4}-\d{2}-\d{2} \d{2}:\d{2}) UTC\)", text or "")
    return m.group(1) if m else None


def stale_warnings(rep, md_text, live):
    """Why the local engine files may be old copies (Claude's task sessions keep files from earlier runs)."""
    w = []
    gen, upd = (rep or {}).get("generated_utc"), md_updated(md_text)
    if rep is not None and gen and upd and upd > gen:
        w.append(f"reports/latest.json is from {gen} UTC, but reports/latest.md on main was updated {upd} UTC - "
                 "the local latest.json is an OLD copy")
    if live:
        for p in live["differs"]:
            w.append(f"{p} is not the newest copy on live-reports ({live['commit']})")
        for p in live["missing"]:
            w.append(f"{p} is missing locally but exists on live-reports ({live['commit']})")
    return w


def playbook_lines(rep, research):
    """Phase 17 B: the playbook (measured results per regime) for the regimes our signal coins are in now."""
    from engine import playbook as pbk
    now_labels = {}
    coins = ((rep.get("regime") or {}).get("coins") or {})
    for c in (rep.get("universe") or {}).get("signal") or []:
        for tf in ("4h", "1h"):
            lab = (((coins.get(c) or {}).get("timeframes") or {}).get(tf) or {}).get("label")
            if lab:
                now_labels.setdefault(lab, []).append(f"{c} {tf}")
    out = ["", "## Playbook for the regimes right now (memory/playbook.md - backtest facts per regime, not signals)"]
    pb = (research or {}).get("playbook")
    if not pb:
        return out + ["- not available yet (written by the daily research run)"]
    for lab, where in sorted(now_labels.items(), key=lambda x: -len(x[1])):
        out += [f"### {lab} - now on {', '.join(where)}"] + pbk.section(lab, pb)[1:-1]
    return out if now_labels else out + ["- no regime information in the engine report"]


def edge_lines_for(research, statuses=("VALIDATION", "PAPER_TRADING", "APPROVED")):
    """Phase 17 B: the edge blocks (why it should work) of the cards that are furthest along, and of lab cards."""
    import yaml
    from engine import strategy_spec as sspec
    cards = {}
    for name in (sspec.LIBRARY_FILE, sspec.LAB_FILE):
        try:
            for c in yaml.safe_load(read(os.path.join(ROOT, name)) or "") or []:
                if isinstance(c, dict):
                    cards[f"{c.get('id')}@{c.get('version')}"] = c
        except yaml.YAMLError:
            pass
    cells = (research or {}).get("cells") or {}
    keys = sorted({f"{c['strategy']}@{c['version']}" for c in cells.values()
                   if c.get("status") in statuses or c.get("lab")})
    out = ["", "## Edge blocks (why each strategy should work - hypotheses; the engine's numbers test them)"]
    for k in keys:
        c = cards.get(k) or {}
        e = sspec.edge_lines(c)
        out += [f"- {k}:"] + ([f"  - {x}" for x in e] or ["  - NO EDGE BLOCK - say so; a strategy without an edge is "
                                                          "a pattern, not an idea"])
    missing = sorted(k for k, c in cards.items() if not c.get("twin_of") and not sspec.edge_lines(c))
    if missing:
        out.append("- cards without an edge block: " + ", ".join(missing))
    return out if len(out) > 2 else out + ["- no strategy in VALIDATION / PAPER / APPROVED and no lab card yet"]


def curriculum_lines():
    """Phase 17 B item 8: today's reading-plan item (memory/curriculum.md) for the daily review."""
    from engine import curriculum as cur
    plan = cur.parse_plan(read(os.path.join(MEMORY, "curriculum.md")))
    done = cur.studied(read(os.path.join(MEMORY, "research_sources.md")))
    item = cur.next_item(plan, done)
    out = ["", "## Today's curriculum item (memory/curriculum.md - study it, then ONE research_sources record titled "
           "'[id] ...' and at most ONE hypothesis in experiments.md)"]
    if item is None:
        return out + ["- the reading plan is empty"]
    out += [f"- {item['id']} ({item['kind']}): {item['title']}" + (f" - studied before on {done[item['id']]}"
                                                                   if item["id"] in done else " - not studied yet")]
    out += [f"  {ln}" for ln in item["lines"]]
    out.append(f"- plan: {len(plan)} items, {sum(x['id'] in done for x in plan)} studied at least once. The reference "
               "is from memory: check it on the real source; if you cannot open it, say so and do not cite it.")
    return out


def project_lines():
    """Phase 18 A item 3: this week's reference project (memory/curriculum.md, R1-R8) for the weekly research."""
    from engine import curriculum as cur
    text = read(os.path.join(MEMORY, "curriculum.md"))
    plan = cur.parse_projects(text)
    done = cur.studied(read(os.path.join(MEMORY, "research_sources.md")))
    item = cur.next_item(plan, done)
    out = ["", "## This week's reference project (memory/curriculum.md - study it, then ONE research_sources record "
           "titled '[Rx] <project>' and at most ONE hypothesis in experiments.md; ideas only, never copy code)"]
    if item is None:
        return out + ["- no reference project in the plan"]
    out += [f"- {item['id']}: {item['title']}" + (f" - studied before on {done[item['id']]}" if item["id"] in done
                                                   else " - not studied yet")]
    out += [f"  {ln}" for ln in item["lines"]]
    out.append("- the record names: the link you opened, the date and commit / release studied, what we take, what "
               "we deliberately do NOT take, and the licence. Could not open it? Say so and cite nothing.")
    return out


def queue_lines(now):
    """Phase 18 C: the idea queue (memory/experiments.md, 'Queue: ...' records) - the next card(s) to copy into the
    lab this week, ready to paste, within their factory's quota."""
    import yaml
    from engine import brain
    from engine import idea_queue as iq
    from engine import strategy_spec as sspec
    queue = iq.parse(read(os.path.join(MEMORY, "experiments.md")))
    out = ["", "## Idea queue (memory/experiments.md) - copy the next card(s) UNCHANGED into strategies_lab.yaml, "
           "only with added = today, while the factory quota allows"]
    if not queue:
        return out + ["- the queue is empty"]
    try:
        cfg = yaml.safe_load(read(os.path.join(ROOT, "config.yaml")) or "") or {}
        lab = brain._cards(read(os.path.join(ROOT, sspec.LAB_FILE)))
        lib = brain._cards(read(os.path.join(ROOT, sspec.LIBRARY_FILE)))
    except (yaml.YAMLError, ValueError) as e:
        return out + [f"- ! the lab or library file is not readable ({e}) - add no card"]
    quota = dict(sspec.DEFAULT_QUOTA, **((cfg.get("lab") or {}).get("factory_quota") or {}))
    today = now.date()
    days = [brain._day(c.get("added")) for c in lab if isinstance(c, dict)]
    left_all = max(0, min(brain.LAB_PER_DAY - sum(d == today for d in days),
                          brain.LAB_PER_WEEK - sum(d is not None and today - dt.timedelta(days=6) <= d <= today
                                                   for d in days)))
    todo = iq.pending(queue, lab + lib)
    out.append(f"- {len(queue) - len(todo)} of {len(queue)} queued cards are in the lab; {len(todo)} waiting")
    used = {}
    for c in lab:
        d = brain._day(c.get("added")) if isinstance(c, dict) else None
        if d and today - dt.timedelta(days=6) <= d <= today:
            used[c.get("factory")] = used.get(c.get("factory"), 0) + 1
    picks = []
    for q in todo:
        f = q["card"].get("factory")
        if len(picks) < left_all and used.get(f, 0) < int(quota.get(f, 0)):
            picks.append(q)
            used[f] = used.get(f, 0) + 1
    if not picks and todo:
        out.append(f"- nothing to add now: the {todo[0]['card'].get('factory')} quota (or the lab limit) is used up "
                   "this week - the queue waits")
    for q in picks:
        out += [f"- NEXT: {q['key']} ({q['card'].get('factory')}) - paste this at the end of strategies_lab.yaml:",
                "```yaml", yaml.dump([iq.ready(q, today)], Dumper=iq._NoAlias, sort_keys=False, allow_unicode=True,
                                     width=110).rstrip(), "```"]
    out.append("- then waiting: " + (", ".join(q["key"] for q in todo[len(picks):]) or "nothing"))
    return out


def market_data_lines(rep):
    """Phase 17 C: the futures data the engine recorded this hour (funding, open interest, long/short, taker)."""
    d = (rep or {}).get("derivs")
    out = ["", "## Futures market data (reports/derivs_quality.json - recorded hourly; building blocks funding_rate, "
           "funding_z(n), oi, oi_chg(n), ls_ratio, taker_ratio, btc_ret(n))"]
    if not d:
        return out + ["- not recorded yet - rules using these blocks read 'unknown'"]
    num = lambda x, f: "-" if x is None or x != x else f.format(x)
    for c, x in d["coins"].items():
        last = x.get("last") or {}
        out.append(f"- {c}: {x['state']} · {x.get('hours', 0)} h of history · funding {num(last.get('funding_pct'), '{:+.4f}%')}"
                   f" · long/short {num(last.get('ls_ratio'), '{:.2f}')} · taker buy/sell {num(last.get('taker_ratio'), '{:.2f}')}"
                   + (f" · liquidated 24h longs ${float(lq['long_24h_usd']):,.0f} / shorts ${float(lq['short_24h_usd']):,.0f}"
                      f" (recorded since {lq['first_utc']} UTC - record only, no building block yet)"
                      if (lq := x.get("liquidations") or {}).get("buckets") else "")
                   + (f" · ! {'; '.join(x['problems'])}" if x.get("problems") else ""))
    return out


def factory_lines(now, research):
    """Phase 17 C: the idea factories - what each needs, how many cards each may still add this week, pass rates,
    the engine's variant search and the BTC lead-lag measurement."""
    import yaml
    from engine import brain
    from engine import strategy_spec as sspec
    try:
        cfg = yaml.safe_load(read(os.path.join(ROOT, "config.yaml")) or "") or {}
        lab = brain._cards(read(os.path.join(ROOT, sspec.LAB_FILE)))
    except (yaml.YAMLError, ValueError):
        cfg, lab = {}, []
    quota = dict(sspec.DEFAULT_QUOTA, **((cfg.get("lab") or {}).get("factory_quota") or {}))
    today = now.date()
    stats = (research or {}).get("factories") or {}
    out = ["", "## Idea factories (every lab card names its `factory` + `factory_evidence`; quota = cards per 7 days)"]
    for f, what in sspec.FACTORIES.items():
        used = sum(1 for c in lab if isinstance(c, dict) and c.get("factory") == f and brain._day(c.get("added"))
                   and today - dt.timedelta(days=6) <= brain._day(c.get("added")) <= today)
        st = stats.get(f) or {}
        rate = (f"{st['passed']}/{st['cells']} cells reached VALIDATION+" if st.get("cells") else "nothing tested yet")
        out.append(f"- {f}: {what} · this week {used}/{quota[f]}"
                   + (" (engine only)" if f == "variant_search" else f" · you may add {max(0, int(quota[f]) - used)}")
                   + f" · {rate}")
    vs = (research or {}).get("variant_search") or {}
    out += [f"- engine variant search, last run: " + ("; ".join(f"{x['id']} ({x['evidence']})" for x in vs.get("new") or [])
                                                    or "no new variant")]
    ll = (research or {}).get("lead_lag") or {}
    rows = [(c, k, v) for c, x in ll.items() if x for k, v in (x.get("lags") or {}).items() if v.get("clear")]
    out.append("- BTC lead-lag (1h; corr of the coin's return with BTC's return k hours earlier; clear = |corr| > 2/sqrt(n)): "
               + ("; ".join(f"{c} lag {k}h corr {v['corr']:+.3f} (n={v['n']})" for c, k, v in rows)
                  or "no clear lead-lag measured" if ll else "not measured yet"))
    return out


def cleanup_lines(now):
    """Phase 17 D: in the first 3 days of a month, the monthly clean-up's lesson work for the daily review."""
    text = read(os.path.join(MEMORY, "cleanup_log.md")) or ""
    head = f"## {now:%Y-%m} clean-up"
    if now.day > 3 or head not in text:
        return []
    part = text[text.rindex(head):].split("\n## ", 1)[0]
    return ["", "## Monthly clean-up (do it in this review - add records only, never edit or delete)",
            "- for each duplicate pair: ONE record 'Merged: <title>' in lessons.md naming both old titles and the "
            "combined lesson (evidence from the fact sheet)",
            "- for each re-check: ONE record 'Re-check: <title>' with status CONFIRMED / WEAKENED / REJECTED and the "
            "numbers below"] + [f"  {ln}" for ln in part.splitlines()[1:] if ln.strip()]


def debate_lines(rep, research, now):
    """Phase 18 A item 2: the bull case, the bear case (engine numbers only) and the risk manager's veto checks - for
    the market verdict per signal coin and for every signal / watched setup. Copy them; never soften a veto."""
    from engine import debate
    out = ["", "## Bull vs bear (copy into '## Bull vs bear' and under each signal; engine numbers only - a VETO "
           "cannot be argued away, it means 'not now')"]
    base = debate.risk_manager(rep, now)
    out.append("- whole market: " + debate.risk_line(base))
    rc = (rep.get("regime") or {}).get("coins") or {}
    for c in (rep.get("universe") or {}).get("signal") or []:
        bull, bear = debate.regime_cases(rc.get(c) or {})
        out.append(f"- {c}:")
        out += [f"  - Bull case: {'; '.join(bull) or 'no bullish timeframe'}",
                f"  - Bear case: {'; '.join(bear) or 'no bearish timeframe'}"]
        out += [f"  - {d}: " + debate.risk_line(debate.risk_manager(rep, now, coin=c, direction=d))
                for d in ("LONG", "SHORT")]
    cells = (research or {}).get("cells") or {}
    sigs = [(p, "LIVE") for p in rep.get("signals") or []] + \
        [(p, p.get("stage") or "PAPER") for p in rep.get("validation_signals") or []]
    sigs += [(dict(coin=w["coin"], direction=w["direction"], timeframe=w["tf"], strategy=w["strategy"],
                   version=w.get("version")), f"watching {w.get('stage')}") for w in rep.get("watching") or []]
    for p, stage in sigs[:12]:
        d = str(p.get("direction") or "").upper()
        cell = cells.get(f"{p.get('strategy')}@{p.get('version')}|{p.get('timeframe')}") or next(
            (x for k, x in cells.items() if x["strategy"] == p.get("strategy") and x["tf"] == p.get("timeframe")), None)
        bull, bear = debate.cell_cases(cell) if cell else ([], ["no research numbers for this strategy / timeframe"])
        out.append(f"- signal {p.get('coin')} {d} {p.get('timeframe')} {p.get('strategy')} ({stage}):")
        out += [f"  - {x}" for x in debate.case_lines(bull, bear, debate.risk_manager(rep, now, coin=p.get("coin"),
                                                                                       direction=d))]
    if not sigs:
        out.append("- no signal or watched setup this run")
    return out


def research_loop_lines(kind):
    """Phase 18 A item 1: results waiting for a feedback record (daily) and the idea chains (daily + weekly)."""
    from engine import research_loop as rloop
    cards, rows, fb = rloop.load(ROOT)
    out = []
    if kind == "daily":
        due = rloop.feedback_due(cards, rows, fb)
        out += ["", "## Research loop: results waiting for feedback (write ONE 'Feedback: <id>@<version>' record in "
                "memory/experiments.md per card - hypothesis -> result -> teaches -> next / 'stop this line')"]
        for d in due[:10]:
            out += [f"- {d['key']} (parent: {d['parent']})" + (f" - last feedback {d['last_feedback']}, a cell changed "
                                                              "status since" if d["last_feedback"] else ""),
                    f"  - hypothesis: {d['hypothesis']}", f"  - result: {'; '.join(d['cells'])}"]
            out += [f"  - failed gates: {g}" for g in d["gates"]]
        if not due:
            out.append("- none (no lab card was tested since its last feedback)")
    # Keep failed experiments visible to the next researcher, even when the idea chain has branched.
    stopped = sorted(key for key, records in fb.items() if records and records[-1].get("next") == rloop.STOP)
    if stopped:
        out += ["", "## Research lines marked to stop",
                "Check the recorded evidence before retrying these versions. Require a new hypothesis. "
                "These notes do not change trading rules.", ", ".join(stopped)]
    out += ["", "## Idea chains (parent -> card [results] -> next)"] + rloop.chain_lines(cards, rows, fb, indent="")
    return out


def _price(x):
    x = float(x)
    return f"{x:,.2f}" if x >= 1000 else f"{x:,.4f}" if x >= 1 else f"{x:.6g}"


def daily_block(dly):
    """The engine's daily block (latest.json `daily`) as text for the fact sheet: market, the signal coins' matrix,
    strategy health, the event calendar."""
    if not dly:
        return ["(the engine's daily block is missing)"]
    btc = dly.get("btc") or {}
    fg = dly.get("fear_greed")
    L = ["MARKET", f"  BTC trend: daily {btc.get('1d', '?')}, 4H {btc.get('4h', '?')}"
         + (f" · Fear & Greed {fg['value']} ({fg['label']})" if fg else ""),
         f"  Data: {dly.get('data_state', '?')}", "",
         "TOP COINS (signal list)",
         "  Coin  | Price       | 24h vol (M) | 1W / 1D / 4H / 1H regime                        | 30m momentum | 15m setup | 5m trigger"]
    for r in dly.get("matrix") or []:
        L.append(f"  {r['coin']:<5} | {_price(r['price']):>11} | {r['vol_24h_m']:>11.0f} | "
                 f"{' / '.join(r['regimes']):<48} | {r['mom_30m']:<12} | {r['setup_15m']:<9} | {r['trigger_5m']}")
    L += ["", "STRATEGY HEALTH (last 24 hours)"] + ([f"  - {c}" for c in dly.get("health") or []] or ["  no status changes"])
    L += ["", "EVENT CALENDAR (next 7 days)"] + ([f"  - {e}" for e in dly.get("events") or []] or ["  none listed"])
    if dly.get("calendar_warning"):
        L.append(f"  ! {dly['calendar_warning']}")
    return L


def pack(kind, now, live=None):
    """live: live_status() (main() checks it; None = not checked)."""
    rep, research = load_json("latest.json"), load_json("research.json")
    warn = stale_warnings(rep, read(os.path.join(REPORTS, "latest.md")), live)
    head = (["!!! STALE ENGINE FILES - read this first !!!"] + [f"!!! {x}" for x in warn]
            + [f"!!! Run `python publish_live.py --refresh`, then `python brain_pack.py {kind}` again. If this "
               "stays, say so at the top of your output and do not present these numbers as current.", ""]
            if warn else [])
    out = head + [f"# Fact sheet for the {kind} task - {now:%Y-%m-%d %H:%M} UTC",
           "All numbers below come from the engine. Quote them; never recompute or invent numbers.",
           f"WRITE YOUR OUTPUT TO: {target(kind, now)}", ""]
    if rep is None:
        return out + ["reports/latest.json is missing - run `python publish_live.py --refresh` first. "
                      "If it is still missing, say in your output that the engine report was not available."]
    age_h = (now - pd.Timestamp(rep["generated_utc"], tz="UTC").to_pydatetime()).total_seconds() / 3600
    out += [f"Engine report: {rep['generated_utc']} UTC ({age_h:.1f} hours old)"
            + (" - STALE: say so, the hourly scan may have failed" if age_h > 2.5 else ""),
            f"Data state: {rep['daily'].get('data_state', '?')}", "", "## Position book (copy as is)"]
    out += rep.get("position_book_text") or ["(none)"]
    out += ["", "## Market, top coins, strategy health, event calendar (the engine's daily block)"]
    out += daily_block(rep.get("daily") or {})
    out += ["", "## Signals this run"]
    sig = rep.get("signals") or []
    out += [f"- LIVE {(p.get('email') or {}).get('subject') or p['coin'] + ' ' + p['direction']}: entry {p.get('entry')}, "
            f"stop {p.get('stop')}, targets {', '.join(str(t['price']) for t in p.get('targets') or [])}"
            for p in sig] or ["- no live signal"]
    vs = rep.get("validation_signals") or []
    out += [f"- {len(vs)} paper / validation signal(s) (logged; PAPER_TRADING ones get a PAPER email): "
            + "; ".join(f"{p['coin']} {p['direction']} {p['timeframe']} {p['strategy']} ({p.get('stage')})" for p in vs[:10])]
    out += [f"- watching (not signals): " + ("; ".join(f"{w['coin']} {w['direction']} {w['tf']} {w['strategy']} "
                                                       f"{w['state']} ({w['stage']})" for w in (rep.get('watching') or [])[:10])
                                             or "none")]
    risk = rep.get("risk") or {}
    out += ["", "## Risk engine", f"- halts: {'; '.join(risk.get('halts_text') or []) or 'none'}",
            f"- suspended strategies: {', '.join(map(str, risk.get('suspended') or [])) or 'none'}",
            f"- next events: {'; '.join(map(str, risk.get('upcoming_events') or [])) or 'none listed'}"
            + (f" (! {risk['calendar_warning']})" if risk.get("calendar_warning") else "")]
    out += feed_lines(now, kind)
    out += market_data_lines(rep)
    out += weather_lines(rep)
    out += playbook_lines(rep, research)
    if kind == "briefing":
        out += debate_lines(rep, research, now)
        out += ["", "## Your earlier outputs (read the newest for continuity)"] + [f"- {p}" for p in
                                                                                    recent_files("briefings", 2)]
        return out

    days = 1 if kind == "daily" else 7
    a, b = pd.Timestamp(now - dt.timedelta(days=days)), pd.Timestamp(now)
    logp = os.path.join(REPORTS, "signals_log.csv")
    logdf = pd.read_csv(logp, dtype=str) if os.path.exists(logp) else pd.DataFrame()
    rows = digest.closed_between(logdf, a, b)
    out += ["", f"## Closed signals, last {days} day(s) (LIVE / PAPER / VALIDATION kept apart)"]
    out += [f"- {r['label']}: {r['n']} closed, {r['wins']} won, total {r['total_r']:+.2f}R" for r in digest.results_by_stage(rows)]
    out += [f"  - {x['coin']} {x['tf']} {x['strategy']} v{x.get('version')} {x.get('direction')} ({x.get('stage')}): "
            f"{fmt_r(float(x['result_r']))} {x.get('close_reason') or ''} · tags: {x.get('tags') or '-'} · "
            f"MAE {x.get('mae_r') or '-'} MFE {x.get('mfe_r') or '-'}" for x in rows[:40]]
    exp = logdf[logdf["state"].isin(["EXPIRED", "INVALIDATED", "NO_TRADE"])] if not logdf.empty and "state" in logdf else []
    if len(exp):
        t = pd.to_datetime(exp["signal_time_utc"], utc=True, errors="coerce")
        exp = exp[(t >= a) & (t < b)]
        out += [f"- {x['state']}: {x['coin']} {x['tf']} {x['strategy']} - {x.get('state_note') or ''}"
                for x in exp.to_dict("records")[:20]]
    out += ["", "## Failure tags on losing signals"] + ([f"- {t}: {n}" for t, n in digest.loss_tags(rows)] or ["- none"])
    life = digest.lifecycle_between(read(os.path.join(MEMORY, "strategy_lifecycle.md")), a, b)
    out += ["", f"## Lifecycle changes, last {days} day(s)"] + ([f"- {x}" for x in life[:40]] or ["- none"])
    research = research or {}
    out += ["", f"## Daily research run: {research.get('run_utc', 'not available')}"]
    out += ["### Candidate lessons (systematic in 2+ backtests)"] + (
        [f"- {c['tag']}: {c['evidence']} ({', '.join(c['cells'][:6])})" for c in research.get("candidate_lessons") or []]
        or ["- none"])
    moves = [m for m in research.get("missed_moves") or [] if pd.Timestamp(m["start_utc"], tz="UTC") >= a]
    out += ["### Missed strong moves"] + ([f"- {m['coin']} {m['direction']} {m['size_atr']}x ATR from {m['start_utc']} "
                                          f"(regime before: {m.get('regime')}): {m['verdict']}" for m in moves[:20]]
                                         or ["- none in this period"])
    failing = [(k, c) for k, c in (research.get("cells") or {}).items()
               if c["status"] in ("FAILED", "BACKTESTING") and c["evidence"]["all"]["n"] >= 30]
    out += ["### Failing strategy cells with 30+ backtest trades (diagnosis from engine/attribution.py)"]
    for k, c in sorted(failing, key=lambda x: x[1]["evidence"]["all"]["avg_r"])[:12]:
        att = c.get("attribution") or {}
        out += [f"- {k}: {c['evidence']['all']['n']} trades, {fmt_r(c['evidence']['all']['avg_r'])}; systematic tags: "
                f"{', '.join(att.get('systematic') or []) or 'none'}"] + [f"  - {d}" for d in (att.get("diagnosis") or [])[:4]]
    appr = research.get("approval") or {}
    out += ["### Approval packs (each pack starts with Bull case / Bear case / Risk manager - copy them)"] + (
        [f"- {p['key']}: {p['pack']}" + (f" · {p['risk']}" if p.get("risk") else "") for p in appr.get("eligible") or []]
        or ["- none eligible"])
    out += [f"- ! {w}" for w in appr.get("warnings") or []]
    if kind == "weekly":
        cells = research.get("cells") or {}
        out += ["### Control-twin comparisons (does the special ingredient add anything?)"]
        out += [f"- {k}: {'beats' if c.get('beats_twin') else 'does not beat' if c.get('beats_twin') is False else 'too few trades vs'} "
                f"its twin" for k, c in sorted(cells.items()) if c.get("beats_twin") is not None or c.get("twin_same_window")][:30]
    out += journal_lines()
    if kind in ("weekly", "daily"):
        out += program_review_lines(kind)
    out += edge_lines_for(research)
    out += lab_lines(now, research)
    out += factory_lines(now, research)
    out += research_loop_lines(kind)
    if kind == "daily":
        out += curriculum_lines()
        out += cleanup_lines(now)
    if kind == "weekly":
        out += queue_lines(now)
        out += project_lines()
        out += calendar_lines(now)
        from engine import report_card as rcard
        try:
            out += ["", "## Agent report card (the engine's numbers - base your ONE process improvement on them)"]
            out += rcard.lines(rcard.collect(ROOT, now, research, logdf))
        except Exception as e:
            out.append(f"- report card not available ({type(e).__name__}: {e})")
    st = mem.status(MEMORY, now)
    out += ["", "## Memory reviews due (write a NEW review record for each; never edit the old one)"]
    out += [f"- {d['file']}: {d['title']} (due {d['review']})" for d in st["due"][:30]] or ["- none"]
    lessons = mem.parse(read(os.path.join(MEMORY, "lessons.md")) or "")
    out += ["", "## Existing lessons"] + ([f"- {r['title']} ({r.get('evidence')})" for r in lessons] or ["- none yet"])
    out += ["", "## Your earlier outputs (read them first)"] + [f"- {p}" for p in
                                                                 recent_files("daily") + recent_files("weekly", 2)]
    return out


def weather_lines(rep):
    """Upgrade 10: the market weather (engine/weather.py, in the hourly scan's latest.json)."""
    from engine import weather as wx
    return ["", "## Market weather (what kind of day it is - explains, never a signal)"] + wx.md_lines((rep or {}).get("weather"))


def program_review_lines(kind):
    """PR 3: the Forward Test Program's weekly review (reports/weekly_review.md, written by the hourly scan)."""
    text = read(os.path.join(REPORTS, "weekly_review.md"))
    if not text:
        return ["", "## Forward Test Program review", "- not built yet (reports/weekly_review.md)"]
    body = text.split("\n", 1)[1] if kind == "weekly" else text.split("## Every live")[0].split("\n", 1)[1]
    return ["", "## Forward Test Program review (reports/weekly_review.md - TEST / PAPER live results, "
                "promotion candidates, ideas)", body.strip()]


def journal_lines():
    """Journal sync: the operator's own trades (reports/journal_review.json, written by the hourly scan)."""
    from engine import journal as jr
    rv = load_json("journal_review.json")
    return ["", "## The operator's own trades (journal sync - Telegram buttons, plan results, /result replies)"] + (
        jr.lines(rv) if rv else ["- journal sync is not set up yet (no reports/journal_review.json)"])


def main():
    kind = sys.argv[1] if len(sys.argv) > 1 else "briefing"
    if kind not in ("briefing", "daily", "weekly"):
        sys.exit("usage: python brain_pack.py briefing|daily|weekly")
    live = live_status()
    lines = pack(kind, dt.datetime.now(dt.timezone.utc), live)
    if live is None:
        lines.insert(lines.index(next(x for x in lines if x.startswith("# Fact sheet"))) + 1,
                     "(could not reach the live-reports branch to check that the engine files are the newest)")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
