"""
Risk engine (AGENT_PROMPT.md sections 14 steps 9-13 and 15) - Phase 11.

Independent of signal generation: the strategies find signals, this module decides whether the account
may take one NOW and how big it may be. Fixed rules only; it never changes a strategy, never increases a
size because of "confidence", and never looks at earlier wins or losses to size a trade.

  blackout        no entry within +-60 min of a high-impact event (calendar: events.yaml + config.yaml -> events)
  day / week      closed LIVE results today <= -3R or this week <= -6R -> no new entries
  suspended       a strategy version x timeframe whose live drawdown exceeds 8R (until the operator resumes it)
  heat            <= 3 open live positions, <= 1 per coin, <= 1 per group of correlated coins and direction
  rr_tp1          reward to TP1 >= 2R (never widen the stop to get there)
  path            no opposing liquidity pool / support-resistance level between entry and TP1
  duplicate       no second signal of the same strategy / coin / timeframe while one is open or cooling down
Position size = equity x risk% / |entry - stop|; risk% capped (0.5% in the first live month, never above 1%),
leverage capped at 3x by making the position SMALLER.

Pure functions: no internet, no files.
"""
import datetime as dt
import os

import numpy as np
import pandas as pd

DEFAULTS = dict(
    blackout_minutes=60,          # section 14 step 11
    day_limit_r=-3.0,             # section 15 drawdown controls
    week_limit_r=-6.0,
    strategy_max_dd_r=8.0,
    strategy_dd_limits={},        # Phase 19 A: "id@version|tf": limit in R from the family table (only when it is active)
    max_positions=3,              # portfolio heat
    max_per_coin=1,
    corr_threshold=0.7,           # 1h returns over corr_bars: >= 0.7 -> one exposure
    corr_bars=720,                # 30 days of 1h candles
    min_tp1_r=2.0,                # section 14 step 9
    path_margin_r=0.05,           # a level within 0.05R of TP1 counts as the target itself, not in the way
    max_risk_pct=1.0,             # section 15: never above 1%
    first_month_risk_pct=0.5,     # 0.5% while validating and in the first live month
    first_month_days=30,
    drawdown_brake_pct=10.0,      # 2026-10-11 (the playbook's section 4): the live account 10% below its peak ...
    drawdown_brake_risk_pct=0.5,  # ... -> 0.5% risk per trade until it is back at the peak
    max_leverage=3.0,
    calendar_horizon_days=7,      # events of the coming 7 days are listed; warn only when no future event exists
    resume={},                    # "id@version|tf": "YYYY-MM-DD" - operator resumes a suspended strategy
)
STEPS = {   # step name -> text (section 14 numbering)
    "blackout": "14.11 high-impact event within ±60 min",
    "day_halt": "15 daily loss limit reached (-3R) - no new entries today",
    "week_halt": "15 weekly loss limit reached (-6R) - no new entries this week",
    "suspended": "15 strategy suspended (live drawdown > 8R)",
    "heat": "14.12 portfolio heat: 3 positions already open",
    "coin": "14.12 already a position on this coin",
    "correlated": "14.12 already exposed in the same direction through a correlated coin",
    "rr_tp1": "14.9 reward to TP1 below 2R",
    "path": "14.10 opposing level between entry and TP1",
    "duplicate": "14.13 same strategy / coin / timeframe still open or cooling down",
    # the operator's playbook (step 3, docs/PLAYBOOK.md) - for its PB-* strategies only
    "pb_blackout": "playbook 2.1: high-impact event within ±15 min",
    "pb_day_halt": "playbook 6.1: daily loss limit reached (-2R) - stop for the day",
    "pb_heat": "playbook 6.1: 2 positions already open",
    "pb_open_risk": "playbook 6.1: total open risk would exceed 1.5%",
    "pb_trades_day": "playbook 6.1: maximum trades for today reached",
    "pb_losses_pause": "playbook 6.1: 3 losses in a row - 30-minute break",
    "pb_losses_stop": "playbook 6.1: 4 losses in a row - stop for the day",
    "pb_coin": "playbook 2.5: not on the playbook's coin list (liquidity / spread filters)",
}
PB_DEFAULTS = dict(blackout_minutes=15, max_positions=2, max_open_risk_pct=1.5, day_limit_r=-2.0, week_limit_r=-6.0,
                   max_trades_day=6, pause_after_losses=3, pause_minutes=30, stop_after_losses=4, big_win_r=2.0,
                   liq_x=2.0)


