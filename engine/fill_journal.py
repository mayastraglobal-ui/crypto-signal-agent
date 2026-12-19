"""Manual execution review for linear USDT trades. The fill database stays on the watcher PC."""
import datetime as dt
import html
import math
import sqlite3
import statistics
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path

from engine import journal

USAGE = (
    "After fully closing a LIVE trade, send:\n"
    "/fill ID YYYY-MM-DD HH:MM ENTRY EXIT QTY FEES FUNDING\n"
    "Use UTC time of first entry, quantity-weighted average entry and exit prices, and total base coin "
    "quantity (e.g. BTC). Fees and funding are totals in USDT: positive paid, negative received. "
    "Enter 0 if none. Resend the same ID to correct it. /fills shows IDs and comparisons."
)
SCHEMA = """CREATE TABLE IF NOT EXISTS fills (
    alert_id TEXT PRIMARY KEY, entry_utc TEXT NOT NULL, entry REAL NOT NULL, exit REAL NOT NULL,
    quantity REAL NOT NULL, fees REAL NOT NULL, funding REAL NOT NULL
)"""


def metrics(alert, fill):
    """Net return on one manually recorded fill. Execution prices already include slippage."""
    side = {"LONG": 1, "SHORT": -1}[alert["side"]]
    planned = float(alert["entry"])
    stop = float(alert["stop"])
    entry, exit_price, quantity, fees, funding = fill[2:]
    unit_risk = side * (planned - stop)
    if planned <= 0 or unit_risk <= 0 or quantity * unit_risk <= 0:
        raise ValueError("The alert has no usable planned stop distance.")
    # Use the planned stop distance with the actual quantity so plan and fill use the same R.
    net = side * (exit_price - entry) * quantity - fees - funding
    net_r = net / (quantity * unit_risk)
    adverse_bps = side * (entry - planned) / planned * 10000
    if not all(math.isfinite(v) for v in (net, net_r, adverse_bps, quantity * unit_risk)):
        raise ValueError("Prices, quantity or costs are outside the supported range.")
    return net, net_r, adverse_bps


def comparison(alert, fill, plan_r):
    net, net_r, adverse_bps = metrics(alert, fill)
    planned = float(alert["entry"])
    entry, exit_price, quantity, fees, funding = fill[2:]
    delay = dt.datetime.fromisoformat(fill[1]) - dt.datetime.fromisoformat(alert["time_utc"])
    gap = f" · gap {net_r - plan_r:+.2f}R" if plan_r is not None else ""
    plan = f"{plan_r:+.2f}R" if plan_r is not None else "pending/unavailable"
    return (f"{alert['coin']} {alert['side']} · {fill[0]}\n"
            f"First entry {fill[1]} UTC · {int(delay.total_seconds() // 60)} min after alert\n"
            f"Alert {planned:g} · filled {entry:g} · exit {exit_price:g} · entry difference {adverse_bps:+.1f} bps "
            "(positive = worse)\n"
            f"Qty {quantity:g} {alert['coin']} · fees {fees:g} · funding {funding:g} · net {net:+.4f} USDT ({net_r:+.2f}R)\n"
            f"Pre-fee plan {plan}{gap}")


@dataclass(frozen=True)
class _Execution:
    strategy: str
    coin: str
    net: float
    net_r: float
    bps: float
    minutes: int
    fees: float
    funding: float
    entry_r: float
    fee_r: float
    funding_r: float
    plan_r: float | None


