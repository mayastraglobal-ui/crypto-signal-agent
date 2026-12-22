"""Read-only LIVE comparison and manually entered execution reports on the watcher PC."""
import csv
import datetime as dt
import html
import math
import sqlite3
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path

import pandas as pd

from engine import fill_journal, journal, signal_overlap, track_record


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
    counts = Counter(r["alert_id"] for r in rows if r["event"] == "alert")
    plans = {r["alert_id"]: r for r in rows if r["event"] in ("plan", "plan not filled")}
    actual = {r["alert_id"]: r.get("result_r") for r in rows if r["event"] == "your result"}
    scans = [r for r in signals if r.get("stage") == "APPROVED"]
    scan_counts = Counter(s["id"] for s in scans if s.get("id"))
    matches = {}
    for i, s in enumerate(scans):
        stamp = minute(s.get("confirm_5m_utc") or s.get("signal_time_utc"))
        if stamp is None or not all(key(s)):
            continue
        for aid, alert in alerts.items():
            sent = minute(alert.get("time_utc"))
            if sent and key(s) == key(alert) and stamp <= sent <= stamp + dt.timedelta(minutes=5):
                matches.setdefault(aid, []).append(i)
    used = set()
    result = []

    def comparison(s, a, state):
        aid = a.get("alert_id")
        unique = counts[aid] == 1
        plan = plans.get(aid, {}) if unique else {}
        sid = s.get("id")
        trade_id = f"scan:{sid}" if sid else f"alert:{aid}" if aid else None
        return dict(match=state, trade_id=trade_id, signal_id=sid, coin=(s or a).get("coin"), strategy=(s or a).get("strategy"),
                    version=(s or a).get("version"), tf=(s or a).get("tf"), side=s.get("direction") or a.get("side"),
                    signal_utc=s.get("signal_time_utc"), sent_utc=a.get("time_utc"), alert_id=aid,
                    scanner_entry=s.get("entry"), watcher_entry=a.get("entry"),
                    scanner_status=s.get("status"), risk_blocks=s.get("risk_blocks"),
                    scanner_exit=s.get("closed_time_utc"), scanner_reason=s.get("close_reason"),
                    watcher_exit=plan.get("time_utc"), watcher_status=plan.get("event"),
                    scanner_net_r=s.get("result_r") if journal._num(s.get("fees_r")) is not None
                    and s.get("status") in track_record.LEGACY_EXITS and state != "blocked by scanner" else None,
                    watcher_plan_r=plan.get("result_r"), reported_r=actual.get(aid) if unique else None)

    candidates = Counter(i for ids in matches.values() for i in ids)
    for aid, a in alerts.items():
        ids = matches.get(aid, [])
        if (counts[aid] == 1 and len(ids) == 1 and candidates[ids[0]] == 1
                and scan_counts[scans[ids[0]].get("id")] <= 1):
            i = ids[0]
            used.add(i)
            state = "blocked by scanner" if "NO_TRADE" in (scans[i].get("status"), scans[i].get("state")) else "paired"
            result.append(comparison(scans[i], a, state))
        else:
            result.append(comparison({}, a, "ambiguous" if ids or counts[aid] > 1 else "watcher only"))
    for i, s in enumerate(scans):
        if i not in used:
            result.append(comparison(s, {}, "ambiguous" if i in candidates or scan_counts[s.get("id")] > 1 else "scanner only"))
    return sorted(result, key=lambda x: x["sent_utc"] or x["signal_utc"] or "", reverse=True)


def _sensitivity(samples):
    minutes, days = defaultdict(list), defaultdict(list)
    for stamp, r in samples:
        minutes[stamp].append(r)
        days[stamp.date()].append(r)
    if not minutes:
        return ["No eligible closes."]
    avg = math.fsum(math.fsum(v) / len(v) for v in minutes.values()) / len(minutes)
    lines = [f"{len(minutes)} UTC minutes on {len(days)} dates · equal minute mean {avg:+.3f}R"]
    if len(days) > 1:
        best = max(days, key=lambda d: (math.fsum(days[d]), d))
        rest = math.fsum(v for d, values in days.items() if d != best for v in values)
        lines.append(f"Without best UTC day ({best}) · remaining total {rest:+.3f}R")
    else:
        lines.append("Need another day to remove the best day.")
    if len(minutes) < 10 or len(days) < 5:
        lines.append("Limited evidence · fewer than 10 minutes or 5 dates.")
    return lines


def _local(path, now):
    rows = journal.read(path.read_text(encoding="utf-8-sig")) if path.exists() else []
    alerts = {r["alert_id"]: r for r in rows if r["event"] == "alert" and r.get("label") == "LIVE"}
    counts = Counter(r["alert_id"] for r in rows if r["event"] == "alert")
    taken = {t["id"]: t for t in journal.trades(rows)
             if t["label"] == "LIVE" and t["choice"] == "took" and t["id"] in alerts}
    db = path.with_name("actual_fills.sqlite3")
    executions, omitted = {}, 0
    if db.exists():
        with closing(sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)) as conn:
            for fill in conn.execute("SELECT alert_id, entry_utc, entry, exit, quantity, fees, funding FROM fills"):
                aid = fill[0]
                if counts[aid] != 1 or aid not in taken:
                    omitted += 1
                    continue
                try:
                    stamp = dt.datetime.strptime(alerts[aid]["time_utc"], "%Y-%m-%d %H:%M")
                    e = fill_journal._execution(alerts[aid], fill, taken[aid]["plan_r"], now, None)
                    executions[aid] = (stamp, e)
                except (TypeError, ValueError, KeyError, ArithmeticError):
                    omitted += 1
    lines = ["LIVE · manually recorded closed fills on this PC",
             f"{len(executions)} of {len(taken)} taken alerts have usable fills · {omitted} excluded records"]
    if executions:
        values = [x for _, x in executions.values()]
        lines += [f"Net {math.fsum(x.net for x in values):+.4f} USDT · {math.fsum(x.net_r for x in values):+.3f}R",
                  f"Fees {math.fsum(x.fees for x in values):+.4f} · funding {math.fsum(x.funding for x in values):+.4f} USDT (positive paid)",
                  f"Mean entry difference {math.fsum(x.bps for x in values) / len(values):+.1f} bps (positive worse, already included)",
                  "Grouped by alert time"]
        lines += _sensitivity((stamp, x.net_r) for stamp, x in executions.values())
    else:
        lines.append("Net unavailable. Use /fills and record a completed trade with /fill.")
    lines.append("Manual sample only. Excludes /result estimates and open positions.")
    return rows, executions, lines


