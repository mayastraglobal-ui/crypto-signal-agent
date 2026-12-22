"""Summarize independent research and delivery health. Only write the two autonomy reports."""
import datetime as dt
import html
import json
from pathlib import Path
import subprocess

PATH = "reports/autonomy.json"
STAMP = "%Y-%m-%d %H:%M"
TASKS = {"briefing": (0, 20), "daily": (15, 30), "weekly": (2, 0)}
BRANCHES = {"chatgpt/brain-" + name: name for name in TASKS}
VERSION = 1


def utc(txt):
    return dt.datetime.strptime(txt, STAMP).replace(tzinfo=dt.timezone.utc)


def fresh(txt, now, hours):
    try:
        return dt.timedelta() <= now - utc(txt) <= dt.timedelta(hours=hours)
    except (TypeError, ValueError):
        return False


def tips(root):
    """Ask only for task refs. Never check out or execute content from a task branch."""
    prefix = "refs/heads/"
    try:
        result = subprocess.run(["git", "ls-remote", "--heads", "origin", *[prefix + b for b in BRANCHES]],
                                cwd=root, capture_output=True, text=True, check=True, timeout=12)
        heads = {}
        for row in result.stdout.splitlines():
            sha, ref = row.split()
            if ref.startswith(prefix) and ref[len(prefix):] in BRANCHES:
                heads[ref[len(prefix):]] = sha
        return heads
    except (OSError, ValueError, subprocess.SubprocessError):
        return None


def due(name, now):
    """Latest scheduled publication with a full hour of grace, UTC."""
    hour, minute = TASKS[name]
    cutoff = now - dt.timedelta(hours=1)
    when = cutoff.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if when > cutoff:
        when -= dt.timedelta(days=1)
    if name == "weekly":
        when -= dt.timedelta(days=(when.weekday() + 1) % 7)
    return when


def deliveries(state, heads, now):
    out = {}
    for branch, name in BRANCHES.items():
        rec = state.get(branch, {})
        when = rec.get("when")
        expected = due(name, now)
        folder = "briefings" if name == "briefing" else name
        suffix = "-0820" if name == "briefing" else ""
        paths = {f"reports/claude/{folder}/{day:%Y-%m-%d}{suffix}.md"
                 for day in (expected, now) if name != "weekly" or day.weekday() == 6}
        if heads is None:
            status = "branch check unavailable"
        elif not heads.get(branch):
            status = "branch missing"
        elif heads[branch] != rec.get("sha"):
            status = "new submission awaiting processing"
        elif rec.get("status") != "applied":
            status = "submission refused"
        elif not fresh(when, now, 24 * 3650):
            status = "invalid delivery time"
        elif paths.intersection(rec.get("applied", [])):
            status = "current"
        else:
            status = "no current report submitted"
        out[name] = dict(status=status, handled=when, expected=expected.strftime(STAMP))
    return out


