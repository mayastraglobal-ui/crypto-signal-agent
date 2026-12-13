#!/usr/bin/env python3
"""
Journal sync, GitHub side (operator request 2026-10-06): read the operator's journal from the branch `journal`
(uploaded by the live watcher, live_watcher.py JournalSync) and write the facts the agent learns from:

  reports/journal_review.json   numbers (the weekly email's "Your own trades" part)
  reports/journal_review.md     the same as text (Claude's fact sheet, brain_pack.py)

  reports/shocks_review.json    ⚡ the shock alarm's week (journal/shocks.csv on the branch `journal`): how many shocks,
                                kept going or reversed 4 hours later, followed by a strategy alert or not
  reports/watcher_health.json   is the live watcher running? (its hourly heartbeat on the branch watcher-heartbeat;
                                notify.py system emails an ALERT when it is silent for 2 hours, FIXED when it is back)
  python journal_review.py              fetch the branch, write both files (run by the hourly scan)
  python journal_review.py --file X     use a local my_trades.csv instead (a test)

No branch yet (journal sync not set up) -> nothing is written. Report only: never changes a gate, cost or strategy.
"""
import argparse
import csv
import datetime as dt
import io
import json
import os
import subprocess
import sys
import time
from collections import Counter

from engine import journal as jr

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(ROOT, "reports", "journal_review.json")
OUT_MD = os.path.join(ROOT, "reports", "journal_review.md")
BRANCH = "journal"
PATH = "journal/my_trades.csv"
DECISIONS = "journal/decisions.csv"      # PR 3: the operator's taps under the weekly review (promote / unpromote)
SHOCKS = "journal/shocks.csv"            # ⚡ the shock alarm's log (2026-10-10)
SHOCKS_JSON = os.path.join(ROOT, "reports", "shocks_review.json")
HEALTH_JSON = os.path.join(ROOT, "reports", "watcher_health.json")
HB_BRANCH, HB_FILE = "watcher-heartbeat", "heartbeat.json"
SILENT_AFTER_MIN = 120                   # no heartbeat for 2 hours = the watcher (PC) is off, asleep or offline


def fetch(root=ROOT, path=PATH, branch=BRANCH):
    """The file's text from origin/<branch>, or None when the branch or the file is not there."""
    git = lambda *a: subprocess.run(["git", "-C", root, *a], capture_output=True, text=True)  # noqa: E731
    if git("fetch", "--quiet", "--depth", "1", "origin", branch).returncode != 0:
        return None
    r = git("show", f"FETCH_HEAD:{path}")
    return r.stdout if r.returncode == 0 else None