def _scanner(path, track, now):
    stamp = dt.datetime.strptime(track["utc"], "%Y-%m-%d %H:%M")
    if not dt.timedelta() <= now - stamp <= dt.timedelta(hours=3):
        raise ValueError("Stale scanner snapshot")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if not {"id", "stage", "status", "signal_time_utc", "fees_r", "result_r"} <= set(reader.fieldnames or []):
            raise ValueError("Incomplete scanner log")
        scans = list(reader)
    if any(None in s or None in s.values() for s in scans):
        raise ValueError("Incomplete row")
    perf, closed = track_record.accounting(pd.DataFrame(scans), with_closed=True)
    if perf["rows"] != track["performance"]["rows"] or perf["by_stage"] != track["performance"]["by_stage"]:
        raise ValueError("Track record and log disagree")
    eligible = signal_overlap.eligible(closed, stamp)
    return scans, perf, eligible[eligible.status.isin(track_record.LEGACY_EXITS)]


def _compare(rows, scans, executions, eligible, aid):
    pairs = reconcile(rows, scans)
    if aid:
        pair = next((p for p in pairs if p["alert_id"] == aid), None)
        if not pair:
            return ["Unknown LIVE alert ID. See /reconcile."]
        def value(v):
            number = journal._num(v)
            return "unavailable" if number is None else f"{number:+.3f}R"

        p = pair
        net = eligible[(eligible["id"] == p["signal_id"]) & (eligible["stage"] == "APPROVED")]
        fill = executions.get(aid)
        return [f"{aid} · {p['coin']} {p['side']} {p['strategy']}@{p['version']} {p['tf']}",
                f"{p['match']} · {p['scanner_status'] or '—'} · {p['risk_blocks'] or '—'}",
                f"Signal {p['signal_utc'] or '—'} · alert {p['sent_utc']} UTC",
                f"Scanner modeled net {value(net.iloc[0]['result_r'] if len(net) == 1 else None)}",
                f"Watcher pre-fee plan {value(p['watcher_plan_r'])} · /result estimate {value(p['reported_r'])}",
                f"Manual fill net {fill[1].net:+.4f} USDT · {fill[1].net_r:+.3f}R" if fill else "No usable manual fill."]
    counts = Counter(p["match"] for p in pairs)
    lines = ["LIVE · scanner and Telegram", " · ".join(f"{label} {counts[label]}" for label in
             ("paired", "blocked by scanner", "watcher only", "scanner only", "ambiguous")),
             "Ambiguous counts include both sides. Different feeds and merged alerts can leave gaps.",
             "Recent alerts · use /reconcile ID"]
    for p in [r for r in pairs if r["alert_id"]][:10]:
        reason = (" · " + p["risk_blocks"][:90]) if p["risk_blocks"] else ""
        fill = "recorded" if p["alert_id"] in executions else "unavailable"
        lines.append(f"{p['alert_id']} · {p['coin']} · {p['match']}{reason} · fill {fill}")
    return lines


def command(cmd, arg, now_ms, journal_path, track):
    path = Path(journal_path)
    now = dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc).replace(tzinfo=None)
    rows, executions, lines = _local(path, now)
    if cmd != "profit":
        if cmd == "reconcile":
            lines = []
        try:
            scans, perf, eligible = _scanner(path.parent.parent / "reports" / "signals_log.csv", track, now)
        except (KeyError, TypeError, ValueError, OSError, csv.Error):
            lines.append("Scanner unavailable, stale or inconsistent. Wait for the hourly sync.")
        else:
            lines.append(f"Scanner snapshot {track['utc']} UTC")
            if cmd == "reconcile":
                lines += _compare(rows, scans, executions, eligible, (arg or "").strip())
            else:
                lines.append("Scanner simulations · grouped by signal time")
                for stage, label in track_record.REPORT_STAGES.items():
                    data = eligible[eligible["stage"] == stage]
                    stats = perf["by_stage"][stage]
                    lines.append(f"{label} · {stats['logged']} logged · {stats['blocked']} blocked · {len(data)} costed closes")
                    if len(data):
                        lines.append(f"Modeled total {math.fsum(data['result_r']):+.3f}R")
                        lines += _sensitivity(zip(data["start"], data["result_r"]))
    message = []
    for line in lines:
        safe = html.escape(line, quote=False)
        if sum(map(len, message)) + len(message) + len(safe) > 3800:
            message.append("Additional details omitted.")
            break
        message.append(safe)
    return "\n".join(message)
