#!/usr/bin/env python3
"""
The Brain workflow uses --chatgpt for report-only inboxes. Read the incoming Git data without
checking it out. Only the expected new file can reach main. See tasks/chatgpt.md.
The original import path remains available for historical replay in local tests.

reports/claude/state.json remembers the last commit handled per branch (so nothing is applied twice).

  python brain_guard.py --chatgpt --out result.json
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess

from engine import brain

ROOT = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(ROOT, "reports", "claude", "state.json")


def git(*args, check=True):
    p = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {p.stderr.strip()}")
    return p


def show(rev, path):
    p = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=ROOT, capture_output=True)
    return p.stdout.decode("utf-8", errors="replace") if p.returncode == 0 else None


def read(path):
    full = os.path.join(ROOT, path)
    if not os.path.exists(full):
        return None
    with open(full, encoding="utf-8", errors="replace") as f:
        return f.read()


def changes_of(sha):
    base = git("merge-base", "HEAD", sha).stdout.strip()
    out = []
    for line in git("diff", "--name-status", "--no-renames", base, sha).stdout.splitlines():
        st, path = line.split("\t", 1)
        out.append(dict(path=path, status=st[0], base=show(base, path), new=show(sha, path)))
    return out


def factory_quota():
    """config.yaml -> lab.factory_quota (new cards per idea factory per 7 days); the defaults when unreadable."""
    try:
        import yaml
        return ((yaml.safe_load(read("config.yaml") or "") or {}).get("lab") or {}).get("factory_quota") or {}
    except Exception:
        return {}


def report_path(kind, now):
    """Accept reports from five minutes early through three hours late, using UTC."""
    from engine.autonomy import TASKS
    hour, minute = TASKS[kind]
    slot = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if not slot - dt.timedelta(minutes=5) <= now <= slot + dt.timedelta(hours=3):
        return None
    if kind == "weekly" and slot.weekday() != 6:
        return None
    name = "briefings" if kind == "briefing" else kind
    suffix = "-0820" if kind == "briefing" else ""
    return f"reports/claude/{name}/{slot:%Y-%m-%d}{suffix}.md"


def validate_report(kind, path, text, now, monitor, track):
    from engine import autonomy
    if not path or path != report_path(kind, now):
        return [], ["Wrong report date, type or delivery window"], []
    if read(path) is not None:
        return [], ["An accepted report cannot be replaced"], []
    scan = monitor.get("scan")
    if not autonomy.fresh(scan, now, 2) or scan != track.get("utc"):
        return [], ["Stale or inconsistent scanner evidence"], []
    if not text.startswith(f"# ChatGPT {kind}\nScan UTC: {scan}\n"):
        return [], ["Wrong title or scanner timestamp"], []
    if (text.count("## Email summary") != 1 or len(text.split()) > 400
            or re.search(r"(?i)https?://|www\.|@|[<>\x00]|journal/|api[_ -]?key|password|bearer |gh[pousr]_|sk-proj-", text)):
        return [], ["Check public content, length and summary format"], []
    if kind == "briefing":
        token = "- Risk manager: [engine]"
        risk = monitor.get("briefing_risk", "")
        if (token not in text.splitlines() or text.lower().count("risk manager:") != 1
                or not isinstance(risk, str) or not (risk == "no veto" or risk.startswith("VETO - "))):
            return [], ["Only the engine may supply the risk check"], []
        text = text.replace(token, "- Risk manager: " + risk)
    return brain.review([dict(path=path, status="A", base=None, new=text)], {path: None}, now)


def inbox(sha, previous, kind, now):
    # An append-only branch keeps older submissions. Compare with its last handled tip,
    # including refusals, so a bad report cannot break every subsequent day's run.
    if previous and git("merge-base", "--is-ancestor", previous, sha, check=False).returncode:
        return [], ["Submission history was replaced"], []
    base = previous or git("merge-base", "HEAD", sha).stdout.strip()
    if base == sha:
        return None  # the branch was just created at main
    changes = git("diff", "--name-status", "--no-renames", base, sha).stdout.splitlines()
    path = report_path(kind, now)
    if not path or changes != ["A\t" + path]:
        return [], ["Only one new report for this slot is allowed"], []
    if not git("ls-tree", sha, "--", path).stdout.startswith("100644 blob "):
        return [], ["Expected a regular Markdown file"], []
    if int(git("cat-file", "-s", f"{sha}:{path}").stdout) > brain.MAX_KB * 1024:
        return [], ["Report too large"], []
    text = show(sha, path) or ""
    return validate_report(kind, path, text, now, json.loads(read("reports/autonomy.json") or "{}"),
                           json.loads(read("reports/track_record.json") or "{}"))


def handle(branch, state, now, kind=None):
    if git("fetch", "--quiet", "origin", branch, check=False).returncode != 0:
        return None                                        # the task has never pushed
    sha = git("rev-parse", "FETCH_HEAD").stdout.strip()
    if state.get(branch, {}).get("sha") == sha:
        return None                                        # already handled
    if kind:
        subject = "ChatGPT " + kind
        result = inbox(sha, state.get(branch, {}).get("sha"), kind,
                       dt.datetime.strptime(now, "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc))
        if result is None:
            return None
        applies, probs, skipped = result
    else:
        subject = git("log", "-1", "--format=%s", sha).stdout.strip()
        changes = changes_of(sha)
        paths = {c["path"] for c in changes} | {brain.sspec.LIBRARY_FILE}      # the library: lab cards are checked against it
        paths |= set(brain.rloop.FILES.values())               # Phase 18 A: the records a lab card's parent may name
        applies, probs, skipped = brain.review(changes, {p: read(p) for p in paths}, dt.datetime.now(dt.timezone.utc), branch,
                                               factory_quota())
    for a in applies:
        full = os.path.join(ROOT, a["path"])
        os.makedirs(os.path.dirname(full), exist_ok=True)
        text = brain.apply_text(read(a["path"]), a)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)
    res = dict(branch=branch, sha=sha, subject=subject, when=now,
               status="rejected" if probs else "applied", problems=probs,
               applied=[a["path"] for a in applies], skipped=skipped)
    state[branch] = {k: res[k] for k in ("sha", "subject", "when", "status", "problems", "applied")}
    log_run(res)
    return res


RUNS = os.path.join(ROOT, "reports", "claude", "runs.csv")


def log_run(res):
    """reports/claude/runs.csv (append-only): every task push the guard handled - for the weekly report card."""
    import csv
    new = not os.path.exists(RUNS)
    os.makedirs(os.path.dirname(RUNS), exist_ok=True)
    with open(RUNS, "a", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if new:
            w.writerow(["when", "branch", "sha", "status", "problems", "applied"])
        w.writerow([res["when"], res["branch"], res["sha"][:8], res["status"], len(res["problems"]),
                    len(res["applied"])])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="write what happened as JSON (for notify.py brain)")
    provider = ap.add_mutually_exclusive_group()
    provider.add_argument("--chatgpt", action="store_true", help="accept only scheduled ChatGPT reports (default)")
    provider.add_argument("--legacy", action="store_true", help="historical replay only")
    args = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    from engine.autonomy import BRANCHES
    branches = dict.fromkeys(brain.BRANCHES) if args.legacy else BRANCHES
    results = [r for r in (handle(b, state, now, kind) for b, kind in branches.items()) if r]
    if results:
        os.makedirs(os.path.dirname(STATE), exist_ok=True)
        with open(STATE, "w") as f:
            json.dump(state, f, indent=1)
    for r in results:
        print(f"{r['branch']} {r['sha'][:8]} ({r['subject']}): {r['status'].upper()}"
              + "".join(f"\n  + {p}" for p in r["applied"]) + "".join(f"\n  = {p} (already on main)" for p in r["skipped"])
              + "".join(f"\n  ! {p}" for p in r["problems"]))
    if not results:
        print("No new research submissions.")
    if args.out:
        with open(args.out, "w") as f:
            json.dump(results, f, indent=1)


if __name__ == "__main__":
    main()
