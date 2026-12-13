"""Manual execution review for linear USDT trades. The fill database stays on the watcher PC."""
import datetime as dt
import math
import sqlite3
from contextlib import closing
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


def command(cmd, arg, now_ms, journal_path):
    """Look up eligible alerts in the durable CSV, including those aged out of watcher state."""
    parts = (arg or "").split()
    if cmd == "fill" and len(parts) != 8:
        return USAGE
    if cmd == "fills" and len(parts) > 1:
        return "Use /fills or /fills ID."
    path = Path(journal_path)
    db = path.with_name("actual_fills.sqlite3")
    try:
        rows = journal.read(path.read_text(encoding="utf-8-sig")) if path.exists() else []
        alerts = {r["alert_id"]: r for r in rows if r.get("label") == "LIVE" and r["event"] == "alert"}
        trades = journal.trades(rows)
        taken = {t["id"] for t in trades if t["label"] == "LIVE" and t["choice"] == "took"}
        plans = {t["id"]: t["plan_r"] for t in trades if t["plan_state"] == "done"}
        if parts:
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
            with closing(sqlite3.connect(db)) as conn:
                fills = {r[0]: r for r in conn.execute("SELECT * FROM fills")}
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