def _execution(alert, fill, plan_r, now, since):
    """Signed R contributions, using the same original risk as metrics()."""
    entered = dt.datetime.fromisoformat(fill[1])
    alerted = dt.datetime.fromisoformat(alert["time_utc"])
    if not alerted <= entered <= now:
        raise ValueError("Invalid entry time")
    if since and entered < since:
        return None
    entry, exit_price, quantity, fees, funding = fill[2:]
    if min(entry, exit_price, quantity) <= 0:
        raise ValueError("Invalid fill")
    net, net_r, bps = metrics(alert, fill)
    planned = float(alert["entry"])
    distance = planned - float(alert["stop"])  # negative for shorts
    risk = abs(distance) * quantity
    entry_r = (planned - entry) / distance
    fee_r, funding_r = -fees / risk, -funding / risk
    if not all(math.isfinite(x) for x in (entry_r, fee_r, funding_r)):
        raise ValueError("Invalid cost")
    strategy = alert.get("strategy") or "Unknown"
    if alert.get("version"):
        strategy += "@" + alert["version"]
    return _Execution(strategy, alert.get("coin") or "Unknown", net, net_r, bps,
                      int((entered - alerted).total_seconds() // 60), fees, funding,
                      entry_r, fee_r, funding_r, plan_r)


def _breakdown(rows, field):
    groups = {}
    for row in rows:
        groups.setdefault(getattr(row, field), []).append(row)
    # Bound the Telegram reply. Show the most represented groups, without ranking returns.
    lines = []
    for key in sorted(groups, key=lambda k: (-len(groups[k]), k))[:5]:
        group = groups[key]
        name = html.escape(" ".join(key.split())[:40], quote=False)
        lines.append(f"{name} · {len(group)} · {statistics.fmean(r.net_r for r in group):+.2f}R avg"
                     f" · {statistics.fmean(r.bps for r in group):+.1f} bps")
    if len(groups) > 5:
        lines.append(f"{len(groups)-5} more groups included in totals.")
    return lines


def _execution_report(window, now_ms, alerts, taken, plans, fills):
    now = dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc).replace(tzinfo=None)
    since = None if window == "all" else now - dt.timedelta(days=int(window[:-1]))
    ids = taken.intersection(alerts)
    rows = []
    invalid = 0
    for aid in sorted(ids.intersection(fills)):
        try:
            row = _execution(alerts[aid], fills[aid], plans.get(aid), now, since)
        except (TypeError, ValueError, KeyError, OverflowError):
            invalid += 1
            continue
        if row is not None:
            rows.append(row)

    n = len(rows)
    period = "all entries" if since is None else f"last {window} by first entry UTC"
    lines = [f"LIVE execution · {period}",
             f"Manual fills · {n} in view · {len(ids - fills.keys())} taken alerts without fills (all time)"]
    if invalid:
        lines.append(f"Excluded {invalid} invalid records. Check /fills ID.")
    if not n:
        return "\n".join(lines + ["No matching fills. Use /fills for IDs and /fill after closing a LIVE trade."])

    wins = sum(r.net > 0 for r in rows)
    net = math.fsum(r.net for r in rows)
    total_r = math.fsum(r.net_r for r in rows)
    fees = math.fsum(r.fees for r in rows)
    funding = math.fsum(r.funding for r in rows)
    lines += [
        f"Net {net:+.4f} USDT · {total_r:+.2f}R · {total_r/n:+.2f}R avg · {wins}/{n} wins",
        f"Gross {math.fsum([net, fees, funding]):+.4f} USDT · fees {fees:g} · funding {funding:g} (+ paid)",
        f"Entry vs alert {statistics.fmean(r.bps for r in rows):+.1f} bps avg (+ worse)"
        f" · median delay {statistics.median(r.minutes for r in rows):g} min",
    ]
    paired = [r for r in rows if r.plan_r is not None]
    lines += ["", f"Finished plans · {len(paired)}/{n} matched"]
    if paired:
        plan = statistics.fmean(r.plan_r for r in paired)
        actual = statistics.fmean(r.net_r for r in paired)
        entry = statistics.fmean(r.entry_r for r in paired)
        fee = statistics.fmean(r.fee_r for r in paired)
        funding_effect = statistics.fmean(r.funding_r for r in paired)
        # The plan may exit in stages. Its final price alone is not a weighted exit.
        other = math.fsum([actual, -plan, -entry, -fee, -funding_effect])
        lines += [
            f"Matched averages · plan before fees {plan:+.3f}R · net {actual:+.3f}R · gap {actual-plan:+.3f}R",
            f"Gap breakdown · entry {entry:+.3f}R · fees {fee:+.3f}R · funding {funding_effect:+.3f}R"
            f" · exits/other {other:+.3f}R",
            "Positive helps. Exits/other is the unexplained remainder.",
        ]
    if len(paired) < journal.MIN_N:
        lines.append("Too few matched trades to draw conclusions.")
    lines += ["", "Strategy · fills · net avg · entry avg", *_breakdown(rows, "strategy"),
              "Coin · fills · net avg · entry avg", *_breakdown(rows, "coin"),
              "Manual data only. /fills ID for individual details."]
    return "\n".join(lines)


