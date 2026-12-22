"""Bounded fallback for missed GitHub schedules. Dry run unless on main in the recovery workflow."""
import datetime as dt
import json
import os
import subprocess
import sys

WORKFLOWS = ("research.yml", "scan.yml", "brain.yml")
REPO = "mayastraglobal-ui/crypto-signal-agent"
UTC = dt.timezone.utc


def parse(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(UTC)


def due(name, runs, now):
    """The PC normally starts late jobs first. Enforce bounds from GitHub history across restarts."""
    if name not in WORKFLOWS or not runs or any(r["status"] != "completed" for r in runs):
        return False
    started = [parse(r["created_at"]) for r in runs]
    if max(started) > now:
        return False
    if name == "research.yml":
        today = [r for r, stamp in zip(runs, started) if stamp.date() == now.date()]
        if now.hour < 2 or len(today) >= 2:
            return False
        if not today:
            return True
        return (today[0]["conclusion"] in ("failure", "timed_out", "cancelled")
                and now - parse(today[0]["updated_at"]) >= dt.timedelta(minutes=45))
    # The scan gate deliberately cancels slots in between full scans.
    recent = [r for r, t in zip(runs, started) if now - t < dt.timedelta(hours=24)]
    manual = [r for r in recent if r["event"] == "workflow_dispatch"]
    if len(manual) >= 2 or any(now - parse(r["created_at"]) < dt.timedelta(hours=2) for r in manual):
        return False
    return not any((r["conclusion"] == "success" and now - parse(r["updated_at"]) < dt.timedelta(hours=2))
                   or (r["conclusion"] != "cancelled" and now - parse(r["updated_at"]) < dt.timedelta(minutes=45))
                   for r in recent)


def choose(history, now):
    """At most one dispatch. Scan and research use the same queue."""
    shared_busy = any(r["status"] != "completed" for n in WORKFLOWS[:2] for r in history[n])
    for name in WORKFLOWS:
        if (not shared_busy or name == "brain.yml") and due(name, history[name], now):
            return name
    return None


def github(name, dispatch=False):
    if name not in WORKFLOWS:
        raise ValueError("unsupported workflow")
    url = f"repos/{REPO}/actions/workflows/{name}"
    operation = [url + "/dispatches", "--method", "POST", "-f", "ref=main"] if dispatch else [
        url + "/runs?branch=main&per_page=100"]
    response = subprocess.run(["gh", "api", *operation], check=True, capture_output=True, text=True, timeout=25)
    if not dispatch:
        return json.loads(response.stdout)["workflow_runs"]


def run(now, apply=False):
    if apply and (os.getenv("GITHUB_REPOSITORY") != REPO or os.getenv("GITHUB_REF") != "refs/heads/main"
                  or os.getenv("GITHUB_EVENT_NAME") != "schedule"
                  or not os.getenv("GITHUB_WORKFLOW_REF", "").endswith("/.github/workflows/recovery.yml@refs/heads/main")):
        raise ValueError("recovery restricted to scheduled main")
    history = {name: github(name) for name in WORKFLOWS}
    name = choose(history, now)
    if not name:
        print("Nothing eligible for recovery.")
        return
    print("Overdue workflow:", name)
    if apply:
        # Close the race with a scheduled start or PC kick while the workflow lists were loading.
        history[name] = github(name)
        if name != "brain.yml":
            other = "scan.yml" if name == "research.yml" else "research.yml"
            history[other] = github(other)
        if choose(history, now) == name:
            github(name, dispatch=True)
            print("Dispatched on main. Inspect the next successful publication to confirm recovery.")


if __name__ == "__main__":
    run(dt.datetime.now(UTC), sys.argv[1:] == ["--recover"])