def pb_settings(section):
    """The playbook's risk rules (config.yaml -> playbook -> risk)."""
    s = dict(PB_DEFAULTS)
    s.update({k: v for k, v in ((section or {}).get("risk") or {}).items() if k in PB_DEFAULTS})
    return s


def today_stats(logdf, now):
    """The LIVE (APPROVED) day so far: entries made today, and the losing streak of today's closed trades
    (count, close time of the last loss in ms)."""
    live = _live(logdf)
    today = now.strftime("%Y-%m-%d")
    et = live["entry_time_utc"].astype(str) if "entry_time_utc" in live else pd.Series(dtype=str)
    entries = int((et.str[:10] == today).sum())
    d = _closed_r(live)
    d = d[d["closed_time_utc"].astype(str).str[:10] == today].sort_values("closed_time_utc")
    streak, last = 0, None
    for _, r in d.iterrows():
        if float(r["result_r"]) < 0:
            streak, last = streak + 1, _ms(r["closed_time_utc"])
        else:
            streak = 0
    return entries, streak, last


def pb_size_factor(logdf, now, PB, late=False, half=False, last_week_r=None, grade=None):
    """The playbook's size rules (sections 2.3, 5.2, 6.1, 11): half size in late US hours / at the weekend, for a
    counter-trend sweep (Strategy B in a trend), after a large win (the last closed live trade >= big_win_r), and in
    the week after a -6R week; step 3d: for a grade B setup (grade = the card's half_size reason). Never larger than
    1. Returns (factor, reasons)."""
    why = []
    if late:
        why.append("late US / weekend: half size (playbook 2.3)")
    if half:
        why.append("counter-trend sweep: half size (playbook 5.2)")
    if grade:
        why.append(f"{grade}: half size")
    d = _closed_r(_live(logdf))
    if len(d) and float(d.sort_values("closed_time_utc")["result_r"].iloc[-1]) >= PB["big_win_r"]:
        why.append(f"after a win of {PB['big_win_r']:g}R or more: half size (playbook 11)")
    if last_week_r is not None and last_week_r <= PB["week_limit_r"]:
        why.append(f"last week {last_week_r:+.1f}R: half size this week (playbook 6.1)")
    return (0.5 if why else 1.0), why


def last_week_r(logdf, now):
    d = _closed_r(_live(logdf))
    w1 = (now - dt.timedelta(days=now.weekday())).strftime("%Y-%m-%d")
    w0 = (now - dt.timedelta(days=now.weekday() + 7)).strftime("%Y-%m-%d")
    t = d["closed_time_utc"].astype(str).str[:10]
    return round(float(d.loc[(t >= w0) & (t < w1), "result_r"].sum()), 3)
LIVE_OPEN = ("AWAITING_5M", "AWAITING_FILL", "ENTRY_TRIGGERED", "POSITION_ACTIVE", "TP1_HIT")


def settings(risk_section, events=None):
    s = dict(DEFAULTS)
    s.update(risk_section or {})
    s["resume"] = dict(s.get("resume") or {})
    s["strategy_dd_limits"] = dict(s.get("strategy_dd_limits") or {})
    s["events"] = parse_events(events)
    return s