def health(text, now_ms, silent_after_min=SILENT_AFTER_MIN):
    """The live watcher's state from its heartbeat file: OK (heard from within silent_after_min), SILENT (older),
    OFF (no heartbeat on GitHub: the journal-sync token is not set up, or the watcher is older than 2026-10-10)."""
    checked = time.strftime("%Y-%m-%d %H:%M", time.gmtime(now_ms / 1000))
    try:
        hb = json.loads(text) if text else None
    except ValueError:
        hb = None
    if not hb or not hb.get("utc"):
        return dict(state="OFF", checked_utc=checked, last_utc=None, age_min=None, heartbeat=None,
                    text="no heartbeat on GitHub - the watcher needs journal sync (JOURNAL_GITHUB_TOKEN) and the "
                         "update of 2026-10-10")
    last = int(_utc_ms(hb["utc"]))
    age = max(0, (now_ms - last) // 60_000)
    ok = age <= silent_after_min
    return dict(state="OK" if ok else "SILENT", checked_utc=checked, last_utc=hb["utc"], age_min=int(age),
                heartbeat=hb, text=(f"live watcher: last heartbeat {hb['utc']} UTC ({age} min ago)" if ok else
                                    f"live watcher SILENT: no heartbeat for {age // 60}h{age % 60:02d}m (last "
                                    f"{hb['utc']} UTC) - the PC may be off, asleep or offline"))


def _utc_ms(txt):
    return dt.datetime.strptime(txt, "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc).timestamp() * 1000


def shocks_review(text, now_ms):
    """The shock alarm's week from journal/shocks.csv (None when there is no log on GitHub yet)."""
    if not text:
        return None
    from engine import shock as shk
    rows = list(csv.DictReader(io.StringIO(text)))
    sv = shk.review(rows, now_ms)
    sv["checked_utc"] = time.strftime("%Y-%m-%d %H:%M", time.gmtime(now_ms / 1000))
    sv["lines"] = shk.lines(sv)
    return sv


def write_health(h, path=HEALTH_JSON):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(h, f, indent=1)


def reconcile(rows, signals):
    """Match only unambiguous LIVE pairs. Scanner minutes label the end of the signal candle."""
    def minute(value):
        try:
            return dt.datetime.strptime(value, "%Y-%m-%d %H:%M")
        except (TypeError, ValueError):
            return None

    def key(r):
        return (r.get("coin"), r.get("strategy"), r.get("version"), r.get("tf"), r.get("side") or r.get("direction"))

    alerts = {r["alert_id"]: r for r in rows if r.get("label") == "LIVE" and r["event"] == "alert"}
    plans = {r["alert_id"]: r for r in rows if r["event"] in ("plan", "plan not filled")}
    actual = {r["alert_id"]: r.get("result_r") for r in rows if r["event"] == "your result"}
    scans = [r for r in signals if r.get("stage") == "APPROVED"]
    matches = {}
    for i, s in enumerate(scans):
        stamp = minute(s.get("confirm_5m_utc") or s.get("signal_time_utc"))
        if stamp is None:
            continue
        for aid, alert in alerts.items():
            sent = minute(alert.get("time_utc"))
            if sent and key(s) == key(alert) and stamp <= sent <= stamp + dt.timedelta(minutes=5):
                matches.setdefault(aid, []).append(i)
    used = set()
    result = []

    def comparison(s, a, state):
        aid = a.get("alert_id")
        plan = plans.get(aid, {})
        sid = s.get("id")
        trade_id = f"scan:{sid}" if sid else f"alert:{aid}" if aid else None
        return dict(match=state, trade_id=trade_id, signal_id=sid, coin=(s or a).get("coin"), strategy=(s or a).get("strategy"),
                    version=(s or a).get("version"), tf=(s or a).get("tf"), side=s.get("direction") or a.get("side"),
                    signal_utc=s.get("signal_time_utc"), sent_utc=a.get("time_utc"), alert_id=aid,
                    scanner_entry=s.get("entry"), watcher_entry=a.get("entry"),
                    scanner_status=s.get("status"), risk_blocks=s.get("risk_blocks"),
                    scanner_exit=s.get("closed_time_utc"), scanner_reason=s.get("close_reason"),
                    watcher_exit=plan.get("time_utc"), watcher_status=plan.get("event"),
                    scanner_net_r=s.get("result_r"), watcher_plan_r=plan.get("result_r"), reported_r=actual.get(aid))

    candidates = Counter(i for ids in matches.values() for i in ids)
    for aid, a in alerts.items():
        ids = matches.get(aid, [])
        if len(ids) == 1 and candidates[ids[0]] == 1:
            i = ids[0]
            used.add(i)
            state = "blocked by scanner" if scans[i].get("status") == "NO_TRADE" else "paired"
            result.append(comparison(scans[i], a, state))
        else:
            result.append(comparison({}, a, "ambiguous" if ids else "watcher only"))
    for i, s in enumerate(scans):
        if i not in used:
            result.append(comparison(s, {}, "ambiguous" if i in candidates else "scanner only"))
    return sorted(result, key=lambda x: x["sent_utc"] or x["signal_utc"] or "", reverse=True)


def comparison_lines(rv):
    if "live_comparison" not in rv:
        return []
    pairs = rv["live_comparison"]
    counts = Counter(r["match"] for r in pairs)
    reasons = Counter(r.get("risk_blocks") or "unspecified" for r in pairs if r["match"] == "blocked by scanner")
    lines = ["", "## LIVE scanner and watcher comparison", "",
             " · ".join(f"{k} {counts[k]}" for k in
                        ("paired", "blocked by scanner", "watcher only", "scanner only", "ambiguous")),
             "Blocked matches by reason group — " + (", ".join(f"{k} {v}" for k, v in sorted(reasons.items())) or "none"),
             "These counts describe matching records. Unmatched records do not imply a loss or a missed alert.", "",
             f"Latest 30 of {len(pairs)} records, UTC. Scanner R includes modeled fees. Watcher plan R is before fees. "
             "Reported R comes from Telegram. A missing match can reflect merged alerts or different exchange feeds.",
             "", "| Signal / alert | Setup | Match | Scanner entry / exit / net R | Watcher entry / exit / plan R | Reported R | Alert ID |",
             "|---|---|---|---|---|---|---|"]
    for r in pairs[:30]:
        def cell(*keys):
            return " / ".join(str(r[k] if r.get(k) not in ("", None) else "—").replace("|", ", ") for k in keys)
        setup = " ".join(str(r[k] or "—") for k in ("coin", "side", "strategy", "version", "tf"))
        scanner = cell("scanner_entry", "scanner_status", "scanner_exit", "scanner_net_r")
        watcher = cell("watcher_entry", "watcher_status", "watcher_exit", "watcher_plan_r")
        lines.append(f"| {cell('signal_utc', 'sent_utc')} | {setup} | {cell('match', 'risk_blocks')} "
                     f"| {scanner} | {watcher} | {cell('reported_r')} | {cell('alert_id')} |")
    return lines


def write(rv, out_json=OUT_JSON, out_md=OUT_MD):
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w") as f:
        json.dump(rv, f, indent=1)
    with open(out_md, "w") as f:
        f.write("# Your own trades (journal sync)\n\n"
                "From journal/my_trades.csv on the branch `journal` (the live watcher's Telegram buttons, the plan "
                "result of every alert and your /result replies). Plan = the backtest rules followed on 5m candles, "
                "before fees. Report only: nothing here changes a strategy, a gate or a cost.\n\n"
                + "\n".join(jr.lines(rv) + comparison_lines(rv)) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--file", help="a local my_trades.csv instead of the branch")
    args = ap.parse_args()
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        text = fetch()
        h = health(fetch(path=HB_FILE, branch=HB_BRANCH), int(time.time() * 1000))
        write_health(h)
        print(h["text"])
        sv = shocks_review(fetch(path=SHOCKS), int(time.time() * 1000))
        if sv is not None:
            write_health(sv, SHOCKS_JSON)
            print(f"shock log: {sv['n']} shock(s) in the last 7 days")
    if text is None:
        print("No journal on GitHub yet (journal sync not set up) - nothing written.")
        return 0
    rows = jr.read(text)
    rv = jr.review(rows, int(time.time() * 1000))
    rv["decisions"] = jr.read_decisions(None if args.file else fetch(path=DECISIONS))
    try:
        with open(os.path.join(ROOT, "reports", "signals_log.csv"), encoding="utf-8", newline="") as stream:
            rv["live_comparison"] = reconcile(rows, csv.DictReader(stream))
            rv["live_match_counts"] = dict(Counter(r["match"] for r in rv["live_comparison"]))
    except (OSError, csv.Error, UnicodeError) as exc:
        print(f"Scanner comparison unavailable: {exc}")
    write(rv)
    print("\n".join(jr.lines(rv)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