def _read(folder, name):
    try:
        return json.loads((folder / (name + ".json")).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _object(folder, name):
    value = _read(folder, name)
    return value if isinstance(value, dict) else {}


def _experiment(folder, track, history):
    import pandas as pd
    from engine import field_trials, intelligence, track_record

    ledger = _object(folder, "intelligence_ledger")
    if ledger.get("version") != intelligence.VERSION or not isinstance(ledger.get("forecasts"), dict):
        raise ValueError("Missing forecast ledger")
    log = pd.read_csv(folder / "signals_log.csv", dtype=str, keep_default_na=False)
    performance = track_record.accounting(log)
    if (performance["rows"] != track["performance"]["rows"]
            or performance["by_stage"] != track["performance"]["by_stage"]):
        raise ValueError("Scanner files disagree")
    data = field_trials.observations(log, ledger["forecasts"], track["utc"])
    return field_trials.advance(history, data, track["utc"])


def briefing_risk(folder, now, scan):
    """Only fixed names of failed checks are public. Do not expose the position book or event text."""
    try:
        from engine import debate
        report = _object(folder, "latest")
        if (not fresh(scan, now, 2) or report.get("generated_utc") != scan
                or not report.get("risk") or not report.get("position_book")):
            return "VETO - incomplete or stale risk snapshot"
        result = debate.risk_manager(report, now)
        failed = [name for name, veto, _ in result["checks"] if veto]
        return "VETO - " + ", ".join(failed) if failed else "no veto"
    except Exception:
        return "VETO - risk snapshot unavailable"


def snapshot(folder, now, heads, previous):
    stamp = now.strftime(STAMP)
    if previous and (previous["version"] != VERSION or utc(previous["utc"]) > now or not isinstance(previous["trials"], list)):
        raise ValueError("Invalid previous monitor state")
    checks = {}
    tasks = deliveries(_object(folder, "claude/state"), heads, now)
    for name, info in tasks.items():
        if info["status"] != "current":
            checks["ChatGPT " + name] = info["status"]

    track = _object(folder, "track_record")
    watch = _object(folder, "watcher_health")
    heartbeat = watch.get("heartbeat") or {}
    if not fresh(watch.get("last_utc"), now, 2) or watch.get("state") != "OK":
        checks["PC"] = "heartbeat missing or stale"
    elif not heartbeat.get("last_check_ok") or heartbeat.get("fails"):
        checks["PC"] = "last market check failed"
    elif heartbeat.get("maintenance_version") != VERSION:
        checks["PC"] = "update or restart watcher, then wait for heartbeat"
    elif heartbeat.get("code_old"):
        checks["PC"] = "code update available"
    if str(heartbeat.get("commands", "")).startswith("failing"):
        checks["Telegram"] = "check watcher connection"
    risk = _object(folder, "risk_state")
    if not fresh(risk.get("updated_utc"), now, 3):
        checks["risk"] = "missing or stale risk report"
    elif risk.get("halts"):
        checks["risk"] = "existing halt recorded, no override"
    counts = _read(folder, "research_counts")
    if not isinstance(counts, list):
        counts = []
    counts = [r for r in counts if isinstance(r, dict) and fresh(r.get("run_utc"), now, 90 * 24)]
    last = max((r["run_utc"] for r in counts), default=None)
    # The source retains 60 observations. Carry up to 90 calendar dates across monitor runs.
    daily = dict(previous.get("daily", {}))
    daily.update({r["run_utc"][:10]: int(r.get("new_cards") or 0) for r in counts})
    start = str(now.date() - dt.timedelta(days=89))
    daily = {k: v for k, v in daily.items() if start <= k <= str(now.date())}
    if not fresh(last, now, 30):
        checks["research"] = "daily run missing or stale"
    memory = _object(folder, "learning_memory")
    if not fresh(memory.get("utc"), now, 30) or memory.get("registry_utc") != last:
        checks["learning"] = "memory missing or behind research"
    audit = _object(folder, "robustness")
    if not fresh(audit.get("utc"), now, 30):
        checks["forward"] = "audit missing or stale"
    elif audit.get("locked"):
        shadow = audit.get("shadow") or {}
        if any(shadow.get(key, {}).get("state") != "ready" for key in audit["locked"]):
            checks["forward"] = "verify daily coverage with /forward"
    trials = previous["trials"] if previous else []
    if not fresh(track.get("utc"), now, 3):
        checks["scanner"] = "missing or stale snapshot"
    elif not fresh(_object(folder, "intelligence").get("utc"), now, 3):
        checks["forecast"] = "stale forecast report, experiments held"
    else:
        try:
            trials = _experiment(folder, track, trials)
        except Exception as exc:
            checks["experiments"] = f"inputs or history unavailable ({type(exc).__name__}), trials held"

    old = previous.get("issues", {})
    issues = {k: dict(note=v, since=old[k]["since"] if old.get(k, {}).get("note") == v else stamp)
              for k, v in checks.items()}
    events = [e for e in previous.get("events", []) if fresh(e["utc"], now, 90 * 24)]
    for name in sorted(set(issues) | set(old)):
        if old.get(name) != issues.get(name):
            events.append(dict(utc=stamp, component=name, note=checks.get(name, "provider retired" if name.startswith("Claude ") else "recovered")))
    cases = {}
    for component, issue in issues.items():
        if now - utc(issue["since"]) < dt.timedelta(hours=2):
            continue
        kind = component.split()[0]
        guidance = {
            "ChatGPT": "Inspect scheduled task history, environment and repository connection. Recheck the task branch.",
            "PC": "Check power, watcher version and heartbeat access on the PC.",
            "Telegram": "Verify the private watcher connection locally.",
            "scanner": "Inspect the last completed scan and its publication step.",
            "research": "Inspect the research workflow and candle coverage.",
            "forward": "Check frozen panel coverage. Never backfill a missing day.",
            "learning": "Check memory refresh against the registry timestamp.",
            "forecast": "Check forecast snapshot publication.",
            "risk": "Review the existing risk controls. Never bypass a halt.",
            "experiments": "Reproduce the inconsistent scanner inputs with a synthetic fixture.",
        }
        cases[component] = guidance[kind]
    return dict(version=VERSION, utc=stamp, cases=cases, started=previous.get("started", stamp), tasks=tasks,
                briefing_risk=briefing_risk(folder, now, track.get("utc")),
                issues=issues, events=events[-500:], trials=trials, scan=track.get("utc"),
                research=last, watcher=watch.get("last_utc"), records=memory.get("records"),
                pending=len(memory.get("pending") or []), days=len(daily), daily=daily,
                new_cards=sum(daily.values()))


def lines(data, view=""):
    result = [f"Research monitor · {data['utc']} UTC"]
    if view in ("", "health"):
        result += [f"Scanner {data['scan'] or 'missing'} · research {data['research'] or 'missing'} UTC",
                   f"PC heartbeat {data['watcher'] or 'missing'} UTC"]
        result += [f"{k} · {v['note']} since {v['since']}" for k, v in data["issues"].items()] or ["All checks current."]
        if view == "health":
            result += [f"ChatGPT {k} · last handled {v['handled'] or 'unknown'} · due {v['expected']} UTC"
                       for k, v in data["tasks"].items()]
            result += [f"{k} · {v}" for k, v in data.get("cases", {}).items()]
            result += ["Check ChatGPT tasks for missing submissions and Brain runs for pending work."]
    if view in ("", "research"):
        from engine.field_trials import describe
        result += [f"Last 90 days · {data['days']} research dates · {data['new_cards']} new cards",
                   f"Learning memory · {data['records']} reviews · {data['pending']} pending"]
        result += [describe(t) for t in reversed(data["trials"])] or ["No qualifying new experiment yet."]
        result += ["Shadow comparisons only. No changes to LIVE, approvals, risk or orders."]
    if view == "history":
        result += [f"Recent changes since {data['started']} UTC (up to 90 days)"]
        result += [f"{e['utc']} · {e['component']} · {e['note']}" for e in reversed(data["events"][-25:])]
    return result + ["/autonomy health · /autonomy research · /autonomy history"]


def telegram(data, arg, now_ms):
    now = dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc)
    if not data or data.get("version") != VERSION or not fresh(data.get("utc"), now, 3):
        return "Research monitor missing, stale or future-dated. Check GitHub scan and PC refresh."
    view = (arg or "").lower().strip()
    if view not in ("", "health", "research", "history"):
        return "Use /autonomy health, /autonomy research or /autonomy history."
    out = []
    for line in lines(data, view):
        safe = html.escape(line)
        if sum(map(len, out)) + len(out) + len(safe) > 3800:
            break
        out.append(safe)
    return "\n".join(out)


def publish(root):
    target = Path(root) / PATH
    previous = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
    if target.exists() and (not isinstance(previous, dict) or not previous):
        raise ValueError("Refusing to reset monitor history")
    heads = tips(root)
    data = snapshot(target.parent, dt.datetime.now(dt.timezone.utc), heads, previous)
    body = "# Research monitor\n\n" + "\n".join("- " + s for s in lines(data, "health")[:-1] + lines(data, "research")[1:])
    body += "\n\n## Recent changes\n\n" + "\n".join("- " + s for s in lines(data, "history")[1:-1])
    payload = json.dumps(data, allow_nan=False, indent=1)
    for path, content in ((target, payload), (target.with_suffix(".md"), body)):
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(content + "\n", encoding="utf-8")
        tmp.replace(path)
