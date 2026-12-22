#!/usr/bin/env python3
"""
Publish weekly review decisions, shocks and watcher health only. Personal review runs locally with --file.
  reports/shocks_review.json    ⚡ the shock alarm's week (journal/shocks.csv on the branch `journal`): how many shocks,
                                kept going or reversed 4 hours later, followed by a strategy alert or not
  reports/watcher_health.json   is the live watcher running? (its hourly heartbeat on the branch watcher-heartbeat;
                                notify.py system emails an ALERT when it is silent for 2 hours, FIXED when it is back)
  python journal_review.py              fetch operational data (run by the hourly scan)
  python journal_review.py --file X     write private review files under journal/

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
from engine.reconciliation import reconcile

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_JSON = os.path.join(ROOT, "reports", "journal_review.json")
OUT_MD = os.path.join(ROOT, "reports", "journal_review.md")
BRANCH = "journal"
LOCAL = os.path.join(ROOT, "journal", "journal_review")
DECISIONS = "journal/decisions.csv"      # PR 3: the operator's taps under the weekly review (promote / unpromote)
SHOCKS = "journal/shocks.csv"            # ⚡ the shock alarm's log (2026-10-10)
SHOCKS_JSON = os.path.join(ROOT, "reports", "shocks_review.json")
HEALTH_JSON = os.path.join(ROOT, "reports", "watcher_health.json")
HB_BRANCH, HB_FILE = "watcher-heartbeat", "heartbeat.json"
SILENT_AFTER_MIN = 120                   # no heartbeat for 2 hours = the watcher (PC) is off, asleep or offline


def fetch(root=ROOT, path=DECISIONS, branch=BRANCH):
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


def write(rv, out_json=LOCAL + ".json", out_md=LOCAL + ".md"):
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w") as f:
        json.dump(rv, f, indent=1)
    with open(out_md, "w") as f:
        if rv.get("local_only"):
            f.write("# Weekly review decisions\n\nPersonal results stay on the watcher PC. Use /profit there.\n")
            return
        f.write("# Your own trades (local)\n\nReport only. Plan results are before fees. Reported results are manual.\n\n"
                + "\n".join(jr.lines(rv) + comparison_lines(rv)) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--file", help="a local my_trades.csv instead of the branch")
    args = ap.parse_args()
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        decisions = fetch(path=DECISIONS)
        h = health(fetch(path=HB_FILE, branch=HB_BRANCH), int(time.time() * 1000))
        write_health(h)
        print(h["text"])
        sv = shocks_review(fetch(path=SHOCKS), int(time.time() * 1000))
        if sv is not None:
            write_health(sv, SHOCKS_JSON)
            print(f"shock log: {sv['n']} shock(s) in the last 7 days")
        if decisions is not None:
            rv = jr.review([], int(time.time() * 1000))
            rv.update(decisions=jr.read_decisions(decisions), local_only=True)
            write(rv, OUT_JSON, OUT_MD)
        return 0
    rows = jr.read(text)
    rv = jr.review(rows, int(time.time() * 1000))
    rv["decisions"] = []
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
    result = main()
    if len(sys.argv) == 1 and os.getenv("GITHUB_ACTIONS") == "true" and os.getenv("GITHUB_REF") == "refs/heads/main":
        try:
            from engine import autonomy
            autonomy.publish(ROOT)
        except Exception as exc:
            print(f"::warning::Research monitor held ({type(exc).__name__}). Check inputs and prior history.")
    sys.exit(result)