def _ms(txt):
    return int(pd.Timestamp(str(txt), tz="UTC").value // 1_000_000)


CALENDAR_FILE = "events.yaml"       # the event calendar file at the repository root (read with config.yaml -> events)


def load_calendar(path):
    """The events list of events.yaml ([] when the file does not exist). A file that cannot be read raises
    ValueError, which the scan reports (the blackout is then off - never silently)."""
    import yaml
    if not os.path.exists(path):
        return []
    try:
        with open(path) as f:
            doc = yaml.safe_load(f) or {}
    except yaml.YAMLError as e:
        raise ValueError(f"{os.path.basename(path)} is not valid YAML: {e}")
    items = doc.get("events") if isinstance(doc, dict) else None
    if items is None:
        return []
    if not isinstance(items, list) or not all(isinstance(e, dict) for e in items):
        raise ValueError(f"{os.path.basename(path)}: 'events' must be a list of {{utc, type, name}} entries")
    return items


def parse_events(items):
    """config.yaml -> events: [{utc: "2026-10-14 12:30", type: CPI, name: ...}] or, for an exchange incident,
    {from: ..., until: ..., type: exchange_incident, name: ...}. Returns [(start_ms, end_ms, type, name)];
    a bad entry raises ValueError (shown in the report, never silently skipped)."""
    out = []
    for i, e in enumerate(items or []):
        try:
            if "utc" in e:
                a = b = _ms(e["utc"])
            else:
                a, b = _ms(e["from"]), _ms(e["until"])
            if b < a:
                raise ValueError("until is before from")
            out.append((a, b, str(e.get("type", "event")), str(e.get("name", e.get("type", "event")))))
        except Exception as x:
            raise ValueError(f"events entry {i + 1} ({e}): {x}")
    return sorted(out)


def blackout(t_ms, events, minutes):
    """Events whose +-minutes window contains t_ms (an incident: its whole from-until span, +- minutes)."""
    w = minutes * 60_000
    return [e for e in events if e[0] - w <= t_ms <= e[1] + w]


def upcoming(events, now_ms, days):
    return [e for e in events if e[1] >= now_ms and e[0] <= now_ms + days * 86_400_000]


def _live(logdf):
    if logdf is None or logdf.empty:
        return pd.DataFrame(columns=list(logdf.columns) if logdf is not None else [])
    return logdf[logdf["stage"] == "APPROVED"]


def _closed_r(live):
    d = live[(live["state"] == "CLOSED") & live["result_r"].notna()].copy()
    d["result_r"] = d["result_r"].astype(float)
    return d


def day_week_r(logdf, now):
    """Closed LIVE (APPROVED) results today and this week (Monday-Sunday, UTC)."""
    d = _closed_r(_live(logdf))
    today = now.strftime("%Y-%m-%d")
    week0 = (now - dt.timedelta(days=now.weekday())).strftime("%Y-%m-%d")
    day = d.loc[d["closed_time_utc"].astype(str).str[:10] == today, "result_r"].sum()
    week = d.loc[d["closed_time_utc"].astype(str).str[:10] >= week0, "result_r"].sum()
    return round(float(day), 3), round(float(week), 3)


def drawdowns(logdf, resume=None):
    """Live drawdown (R, from the best point) per 'id@version|tf', counting only trades closed after the
    operator's resume date for that key."""
    resume = resume or {}
    d = _closed_r(_live(logdf))
    out = {}
    if d.empty:
        return out
    d["version"] = d["version"].fillna("1.0").astype(str)
    for (s, v, tf), g in d.sort_values("closed_time_utc").groupby(["strategy", "version", "tf"]):
        key = f"{s}@{v}|{tf}"
        if key in resume:
            g = g[g["closed_time_utc"].astype(str).str[:10] >= str(resume[key])]
        eq = np.cumsum(np.r_[0.0, g["result_r"].to_numpy()])
        out[key] = round(float((np.maximum.accumulate(eq) - eq).max()), 3)
    return out


def corr_groups(closes, threshold, bars):
    """Groups of coins whose 1h returns (last `bars`) correlate >= threshold, joined transitively.
    closes: {coin: pd.Series of 1h closes indexed by close time}. Returns {coin: group name}."""
    coins = sorted(closes)
    rets = pd.DataFrame({c: closes[c].iloc[-(bars + 1):].pct_change() for c in coins}).dropna(how="all")
    parent = {c: c for c in coins}

    def root(c):
        while parent[c] != c:
            c = parent[c]
        return c
    if len(coins) > 1 and len(rets) > 30:
        cm = rets.corr(min_periods=30)
        for i, a in enumerate(coins):
            for b in coins[i + 1:]:
                if np.isfinite(cm.at[a, b]) and cm.at[a, b] >= threshold:
                    parent[root(b)] = root(a)
    groups = {}
    for c in coins:
        groups.setdefault(root(c), []).append(c)
    return {c: "+".join(sorted(groups[root(c)])) for c in coins}


def risk_pct(cfg_pct, logdf, now, S):
    """The risk % actually used: the config value, capped at 1%, and at 0.5% until 30 days after the first
    LIVE entry (no live entry yet = still validating). Returns (pct, note)."""
    pct, notes = float(cfg_pct), []
    if pct > S["max_risk_pct"]:
        notes.append(f"config risk {pct:g}% is above the {S['max_risk_pct']:g}% maximum - capped")
        pct = S["max_risk_pct"]
    live = _live(logdf)
    started = live["entry_time_utc"].dropna().astype(str) if "entry_time_utc" in live else pd.Series(dtype=str)
    started = started[started != ""]
    first = pd.Timestamp(started.min(), tz="UTC") if len(started) else None
    if first is None or now - first.to_pydatetime() < dt.timedelta(days=S["first_month_days"]):
        if pct > S["first_month_risk_pct"]:
            notes.append(f"first live month: {S['first_month_risk_pct']:g}% maximum")
            pct = S["first_month_risk_pct"]
    brake = drawdown_brake(logdf, pct, S)
    if brake["on"] and pct > S["drawdown_brake_risk_pct"]:
        notes.append(f"drawdown brake: the live account is {brake['dd_pct']:.1f}% below its peak - "
                     f"{S['drawdown_brake_risk_pct']:g}% until it is back at the peak")
        pct = S["drawdown_brake_risk_pct"]
    return pct, "; ".join(notes)


def drawdown_brake(logdf, pct, S):
    """The playbook's drawdown brake (section 4): walk the closed LIVE trades in time order as account % (each
    result in R x the risk % used then: pct, or the brake's lower % while the brake was on). The brake goes ON
    when the account is drawdown_brake_pct below its peak and OFF again only back at the peak.
    Returns dict(on, dd_pct, peak_pct, now_pct) - all 0 / False without closed live trades."""
    out = dict(on=False, dd_pct=0.0, peak_pct=0.0, now_pct=0.0)
    lim, low = float(S.get("drawdown_brake_pct") or 0), float(S.get("drawdown_brake_risk_pct") or pct)
    if lim <= 0:
        return out
    live = _live(logdf)
    if live.empty or "result_r" not in live or "state" not in live:
        return out
    done = _closed_r(live)
    if "closed_time_utc" in done:
        done = done.assign(_t=done["closed_time_utc"].astype(str)).sort_values("_t", kind="stable")
    eq, peak, on = 0.0, 0.0, False
    for r in done["result_r"].astype(float):
        eq += r * (min(low, pct) if on else pct)
        peak = max(peak, eq)
        dd = (peak - eq) / (100 + peak) * 100
        if dd >= lim:
            on = True
        elif eq >= peak:
            on = False
    return dict(on=on, dd_pct=round((peak - eq) / (100 + peak) * 100, 2), peak_pct=round(peak, 2),
                now_pct=round(eq, 2))


def size(equity, pct, entry, stop, max_leverage):
    """Position size (section 15). Never larger than max_leverage x equity: a tighter stop gives a SMALLER
    risk instead. Returns dict(qty, notional, leverage, risk_usdt, capped)."""
    R = abs(entry - stop)
    qty = equity * pct / 100 / R if R > 0 else 0.0
    capped = qty * entry > max_leverage * equity
    if capped:
        qty = max_leverage * equity / entry
    return dict(qty=qty, notional=qty * entry, leverage=qty * entry / equity, risk_usdt=qty * R, capped=capped)


def meets_min_tp1_r(direction, entry, tp1, risk_distance, minimum_r):
    """Compare in R units so rounding at the threshold is independent of the coin's price scale."""
    if risk_distance <= 0:
        return False
    reward_r = direction * (tp1 - entry) / risk_distance
    return np.isfinite(reward_r) and reward_r >= minimum_r - 1e-9


def path_levels(feats, t, d):
    """Freeze finite opposing levels from the signal candle for both LIVE checks."""
    names = ("smc_liq_above", "resistance") if d == 1 else ("smc_liq_below", "support")
    levels = []
    for name in names:
        if feats is not None and name in feats:
            value = feats[name].iloc[t]
            if pd.notna(value) and np.isfinite(value):
                levels.append(float(value))
    return levels


def path_blocked(d, entry, tp1, R, levels, margin_r):
    """True when an OPPOSING level (long: pools / resistance above, short: below) lies between entry and TP1."""
    lim = tp1 - d * margin_r * R
    for x in levels:
        if x is not None and np.isfinite(x) and d * (x - entry) > 0 and d * (lim - x) > 0:
            return True
    return False


def portfolio_blocks(positions, p, groups, S):
    """Exposure limits shared by the scanner and watcher, including pending entries."""
    fails = []
    if len(positions) >= S["max_positions"]:
        fails.append("heat")
    if sum(o["coin"] == p["coin"] for o in positions) >= S["max_per_coin"]:
        fails.append("coin")
    g = groups.get(p["coin"], p["coin"])
    if any(o["coin"] != p["coin"] and groups.get(o["coin"], o["coin"]) == g and o["direction"] == p["direction"]
           for o in positions):
        fails.append("correlated")
    return fails


class Book:
    """The account's risk state during one run: what is open live, and what this run already accepted."""

    def __init__(self, logdf, now, S, groups):
        self.S, self.now, self.groups = S, now, groups
        self.day_r, self.week_r = day_week_r(logdf, now)
        self.dd = drawdowns(logdf, S["resume"])
        live = _live(logdf)
        is_open = live["state"].isin(LIVE_OPEN) if "state" in live else pd.Series(False, index=live.index)
        self.open = [dict(coin=r["coin"], direction=r["direction"]) for _, r in live[is_open].iterrows()]
        self.logdf = logdf
        self.accepted_today = 0

    def dd_limit(self, key):
        """The live drawdown limit of one strategy version x timeframe: its family-table limit when the family table
        is active (Phase 19 A: the card's own Monte Carlo 95% drawdown per 100 trades), else strategy_max_dd_r."""
        return float(self.S.get("strategy_dd_limits", {}).get(key, self.S["strategy_max_dd_r"]))

    def suspended(self):
        return sorted(k for k, v in self.dd.items() if v > self.dd_limit(k))

    def halts(self):
        out = []
        if self.day_r <= self.S["day_limit_r"]:
            out.append("day_halt")
        if self.week_r <= self.S["week_limit_r"]:
            out.append("week_halt")
        return out

    def check(self, p, cooldown_ms=0):
        """Section 14 steps 9-13 + section 15 for one plan (dict with coin, timeframe, strategy, version,
        direction, entry, stop, tp1, signal_ms, levels). Returns the failed steps (empty = allowed).
        A playbook plan (p['gate'] == 'playbook') is checked by the playbook's own rules instead (check_pb)."""
        if p.get("gate") == "playbook" and self.S.get("playbook"):
            return self.check_pb(p, cooldown_ms)
        S, fails = self.S, []
        d = 1 if p["direction"] == "LONG" else -1
        R = abs(p["entry"] - p["stop"])
        if blackout(p["signal_ms"], S["events"], S["blackout_minutes"]) or \
                blackout(int(self.now.timestamp() * 1000), S["events"], S["blackout_minutes"]):
            fails.append("blackout")
        fails += self.halts()
        if f"{p['strategy']}@{p['version']}|{p['timeframe']}" in self.suspended():
            fails.append("suspended")
        fails += portfolio_blocks(self.open, p, self.groups, S)
        if not meets_min_tp1_r(d, p["entry"], p["tp1"], R, S["min_tp1_r"]):
            fails.append("rr_tp1")
        if path_blocked(d, p["entry"], p["tp1"], R, p.get("levels") or [], S["path_margin_r"]):
            fails.append("path")
        if self.duplicate(p, cooldown_ms):
            fails.append("duplicate")
        return fails

    def check_pb(self, p, cooldown_ms=0):
        """The playbook's rules (step 3, docs/PLAYBOOK.md) for one PB-* plan: news +-15 min, the -2R day / -6R week,
        2 open positions and 1.5% open risk, the trades-per-day and losing-streak limits, the coin list; plus the
        agent's per-coin, correlation, suspension and duplicate checks. The 2R-to-TP1 and path rules are the
        agent's, not the playbook's (it asks >= 1.5R to TP2 after fees, checked when the trade is planned)."""
        S, PB, fails = self.S, self.S["playbook"], []
        now_ms = int(self.now.timestamp() * 1000)
        if blackout(p["signal_ms"], S["events"], PB["blackout_minutes"]) or \
                blackout(now_ms, S["events"], PB["blackout_minutes"]):
            fails.append("pb_blackout")
        if self.day_r <= PB["day_limit_r"]:
            fails.append("pb_day_halt")
        if self.week_r <= PB["week_limit_r"]:
            fails.append("week_halt")
        if f"{p['strategy']}@{p['version']}|{p['timeframe']}" in self.suspended():
            fails.append("suspended")
        if len(self.open) >= PB["max_positions"]:
            fails.append("pb_heat")
        if (len(self.open) + 1) * float(p.get("risk_pct") or 0) > PB["max_open_risk_pct"] + 1e-9:
            fails.append("pb_open_risk")
        entries, streak, last = today_stats(self.logdf, self.now)
        if entries + self.accepted_today >= PB["max_trades_day"]:
            fails.append("pb_trades_day")
        if streak >= PB["stop_after_losses"]:
            fails.append("pb_losses_stop")
        elif streak >= PB["pause_after_losses"] and last is not None and now_ms - last < PB["pause_minutes"] * 60_000:
            fails.append("pb_losses_pause")
        coins = S.get("pb_coins")
        if coins is not None and p["coin"] not in coins:
            fails.append("pb_coin")
        if sum(o["coin"] == p["coin"] for o in self.open) >= S["max_per_coin"]:
            fails.append("coin")
        g = self.groups.get(p["coin"], p["coin"])
        if any(o["coin"] != p["coin"] and self.groups.get(o["coin"], o["coin"]) == g and o["direction"] == p["direction"]
               for o in self.open):
            fails.append("correlated")
        if self.duplicate(p, cooldown_ms):
            fails.append("duplicate")
        return fails

    def duplicate(self, p, cooldown_ms):
        lg = self.logdf
        if lg is None or lg.empty:
            return False
        same = lg[(lg["strategy"] == p["strategy"]) & (lg["coin"] == p["coin"]) & (lg["tf"] == p["timeframe"])
                  & (lg["stage"] == "APPROVED")]
        if same["state"].isin(LIVE_OPEN).any():
            return True
        done = same.loc[same["state"] == "CLOSED", "closed_time_utc"].dropna().astype(str)   # real trades only
        done = done[done != ""]
        return bool(len(done)) and p["signal_ms"] < _ms(done.max()) + 60_000 + cooldown_ms

    def accept(self, p):
        self.open.append(dict(coin=p["coin"], direction=p["direction"]))
        self.accepted_today += 1