def command(cmd, arg, now_ms, journal_path):
    """Look up eligible alerts in the durable CSV, including those aged out of watcher state."""
    parts = (arg or "").split()
    if cmd == "fill" and len(parts) != 8:
        return USAGE
    if cmd == "fills" and len(parts) > 1:
        return "Use /fills or /fills ID."
    if cmd == "execution":
        window = (arg or "all").strip().lower()
        if window not in ("all", "7d", "30d", "90d"):
            return "Use /execution for all entries or /execution 7d, 30d or 90d."
    path = Path(journal_path)
    db = path.with_name("actual_fills.sqlite3")
    try:
        rows = journal.read(path.read_text(encoding="utf-8-sig")) if path.exists() else []
        alerts = {r["alert_id"]: r for r in rows if r.get("label") == "LIVE" and r["event"] == "alert"}
        trades = journal.trades(rows)
        taken = {t["id"] for t in trades if t["label"] == "LIVE" and t["choice"] == "took"}
        plans = {t["id"]: t["plan_r"] for t in trades if t["plan_state"] == "done"}
        if cmd != "execution" and parts:
            aid = parts[0]
            if aid not in taken or aid not in alerts:
                return "Choose a LIVE alert marked Took it in this PC's journal. See /fills."
        if cmd == "fill":
            entered = dt.datetime.strptime(" ".join(parts[1:3]), "%Y-%m-%d %H:%M")
            alert = alerts[aid]
            if not dt.datetime.fromisoformat(alert["time_utc"]) <= entered <= dt.datetime.fromtimestamp(
                    now_ms / 1000, dt.timezone.utc).replace(tzinfo=None):
                return "Use a UTC fill time between the alert minute and now."
            numbers = [float(s) for s in parts[3:]]
            if not all(math.isfinite(v) for v in numbers) or min(numbers[:3]) <= 0:
                return "Entry, exit and quantity must be positive. All five numbers must be finite."
            fill = (aid, entered.strftime("%Y-%m-%d %H:%M"), *numbers)
            detail = comparison(alert, fill, plans.get(aid))
            with closing(sqlite3.connect(db)) as conn, conn:
                conn.execute(SCHEMA)
                conn.execute("INSERT OR REPLACE INTO fills VALUES (?, ?, ?, ?, ?, ?, ?)", fill)
            return "Saved on this PC.\n" + detail

        fills = {}
        if db.exists():
            with closing(sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)) as conn:
                fills = {r[0]: r for r in conn.execute("SELECT * FROM fills")}
        if cmd == "execution":
            return _execution_report(window, now_ms, alerts, taken, plans, fills)
        if parts:
            return comparison(alerts[aid], fills[aid], plans.get(aid)) if aid in fills else f"No fill yet for {aid}."
        ids = [aid for aid in reversed(alerts) if aid in taken]
        recorded = [aid for aid in ids if aid in fills]
        lines = [f"LIVE fills on this PC: {len(recorded)} of {len(ids)} taken alerts recorded."]
        results = []
        for aid in recorded:
            try:
                results.append((*metrics(alerts[aid], fills[aid]), *fills[aid][5:]))
            except (ValueError, OverflowError, KeyError, TypeError):
                continue
        if len(recorded) != len(results):
            lines.append(f"Excluded {len(recorded)-len(results)} invalid entries. Check individual fills.")
        if results:
            n = len(results)
            net, total_r, bps, fees, funding = map(math.fsum, zip(*results))
            wins = sum(r[0] > 0 for r in results)
            lines += [f"Manual entries only · {wins}/{n} wins ({100*wins/n:.1f}%) · avg {total_r/n:+.2f}R",
                      f"Net {net:+.4f} USDT ({total_r:+.2f}R) including fees {fees:g} and funding {funding:g} USDT",
                      f"Mean entry difference {bps/n:+.1f} bps (positive = worse, already in prices)"]
        lines.append("Recent IDs · /fills ID for details · /fill for entry instructions")
        for aid in ids[:10]:
            status = "recorded" if aid in fills else "awaiting fill"
            lines.append(f"{alerts[aid]['time_utc']} UTC · {alerts[aid]['coin']} · {aid} · {status}")
        return "\n".join(lines)
    except (ValueError, OverflowError, KeyError, TypeError):
        return "Check the UTC date, prices, quantity, costs and original alert data. " + USAGE
    except (OSError, sqlite3.Error):
        return "Cannot access the local fill journal. Check the PC journal folder and retry."
