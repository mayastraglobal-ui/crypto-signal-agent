"""
Live watcher - instant Telegram alerts at every 5-minute candle close (operator request 2026-10-05).

The hourly GitHub scan checks the market once an hour, which is too late for scalping. This program runs all the
time on an always-on server (setup: docs/LIVE_WATCHER.md). Every 5 minutes, a few seconds after a candle closes,
it downloads the newest OKX USDT-perpetual candles and runs the SAME engine code as the hourly scan:

  1W / 1D / 4H / 1H regimes and timeframe permission  ->  the strategy rules on the timeframe that just closed
  ->  stop / targets (plan_trade)  ->  the 5m confirmation for cards with confirm_5m  ->  Telegram alert

Only strategy versions x timeframes whose research status allows it alert: APPROVED = LIVE alert, PAPER_TRADING =
PAPER alert (config.yaml -> live_watcher.stages). The hourly scan stays the official record: it logs the same
signals, emails them and keeps the risk book. This watcher never places orders and never needs exchange keys.

  python live_watcher.py                    run forever (the server service)
  python live_watcher.py --once             one pass now: print what would be sent (nothing is sent)
  python live_watcher.py --once --send      one pass now, and send the alerts
  python live_watcher.py --test-telegram    send one test message (checks the bot token and chat id)
  python live_watcher.py --status           which strategy versions x timeframes may alert right now
  python live_watcher.py --find-chat-id     your Telegram chat id (send the bot a message first)
  python live_watcher.py --setup-telegram   step-by-step Telegram setup (writes telegram.env)

TEST alerts (the Signal Center, Forward Test Program PR 2): program strategies positive on a coin in the 5-year backtest
(reports/program.json) also alert, labelled TEST, after a 5m confirmation, at most 10 a day (engine/signal_center.py).

  python live_watcher.py --replay 14        the Signal Center's safety check: the last 14 days with the TEST rules

While it runs, the bot answers the operator's commands (/status, /trades, /weather, /tests, /pause, /resume, /help)
and the buttons under each alert: "✅ Took it" makes the watcher follow that trade and say when TP1 / TP2, the stop or the time stop
is reached (engine/follow.py: the backtests' rules); every choice and result is written to journal/my_trades.csv.
Only the chat in TELEGRAM_CHAT_ID is answered.

Telegram settings come from the environment (TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID) or from the file telegram.env
next to this script (python live_watcher.py --setup-telegram writes it). Never put them in the repository.
Without git (a Windows PC with the ZIP download, docs/WINDOWS_WATCHER.md), GitHub's newest decisions are downloaded
directly every hour (sync_files).
"""
import argparse
import base64
import csv
import datetime as dt
import html
import json
import os
import subprocess
import sys
import time
import traceback
import warnings

import numpy as np
import pandas as pd
import requests
import socket
import yaml

import scanner as sc
from engine import confirm5m as c5m
from engine import data_quality as dq
from engine import flow_history as fh
from engine import follow as fl
from engine import fill_journal
from engine import journal as jr
from engine import lifecycle as lc
from engine import live as lv
from engine import momentum_notes as mnt
from engine import track_record as trk
from engine import loss_review
from engine import trend_portfolio as tpf
from engine import regime_fit as rfit
from engine import regime_monitor
from engine import scalp_playbook as spb
from engine import shock as shk
from engine import structure as stc
from engine import signal_center as scx
from engine import signal_rank
from engine import manage as mg
from engine import risk as rk
from engine import strategy_spec as sspec
from engine import timeframes as tfm
from engine import weather as wx

warnings.filterwarnings("ignore", category=pd.errors.PerformanceWarning)     # the scanner's feature tables
ROOT = sc.ROOT
STATE = os.path.join(ROOT, "reports", "live_watcher_state.json")     # local only (.gitignore)
SETTINGS_FILE = os.path.join(ROOT, "telegram.env")                  # local only (.gitignore): bot token + chat id
LOG_FILE = os.path.join(ROOT, "logs", "live_watcher.log")           # local only (.gitignore)
JOURNAL = os.path.join(ROOT, "journal", "my_trades.csv")            # local only (.gitignore): took / skipped / results
JOURNAL_COLS = ["time_utc", "alert_id", "event", "label", "coin", "side", "tf", "strategy", "version", "entry", "stop",
                "tp1", "tp2", "tp3", "price", "result_r"]
JOURNAL_BRANCH = "journal"           # operational logs only (decisions and shocks)
DECISIONS = os.path.join(ROOT, "journal", "decisions.csv")   # PR 3: the operator's taps under the weekly review
SHOCKS = os.path.join(ROOT, "journal", "shocks.csv")         # ⚡ the shock alarm's log (with the 1h / 4h outcome)
SHADOW_DAYS = 14                     # a silent plan follow-up still open after 14 days is dropped
RESULT_HINT = ("\n📒 Send your real result: <b>/result 1.2</b> (in R after fees: -1 = full stop lost, 2 = twice your "
               "risk). It teaches the agent how the plan works for you.")
DATA_TFS = ["1w", "1d", "4h", "1h", "30m", "15m", "5m"]
MOM_TFS = ["1h", "30m", "15m"]           # 🌊 strategy 11's momentum notes read these (prepared at every 15m close)
REPO = os.environ.get("CRYPTO_AGENT_REPO", "mayastraglobal-ui/crypto-signal-agent")
RAW = "https://raw.githubusercontent.com/{repo}/{branch}/{path}"
# Without git (a Windows PC with the ZIP download): the files that carry GitHub's decisions, fetched every hour
SYNC_FILES = [("main", "config.yaml"), ("main", "events.yaml"), ("main", "strategies.yaml"),
              ("main", "strategies_lab.yaml"), ("main", "strategies_program.yaml"),
              ("main", "memory/strategy_registry.csv"),
              ("main", "reports/universe.json"), ("main", "reports/regime_fit.json"),
              ("main", "reports/market_weather.json"), ("main", "reports/program.json"),
              ("main", "reports/library_tests.json"), ("main", "reports/track_record.json"),
              ("main", "reports/risk_state.json"), ("main", "reports/signals_log.csv"),
              ("main", "reports/intelligence.json"), ("main", "reports/robustness.json"),
              ("main", "reports/learning_memory.json"), ("main", "reports/challengers.json"),
              ("main", "reports/autonomy.json"),
              ("main", "reports/weekly_review.json"), ("main", "reports/promotions_state.json"),
              ("main", "reports/trend_portfolio.json"),                 # 📊 2026-10-29: the paper trend portfolio
              ("live-reports", "reports/derivs_hourly.csv.gz"), ("live-reports", "reports/funding.csv.gz")]
CODE_FILES = ["live_watcher.py", "engine/risk.py", "scanner.py", "engine/live.py", "engine/follow.py", "engine/scalp_playbook.py",
              "engine/manage.py", "engine/flow_history.py", "engine/trend4h.py", "engine/regime_fit.py",
              "engine/regime_monitor.py", "engine/intelligence.py", "engine/robustness.py",
              "engine/autonomy.py", "engine/field_trials.py",
              "engine/reconciliation.py", "engine/forward_audit.py",
              "engine/journal.py", "engine/fill_journal.py", "engine/sessions.py", "engine/strategy_spec.py",
              "engine/lifecycle.py", "engine/signal_center.py", "engine/signal_rank.py", "engine/weather.py",
              "engine/learning_memory.py", "engine/research_loop.py", "engine/memory.py",
              "engine/weekly_review.py", "engine/strategy_evaluator.py", "engine/shock.py", "engine/smc.py",
              "engine/structure.py", "engine/momentum_notes.py", "engine/track_record.py", "engine/loss_review.py",
              "engine/signal_overlap.py", "engine/adaptive.py", "engine/challengers.py",
              "engine/trend_portfolio.py"]                                                    # changed -> "run update.bat"


def trail_on_5m(m5, card, trail):
    """{trail_long, trail_short} for each closed 5m candle: the card timeframe's trailing ATR level of the newest card
    candle closed by then (no look-ahead). No card candles -> unknown (NaN: the stop just stays where it is)."""
    if card is None or not len(card):
        return dict(trail_long=np.full(len(m5), np.nan), trail_short=np.full(len(m5), np.nan))
    tl, ts = mg.trail_for(trail, card["high"].to_numpy(), card["low"].to_numpy(), card["close"].to_numpy())
    m = tfm.align_higher(m5, pd.DataFrame({"close_time": card["close_time"].to_numpy(), "tl": tl, "ts": ts}),
                         ["tl", "ts"])
    return dict(trail_long=m["tl"].to_numpy(dtype=float), trail_short=m["ts"].to_numpy(dtype=float))


def channel_on_5m(m5, card, n, d, from_ms=0):
    """{chan_line, chan_exit} for each closed 5m candle - strategy 13's trend exit, on the card's own candles: the exit
    line known by then (the lowest low - shorts: highest high - of the newest n closed card candles) and chan_exit =
    True from the 5m candle that closes the first card candle (closed at or after from_ms, the trade's entry) beyond
    the line of the n candles before it (the card's exit rule close < prev(lowest(low,n))) - on every later 5m candle
    too, so a card candle that arrives late still closes the trade at the next pass. Too few card candles -> unknown
    (no line, no exit)."""
    if card is None or len(card) <= n:
        return dict(chan_line=np.full(len(m5), np.nan), chan_exit=np.zeros(len(m5), dtype=bool))
    lo = card["low" if d == 1 else "high"].astype(float)
    line = lo.rolling(n, min_periods=n).min() if d == 1 else lo.rolling(n, min_periods=n).max()
    c = card["close"].astype(float)
    beyond = ((c < line.shift(1)) if d == 1 else (c > line.shift(1))).to_numpy()
    times = card["close_time"].to_numpy(dtype=np.int64)
    # Keep the crossing time so a pending limit can ignore breaks before its fill, even during catch-up.
    crossings = np.maximum.accumulate(np.where(beyond, times, -1))
    levels = pd.DataFrame(dict(close_time=times, ln=line.to_numpy(), crossing=crossings))
    aligned = tfm.align_higher(m5, levels, ["ln", "crossing"])
    last = aligned["crossing"].fillna(-1).to_numpy(dtype=np.int64)
    return dict(chan_line=aligned["ln"].to_numpy(dtype=float), chan_exit=last >= from_ms, chan_exit_ms=last)


def log(*a):
    line = " ".join([dt.datetime.now(dt.timezone.utc).strftime("%H:%M:%S")] + [str(x) for x in a])
    print(line, flush=True)
    try:
        os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
        if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > 5_000_000:      # keep the log small
            os.replace(LOG_FILE, LOG_FILE + ".1")
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d ") + line + "\n")
    except OSError:
        pass


def load_settings(path=SETTINGS_FILE):
    """KEY=VALUE lines (telegram.env) into the environment; a value already set in the environment wins."""
    try:
        with open(path, encoding="utf-8") as f:
            for raw in f:
                k, sep, v = raw.strip().partition("=")
                if sep and k and not k.startswith("#") and v.strip() and not os.environ.get(k.strip()):
                    os.environ[k.strip()] = v.strip().strip('"').strip("'")
    except OSError:
        pass


def _valid(path, data):
    """A downloaded file is only used when it looks right (never replace a good file with an error page)."""
    if not data:
        return False
    if path.endswith((".yaml", ".json")):
        try:
            (yaml.safe_load if path.endswith(".yaml") else json.loads)(data.decode("utf-8"))
        except (ValueError, yaml.YAMLError, UnicodeDecodeError):
            return False
    if path.endswith(".csv") and b"," not in data[:500]:
        return False
    if path.endswith(".gz") and data[:2] != b"\x1f\x8b":
        return False
    return True


def _fetch(get, url, path, deadline, tries=3, wait=(3, 8), sleep=None):
    """One file from GitHub, retried when the connection breaks or the download is incomplete (a slow VPN cuts
    downloads half way: ChunkedEncodingError / ConnectionError). Retries stop at the deadline (time.monotonic()), so a
    bad connection never holds up the 5-minute market check for long. Returns (data or None, problem or None)."""
    sleep = sleep or time.sleep
    problem = None
    for attempt in range(tries):
        try:
            r = get(url)
            data = r.content if r.status_code == 200 else None
            if r.status_code == 404:
                return None, f"{path}: not on GitHub (HTTP 404)"
            problem = None if _valid(path, data) else f"{path}: not downloaded (HTTP {r.status_code})"
        except requests.RequestException as e:
            data, problem = None, f"{path}: {e.__class__.__name__}"
        if problem is None:
            return data, None
        if attempt + 1 < tries:
            pause = wait[min(attempt, len(wait) - 1)]
            if time.monotonic() + pause >= deadline:
                break
            sleep(pause)
    return None, problem + (f" (after {attempt + 1} tries)" if attempt else "")


def sync_files(root=ROOT, repo=REPO, get=None, budget_s=120, sleep=None):
    """No git: download GitHub's newest decision files (statuses, coins, cards, settings, futures data).
    Returns (updated paths, problems). Each file is written only when it downloaded completely and looks valid;
    a broken download is tried again (up to 3 times, within budget_s seconds for all files together)."""
    get = get or (lambda url: requests.get(url, timeout=30))
    deadline = time.monotonic() + budget_s
    updated, problems = [], []
    for branch, path in SYNC_FILES:
        data, problem = _fetch(get, RAW.format(repo=repo, branch=branch, path=path), path, deadline, sleep=sleep)
        if problem:
            problems.append(problem)
            continue
        full = os.path.join(root, *path.split("/"))
        try:
            with open(full, "rb") as f:
                if f.read() == data:
                    continue
        except OSError:
            pass
        os.makedirs(os.path.dirname(full) or root, exist_ok=True)
        tmp = full + ".download"
        with open(tmp, "wb") as f:
            f.write(data)
        os.replace(tmp, full)
        updated.append(path)
    return updated, problems


def code_outdated(root=ROOT, repo=REPO, get=None):
    """The watcher's own code files that differ from GitHub main ([] = up to date or unknown)."""
    get = get or (lambda url: requests.get(url, timeout=60))
    out = []
    for path in CODE_FILES:
        try:
            r = get(RAW.format(repo=repo, branch="main", path=path))
            if r.status_code != 200 or not r.content:
                continue
            with open(os.path.join(root, *path.split("/")), "rb") as f:
                if f.read().replace(b"\r\n", b"\n") != r.content.replace(b"\r\n", b"\n"):
                    out.append(path)
        except (requests.RequestException, OSError):
            continue
    return out


# ---------------------------------------------------------------- market data: OKX USDT perpetuals
class OKXSwap:
    """Candles of OKX USDT-margined perpetual swaps (what the operator trades). Volume = coin amount (volCcy)."""
    name = "OKX USDT perpetuals"
    BASE = "https://www.okx.com"

    def __init__(self):
        self.s = requests.Session()

    @staticmethod
    def inst(coin):
        return f"{coin}-USDT-SWAP"

    def _get(self, path, params):
        last = None
        for attempt in range(4):
            try:
                r = self.s.get(self.BASE + path, params=params, timeout=15)
                j = r.json() if r.status_code == 200 else {}
                if j.get("code") == "0":
                    return j["data"]
                last = f"HTTP {r.status_code} {r.text[:120]}"
            except (requests.RequestException, ValueError) as e:
                last = e.__class__.__name__
            time.sleep(1 + 2 * attempt)
        raise RuntimeError(f"OKX request failed: {last}")

    def candles(self, coin, tf, n, recent_only=False):
        """Newest n CLOSED candles (fewer when recent_only: one call to the fast endpoint, at most 300)."""
        bar = sc.OKX.BAR[tf]
        if recent_only:
            rows = self._get("/api/v5/market/candles", {"instId": self.inst(coin), "bar": bar, "limit": min(n, 300)})
        else:
            rows, after = [], None
            while len(rows) < n:
                p = {"instId": self.inst(coin), "bar": bar, "limit": 100}
                if after:
                    p["after"] = after
                data = self._get("/api/v5/market/history-candles", p)
                if not data:
                    break
                rows += data
                after = data[-1][0]
                time.sleep(0.12)
                if len(data) < 100:
                    break
        rows = [r for r in rows if len(r) < 9 or r[8] == "1"]                 # confirmed candles only
        if not rows:
            return pd.DataFrame(columns=["open_time", "open", "high", "low", "close", "volume", "quote_volume"])
        df = pd.DataFrame([[r[0], r[1], r[2], r[3], r[4], r[6], r[7] if len(r) > 7 else np.nan] for r in rows],
                          columns=["open_time", "open", "high", "low", "close", "volume", "quote_volume"])
        df = sc._finish(df, tf)          # OKX answers newest first: every caller gets them oldest first (2026-10-12)
        return df.drop_duplicates("open_time", keep="last").sort_values("open_time").reset_index(drop=True)

    def recent(self, coin, tf, n=3):
        """The newest n candles INCLUDING the one still open, oldest first: [(open_time, open, high, low, close,
        closed)] - the live candle report of /weather (2026-11-03). One call to the fast endpoint."""
        rows = self._get("/api/v5/market/candles", {"instId": self.inst(coin), "bar": sc.OKX.BAR[tf], "limit": n})
        return [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), len(r) < 9 or r[8] == "1")
                for r in reversed(rows or [])]

    def minutes(self, coin, n):
        """The newest n CLOSED 1-minute candles (the shock alarm) as arrays open_time / open / high / low / close /
        volume, oldest first: one call to the fast endpoint up to 300, else the history endpoint page by page."""
        rows, after = [], None
        while len(rows) < n:
            p = {"instId": self.inst(coin), "bar": "1m", "limit": min(n, 300) if n <= 300 else 100}
            if after:
                p["after"] = after
            data = self._get("/api/v5/market/candles" if n <= 300 else "/api/v5/market/history-candles", p)
            if not data:
                break
            rows += data
            if n <= 300:
                break
            after = data[-1][0]
            time.sleep(0.12)
            if len(data) < 100:
                break
        rows = sorted({r[0]: r for r in rows if len(r) < 9 or r[8] == "1"}.values(), key=lambda r: int(r[0]))[-n:]
        a = np.array([[float(r[i]) for i in (0, 1, 2, 3, 4, 6)] for r in rows]).reshape(-1, 6)
        return dict(open_time=a[:, 0].astype(np.int64), open=a[:, 1], high=a[:, 2], low=a[:, 3], close=a[:, 4],
                    volume=a[:, 5])


class SyntheticSwap:
    """Offline test feed: the scanner's synthetic prices (no internet)."""
    name = "Synthetic (offline test)"

    def __init__(self, seed=7):
        self.f = sc.Synthetic(seed=seed)

    @staticmethod
    def inst(coin):
        return f"{coin}-USDT-SWAP"

    def candles(self, coin, tf, n, recent_only=False):
        return self.f.klines(coin + "USDT", tf, n)

    def recent(self, coin, tf, n=3):
        d = self.f.klines(coin + "USDT", tf, n)
        return [(int(t), float(o), float(h), float(lo), float(c), i < len(d) - 1)
                for i, (t, o, h, lo, c) in enumerate(zip(d["open_time"], d["open"], d["high"], d["low"], d["close"]))]


# ---------------------------------------------------------------- Telegram
def tg_api(method, payload, token=None, timeout=15):
    """One Telegram Bot API call. Returns (ok, result or error text)."""
    token = token or os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        return False, "TELEGRAM_BOT_TOKEN not set"
    try:
        r = requests.post(f"https://api.telegram.org/bot{token}/{method}", json=payload, timeout=timeout)
        j = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
        if r.status_code == 200 and j.get("ok"):
            return True, j.get("result")
        return False, f"HTTP {r.status_code}: {(j.get('description') or r.text)[:200]}"
    except (requests.RequestException, ValueError) as e:
        return False, e.__class__.__name__


def telegram_message(text, token=None, chat=None, timeout=15, buttons=None):
    """Send one message (with buttons = an inline keyboard). Returns (ok, error text, message id)."""
    chat = chat or os.environ.get("TELEGRAM_CHAT_ID")
    if not (token or os.environ.get("TELEGRAM_BOT_TOKEN")) or not chat:
        return False, "TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set", None
    p = dict(chat_id=chat, text=text[:4000], parse_mode="HTML", disable_web_page_preview=True)
    if buttons:
        p["reply_markup"] = buttons
    ok, res = tg_api("sendMessage", p, token, timeout)
    return (True, "", (res or {}).get("message_id")) if ok else (False, res, None)


def telegram(text, token=None, chat=None, timeout=15):
    """Send one message. Returns (ok, error text)."""
    return telegram_message(text, token, chat, timeout)[:2]


def find_chat_ids(token=None):
    """The chats that wrote to the bot recently (send the bot any message first): [(chat id, name)]."""
    token = token or os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise SystemExit("TELEGRAM_BOT_TOKEN is not set (put it in ~/.crypto-agent.env first)")
    r = requests.get(f"https://api.telegram.org/bot{token}/getUpdates", timeout=15).json()
    if not r.get("ok"):
        raise SystemExit(f"Telegram refused the token: {r.get('description')}")
    out = {}
    for u in r.get("result", []):
        c = (u.get("message") or u.get("channel_post") or {}).get("chat") or {}
        if c.get("id") is not None:
            out[c["id"]] = c.get("username") or c.get("title") or c.get("first_name") or ""
    return sorted(out.items())


# ---------------------------------------------------------------- the watcher
class JournalSync:
    """Optional GitHub transport. Only weekly decisions and shock logs may use CSV sync."""
    API = "https://api.github.com"

    def __init__(self, path=None, repo=REPO, http=None, remote=None):
        self.path, self.repo, self.remote = path, repo, remote
        self.http = http or (lambda method, url, **kw: requests.request(method, url, timeout=30, **kw))
        self.sent = None          # the bytes last uploaded
        self.sha = None           # the file's blob sha on the branch (needed to replace it)
        self.last = None          # (ms, ok, note)

    @staticmethod
    def token():
        return os.environ.get("JOURNAL_GITHUB_TOKEN", "").strip()

    def _call(self, method, path, **kw):
        h = {"Authorization": f"Bearer {self.token()}", "Accept": "application/vnd.github+json",
             "X-GitHub-Api-Version": "2022-11-28"}
        r = self.http(method, f"{self.API}/repos/{self.repo}{path}", headers=h, **kw)
        try:
            body = r.json()
        except ValueError:
            body = {}
        return r.status_code, body

    def _branch(self):
        """Make sure the branch exists: a branch of its own (no history from main) with a README."""
        code, _ = self._call("GET", f"/git/ref/heads/{JOURNAL_BRANCH}")
        if code == 200:
            return
        if code != 404:
            raise RuntimeError(f"GitHub answered HTTP {code} (check the token)")
        readme = "# Operational logs\n\nWeekly review decisions and shock events.\n"
        code, tree = self._call("POST", "/git/trees", json=dict(tree=[dict(path="README.md", mode="100644",
                                                                             type="blob", content=readme)]))
        if code != 201:
            raise RuntimeError(f"branch not created: HTTP {code} {tree.get('message', '')}")
        code, commit = self._call("POST", "/git/commits", json=dict(message="Journal branch", tree=tree["sha"],
                                                                     parents=[]))
        if code != 201:
            raise RuntimeError(f"branch not created: HTTP {code} {commit.get('message', '')}")
        code, ref = self._call("POST", "/git/refs", json=dict(ref=f"refs/heads/{JOURNAL_BRANCH}", sha=commit["sha"]))
        if code not in (201, 422):                       # 422: created meanwhile by another copy
            raise RuntimeError(f"branch not created: HTTP {code} {ref.get('message', '')}")

    def check(self):
        """Read repository metadata without sending any file during setup."""
        try:
            code, data = self._call("GET", "")
            if code == 200 and data.get("permissions", {}).get("push"):
                return True, "repository visible, account has push access"
            return False, f"HTTP {code}, check repository access"
        except Exception:
            return False, "GitHub unavailable"

    def push(self, now_ms, force=False):
        """Never upload the personal journal, even during setup or a forced retry."""
        if not self.token():
            return False, "off"
        allowed = {"journal/decisions.csv": jr.DECISION_COLS, "journal/shocks.csv": shk.COLS}
        if self.remote not in allowed or not self.path or os.path.basename(self.path) != self.remote.split("/")[-1]:
            return False, "local only"
        try:
            with open(self.path, "rb") as f:
                data = f.read()
        except OSError:
            return True, "unchanged"
        if not data or data.splitlines()[0] != ",".join(allowed[self.remote]).encode():
            return False, "unexpected header"
        if data == self.sent and not force:
            return True, "unchanged"
        try:
            self._branch()
            for attempt in range(2):
                if self.sha is None:
                    code, cur = self._call("GET", f"/contents/{self.remote}?ref={JOURNAL_BRANCH}")
                    self.sha = cur.get("sha") if code == 200 else None
                body = dict(message=f"Journal {dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc):%Y-%m-%d %H:%M} UTC",
                            content=base64.b64encode(data).decode(), branch=JOURNAL_BRANCH)
                if self.sha:
                    body["sha"] = self.sha
                code, res = self._call("PUT", f"/contents/{self.remote}", json=body)
                if code in (200, 201):
                    self.sha, self.sent = (res.get("content") or {}).get("sha"), data
                    rows = max(0, data.count(b"\n") - 1)
                    self.last = (now_ms, True, f"{rows} rows")
                    return True, self.last[2]
                if code in (409, 422) and attempt == 0:   # the copy on GitHub changed: read its sha again
                    self.sha = None
                    continue
                raise RuntimeError(f"HTTP {code} {res.get('message', '')}".strip())
        except Exception as e:
            self.last = (now_ms, False, str(e)[:120])
            return False, self.last[2]
        return False, "not uploaded"

    def status(self, now_ms):
        """The /status line."""
        if not self.token():
            return "off (no JOURNAL_GITHUB_TOKEN - see docs/WINDOWS_WATCHER.md, Journal sync)"
        if not self.last:
            return "on, nothing uploaded yet"
        ms, ok, note = self.last
        return f"uploaded {lv.ago(ms, now_ms)} ({note})" if ok else f"⚠️ failing: {note}"


class Heartbeat(JournalSync):
    """"I am running" for GitHub (2026-10-10): every hour the watcher writes heartbeat.json to the branch
    `watcher-heartbeat` - ONE commit with no parent, replaced each time (no history builds up; main and the journal
    branch are never touched). The hourly scan reads it (journal_review.py -> reports/watcher_health.json) and emails
    an ALERT when it goes silent for 2 hours (the PC is off, asleep or offline), FIXED when it is back. Uses the
    journal-sync token (JOURNAL_GITHUB_TOKEN, Contents: read and write); without it nothing is sent."""
    BRANCH, FILE = "watcher-heartbeat", "heartbeat.json"

    def __init__(self, http=None, every_min=60):
        super().__init__(None, http=http)
        self.every_ms = int(every_min) * 60_000

    def push(self, now_ms, info=None, force=False):
        """Send the heartbeat when due (every_min after the last good one). Returns (ok, note); never raises."""
        if not self.token():
            return False, "off"
        if not force and self.last and self.last[1] and now_ms - self.last[0] < self.every_ms:
            return True, "not due"
        utc = dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
        body = json.dumps(dict(utc=utc, **(info or {})), indent=1, default=str)
        try:
            code, tree = self._call("POST", "/git/trees", json=dict(tree=[dict(path=self.FILE, mode="100644",
                                                                               type="blob", content=body)]))
            if code != 201:
                raise RuntimeError(f"HTTP {code} {tree.get('message', '')}".strip())
            code, commit = self._call("POST", "/git/commits", json=dict(message=f"Heartbeat {utc} UTC",
                                                                         tree=tree["sha"], parents=[]))
            if code != 201:
                raise RuntimeError(f"HTTP {code} {commit.get('message', '')}".strip())
            code, res = self._call("PATCH", f"/git/refs/heads/{self.BRANCH}", json=dict(sha=commit["sha"], force=True))
            if code in (404, 422):                       # no branch yet: create it
                code, res = self._call("POST", "/git/refs", json=dict(ref=f"refs/heads/{self.BRANCH}",
                                                                      sha=commit["sha"]))
            if code not in (200, 201):
                raise RuntimeError(f"HTTP {code} {res.get('message', '')}".strip())
            self.last = (now_ms, True, "sent")
            return True, "sent"
        except Exception as e:
            self.last = (now_ms, False, str(e)[:120])
            return False, self.last[2]

    def status(self, now_ms):
        if not self.token():
            return None
        if not self.last:
            return "on, first one within 5 minutes"
        ms, ok, note = self.last
        return f"sent {lv.ago(ms, now_ms)} - GitHub emails you if it stops" if ok else f"⚠️ failing: {note}"



class ScanKick(JournalSync):
    """2026-10-26 (operator: "I got mail: no scan for 2 hours"): GitHub started the hourly scan only every 3-5 hours
    (24-26 Oct: every run that started succeeded - the schedule itself was late or skipped). The watcher is always on,
    so every check_min minutes it looks at each workflow's newest run: none waiting or running and the newest one
    started more than late_min minutes ago -> it starts one (workflow_dispatch on main - the "Run workflow" button).
    The scan still checks out main and runs as before; a late scheduled run that comes too is harmless (they queue).
    Needs the journal token with Actions: Read and write (docs/WINDOWS_WATCHER.md); without it: off, said once.
    2026-10-31 (operator: "hourly scan is too late"): GitHub still started only 9 of 48 scheduled scans in 2 days, and
    "75 minutes late, checked every 20" gave a scan only every ~90 minutes. Now ONE RUN PER CLOCK HOUR: every
    check_min (5) minutes, an hourly workflow whose newest run started before this hour's minute (scan :07, the Brain's
    watchdog :47 - their cron minutes; a run up to SLACK_MIN before it counts) is started -> the scan runs at about
    :07-:12 every hour while the PC is on. The Brain is kicked too, so its late-email backstop comes on time."""
    WORKFLOWS = (("scan.yml", 7), ("brain.yml", 47), ("research.yml", None))
    RESEARCH_DUE = dt.time(1, 15)  # allow the 00:40 UTC schedule 35 minutes to start
    RESEARCH_RETRY = dt.timedelta(minutes=45)
    SLACK_MIN = 10

    def __init__(self, http=None, check_min=5):
        super().__init__(None, http=http)
        self.check_ms = int(check_min) * 60_000
        self.next_ms = 0
        self.denied_until = 0
        self.research_retry_ms = 0
        self.last = None          # (ms, ok, note)

    def research_due(self, runs, now):
        """At most two starts per UTC day. A previous afternoon's run cannot delay today's check."""
        if now.time() < self.RESEARCH_DUE or any(r["status"] != "completed" for r in runs):
            return False
        today = [r for r in runs if r["created_at"][:10] == now.date().isoformat()]
        if len(today) >= 2 or any(r.get("conclusion") not in ("cancelled", "failure", "timed_out") for r in today):
            return False
        if today:
            finished = dt.datetime.fromisoformat((today[0].get("updated_at") or today[0]["created_at"]).replace("Z", "+00:00"))
            if now - finished < self.RESEARCH_RETRY:
                return False
        return True

    def check(self, now_ms):
        """Start the late workflows. Returns a list of notes (empty = nothing to say); never raises."""
        if not self.token() or now_ms < self.next_ms or now_ms < self.denied_until:
            return []
        self.next_ms = now_ms + self.check_ms
        notes = []
        scan_busy = False
        try:
            now = dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc)
            for wf, minute in self.WORKFLOWS:
                daily = wf == "research.yml"
                if daily and now_ms < self.research_retry_ms:
                    continue
                count = 10 if daily else 1
                code, body = self._call("GET", f"/actions/workflows/{wf}/runs?per_page={count}&branch=main")
                if code in (401, 403, 404):
                    self.denied_until = now_ms + 6 * 3_600_000
                    self.last = (now_ms, False, "the token needs Actions: Read and write")
                    return [f"scan kick off: GitHub answered HTTP {code} - give the journal token Actions: Read and write"]
                if code != 200:
                    raise RuntimeError(f"HTTP {code} {body.get('message', '')}".strip())
                runs = body["workflow_runs"]
                if daily:
                    if not self.research_due(runs, now):
                        continue
                    # The scan and research share a queue. Give a just-dispatched scan time to start.
                    if scan_busy:
                        continue
                    why = f"daily research overdue for {now:%Y-%m-%d} UTC"
                    self.research_retry_ms = now_ms + int(self.RESEARCH_RETRY.total_seconds() * 1000)
                else:
                    if runs and runs[0].get("status") != "completed":
                        if wf == "scan.yml":
                            scan_busy = True
                        continue
                    due = now.replace(minute=minute, second=0, microsecond=0)
                    if due > now:
                        due -= dt.timedelta(hours=1)
                    if runs:
                        started = dt.datetime.fromisoformat(runs[0]["created_at"].replace("Z", "+00:00"))
                        if started >= due - dt.timedelta(minutes=self.SLACK_MIN):
                            continue
                    why = f"no run since {due:%H:%M} UTC"
                code, body = self._call("POST", f"/actions/workflows/{wf}/dispatches", json=dict(ref="main"))
                if code in (401, 403, 404):
                    self.denied_until = now_ms + 6 * 3_600_000
                    self.last = (now_ms, False, "the token needs Actions: Read and write")
                    return [f"scan kick off: GitHub answered HTTP {code} - give the journal token Actions: Read and write"]
                if code not in (200, 204):
                    raise RuntimeError(f"start {wf}: HTTP {code} {body.get('message', '')}".strip())
                notes.append(f"started {wf} ({why})")
                if wf == "scan.yml":
                    scan_busy = True
            self.last = (now_ms, True, "; ".join(notes) or "on time")
        except Exception as e:
            self.last = (now_ms, False, str(e)[:120])
            notes.append(f"scan kick failed: {self.last[2]}")
        return notes

    def status(self, now_ms):
        if not self.token():
            return None
        if not self.last:
            return f"on, first check within {self.check_ms // 60_000} minutes"
        ms, ok, note = self.last
        return f"checked {lv.ago(ms, now_ms)}: {note}" if ok else f"⚠️ {note}"


class Watcher:
    def __init__(self, feed, send=True, git=True, now_fn=None, also=()):
        self.feed, self.send, self.git, self.also = feed, send, git, list(also or ())
        self.now_fn = now_fn or (lambda: int(time.time() * 1000))
        self.frames = {}          # (coin, tf) -> candles (raw, newest last)
        self.pending = []         # 5m confirmations waiting for their bars
        self.state = self._load_state()
        self.fails = 0
        self.started_ms = self.now_fn()
        self.last_tick = None     # (ms, ok, note) of the newest market check, for /status
        self.last_refresh = None  # (ms, note) of the newest GitHub refresh
        self.code_old = []        # watcher code files that differ from GitHub main
        self._poll_err = None
        self.last_poll_ms, self.poll_fail_ms, self.poll_warned = None, None, False   # Telegram commands health
        self.dsync = JournalSync(DECISIONS, remote="journal/decisions.csv")     # PR 3: promote taps
        self.hb = Heartbeat()                                                 # "I am running" for GitHub
        self.kick = ScanKick()                                                # starts a late GitHub scan
        self.ssync = JournalSync(SHOCKS, remote="journal/shocks.csv")         # ⚡ the shock log for the Sunday review
        self.next_shock_ms = 0
        self._shock_err = None
        self._h1_ctx = {}         # (coin, hour) -> the shock context of that hour
        self.regime_snapshots = {}  # closed-candle context only, refreshed on each scan
        self.struct = {}          # coin -> 🧭 the newest 4H structure snapshot + price (for /structure)
        self.reload()

    # ---- configuration, strategy statuses, coins ----
    def reload(self):
        self.cfg = yaml.safe_load(open(os.path.join(ROOT, "config.yaml")))
        self.S = lv.settings(self.cfg.get("live_watcher"))
        for st in self.also:                                        # --also: a code test only, labelled CHECK
            self.S["stages"].setdefault(st, "CHECK")
        self.SC = scx.settings(self.cfg.get("signal_center"))
        self.dq_cfg = dq.settings(self.cfg.get("data_quality"))
        self.S5 = c5m.settings(self.cfg.get("confirm_5m"))
        self.SH = shk.settings(self.cfg.get("shock_alarm"))
        self.ST = stc.settings(self.cfg.get("structure"))
        self.MN = mnt.settings(self.cfg.get("momentum_notes"))
        try:
            self.RK = rk.settings(self.cfg.get("risk"), (self.cfg.get("events") or [])
                                  + rk.load_calendar(os.path.join(ROOT, rk.CALENDAR_FILE)))
            self.calendar_problem = None
        except ValueError as e:
            self.RK, self.calendar_problem = rk.settings(self.cfg.get("risk"), []), str(e)
        cards, _, _, _ = sc.load_cards()
        reg = (lc.registry_from_frame(pd.read_csv(sc.REGISTRY, dtype={"version": str}))
               if os.path.exists(sc.REGISTRY) else lc.empty_registry())
        self.watch = []           # (card, tf, label)
        for s in cards:
            for tf in s["timeframes"]:
                st = sc.lab_status(s, (reg["cells"].get(f"{sspec.key(s)}|{tf}") or {}).get("status"))   # never a control
                label = lv.alert_label(st, s.get("lab"), self.S)
                if label:
                    self.watch.append((s, tf, label))
        # the Signal Center (Forward Test Program PR 2): 🔵 TEST alerts for program cells positive on a coin in the
        # 5-year backtest (reports/program.json) - only where the cell does not already alert as PAPER / LIVE
        self.program = scx.with_library(self._json("reports/program.json"),         # + the operator's library
                                        (self._json("reports/library_tests.json") or {}).get("cells"))   # TEST rows
        self.weather = self._json("reports/market_weather.json")
        self.track = self._json("reports/track_record.json")        # 📈 2026-10-13: the live track record
        self.drift_paused = {(p["key"], p["coin"]) for p in (self.track or {}).get("paused") or []}
        self.promoted = (self._json("reports/promotions_state.json") or {}).get("active") or {}   # PR 3
        self.tests = scx.alert_list(scx.test_list(self.program, reg["cells"], self.SC, self.promoted), self.program,
                                    reg["cells"], self.SC)        # GitHub still records every TEST setup
        have = {(sspec.key(s), tf) for s, tf, _ in self.watch}
        for s in cards:
            for tf in s["timeframes"]:
                if f"{sspec.key(s)}|{tf}" in self.tests and (sspec.key(s), tf) not in have:
                    self.watch.append((s, tf, "TEST"))
        self.cards = {sspec.key(s): s for s in cards}
        self._restore_channel_exits()
        self.cell_avg = {k: float(c["avg_r"]) for k, c in reg["cells"].items()   # merging PAPER / LIVE alerts
                         if str(c.get("avg_r", "")).strip() not in ("", "nan", "None")}
        try:
            u = json.load(open(os.path.join(ROOT, "reports", "universe.json")))
            self.coins = list(u.get("signal") or [])
        except (OSError, ValueError):
            self.coins = ["BTC", "ETH"]
        # downloaded but never signalled: BTC (the btc_ret building block) and the rest of the operator's own coins
        # (2026-10-14: the market-wide counts of strategy 11 and the leader ranks of strategy 12 count the same coins
        # live as in the backtest - BNB was missing live, below the volume rule)
        self.extra = [c for c in dict.fromkeys(["BTC"] + sc.breadth_coins(self.cfg)) if c not in self.coins]
        try:                                                        # roadmap step 5: strategies by market type
            self.regime_fit = json.load(open(os.path.join(ROOT, "reports", "regime_fit.json")))
        except (OSError, ValueError):
            self.regime_fit = {}
        self.reloaded_ms = self.now_fn()
        log(f"watching {len(self.watch)} strategy timeframe(s) on {', '.join(self.coins)}: "
            + (", ".join(f"{s['id']} {tf} ({lab})" for s, tf, lab in self.watch) or "none yet (nothing is APPROVED "
               "or PAPER_TRADING - the watcher stays quiet until the daily research run promotes a strategy)"))

    @staticmethod
    def _json(rel):
        try:
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return None

    def refresh_repo(self):
        """GitHub's newest decisions (statuses, cards, coins, settings) + the newest futures-data files:
        git pull in a git checkout (a server), else a direct download of those files (a PC with the ZIP)."""
        if not self.git:
            return
        if os.path.isdir(os.path.join(ROOT, ".git")):
            note = "git pull"
            for cmd in (["git", "pull", "--ff-only", "-q"], [sys.executable, "publish_live.py", "--refresh"]):
                try:
                    subprocess.run(cmd, cwd=ROOT, timeout=180, capture_output=True, check=False)
                except (OSError, subprocess.TimeoutExpired) as e:
                    log(f"refresh: {' '.join(cmd[:2])} failed: {e}")
                    note = f"{' '.join(cmd[:2])} failed"
        else:
            updated, problems = sync_files()
            note = (", ".join(updated) or "nothing new") + ("" if not problems else " · problems: " + "; ".join(problems))
            log("refresh from GitHub: " + note)
            day = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
            if self.state.get("update_note") != day:
                self.code_old = code_outdated()
                if self.code_old:
                    self.state["update_note"] = day
                    log(f"newer code on GitHub: {', '.join(self.code_old)} - run windows\\4_update.bat")
                    if self.send:
                        telegram("🔄 A newer version of the live watcher is on GitHub. On the PC, double-click "
                                 "<b>windows\\4_update.bat</b> (it stops the watcher, updates it and starts it again).")
        self.last_refresh = (self.now_fn(), note)
        self.reload()
        if self.send:
            self.weekly_review(self.now_fn())
            self.drift_notes()
            self.portfolio_note()
            self.monitor_note()

    def monitor_note(self):
        """Send health transitions once in the operator's private chat. Never block a market check."""
        try:
            from engine import autonomy
            if not os.environ.get("TELEGRAM_CHAT_ID", "").strip().isdigit():
                return
            data = self._json(autonomy.PATH)
            now = dt.datetime.fromtimestamp(self.now_fn() / 1000, dt.timezone.utc)
            if not data or data.get("version") != autonomy.VERSION or not autonomy.fresh(data.get("utc"), now, 3):
                key = "stale"
                note = "Research monitor stale or missing. Check /autonomy health and PC refresh."
            else:
                key = sorted((k + " " + v["note"]) for k, v in data["issues"].items())
                if not key and "monitor_state" not in self.state:
                    return
                note = (f"Research monitor · {len(key)} open checks. See /autonomy health." if key
                        else "Research monitor recovered. All current checks passed.")
            if self.state.get("monitor_state") != key:
                ok, _ = telegram(note)
                if ok:
                    self.state["monitor_state"] = key
                    self._save_state()
        except Exception as exc:
            log(f"Research monitor unavailable ({type(exc).__name__})")

    def portfolio_note(self):
        """📊 The paper trend portfolio (GitHub books it once per daily close): one Telegram message per new day, unless
        /portfolio off (or trend_portfolio.telegram: false). Sent even while /pause holds new alerts (it is a
        once-a-day plan, not a trade alert). Returns True when sent."""
        st = self._json("reports/trend_portfolio.json")
        S = tpf.settings(self.cfg.get("trend_portfolio"))
        if not st or not st.get("coins") or not S["enabled"] or not S["telegram"] or \
                not self.state.get("portfolio_on", True) or st.get("day") == self.state.get("portfolio_day"):
            return False
        self.state["portfolio_day"] = st["day"]
        self.say(tpf.telegram_text(st))
        self._save_state()
        return True

    def drift_notes(self):
        """🚨 One Telegram note when the drift monitor (GitHub's hourly track record) pauses a pair, one when the pause
        ends. Sent even while /pause holds new alerts (it is about the safety of the alerts). Returns the notes."""
        if not self.track:
            return []
        notes, known = trk.change_notes(self.track, set(self.state.get("drift_known") or []))
        for n in notes:
            self.say(n)
        self.state["drift_known"] = sorted(known)
        if notes:
            self._save_state()
        return notes

    # ---- local state (duplicate guard, heartbeat) ----
    def _load_state(self):
        try:
            st = json.load(open(STATE))
        except (OSError, ValueError):
            st = {}
        # alerts: the buttons' memory (3 days) · trades: the ones being followed · paused_until: 0 = alerts on,
        # -1 = until /resume, else the end (ms) · tg_offset: the next Telegram update to read
        # shadow: every alert followed silently by the plan's rules (its "plan" result goes to the journal)
        # tests_on: 🔵 TEST alerts on / off (/tests) · test_sent: when each TEST alert went out (the daily cap)
        # watch_on / watch_sent: 👀 watch notes on / off (/watch) and when each went out (their own daily cap)
        # shock_*: ⚡ the shock alarm - on / off (/shock), notes sent, last note per coin, sides swept today, shocks
        # waiting for their 4-hour outcome
        # mom_*: 🌊 strategy 11's momentum notes - mom_choice: the operator's /momentum on|off (None = config.yaml's
        # momentum_notes.enabled; the old mom_on key is ignored), when each went out, the last note per kind / coin /
        # direction
        # waves: 🌊 the TEST alert wave per direction {"1" / "-1": {start, n, note}} (signal_center.wave_filter)
        for k, v in dict(sent={}, heartbeat=None, alerts={}, trades={}, results=[], paused_until=0, tg_offset=None,
                         next_id=0, shadow={}, tests_on=True, test_sent=[], review_week=None, review=None,
                         watch_on=True, watch_sent=[], shock_on=True, shock_sent=[], shock_last={}, shock_swept={},
                         shock_pending=[], mom_choice=None, mom_sent=[], mom_last={}, waves={}).items():
            st.setdefault(k, v)
        return st

    def _save_state(self):
        now = self.now_fn()
        cut = now - 2 * 86_400_000                                   # the duplicate guard needs hours, not weeks
        self.state["sent"] = {k: v for k, v in self.state["sent"].items() if int(v) >= cut}
        self.state["alerts"] = {k: a for k, a in self.state["alerts"].items()
                                if k in self.state["trades"] or int(a["sent_ms"]) >= now - 3 * 86_400_000}
        self.state["results"] = self.state["results"][-200:]
        self.state["test_sent"] = [m for m in self.state["test_sent"] if int(m) >= now - 3 * 86_400_000]
        self.state["watch_sent"] = [m for m in self.state["watch_sent"] if int(m) >= now - 3 * 86_400_000]
        self.state["shock_sent"] = [m for m in self.state["shock_sent"] if int(m) >= now - 3 * 86_400_000]
        self.state["shock_last"] = {c: v for c, v in self.state["shock_last"].items() if int(v[0]) >= now - 86_400_000}
        self.state["mom_sent"] = [m for m in self.state["mom_sent"] if int(m) >= now - 3 * 86_400_000]
        self.state["mom_last"] = {k: v for k, v in self.state["mom_last"].items() if int(v) >= now - 2 * 86_400_000}
        try:
            os.makedirs(os.path.dirname(STATE), exist_ok=True)
            with open(STATE, "w") as f:
                json.dump(self.state, f)
        except OSError as e:
            log(f"state not saved: {e}")

    # ---- data ----
    def update(self, coin, tf, now_ms):
        """Keep the newest S['bars'] closed candles of coin x tf (S['bars_tf'] for the timeframes it names; full
        download once, then the newest 100)."""
        key, n = (coin, tf), int((self.S.get("bars_tf") or {}).get(tf, self.S["bars"]))
        have = self.frames.get(key)
        if have is None or len(have) < 300:
            new = self.feed.candles(coin, tf, n)
        else:
            new = pd.concat([have, self.feed.candles(coin, tf, 100, recent_only=True)])
        new = new.drop_duplicates("open_time", keep="last").sort_values("open_time").tail(n).reset_index(drop=True)
        self.frames[key] = new
        return new

    def coin_data(self, coin, now_ms):
        """(data, quality) in the scanner's layout for prepare_coin; quality from the same data checks."""
        sym = coin + self.cfg["market"]["quote"]
        data, quality = {}, {}
        for tf in DATA_TFS:
            raw = self.frames.get((coin, tf))
            if raw is None or not len(raw):
                continue
            clean, rep = dq.check_candles(raw, sc.TF_MS[tf], now_ms, self.dq_cfg)
            data[(sym, tf)], quality[(coin, tf)] = clean, rep
        return sym, data, quality

    # ---- one pass, at a 5-minute boundary ----
    def tick(self, now_ms=None):
        """One pass: new trade alerts, then the trades the operator took. Returns the new alerts."""
        now_ms = now_ms or self.now_fn()
        b = lv.boundary(now_ms)
        closed = lv.closed_at(b)
        need_tfs = sorted({tf for _, tf, _ in self.watch if tf in closed} | ({"5m"} if self.pending else set())
                          | (set(MOM_TFS) if self.momentum_ok() and "15m" in closed else set()),
                          key=sc.TF_ORDER.index)
        alerts = self.scan(now_ms, b, closed, need_tfs) if need_tfs else []
        self.pause_check(now_ms)
        self.deliver(alerts, now_ms)
        self.follow(now_ms)
        self._save_state()
        return alerts

    def scan(self, now_ms, b, closed, need_tfs):
        alerts = []
        self.regime_snapshots = {}  # do not reuse an earlier snapshot if this scan fails
        hourly = b % sc.TF_MS["1h"] == 0
        for coin in self.coins + self.extra:
            for tf in DATA_TFS:
                if (coin, tf) not in self.frames or tf in closed or (tf in ("1d", "1w") and hourly):
                    try:
                        self.update(coin, tf, now_ms)
                    except Exception as e:
                        log(f"{coin} {tf}: download failed: {e}")
        cdata = {c: self.coin_data(c, now_ms) for c in dict.fromkeys(self.coins + self.extra)}
        allD, allQ = {}, {}                          # strategy 11: every coin's candles for the market-wide breaks
        for _, d_, q_ in cdata.values():
            allD.update(d_)
            allQ.update(q_)
        btc = sc.btc_frames(cdata["BTC"][1] if "BTC" in cdata else self.coin_data("BTC", now_ms)[1],
                            self.cfg["market"]["quote"], sc.TF_ORDER,
                            sc.market_breadth(allD, self.cfg["market"]["quote"], self.cfg, allQ))
        prep = sorted(set(need_tfs) | {"4h"}, key=sc.TF_ORDER.index)      # 4H: the h4_* context columns
        mom = self.momentum_ok() and "15m" in closed
        states = {}
        try:
            derivs = sc.load_derivs(False, self.coins, now_ms)
        except Exception:
            derivs = {}
        for coin in self.coins:
            sym, data, quality = cdata[coin]
            try:
                flow = None                          # step 3: today's order flow (CVD) for playbook strategies
                if any(s.get("gate") == "playbook" for s, _, _ in self.watch):
                    try:
                        flow = fh.okx_today(coin, now_ms)
                    except Exception as e:
                        log(f"{coin}: order flow not loaded ({e}) - CVD unknown")
                pc = sc.prepare_coin(sym, coin, data, quality, [t for t in prep if (sym, t) in data], self.cfg,
                                     derivs.get(coin), btc, flow)
            except Exception as e:
                log(f"{coin}: prepare failed: {e}")
                continue
            try:
                self.regime_snapshots[coin] = regime_monitor.snapshot(coin, pc, quality, now_ms)
            except Exception as exc:
                log(f"{coin}: regime context unavailable ({type(exc).__name__})")
            self.keep_structure(coin, pc, now_ms)
            if mom:
                try:
                    states[coin] = mnt.coin_state(pc)
                except Exception as e:                   # never let a note break the alerts
                    log(f"{coin}: momentum note state failed ({type(e).__name__}: {e})")
            alerts += self.signals(coin, pc, quality, b, closed, now_ms)
            alerts += self.confirmations(coin, pc, now_ms)
        if mom:
            self.momentum_notes(states, now_ms, closed)
        return alerts

    # ---- 🌊 strategy 11's momentum notes (2026-10-13): information only, never a trade signal ----
    def momentum_ok(self):
        ch = self.state.get("mom_choice")
        return bool(self.MN["enabled"] if ch is None else ch)

    def momentum_notes(self, states, now_ms, closed):
        """👀 forming / ⚠️ late / 🔄 bounce notes (engine/momentum_notes.py). Never while paused, at most
        max_per_day a Beijing day. Returns the notes sent."""
        if self.paused(now_ms):
            return []
        sent = []
        for n in mnt.plan({c: st for c, st in states.items() if st}, now_ms, closed, self.state["mom_last"], self.MN):
            if scx.sent_today(self.state["mom_sent"], now_ms) >= self.MN["max_per_day"]:
                log(f"MOMENTUM {n['kind']} {', '.join(n['coins'])}: daily maximum of {self.MN['max_per_day']} notes "
                    "reached")
                break
            ok, err, _ = self.say(n["text"])
            for k in n["keys"]:
                self.state["mom_last"][k] = now_ms
            self.state["mom_sent"].append(now_ms)
            sent.append(n)
            if self.send:
                log(f"MOMENTUM {n['kind']} {mnt.SIDE[n['d']]} {', '.join(n['coins'])}: "
                    + ("sent" if ok else f"NOT sent ({err})"))
        return sent

    # ---- Telegram out: alerts with buttons, follow-ups, replies ----
    def say(self, text, buttons=None):
        if not self.send:
            print("\n" + text + "\n", flush=True)
            return True, "", None
        return telegram_message(text, buttons=buttons)

    def paused(self, now_ms):
        p = int(self.state.get("paused_until") or 0)
        return p < 0 or p > now_ms

    def pause_check(self, now_ms):
        p = int(self.state.get("paused_until") or 0)
        if 0 < p <= now_ms:
            self.state["paused_until"] = 0
            self.say("▶️ The pause is over: new trade alerts are on again.")

    @staticmethod
    def exposure(a):
        return dict(coin=a["coin"], direction="LONG" if a["d"] == 1 else "SHORT")

    def _path_blocked(self, a):
        """Use the signal candle's levels with the final entry and TP1, including after 5m confirmation."""
        if a["label"] != "LIVE" or a.get("gate") == "playbook" or not a.get("tps"):
            return False
        return rk.path_blocked(a["d"], a["entry"], a["tps"][0], a["R"],
                               a.get("levels") or [], self.RK["path_margin_r"])

    def live_blocks(self, a, now_ms, reserved=()):
        """Check actual watcher choices plus earlier successful sends in this pass."""
        if a["label"] != "LIVE":
            return []
        positions = [self.exposure(t) for t in self.state["trades"].values() if t.get("label") == "LIVE"]
        positions.extend(reserved)
        candidate = self.exposure(a)
        snapshot = self._json("reports/risk_state.json") or {}
        if not isinstance(snapshot, dict):
            snapshot = {}
        try:
            stamp = dt.datetime.strptime(snapshot["updated_utc"], "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc)
            fresh = 0 <= now_ms - stamp.timestamp() * 1000 <= 2 * sc.TF_MS["1h"]
        except (KeyError, TypeError, ValueError):
            fresh = False
        groups = snapshot.get("groups") if fresh else {}
        if not isinstance(groups, dict):
            groups = {}
        reasons = [rk.STEPS[k] for k in rk.portfolio_blocks(positions, candidate, groups, self.RK)]
        for other in positions:
            if other["direction"] == candidate["direction"] and other["coin"] != a["coin"]:
                if not groups.get(other["coin"]) or not groups.get(a["coin"]):
                    reasons.append("current correlation data unavailable")
                    break
        if snapshot.get("halts"):
            reasons.append("scanner loss limit active")
        key = f"{a['strategy']}@{a['version']}|{a['tf']}"
        if key in (snapshot.get("suspended") or []):
            reasons.append("strategy suspended")
        if a.get("gate") != "playbook":
            if not a["tps"] or not rk.meets_min_tp1_r(a["d"], a["entry"], a["tps"][0], a["R"],
                                                      self.RK["min_tp1_r"]):
                reasons.append(f"TP1 below {self.RK['min_tp1_r']:g}R")
            if self._path_blocked(a):
                reasons.append(rk.STEPS["path"])
            if rk.blackout(now_ms, self.RK["events"], self.RK["blackout_minutes"]):
                reasons.append("high-impact event blackout")
        return reasons

    def deliver(self, alerts, now_ms):
        tests = [a for a in alerts if a["label"] == "TEST"]
        if tests:                                    # the Signal Center: /tests off, then at most N a day
            if not self.state.get("tests_on", True):
                keep, drop = [], tests
            else:
                send, over = scx.wave_filter(tests, self.state.setdefault("waves", {}), now_ms, self.SC)
                if over:
                    self.wave_note(over, now_ms)
                keep, drop = scx.cap(send, scx.sent_today(self.state["test_sent"], now_ms), self.SC)
            for a in drop:
                log(f"ALERT TEST {a['coin']} {a['tf']} {a['strategy']}: not sent ("
                    + ("TEST alerts off" if not self.state.get("tests_on", True) else
                       f"daily maximum of {self.SC['max_per_day']} reached") + ") - GitHub still records it")
            alerts = [a for a in alerts if a["label"] != "TEST"] + keep
        history = None
        overlap_groups = None
        live_preview = None
        reserved = []
        for a in alerts:
            what = f"ALERT {a['label']} {a['coin']} {a['tf']} {a['strategy']}: "
            if self.send and self.paused(now_ms):
                log(what + "alerts are paused (/resume) - not sent")
                continue
            if a["label"] == "TEST":
                self.state["test_sent"].append(now_ms)
            blocks = self.live_blocks(a, now_ms, reserved)
            if blocks:
                detail = ", ".join(blocks)
                log(what + "blocked: " + detail)
                self.say(f"🛡 LIVE blocked · {a['coin']} {a['tf']} · {detail}")
                continue
            aid = self._remember(a)
            message = lv.message(a)
            if self.send and a["label"] in signal_rank.STAGES:
                try:
                    if history is None:
                        history = signal_rank.read_history(JOURNAL)
                    note = signal_rank.alert_note(history, a)
                    if len(message) + len(note) + 1 <= 4000:
                        message = message.replace("\n", "\n" + note + "\n", 1)
                except Exception as exc:
                    # An optional annotation must never prevent the original alert.
                    log(f"Rank unavailable ({type(exc).__name__})")
                try:
                    context = regime_monitor.alert_note(self.regime_snapshots.get(a["coin"], {}), a["d"], now_ms)
                    if context and len(message) + len(context) + 1 <= 4000:
                        message = message.replace("\n", "\n" + context + "\n", 1)
                except Exception as exc:
                    log(f"Regime note unavailable ({type(exc).__name__})")
                try:
                    from engine import signal_overlap
                    if overlap_groups is None:
                        overlap_groups = signal_overlap.current_groups(self._json("reports/risk_state.json"), now_ms)
                    # Compare only setups eligible on their own. Actual delivery still uses reserved above.
                    candidates = alerts
                    if a["label"] == "LIVE":
                        if live_preview is None:
                            live_preview = [r for r in alerts if r["label"] == "LIVE"
                                            and (r is a or not self.live_blocks(r, now_ms))]
                        candidates = live_preview
                    note = signal_overlap.alert_note(a, candidates, overlap_groups, self.cfg["account"]["size_usdt"])
                    if note and len(message) + len(note) + 1 <= 4000:
                        message += "\n" + note
                except Exception as exc:
                    log(f"Overlap note unavailable ({type(exc).__name__})")
            ok, err, mid = self.say(message, lv.choice_buttons(aid))
            if ok and a["label"] == "LIVE":
                reserved.append(self.exposure(a))
            self.state["alerts"][aid]["msg_id"] = mid
            if self.send:
                log(what + ("sent" if ok else f"NOT sent ({err})"))
                if not ok and a["label"] == "LIVE":
                    self.state["alerts"].pop(aid, None)
                    continue
                st = self.state["alerts"][aid]                  # journal sync: the alert and its silent plan follow-up
                self.journal(dict(st, id=aid), "alert", int(st["sent_ms"]))
                self.state["shadow"][aid] = fl.open_trade(st, aid, int(st["sent_ms"]), self.cfg.get("trade_plan"))

    def wave_note(self, over, now_ms):
        """🌊 The setups over the wave maximum (2026-10-15): one note per wave and direction naming them (information
        only, no buttons; never while paused); later ones in the same wave are only logged. GitHub records them all."""
        for d in sorted({int(a["d"]) for a in over}):
            these = [a for a in over if int(a["d"]) == d]
            for a in these:
                log(f"ALERT TEST {a['coin']} {a['tf']} {a['strategy']}: not sent (wave maximum of "
                    f"{self.SC['wave_max']} reached) - GitHub still records it")
            w = self.state["waves"].get(str(d)) or {}
            if w.get("note") or self.paused(now_ms):
                continue
            w["note"] = True
            ok, err, _ = self.say(scx.wave_text(these, self.SC["wave_max"]))
            if self.send:
                log("WAVE note: " + ("sent" if ok else f"NOT sent ({err})"))

    def watch_note(self, a, now_ms):
        """👀 Watch note (2026-10-10): the operator sees a TEST setup at once, while it waits for its 5m confirmation
        (information only, no buttons). Off with /watch off or /tests off, never while paused, at most
        watch_max_per_day a Beijing day. Returns True when sent."""
        if not (self.SC["watch_notes"] and self.state.get("watch_on", True) and self.state.get("tests_on", True)):
            return False
        if self.paused(now_ms):
            return False
        if scx.sent_today(self.state["watch_sent"], now_ms) >= int(self.SC["watch_max_per_day"]):
            log(f"WATCH {a['coin']} {a['tf']} {a['strategy']}: daily maximum of {self.SC['watch_max_per_day']} "
                "watch notes reached - not sent")
            return False
        ok, err, _ = self.say(lv.watch_text(a, int(self.S5["bars"]) * 5))
        self.state["watch_sent"].append(now_ms)
        if self.send:
            log(f"WATCH {a['coin']} {a['tf']} {a['strategy']}: " + ("sent" if ok else f"NOT sent ({err})"))
        return ok

    def _restore_channel_exits(self):
        """Recover the channel omitted by older watchers using the exact saved strategy version."""
        for group in ("alerts", "trades", "shadow"):
            for item in self.state[group].values():
                if item.get("chan_n") is not None or item.get("closed") or item.get("choice") in ("done", "closed"):
                    continue
                card = self.cards.get(f"{item.get('strategy')}@{item.get('version')}")
                if not card or item.get("tf") not in card["timeframes"] or item.get("d") not in (1, -1):
                    continue
                n = fl.channel_exit(card, item["d"])
                if n:
                    item["chan_n"] = n
                    if group != "alerts":
                        # Never turn a previously processed candle into a new exit on upgrade.
                        item["chan_from"] = max(item.get("chan_from") or 0, item["checked_ms"])

    def _remember(self, a):
        """Keep what the buttons and the follow-up need; returns the alert id (in the buttons' data)."""
        self.state["next_id"] = int(self.state["next_id"]) + 1
        aid = f"{int(a['sent_ms']) // 1000:x}{self.state['next_id'] % 1000:03d}"
        self.state["alerts"][aid] = dict({k: a.get(k) for k in ("label", "coin", "inst", "d", "tf", "strategy",
                                          "version", "entry", "R", "tps", "split", "max_hold", "close_ms", "sent_ms",
                                          "limit_bars", "manage", "inval", "be_frac", "test", "program", "market", "gate",
                                          "against", "chan_n")},
                                         choice=None, msg_id=None)
        if a["label"] == "LIVE":
            self.state["alerts"][aid]["levels"] = a.get("levels") or []
            # Freeze the actual modeled allocation after the leverage cap.
            amount = (a.get("size") or {}).get("risk_usdt")
            equity = float(self.cfg["account"]["size_usdt"])
            if amount is not None and equity > 0:
                self.state["alerts"][aid]["initial_risk_pct"] = 100 * amount / equity
        return aid

    def journal(self, a, event, ms, price=None, result_r=None):
        """One row in journal/my_trades.csv (the operator's own record: took / skipped / closed / results)."""
        tps = list(a.get("tps") or []) + [None] * 3
        row = [dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m-%d %H:%M"), a.get("id", ""),
               event, a["label"], a["coin"], "LONG" if a["d"] == 1 else "SHORT", a["tf"], a["strategy"],
               a.get("version"), a["entry"], a["entry"] - a["d"] * a["R"], *tps[:3], price,
               None if result_r is None else round(result_r, 3)]
        try:
            os.makedirs(os.path.dirname(JOURNAL), exist_ok=True)
            new = not os.path.exists(JOURNAL)
            with open(JOURNAL, "a", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(JOURNAL_COLS)
                w.writerow(["" if x is None else x for x in row])
        except OSError as e:
            log(f"journal not written: {e}")

    def too_late(self, aid, a):
        """✅ Took it pressed after the setup already played out (2026-10-13: ETH pressed 3.5 hours after the alert, the
        plan had hit its stop 1.5 hours before - the demo book then booked -1.67R at once). The text why, or None."""
        pe = a.get("plan_end")
        side = "LONG" if a["d"] == 1 else "SHORT"
        if pe:
            what = {"stop": "hit its stop", "tp": "reached its targets", "time": "reached its time stop",
                    "channel": "reached its trend exit",
                    "expired": "expired (the limit order was not filled)"}.get(pe.get("kind"), "finished")
            return (f"⏰ <b>Too late</b> - this {side} {a['coin']} setup already {what} at {lv.bj(pe['at_ms'])}"
                    + (f" (plan {pe['r']:+.2f}R)" if pe.get("r") is not None else "")
                    + ". Not recorded as a trade - don't enter it now; wait for the next alert.")
        sh = self.state["shadow"].get(aid) or {}
        if int(sh.get("hit") or 0) >= 1:
            return (f"⏰ <b>Too late</b> - this {side} {a['coin']} setup already reached TP1: most of the move is done "
                    "and the stop is far away now. Not recorded as a trade - wait for the next alert.")
        return None

    # ---- the trades the operator took ----
    def _advance(self, t, now_ms, cache):
        """Walk one trade through the 5m candles closed since its last check; None when the download failed."""
        if t["coin"] not in cache:
            try:
                raw = self.update(t["coin"], "5m", now_ms)
                cache[t["coin"]] = raw[raw["close_time"] < now_ms]
            except Exception as e:
                log(f"follow {t['coin']}: download failed: {e}")
                cache[t["coin"]] = None
        closed = cache[t["coin"]]
        if closed is None:
            return None
        tc = t.get("trail_cfg") or {}
        if t.get("trailing") and len(closed) and "atr_n" in tc:   # the trailing ATR exit: on the card's own candles
            closed = closed.assign(**trail_on_5m(closed, self._card_candles(t, now_ms, cache), tc))
        elif t.get("trailing") and len(closed):      # step 3: the playbook's trail (last 5m swing / EMA9)
            tl, ts = mg.trail_levels(closed["high"].to_numpy(), closed["low"].to_numpy(), closed["close"].to_numpy(),
                                     int(tc.get("swing_n", 3)), int(tc.get("ema", 9)))
            closed = closed.assign(trail_long=tl, trail_short=ts)
        if t.get("chan_n") and len(closed):          # strategy 13: the trend exit, on the card's own candles
            closed = closed.assign(**channel_on_5m(closed, self._card_candles(t, now_ms, cache), int(t["chan_n"]),
                                                   t["d"], int(t.get("chan_from") or 0)))
        return fl.step(t, closed[closed["open_time"] >= t["checked_ms"]].to_dict("records"))

    def _card_candles(self, t, now_ms, cache):
        """The closed candles of the trade's own timeframe (once per pass and coin); None when the download failed."""
        key = (t["coin"], t["tf"])
        if key not in cache:
            try:
                raw = self.update(t["coin"], t["tf"], now_ms)
                cache[key] = raw[raw["close_time"] < now_ms]
            except Exception as e:
                log(f"follow {t['coin']} {t['tf']}: download failed: {e}")
                cache[key] = None
        return cache[key]

    def follow(self, now_ms):
        cache = {}
        for tid, t in list(self.state["trades"].items()):
            evs = self._advance(t, now_ms, cache)
            for ev in evs or []:
                self.say(fl.text(t, ev) + (RESULT_HINT if ev.get("final") and ev["kind"] != "expired" else ""))
                name = f"tp{ev['n']}" if ev["kind"] == "tp" else ev["kind"]
                self.journal(t, name, ev["at_ms"], ev["px"], ev.get("result_r") if ev.get("final") else None)
                log(f"FOLLOW {t['coin']} {t['tf']} {t['strategy']}: {name}")
            if t["closed"]:
                filled = t.get("filled", True)
                self._end_trade(tid, "done", now_ms, t["realized"] if filled else None,
                                "finished" if filled else "limit not filled")
        for sid, t in list(self.state["shadow"].items()):     # every alert, silently: the plan's result
            evs = self._advance(t, now_ms, cache)
            fin = next((e for e in evs or [] if e.get("final")), None)
            if fin:
                name = "plan" if t.get("filled", True) else "plan not filled"
                if t.get("no5m"):                         # the 4H side-by-side twin (no 5m check)
                    name = f"plan no5m {t.get('five_min') or 'undecided'}"
                self.journal(t, name, fin["at_ms"], fin["px"], fin.get("result_r"))
                self.state["shadow"].pop(sid)
                if sid in self.state["alerts"]:            # ✅ Took it after this = too late (2026-10-13)
                    self.state["alerts"][sid]["plan_end"] = dict(kind=fin["kind"], at_ms=int(fin["at_ms"]),
                                                                 r=fin.get("result_r"))
            elif now_ms - int(t["taken_ms"]) > max(SHADOW_DAYS * 86_400_000,
                                                    int(t.get("end_ms") or 0) - int(t["taken_ms"]) + 86_400_000):
                self.state["shadow"].pop(sid)     # no stop, target or time stop in 14 days (or its max hold): dropped

    def _end_trade(self, tid, choice, now_ms, r, how):
        t = self.state["trades"].pop(tid, None)
        if t:
            self.state["results"].append(dict(id=tid, coin=t["coin"], d=t["d"], tf=t["tf"], label=t["label"],
                                              strategy=t["strategy"], r=r, how=how, ended_ms=now_ms))
        a = self.state["alerts"].get(tid)
        if a:
            a["choice"] = choice
            if a.get("msg_id") and self.send:
                tg_api("editMessageReplyMarkup", dict(chat_id=os.environ.get("TELEGRAM_CHAT_ID"),
                                                      message_id=a["msg_id"],
                                                      reply_markup=lv.choice_buttons(tid, choice)))

    # ---- Telegram in: the operator's commands and button presses ----
    def commands_on(self):
        return bool(self.send and os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID"))

    def poll(self, wait_s):
        """Wait up to wait_s seconds for the operator's messages / button presses and answer them."""
        p = dict(timeout=int(wait_s), allowed_updates=["message", "callback_query"])
        if self.state.get("tg_offset") is not None:
            p["offset"] = int(self.state["tg_offset"])
        ok, res = tg_api("getUpdates", p, timeout=wait_s + 15)
        now = self.now_fn()
        if not ok:
            if res != self._poll_err:
                log(f"Telegram commands: {res}")
            self._poll_err = res
            self.poll_fail_ms = getattr(self, "poll_fail_ms", None) or now
            if now - self.poll_fail_ms >= self.POLL_WARN_MS and not getattr(self, "poll_warned", False):
                self.poll_warned = True                  # 2026-11-18: say it once in Telegram (sending still works)
                telegram("⚠️ Your Telegram commands are not reaching the watcher: " + html.escape(str(res)[:200])
                         + ("\nAnother program is reading this bot's messages (a second watcher on another PC or a "
                            "server, or a webhook). Only ONE watcher may use this bot token: stop the other one."
                            if "409" in str(res) else "") + "\nAlerts and notes still arrive.")
            time.sleep(min(wait_s, 10))
            return
        self._poll_err, self.last_poll_ms, self.poll_fail_ms = None, now, None
        if getattr(self, "poll_warned", False):
            self.poll_warned = False
            telegram("✅ Telegram commands work again.")
        for u in res or []:
            self.state["tg_offset"] = int(u["update_id"]) + 1
            try:
                self.on_update(u, self.now_fn())
            except Exception as e:
                log(f"command failed: {e}\n{traceback.format_exc()}")
        if res:
            self._save_state()

    def wait_until(self, ms):
        """Sleep until ms, answering Telegram commands meanwhile; the ⚡ shock check runs at every minute."""
        while True:
            now = self.now_fn()
            if self.shock_ok() and now >= self.next_shock_ms:
                self.shock_minute(now)
                if self.commands_on():                   # 2026-11-18: commands always get a turn - a shock check
                    self.poll(1)                         # slower than a minute (slow OKX) starved them for hours
                now = self.now_fn()
            rem = (ms - now) / 1000
            if rem <= 0:
                return
            nxt = min(ms, self.next_shock_ms) if self.shock_ok() else ms
            wait = max(0.0, (nxt - now) / 1000)
            if self.commands_on() and wait >= 2:
                self.poll(min(25, int(wait) - 1))
            else:
                time.sleep(min(wait, rem) or 0.5)

    def on_update(self, u, now_ms):
        chat = str(os.environ.get("TELEGRAM_CHAT_ID", ""))
        cq = u.get("callback_query")
        m = (cq or {}).get("message") or u.get("message") or {}
        sender = str((m.get("chat") or {}).get("id", ""))
        if not chat or sender != chat:                               # only the operator's own chat is answered
            log(f"Telegram: ignored an update from chat {sender or '?'} (not TELEGRAM_CHAT_ID)")
            return
        if cq:
            return self.on_button(cq, now_ms)
        if int(m.get("date") or 0) * 1000 < now_ms - 10 * 60_000:  # sent while the watcher was off: too old
            return
        cmd, arg = lv.parse_command(m.get("text"))
        if (cmd in {"execution", "fill", "fills", "result", "profit", "profitability", "reconcile", "forward", "autonomy"}
                and m["chat"].get("type") != "private"):
            return self.say("Execution reports are available only in a configured private chat.")
        self.say(self.command(cmd, arg, now_ms))

    def command(self, cmd, arg, now_ms):
        if cmd in ("start", "help"):
            return lv.HELP
        if cmd == "status":
            return self.status_text(now_ms)
        if cmd == "overlap":
            try:
                from engine import signal_overlap
                return signal_overlap.telegram(self._json("reports/risk_state.json"), self.state["trades"],
                                               self.state["alerts"], self.track, arg, now_ms)
            except Exception as exc:
                log(f"Overlap report unavailable ({type(exc).__name__})")
                return "Overlap report unavailable. Signal rules are unchanged."
        if cmd == "autonomy":
            try:
                from engine import autonomy
                return autonomy.telegram(self._json(autonomy.PATH), arg, now_ms)
            except Exception as exc:
                log(f"Research monitor unavailable ({type(exc).__name__})")
                return "Monitor unavailable. Check scanner and PC sync."
        if cmd in ("profit", "profitability", "reconcile"):
            try:
                from engine import reconciliation
                return reconciliation.command(cmd, arg, now_ms, JOURNAL, self.track)
            except Exception as exc:
                log(f"Private report unavailable ({type(exc).__name__})")
                return "Private report unavailable. Check the local journal and fill database."
        if cmd in ("robustness", "forward"):
            if cmd == "forward":
                arg = "forward"
            try:
                from engine import robustness
                return robustness.telegram(self._json(robustness.PATH), arg, now_ms)
            except Exception as exc:
                log(f"Robustness unavailable ({type(exc).__name__})")
                return "Robustness unavailable. Signal rules are unchanged."
        if cmd == "intelligence":
            try:
                from engine import intelligence
                return intelligence.telegram(self._json(intelligence.PATH), arg, now_ms)
            except Exception as exc:
                log(f"Intelligence unavailable ({type(exc).__name__})")
                return "Intelligence unavailable. Signal rules are unchanged."
        if cmd == "challengers":
            try:
                from engine import challengers
                return challengers.telegram(self._json(challengers.PATH), arg, now_ms)
            except Exception as exc:
                log(f"Challengers unavailable ({type(exc).__name__})")
                return "Challenger report unavailable. Signal rules are unchanged."
        if cmd == "adaptive":
            try:
                from engine import adaptive
                return adaptive.telegram(self.track, self.regime_snapshots, self.coins, self.watch, arg, now_ms,
                                         self.tests, self.promoted)
            except Exception as exc:
                log(f"Adaptive report unavailable ({type(exc).__name__})")
                return "Adaptive report unavailable. Signal rules are unchanged."
        if cmd == "regime":
            try:
                return regime_monitor.report(self.regime_snapshots, self.coins, self.watch, self.regime_fit, arg, now_ms)
            except Exception as exc:
                log(f"Regime report unavailable ({type(exc).__name__})")
                return "Regime report unavailable. Signal rules are unchanged."
        if cmd == "rank":
            try:
                return signal_rank.report(signal_rank.read_history(JOURNAL), arg, now_ms)
            except Exception as exc:
                log(f"Rank unavailable ({type(exc).__name__})")
                return "Rank unavailable. Check the watcher journal. Signal rules are unchanged."
        if cmd == "trades":
            return self.trades_text(now_ms)
        if cmd == "pause":
            try:
                dur = lv.parse_duration(arg)
            except ValueError:
                return "Use /pause (until /resume), /pause 2h or /pause 30m (at most 7 days)."
            self.state["paused_until"] = -1 if dur is None else now_ms + dur
            self._save_state()
            return ("⏸ New trade alerts paused " + ("until /resume." if dur is None else f"until {lv.bj(now_ms + dur)}.")
                    + "\nYou still get the messages about trades you took and the daily 'running' message.")
        if cmd == "resume":
            self.state["paused_until"] = 0
            self._save_state()
            return "▶️ New trade alerts are on again."
        if cmd in ("fill", "fills", "execution"):
            return fill_journal.command(cmd, arg, now_ms, JOURNAL)
        if cmd == "result":
            return self.result(arg, now_ms)
        if cmd in ("morning", "trendalert"):
            key = "morning_on" if cmd == "morning" else "trend_alert_on"
            arg = (arg or "").strip().lower()
            if arg in ("on", "off"):
                self.state[key] = arg == "on"
                self._save_state()
            on = self.state.get(key, True)
            what = ("☀️ The morning candle report (08:05 Beijing)" if cmd == "morning" else
                    "🔔 The BTC trend-change notes (Daily / 4H / 1H)")
            return f"{what} {'is' if arg not in ('on', 'off') else 'is now'} <b>{'ON' if on else 'OFF'}</b>. " \
                f"/{cmd} {'off' if on else 'on'} to switch it {'off' if on else 'on'}."
        if cmd == "portfolio":
            arg = (arg or "").strip().lower()
            if arg in ("on", "off"):
                self.state["portfolio_on"] = arg == "on"
                self._save_state()
                return (f"📊 The daily trend portfolio message is <b>{arg.upper()}</b>. "
                        + ("/portfolio shows it any time." if arg == "off" else "It comes once a day after the daily "
                           "close (from about 08:00 Beijing)."))
            return tpf.telegram_text(self._json("reports/trend_portfolio.json"))
        if cmd == "memory":
            try:
                from engine import learning_memory
                return learning_memory.telegram(self._json(learning_memory.PATH), arg, now_ms)
            except Exception as exc:
                log(f"Learning memory unavailable ({type(exc).__name__})")
                return "Learning memory unavailable. Check nightly research and PC sync."
        if cmd == "evaluate":
            try:
                from engine import strategy_evaluator
                return strategy_evaluator.telegram(self._json("reports/weekly_review.json"), arg, now_ms)
            except Exception as exc:
                log(f"Independent review unavailable ({type(exc).__name__})")
                return "Independent review unavailable. Signal rules are unchanged."
        if cmd == "review":
            rv = self._json("reports/weekly_review.json")
            return (rv or {}).get("telegram") or "📊 No weekly review yet - GitHub's hourly scan writes it."
        if cmd == "watch":
            arg = (arg or "").strip().lower()
            if arg in ("on", "off"):
                self.state["watch_on"] = arg == "on"
                self._save_state()
            on = self.state.get("watch_on", True)
            return (f"👀 Watch notes are <b>{'ON' if on else 'OFF'}</b>. "
                    + (f"A note comes as soon as a TEST setup is found, while it waits for its 5m confirmation "
                       f"(information only, at most {self.SC['watch_max_per_day']} a day). /watch off to stop them."
                       if on else "/watch on to switch them on.")
                    + ("" if self.state.get("tests_on", True) else " (TEST alerts are off too: /tests on.)"))
        if cmd == "lessons":
            return loss_review.telegram(self.track, arg)
        if cmd == "track":
            return trk.telegram(self.track) if self.track else ("📈 No track record yet - GitHub's hourly scan writes "
                                                               "it and the watcher downloads it every hour.")
        if cmd == "momentum":
            arg = (arg or "").strip().lower()
            if arg in ("on", "off"):
                self.state["mom_choice"] = arg == "on"
                self._save_state()
            on = self.momentum_ok()
            return (f"🌊 Momentum notes are <b>{'ON' if on else 'OFF'}</b>. "
                    + ("👀 a market-wide breakout / breakdown forming (checked every 15 minutes), ⚠️ a move that is "
                       "already late (no new trade that way), 🔄 a bounce after a late move. Information only, at most "
                       f"{self.MN['max_per_day']} a day. /momentum off to stop them." if on else
                       "/momentum on to switch them on. (Off by default since 13 Oct: in 5 years of 30m candles, "
                       "trading these breaks lost about -0.1R a trade after fees - docs/STRATEGY_11.md.)"))
        if cmd == "shock":
            arg = (arg or "").strip().lower()
            if arg in ("on", "off"):
                self.state["shock_on"] = arg == "on"
                self._save_state()
            return self.shock_status(now_ms)
        if cmd == "tests":
            arg = (arg or "").strip().lower()
            if arg in ("on", "off"):
                self.state["tests_on"] = arg == "on"
                self._save_state()
            on = self.state.get("tests_on", True)
            n = sum(1 for _, _, lab in self.watch if lab == "TEST")
            return (f"🔵 TEST alerts are <b>{'ON' if on else 'OFF'}</b>. "
                    + (f"{n} backtest-positive strategy timeframe(s) watched on their positive coins; at most "
                       f"{self.SC['max_per_day']} a day, each confirmed by a 5m candle. " if on else
                       "GitHub still records every TEST setup for the weekly review. ")
                    + ("/tests off to stop them." if on else "/tests on to switch them on."))
        if cmd == "structure":
            return self.structure_text(arg, now_ms)
        if cmd == "weather":
            try:
                with open(os.path.join(ROOT, "reports", "market_weather.json"), encoding="utf-8") as f:
                    w = json.load(f)
            except (OSError, ValueError):
                w = None
            live = self.candles_now(now_ms, w)
            return live or lv.weather_text(w, now_ms)                 # OKX not answering: GitHub's full weather
        if cmd is None:
            return "I only understand commands. Send /help for the list."
        return f"I don't know /{cmd}. Send /help for the list."

    MORNING_UTC = (0, 5, 2)          # C: the morning report from 00:05 UTC (08:05 Beijing), sent until 02:00 UTC at most
    TREND_TFS = ("1d", "4h", "1h")    # D: BTC's trend-change notes on these timeframes (1h: operator "1H option 1")

    def candle_notes(self, now_ms):
        """2026-11-03 (operator: "build C and D"). C: the /weather candle report once a day after the daily close
        (08:05 Beijing; /morning off stops it). D: a note when BTC's Daily, 4H or 1H trend (the majority colour of the
        last closed candles) flips between BULL and BEAR, checked once per candle close (/trendalert off stops it). Both
        are information, sent even during /pause; OKX not answering = tried again on the next pass. Returns notes."""
        sent = []
        t = dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc)
        h, m, until = self.MORNING_UTC
        day = t.strftime("%Y-%m-%d")
        if self.state.get("morning_on", True) and self.state.get("morning_day") != day and \
                (t.hour, t.minute) >= (h, m) and t.hour < until:
            txt = self.candles_now(now_ms, self._json("reports/market_weather.json"), title="☀️ Morning candle report")
            if txt:
                self.state["morning_day"] = day
                self.say(txt)
                sent.append("morning")
        last = self.state.setdefault("trend_last", {})
        seen = self.state.setdefault("trend_seen", {})
        for tf in self.TREND_TFS:
            ms = sc.TF_MS[tf]
            closed_open = now_ms // ms * ms - ms                   # the newest candle that has closed
            if seen.get(tf) == closed_open or now_ms - (closed_open + ms) < 60_000:
                continue                                           # done for this close, or OKX may not have it yet
            try:
                rows = self.feed.recent("BTC", tf, wx.TREND_N[tf] + 1)
            except Exception as e:                                 # noqa: BLE001 - tried again next pass
                log(f"trend note {tf}: {type(e).__name__}: {str(e)[:80]}")
                continue
            done = [q for q in rows if q[5]]
            if not done or int(done[-1][0]) != closed_open:
                continue                                           # OKX has not confirmed the close yet
            closed = [wx.candle(q[1], q[4]) for q in done][-wx.TREND_N[tf]:]
            new = wx.trend_of(closed)
            seen[tf] = closed_open
            if new not in ("bull", "bear"):
                continue                                           # mixed: keep the last clear trend
            old = last.get(tf)
            last[tf] = new
            if old and old != new and self.state.get("trend_alert_on", True):
                self.say(wx.trend_change_text("BTC", tf, old, new, closed, float(rows[-1][4])))
                sent.append(tf)
        self._save_state()
        return sent

    def candles_now(self, now_ms, w=None, title=None):
        """2026-11-03 (operator: "daily / 4H / 1H: the trend from the last closed candles and the live candle, well
        organized"): the /weather candle report of the operator's own coins, read from OKX when asked (3 short calls
        a coin), with 2 short strategy lines from GitHub's weather `w` at the bottom. None when OKX does not answer -
        /weather then shows GitHub's full weather."""
        rows, coins = {}, ["BTC"]
        try:
            coins = list(dict.fromkeys(["BTC"] + list(sc.breadth_coins(self.cfg))))
            for c in coins:
                rows[c] = {tf: self.feed.recent(c, tf, wx.TREND_N[tf] + 1) for tf in wx.TREND_N}
        except Exception as e:                                       # noqa: BLE001 - an answer without it is fine
            log(f"/weather candles: {type(e).__name__}: {str(e)[:80]}")
            if "BTC" not in rows:
                return None
        return wx.candles_text(wx.candle_report(rows, [c for c in coins if c in rows]), wx.beijing(
            dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc).strftime("%Y-%m-%d %H:%M")),
            wx.strategy_note(w), title)

    def on_button(self, cq, now_ms):
        action, _, aid = (cq.get("data") or "").partition("|")
        if action == "promo":                        # PR 3: a tap under the weekly review
            return self.on_promote(cq, aid, now_ms)
        a = self.state["alerts"].get(aid)
        toast = ""
        if a is None:
            toast = "This alert is too old (buttons work for 3 days)."
        elif action == "info":                       # ℹ️ Details: the strategy, its rules, its backtest on this coin
            self.say(lv.details_text(a, self.cards.get(f"{a['strategy']}@{a['version']}")))
            toast = "Details sent below."
        elif a.get("choice") in ("closed", "done") or action == "noop":
            toast = "This trade is already finished."
        elif action == "took" and a.get("choice") != "took" and self.too_late(aid, a):
            toast = "Too late - not recorded."
            self.say(self.too_late(aid, a))
        elif action == "took" and a.get("choice") != "took":
            # A tap records an external action. Keep following it even if exposure changed.
            blocks = self.live_blocks(a, now_ms)
            if blocks:
                self.say(f"⚠️ {a['coin']} exceeds LIVE rules · " + ", ".join(blocks))
            a["choice"] = "took"
            self.state["trades"][aid] = fl.open_trade(a, aid, now_ms, self.cfg.get("trade_plan"))
            self.journal(dict(a, id=aid), "took", now_ms)
            demo = a.get("label") == "TEST"
            toast = "Recorded as a demo trade (TEST)." if demo else "Recorded: you took it. I'll follow this trade."
            self.say(("🔵 Demo book: " if demo else "")
                     + f"👀 Following your {'LONG' if a['d'] == 1 else 'SHORT'} {a['coin']} "
                     + f"({a['tf']} {a['strategy']}). "
                     + ("It never counts in your loss limits. " if demo else "")
                     + ("Your limit order waits for a fill: I'll tell you when it fills or when to cancel it. "
                        if a.get("limit_bars") else "Put the stop-loss and the TPs on OKX now if you haven't. ")
                     + "I'll message you when a TP, the stop or the time stop is reached. Press 🏁 I closed it under "
                     "the alert if you close it yourself."
                     + (f" After closing, use /fill with ID {aid} to record your fills." if a.get("label") == "LIVE" else ""))
        elif action == "skip" and a.get("choice") != "skip":
            a["choice"] = "skip"
            self.state["trades"].pop(aid, None)
            self.journal(dict(a, id=aid), "skipped", now_ms)
            toast = "Recorded: skipped."
        elif action == "closed" and a.get("choice") == "took":
            self.journal(dict(a, id=aid), "closed by you", now_ms)
            self._end_trade(aid, "closed", now_ms, None, "closed by you")
            toast = "Recorded: closed. I stopped following it."
            self.say(f"🏁 Closed by you · {a['coin']} {a['tf']} {a['strategy']}." + RESULT_HINT)
        msg = cq.get("message") or {}
        if self.send:
            tg_api("answerCallbackQuery", dict(callback_query_id=cq.get("id"), text=toast))
        if a is not None and msg.get("message_id") and self.send:
            tg_api("editMessageReplyMarkup", dict(chat_id=msg["chat"]["id"], message_id=msg["message_id"],
                                                  reply_markup=lv.choice_buttons(aid, a.get("choice"))))
        self._save_state()
        return toast

    def result(self, arg, now_ms):
        """/result 1.2 - the operator's real result (R, after fees) of their newest finished trade without one;
        /result <id> 1.2 for another (the id is in /trades). Written to the journal as 'your result'."""
        try:
            aid, r = jr.parse_result(arg)
        except ValueError:
            return ("Send your real result in R after fees, e.g. /result 1.2 or /result -1 (-1 = the full stop lost, "
                    "2 = twice what you risked). For an older trade: /result &lt;id&gt; 1.2 (ids in /trades).")
        done = [x for x in self.state["results"] if x.get("how") != "limit not filled"
                and (x.get("id") == aid if aid else x.get("your_r") is None)]
        if aid is None and not done and self.state["trades"]:
            return "Your trades are still open. Send /result when one is finished."
        if not done:
            return "No finished trade " + (f"with id {aid}" if aid else "is waiting for a result") + ". See /trades."
        x = done[-1]
        x["your_r"] = r
        a = dict(self.state["alerts"].get(x["id"]) or {}, id=x["id"])
        if a.get("entry") is not None:
            self.journal(a, "your result", now_ms, None, r)
        else:                                                  # the alert is older than 3 days: the short record
            self.journal(dict(a, label=x["label"], coin=x["coin"], d=x["d"], tf=x["tf"], strategy=x["strategy"],
                              entry=0.0, R=0.0, tps=[]), "your result", now_ms, None, r)
        self._save_state()
        plan = f" (plan: {x['r']:+.1f}R)" if x.get("r") is not None else ""
        return (f"📒 Recorded: your result {r:+.2f}R · {'LONG' if x['d'] == 1 else 'SHORT'} {x['coin']} {x['tf']} "
                f"{x['strategy']}{plan}. It goes into the weekly review of your trades.")

    # ---- PR 3: the weekly review in Telegram, and the operator's promote taps ----
    def weekly_review(self, now_ms):
        """Send the final weekly review once (Sunday, from 04:00 UTC), with one Promote button per candidate."""
        rv = self._json("reports/weekly_review.json")
        if not rv or not rv.get("final") or rv.get("week") == self.state.get("review_week"):
            return False
        self.state["review_week"] = rv["week"]
        self.state["review"] = dict(week=rv["week"], promote=[
            dict(key=p["key"], coin=p["coin"], name=f"{p['key'].split('@')[0]} {p['tf']} {p['coin']}")
            for p in rv.get("promote") or []])
        rows = [[{"text": f"🟡 Promote {i + 1}: {p['name']}"[:60], "callback_data": f"promo|{i}"}]
                for i, p in enumerate(self.state["review"]["promote"])]
        self.say(rv.get("telegram") or "📊 Weekly review ready.", {"inline_keyboard": rows} if rows else None)
        self._save_state()
        return True

    def on_promote(self, cq, idx, now_ms):
        rv = self.state.get("review") or {}
        try:
            p = (rv.get("promote") or [])[int(idx)]
        except (ValueError, IndexError):
            p = None
        if p is None:
            toast = "This weekly review is no longer current."
        else:
            row = [dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc).strftime("%Y-%m-%d %H:%M"), rv["week"],
                   "promote", p["key"], p["coin"]]
            try:
                os.makedirs(os.path.dirname(DECISIONS), exist_ok=True)
                new = not os.path.exists(DECISIONS)
                with open(DECISIONS, "a", newline="", encoding="utf-8") as f:
                    w = csv.writer(f)
                    if new:
                        w.writerow(jr.DECISION_COLS)
                    w.writerow(row)
            except OSError as e:
                log(f"decision not written: {e}")
            ok, note = self.dsync.push(now_ms)
            sid, rest = p["key"].split("@", 1)
            ver, tf = rest.split("|")
            if ok and note != "off":
                toast = "Promoted - GitHub applies it in the next research run."
                self.say(f"🟡 Promoted: {p['name']}. GitHub's next nightly research run makes it PAPER on {p['coin']} "
                         "(practice alerts, 🟡). LIVE still needs 20 good paper signals, the full pass bar and your "
                         "approval line.")
            else:
                toast = "Recorded on this PC - add the line to config.yaml (see the message)."
                self.say(f"🟡 Recorded on this PC, but GitHub cannot see it: journal sync is off "
                         f"({'no token' if note == 'off' else note}). Either set it up (windows\\6_journal_sync.bat) "
                         "or add this line under <code>promotions:</code> in config.yaml on GitHub:\n"
                         f"<code>  - {{strategy: {sid}, version: \"{ver}\", tf: {tf}, coin: {p['coin']}, "
                         f"date: {row[0][:10]}}}</code>")
        if self.send:
            tg_api("answerCallbackQuery", dict(callback_query_id=cq.get("id"), text=toast))
        self._save_state()
        return toast

    def status_text(self, now_ms):
        day = lv.boundary(now_ms, "1d")
        return lv.status_text(dict(
            feed=self.feed.name, started_ms=self.started_ms, now_ms=now_ms, last_tick=self.last_tick,
            paused_until=self.state.get("paused_until"), watch=[(s["id"], tf, lab) for s, tf, lab in self.watch],
            coins=self.coins, open_trades=len(self.state["trades"]),
            exposure=lv.exposure_text(self.state["trades"], self.state["alerts"], self.RK["max_positions"]),
            alerts_today=sum(1 for a in self.state["alerts"].values() if int(a["sent_ms"]) >= day),
            tests_on=self.state.get("tests_on", True), tests_today=scx.sent_today(self.state["test_sent"], now_ms),
            watch_on=self.state.get("watch_on", True) and self.SC["watch_notes"],
            watch_today=scx.sent_today(self.state["watch_sent"], now_ms),
            shock_on=self.shock_ok() and self.state.get("shock_on", True),
            shock_today=shk.sent_today(self.state["shock_sent"], now_ms), shock_max=self.SH["max_per_day"],
            mom_on=self.momentum_ok(), mom_today=scx.sent_today(self.state["mom_sent"], now_ms),
            drift_paused=sorted(f"{k.split('@')[0]} {k.split('|')[1]} {c}" for k, c in self.drift_paused),
            mom_max=self.MN["max_per_day"],
            tests_max=self.SC["max_per_day"],
            refresh=self.last_refresh, code_old=self.code_old, journal_sync="off for personal trades (PC only)",
            heartbeat=self.hb.status(now_ms), scan_kick=self.kick.status(now_ms)))

    def trades_text(self, now_ms):
        lines = ["📒 <b>Your trades</b>"]
        real = [t for t in self.state["trades"].values() if t.get("label") != "TEST"]
        demo = [t for t in self.state["trades"].values() if t.get("label") == "TEST"]
        if real:
            lines.append("Being followed:")
            lines += [fl.summary(t) for t in real]
        if demo:
            lines.append("🔵 Demo book (TEST trades - never in your loss limits):")
            lines += [fl.summary(t) for t in demo]
        if not real and not demo:
            lines.append("No trade is being followed. Press ✅ Took it under an alert and I'll follow it.")
        res_all = [r for r in self.state["results"] if int(r["ended_ms"]) >= now_ms - 30 * 86_400_000]
        for title, res in (("Last 30 days", [r for r in res_all if r.get("label") != "TEST"]),
                           ("Demo book, last 30 days", [r for r in res_all if r.get("label") == "TEST"])):
            if not res:
                continue
            known = [r["r"] for r in res if r["r"] is not None]
            lines.append(f"\n{title}: {len(res)} finished" + (
                f" · {sum(1 for r in known if r > 0)} won · total about {sum(known):+.1f}R before fees" if known else ""))
            for r in res[-5:]:
                when = dt.datetime.fromtimestamp(int(r["ended_ms"]) / 1000, dt.timezone.utc)
                lines.append(f"• {when:%d %b} {'LONG' if r['d'] == 1 else 'SHORT'} {r['coin']} {r['tf']} ({r['label']}): "
                             + (f"{r['r']:+.1f}R" if r["r"] is not None else r["how"])
                             + (f" · yours {r['your_r']:+.1f}R" if r.get("your_r") is not None else
                                f" · /result {r['id']} …" if r.get("id") else ""))
        lines.append("\nFull record on the PC: journal\\my_trades.csv")
        return "\n".join(lines)

    def _good(self, coin, tf, quality):
        for t in (tf, sc.HTF.get(tf)):
            r = quality.get((coin, t))
            if t and (r is None or r["state"] != dq.GOOD):
                return False
        return True

    def signals(self, coin, pc, quality, b, closed, now_ms):
        out, test_cands = [], []
        for s, tf, label in self.watch:
            fr = pc["frames"].get(tf)
            if tf not in closed or fr is None or not self._good(coin, tf, quality):
                continue
            stats = (self.tests.get(f"{sspec.key(s)}|{tf}") or {}).get(coin) if label == "TEST" else None
            if label == "TEST" and (stats is None or not self.state.get("tests_on", True)):
                continue                             # TEST: only on the coins where the backtest was positive
            promo = self.promoted.get(f"{sspec.key(s)}|{tf}")
            if label == "PAPER" and promo is not None and coin not in promo:
                continue                             # PR 3: PAPER by your tap - only on the promoted coins
            if (f"{sspec.key(s)}|{tf}", coin) in self.drift_paused:
                continue                             # 🚨 the drift monitor paused this pair (GitHub keeps recording it)
            df, t = fr["df"], fr["n"] - 1
            if int(df["close_time"].iloc[t]) != b - 1:              # the candle that just closed must be there
                log(f"{coin} {tf}: newest candle not in yet - skipped this close")
                continue
            try:
                L, S, XL, XS, cols = sc.strategy_signals(s, tf, fr, self.cfg)
            except Exception as e:
                log(f"RULE ERROR {s['id']} {tf}: {e}")
                continue
            d = 1 if L[t] else (-1 if S[t] else 0)
            if d == 0:
                continue
            if s.get("one_trade"):                   # strategy 13: one trade per coin at a time, as in the backtest
                open_now = []
                tr = sc.backtest(df, L, S, XL, XS, s, self.cfg, tf, cols, None, open_now)
                if not sc.backtest_takes(s, tr, open_now, t, fr["n"]):
                    log(f"{coin} {tf} {s['id']}: no alert - its trade from an earlier signal is still open")
                    continue
            entry, atr = float(df["close"].iloc[t]), float(df["_atr"].iloc[t])
            lim, levs = sspec.limit_entry(s), sspec.limit_levels(s)
            pull = scx.pullback_entry(s, tf, self.SC) if label == "TEST" else None
            if pull:                                 # 🎯 2026-10-25: a TEST setup waits for a small pullback
                lim, levs = pull, None
            if lim:                                  # roadmap step 2B: limit order at the close -/+ offset x ATR
                lpx = float(cols[levs[0 if d == 1 else 1]][t]) if levs else entry - d * lim[0] * atr
                if np.isfinite(lpx):                 # step 3: an unknown level = market entry (playbook)
                    entry = lpx
                else:
                    lim = None
            plan = sc.plan_trade(s, t, d, entry, atr, cols, self.cfg, maker=bool(lim))
            if plan is None:
                continue
            R, tps, split = plan
            reg_now = (pc["recs"].get(lc.regime_tf(tf)) or {}).get("label")
            why = rfit.blocked(self.regime_fit, f"{sspec.key(s)}|{tf}", reg_now)
            if why:                                  # roadmap step 5: not in a market type where it lost money
                log(f"{coin} {tf} {s['id']}: no alert - {why}")
                continue
            if s.get("gate") == "playbook":
                why = self.pb_coin_problem(coin, now_ms)
                if why:                              # playbook 2.5 / 5.4: skip the pair
                    log(f"{coin} {tf} {s['id']}: playbook filter - {why}")
                    continue
            if label == "TEST":                      # one per coin + direction + strategy within the TEST cooldown
                key = scx.group_key(dict(coin=coin, d=d, strategy=s["id"], test=stats))
                last = self.state["sent"].get(key)
                if (last is not None and now_ms - int(last) < self.SC["cooldown_minutes"] * 60_000) or \
                        any(p["key"] == key for p in self.pending):
                    continue
            else:
                key = lv.dedupe_key(coin, d, s["id"], s["version"], tf)
                if not lv.allowed(self.state["sent"], key, now_ms, self.S) or \
                        any(p["key"] == key for p in self.pending):
                    continue
            base = dict(label=label, coin=coin, inst=self.feed.inst(coin), d=d, tf=tf, strategy=s["id"],
                        version=s["version"], entry=entry, R=float(R), tps=[float(x) for x in tps], split=split,
                        zone_r=float(self.S["entry_zone_r"]), max_hold=s.get("time_stop_bars"),
                        limit_bars=lim[1] if lim else None, pullback=bool(pull and lim), manage=s.get("manage"),
                        gate=s.get("gate"),
                        pb_late=self._col(fr, "pb_late", t), pb_half=self._col(fr, f"pbB_half_{'long' if d == 1 else 'short'}", t)
                        if s["id"].startswith("PB-B") else False, pb_grade=sc.half_size_reason(s, fr.get("feats"), d, t),
                        inval=self._inval(s, d, cols, t), be_frac=self._be_frac(d, bool(lim)),
                        chan_n=fl.channel_exit(s, d), chan_line=self._chan_line(s, d, df),
                        regimes={k: v["label"] for k, v in pc["recs"].items()}, close_ms=b - 1,
                        valid_bars=int(self.cfg["signals"]["lookback_bars"]), key=key)
            base["structure"] = self.structure_card(coin, d, entry, float(R), [float(x) for x in tps])
            if label == "LIVE" and s.get("gate") != "playbook":
                base["levels"] = rk.path_levels(fr.get("feats"), t, d)
            if label == "TEST":
                prog = s.get("program") or {}
                base.update(test=stats, program=dict(name=prog.get("name"), version=prog.get("version")),
                            against=scx.against_daily(d, pc["recs"]), market=scx.market_type(pc["recs"]),
                            weather=scx.weather_line(self.weather, coin))
                test_cands.append(base)
                continue
            if s.get("confirm_5m"):
                self.pending.append(dict(base, after_ms=b, coin=coin, twin=self.twin_5m(base, now_ms)))
                log(f"{coin} {tf} {s['id']}: trigger - waiting for the 5m confirmation")
                continue
            out.append(self._finish(base, now_ms))
        out = self.merge_same(out)
        covered = self.covered(coin, out, now_ms)
        test_cands = [c for c in test_cands if not self._covered_test(c, covered, out)]
        recent = [a for a in self.state["alerts"].values() if a.get("coin") == coin] + \
            [p for p in self.pending if p.get("coin") == coin and not p.get("verdict_only")]
        for a in scx.merge(test_cands):             # the Signal Center: merged, then the 5m candle confirms
            a["agree"] = scx.agreement(a, recent, now_ms, self.SC, others=test_cands + out)
            if scx.needs_5m(a["tf"], self.SC):      # 30m and faster: a 5m candle confirms first
                self.state["sent"][a["key"]] = now_ms          # reserved: no duplicate while it waits
                self.pending.append(dict(a, after_ms=b, reserved_ms=now_ms, twin=self.twin_5m(a, now_ms)))
                log(f"{coin} {a['tf']} {a['strategy']}: TEST trigger - waiting for the 5m confirmation")
                self.watch_note(a, now_ms)
            else:                                    # 4H / 1H (2026-10-15): at the candle close, as backtested
                f = self._finish(a, now_ms)
                out.append(f)
                if self.SC["confirm_5m"] and a["tf"] in (self.S5.get("compare_tfs") or []) and not a.get("limit_bars"):
                    # the side-by-side record goes on: what the 5m check WOULD have said, never sent
                    self.pending.append(dict(f, after_ms=b, verdict_only=True, twin=self.twin_5m(f, now_ms)))
        return out

    # ---- 🧭 structure card (2026-10-11): information only, never changes an alert ----
    def keep_structure(self, coin, pc, now_ms):
        """Remember the coin's newest 4H structure (engine/structure.py) after each prepare. Never raises."""
        if not self.ST.get("enabled", True):
            return
        try:
            tf = self.ST["tf"]
            fr, res = pc["frames"].get(tf), (pc.get("smc") or {}).get(tf)
            if fr is None or res is None:
                return
            snap = stc.snapshot(res, fr["df"], fr["feats"]["atr"].to_numpy())
            if snap is None:
                return
            last = [f["df"] for f in pc["frames"].values() if f is not None and len(f["df"])]
            newest = max(last, key=lambda df: int(df["close_time"].iloc[-1])) if last else fr["df"]
            self.struct[coin] = dict(snap=snap, price=float(newest["close"].iloc[-1]),
                                     price_ms=int(newest["close_time"].iloc[-1]) + 1, ms=now_ms)
        except Exception as e:                       # the card is a convenience: alerts never wait for it
            log(f"{coin}: structure card not built ({e})")

    def structure_card(self, coin, d, entry, R, tps):
        """The card of one alert (or None): 3 lines under the plan + its location tag."""
        k = self.struct.get(coin)
        if not k or not self.ST.get("enabled", True):
            return None
        try:
            return stc.card(k["snap"], entry, d, R=R, tp1=tps[0] if tps else None, s=self.ST)
        except Exception as e:
            log(f"{coin}: structure card not built ({e})")
            return None

    def structure_text(self, arg, now_ms):
        """/structure [COIN]: one coin's 4H picture, or one line per watched coin."""
        if not self.ST.get("enabled", True):
            return "🧭 The structure card is switched off in config.yaml (structure: enabled: false)."
        coin = (arg or "").strip().upper().replace("-USDT-SWAP", "").replace("USDT", "")
        if not self.struct:
            return "🧭 No structure yet - it is read at the next market check (within 15 minutes). Try again soon."
        if coin:
            k = self.struct.get(coin)
            if not k:
                return f"🧭 I don't watch {html.escape(coin)}. Coins: " + ", ".join(sorted(self.struct))
            out = stc.overview(k["snap"], k["price"], coin, self.ST)
            return "\n".join(out + [f"Price from the {lv.bj(k['price_ms'])} close."])
        names = {"demand": "at a demand zone", "supply": "at a supply zone", "discount": "lower part",
                 "premium": "upper part", "middle": "middle", "above": "above the range", "below": "below the range",
                 "unknown": "no range yet"}
        lines = ["🧭 <b>4H structure</b> (last 4H close)"]
        for c in self.coins:
            k = self.struct.get(c)
            if not k:
                continue
            loc, _, pos = stc.place(k["snap"], k["price"], self.ST)
            tr = k["snap"].get("trend")
            lines.append(f"{c}: {'UP' if tr == 1 else 'DOWN' if tr == -1 else 'no trend'} · {names[loc]}"
                         + ("" if pos is None or not 0 <= pos <= 1 else f" ({pos * 100:.0f}%)"))
        lines.append("/structure BTC for one coin's levels. Information only.")
        return "\n".join(lines)

    def merge_same(self, alerts):
        """2026-10-11: PAPER / LIVE alerts of one pass for the same coin, direction and label are ONE trade (e.g. the
        three Donchian 4H versions in PAPER fire together) -> one message: the version meeting the minimum TP1 reward with the best
        backtest first, the others listed in 'same'. Each version keeps its own cooldown; GitHub's paper record
        still counts every version separately."""
        groups, rest = {}, []
        for a in alerts:
            if a["label"] in ("PAPER", "LIVE"):
                groups.setdefault((a["label"], a["coin"], a["d"]), []).append(a)
            else:
                rest.append(a)
        out = []
        for g in groups.values():
            # A blocked variant cannot lead or endorse a clear one. Keep an all-blocked
            # group together so deliver() can still explain the block without buttons.
            if len(g) > 1 and g[0]["label"] == "LIVE":
                g = [a for a in g if not self._path_blocked(a)] or g

            def rank(a):
                tp1_ok = bool(a["tps"]) and rk.meets_min_tp1_r(
                    a["d"], a["entry"], a["tps"][0], a["R"], self.RK["min_tp1_r"])
                return (not tp1_ok, -self.cell_avg.get(f"{a['strategy']}@{a['version']}|{a['tf']}", 0.0))
            g = sorted(g, key=rank)
            best = dict(g[0], same=[f"{a['strategy']} v{a['version']} {a['tf']}" for a in g[1:]])
            if len(g) > 1:
                log(f"ALERT {best['label']} {best['coin']}: {len(g)} versions of one setup merged into one message "
                    f"({best['strategy']} {best['tf']} first)")
            out.append(best)
        return rest + out

    def covered(self, coin, out, now_ms):
        """Directions on this coin a PAPER / LIVE alert already covers: this pass, waiting for its 5m candle, or
        sent within the TEST cooldown. {d: the covering alert or None}."""
        cut = now_ms - int(self.SC["cooldown_minutes"]) * 60_000
        cov = {}
        for a in list(self.state["alerts"].values()) + list(self.pending):
            if a.get("coin") == coin and a.get("label") in ("PAPER", "LIVE") and \
                    int(a.get("sent_ms") or a.get("after_ms") or now_ms) >= cut:
                cov.setdefault(int(a["d"]), None)
        for a in out:
            if a["label"] in ("PAPER", "LIVE"):
                cov[int(a["d"])] = a
        return cov

    def _covered_test(self, c, covered, out):
        """A TEST setup in the direction of a PAPER / LIVE alert is the same trade: no second message (GitHub still
        records the TEST setup); it is named in this pass's PAPER / LIVE message."""
        if int(c["d"]) not in covered:
            return False
        a = covered[int(c["d"])]
        if a is not None:
            a.setdefault("test_agrees", []).append(f"{c['strategy']} {c['tf']}")
        log(f"{c['coin']} {c['tf']} {c['strategy']}: TEST setup not sent - a PAPER / LIVE alert covers this trade")
        return True

    def pb_coin_problem(self, coin, now_ms):
        """Playbook 2.5 / 5.4 on the exchange the operator trades: the coin must be on the playbook's coin list (24h
        volume, spread) and the spread right now at most 2x the normal maximum. None = fine; unknown data = fine."""
        if now_ms - getattr(self, "_pb_stats_ms", 0) > 5 * 60_000:
            self._pb_stats, self._pb_stats_ms = sc.okx_swap_stats(), now_ms
        sec = self.cfg.get("playbook") or {}
        coins = spb.coin_list(sec, self._pb_stats)
        if coins is not None and coin not in coins:
            return f"not on the playbook's coin list now ({', '.join(coins)})"
        sp = (self._pb_stats.get(coin) or (None, None))[1]
        if sp is not None and sp > 2 * float(sec.get("max_spread_pct", 0.02)):
            return f"spread {sp:.3f}% is above 2x normal"
        return None

    @staticmethod
    def _col(fr, name, t):
        f = fr.get("feats")
        return bool(f is not None and name in f and f[name].iloc[t] == 1)

    @staticmethod
    def _inval(s, d, cols, t):
        iv = (s.get("manage") or {}).get("invalidate")
        if not iv:
            return None
        v = float(cols[iv["long" if d == 1 else "short"]][t])
        return v if np.isfinite(v) else None

    @staticmethod
    def _chan_line(s, d, df):
        """Strategy 13: the trend exit line at the signal (the lowest low - shorts: highest high - of the newest n
        candles), shown in the alert; None for other cards."""
        n = fl.channel_exit(s, d)
        if not n or len(df) < n:
            return None
        v = float(df["low"].iloc[-n:].min() if d == 1 else df["high"].iloc[-n:].max())
        return v if np.isfinite(v) else None

    def _be_frac(self, d, limit):
        """Breakeven + fees: the entry fee (maker for a limit) and a market exit, as a fraction of the entry."""
        k = sc.trade_costs(self.cfg, d)
        return (k["maker"] if limit else k["taker"]) + k["taker"] + k["slip"]

    def confirmations(self, coin, pc, now_ms):
        out, keep = [], []
        m5 = sc.m5_arrays(pc["frames"])
        for p in self.pending:
            if p["coin"] != coin:
                keep.append(p)
                continue
            if m5 is None:
                if now_ms - p["after_ms"] < 2 * sc.TF_MS["1h"]:      # no 5m data: give up after 2 hours
                    keep.append(p)
                else:
                    self.twin_mark(p, "no 5m data")
                continue
            res = c5m.check(m5, p["after_ms"], p["d"], p["entry"], p["entry"] - p["d"] * p["R"], self.S5)
            if res["state"] == c5m.AWAITING:
                keep.append(p)
            elif p.get("verdict_only"):                # the alert already went out at the 4H / 1H close
                self.twin_mark(p, "passed" if res["state"] == c5m.CONFIRMED else "rejected")
            elif res["state"] == c5m.CONFIRMED:
                self.twin_mark(p, "passed")
                j = res["idx"]
                a = dict(p, entry=float(m5["close"][j]), close_ms=int(m5["close_time"][j]),
                         confirm=f"CONFIRMED on the {lv.bj(int(m5['close_time'][j]) + 1)} 5m bar close"
                         + (f" ({', '.join(res['smc'])})" if res["smc"] else ""))
                a["tps"] = [a["entry"] + (tp - p["entry"]) for tp in p["tps"]]   # same distances from the 5m entry
                a["structure"] = self.structure_card(coin, a["d"], a["entry"], a["R"], a["tps"]) or p.get("structure")
                out.append(self._finish(a, now_ms))
            else:
                self.twin_mark(p, "rejected")
                log(f"{coin} {p['tf']} {p['strategy']}: 5m {res['state']} - {res['why']}")
                if p.get("reserved_ms") is not None and self.state["sent"].get(p["key"]) == p["reserved_ms"]:
                    self.state["sent"].pop(p["key"])            # a TEST setup that failed may alert again
        self.pending = keep
        return out

    # ---- the 4H side-by-side record (operator 2026-10-13: "test 4H without 5m check") ----
    def twin_5m(self, p, now_ms):
        """A silent twin of a setup that waits for its 5m candle: the same plan entered at the signal candle's close
        (no 5m check), followed like every alert's plan and written to the journal as "plan no5m <passed | rejected>"
        once it ends. Only for the timeframes in confirm_5m.compare_tfs (default 4H). Never sends anything and never
        changes the alert. Returns the twin's id or None."""
        if p.get("tf") not in (self.S5.get("compare_tfs") or []):
            return None
        self.state["next_id"] = int(self.state["next_id"]) + 1
        sid = f"n5{int(now_ms) // 1000:x}{self.state['next_id'] % 1000:03d}"
        a = {k: p.get(k) for k in ("label", "coin", "inst", "d", "tf", "strategy", "version", "entry", "R", "tps",
                                   "split", "max_hold", "close_ms", "limit_bars", "manage", "inval", "be_frac", "chan_n")}
        t = fl.open_trade(a, sid, int(p["close_ms"]) + 1, self.cfg.get("trade_plan"))
        t.update(no5m=True, five_min=None)
        self.state["shadow"][sid] = t
        return sid

    def twin_mark(self, p, verdict):
        """What the 5m check decided for the twin's setup: passed / rejected / no 5m data."""
        t = self.state["shadow"].get(p.get("twin") or "")
        if t is not None:
            t["five_min"] = verdict

    def _finish(self, a, now_ms):
        RK = self.RK
        stop = a["entry"] - a["d"] * a["R"]
        warn = []
        pbook = a.get("gate") == "playbook"          # step 3: the operator's playbook rules for its PB-* strategies
        PB = rk.pb_settings(self.cfg.get("playbook"))
        mins = PB["blackout_minutes"] if pbook else RK["blackout_minutes"]
        ev = rk.blackout(now_ms, RK["events"], mins)
        if ev:
            warn.append(f"high-impact event within {mins} min ({ev[0][3]}) - the risk rules say NO live entry now")
        if self.calendar_problem:
            warn.append(f"event calendar unreadable: {self.calendar_problem}")
        if not pbook and a["tps"] and not rk.meets_min_tp1_r(
                a["d"], a["entry"], a["tps"][0], a["R"], RK["min_tp1_r"]):
            warn.append(f"reward to TP1 below {RK['min_tp1_r']:g}R")
        pct = float(self.cfg["account"]["risk_per_trade_pct"])
        notes = []
        gh = self._json("reports/risk_state.json") or {}          # GitHub's risk %: first live month, drawdown brake
        try:
            gp = float(gh["risk_pct"]) if gh.get("risk_pct") is not None else None
        except (TypeError, ValueError):
            gp = None
        if gp is not None and 0 < gp < pct:
            pct = gp
            warn.append(f"risk {gp:g}% - {gh.get('risk_note') or 'GitHub risk engine'}")
        if pbook:
            warn += self.pb_limits(now_ms, PB)
            fac, notes = self.pb_size(PB, a)
            pct *= fac
            a = dict(a, max_isolated_leverage=spb.max_isolated_leverage(a["entry"], a["R"], PB["liq_x"]))
        size = rk.size(float(self.cfg["account"]["size_usdt"]), pct, a["entry"], stop, float(RK["max_leverage"]))
        self.state["sent"][a["key"]] = now_ms
        return dict(a, size=size, risk_pct=pct, warnings=warn, size_note=notes, sent_ms=self.now_fn())

    def pb_journal(self, now_ms):
        """The operator's own trades (✅ Took it) today, from the buttons' record: (count, R today, losing streak,
        last loss ms, last result, last week's R)."""
        day = now_ms // 86_400_000 * 86_400_000
        res = sorted([r for r in self.state.get("results") or [] if r.get("label") != "TEST"],   # demo book: never
                     key=lambda r: int(r["ended_ms"]))                                          # in the limits
        took_today = sum(1 for a in self.state["alerts"].values() if a.get("choice") in ("took", "closed", "done")
                         and int(a["sent_ms"]) >= day and a.get("label") != "TEST")
        today = [r for r in res if int(r["ended_ms"]) >= day and r.get("r") is not None]
        streak, last = 0, None
        for r in today:
            streak, last = (streak + 1, int(r["ended_ms"])) if r["r"] < 0 else (0, last)
        wk = dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc)
        w1 = int((wk - dt.timedelta(days=wk.weekday())).replace(hour=0, minute=0, second=0, microsecond=0).timestamp() * 1000)
        last_week = sum(r["r"] for r in res if r.get("r") is not None and w1 - 7 * 86_400_000 <= int(r["ended_ms"]) < w1)
        known = [r for r in res if r.get("r") is not None]
        return took_today, sum(r["r"] for r in today), streak, last, (known[-1]["r"] if known else None), last_week

    def pb_limits(self, now_ms, PB):
        n, day_r, streak, last, _, _ = self.pb_journal(now_ms)
        out = []
        if day_r <= PB["day_limit_r"]:
            out.append(f"playbook: your trades today are {day_r:+.1f}R - daily loss limit, stop for the day")
        if n >= PB["max_trades_day"]:
            out.append(f"playbook: {n} trades taken today - the maximum is {PB['max_trades_day']}")
        if streak >= PB["stop_after_losses"]:
            out.append(f"playbook: {streak} losses in a row - stop for the day")
        elif streak >= PB["pause_after_losses"] and last and now_ms - last < PB["pause_minutes"] * 60_000:
            out.append(f"playbook: {streak} losses in a row - {PB['pause_minutes']}-minute break")
        return out

    def pb_size(self, PB, a):
        _, _, _, _, last_r, last_week = self.pb_journal(self.now_fn())
        why = []
        if a.get("pb_late"):
            why.append("late US / weekend: half size (playbook 2.3)")
        if a.get("pb_half"):
            why.append("counter-trend sweep: half size (playbook 5.2)")
        if a.get("pb_grade"):
            why.append(f"{a['pb_grade']}: half size")
        if last_r is not None and last_r >= PB["big_win_r"]:
            why.append(f"after a win of {PB['big_win_r']:g}R or more: half size (playbook 11)")
        if last_week <= PB["week_limit_r"]:
            why.append(f"last week {last_week:+.1f}R: half size this week (playbook 6.1)")
        return (0.5 if why else 1.0), why

    # ---- ⚡ the shock alarm (2026-10-10): every minute, between the 5m passes - information only ----
    def shock_ok(self):
        return bool(self.SH["enabled"] and hasattr(self.feed, "minutes"))

    def _h1(self, coin, now_ms):
        """The closed 1H candles of a coin as arrays (refreshed when the newest is more than an hour old)."""
        fr = self.frames.get((coin, "1h"))
        if fr is None or not len(fr) or int(fr["open_time"].iloc[-1]) + 2 * shk.H + 3 * shk.M <= now_ms:
            fr = self.update(coin, "1h", now_ms)
        fr = fr[fr["open_time"] + shk.H <= now_ms]
        return {k: fr[k].to_numpy() for k in ("open_time", "high", "low", "close")}

    def shock_minute(self, now_ms):
        """Run the shock check once, then schedule the next one (minute boundary + check_delay_s). Never raises."""
        self.next_shock_ms = (now_ms // shk.M + 1) * shk.M + int(self.SH["check_delay_s"]) * 1000
        t0 = time.time()
        try:
            self.shock_check(now_ms)
            took = time.time() - t0
            if took > 45 and not getattr(self, "_shock_slow", False):
                log(f"shock check took {took:.0f} s (OKX slow?) - commands still get a turn between checks")
            self._shock_slow = took > 45
            if self._shock_err:
                log("shock check works again")
            self._shock_err = None
        except Exception as e:
            note = f"{type(e).__name__}: {str(e)[:120]}"
            if note != self._shock_err:
                log(f"shock check failed: {note}")
            self._shock_err = note

    def shock_check(self, now_ms):
        """⚡ One minute: measure every coin on its closed 1-minute candles, send the new shocks (one note for all
        coins), then write the 4-hour outcomes that are due. Returns the new shocks."""
        S, W = self.SH, int(self.SH["window_min"])
        found, others = {}, {}
        for coin in self.coins:
            try:
                m1 = self.feed.minutes(coin, W + int(S["vol_base_min"]) + 30)
            except Exception as e:
                log(f"shock {coin}: download failed: {e}")
                continue
            n = len(m1["close"])
            if n <= W or int(m1["open_time"][-1]) + shk.M < now_ms - 3 * shk.M:     # too few or stale candles
                continue
            start = int(m1["open_time"][n - W])
            key = (coin, start // shk.H)
            if key not in self._h1_ctx:
                self._h1_ctx = {k: v for k, v in self._h1_ctx.items() if k[1] >= start // shk.H - 1}
                self._h1_ctx[key] = shk.context(self._h1(coin, now_ms), start, int(S["atr_n"]))
            f = shk.measure(m1, n, self._h1_ctx[key], S)
            if f is None:
                continue
            (found if f["triggers"] else others)[coin] = f
        new = shk.decide(found, self.state, now_ms, S)
        hit = {s["coin"] for s in new}
        others = {c: f["move_pct"] for c, f in {**others, **found}.items() if c not in hit}
        if new:
            self.shock_send(new, others, now_ms)
        self.shock_outcomes(now_ms)
        return new

    def shock_send(self, new, others, now_ms):
        why = None
        if not self.state.get("shock_on", True):
            why = "off"
        elif self.paused(now_ms):
            why = "paused"
        else:
            why = shk.hold(new, self.state, now_ms, self.SH)
        what = "SHOCK " + ", ".join(f"{s['coin']} {s['move_pct']:+.1f}% ({'+'.join(s['triggers'])})" for s in new)
        if why is None:
            trades = [(t["coin"], int(t["d"]), t.get("label")) for t in self.state["trades"].values()]
            ok, err, _ = self.say(shk.text(new, others, trades, now_ms))
            shk.sent(new, self.state, now_ms)
            log(what + (": sent" if ok else f": NOT sent ({err})"))
        else:
            log(what + f": not sent ({why}) - logged for the weekly review")
        for s in new:
            self.state["shock_pending"].append(dict({k: s.get(k) for k in ("ms", "coin", "d", "triggers", "move_pct",
                                                                           "move_atr", "vol_x", "level", "price")},
                                                    sent="sent" if why is None else why))
        self._save_state()

    def shock_outcomes(self, now_ms):
        """Shocks 4 hours old: what price did after 1h / 4h and whether a strategy alert followed -> journal/
        shocks.csv (synced to GitHub for the Sunday review). A shock more than 3 days old is written without them."""
        hours = int(self.SH["outcome_hours"])
        due = [p for p in self.state["shock_pending"] if int(p["ms"]) + hours * shk.H + 6 * shk.M <= now_ms]
        if not due:
            return 0
        alerts = [(a["sent_ms"], a["coin"], a["d"]) for a in self.state["alerts"].values()]
        written = 0
        for p in due:
            res = None
            try:
                n = int((now_ms - int(p["ms"])) // tfm.TF_MS["5m"]) + 3
                fr = self.feed.candles(p["coin"], "5m", n, recent_only=n <= 300)
                res = shk.outcome({k: fr[k].to_numpy() for k in ("open_time", "high", "low", "close")}, int(p["ms"]),
                                  int(p["d"]), float(p["price"]), hours)
            except Exception as e:
                log(f"shock outcome {p['coin']}: download failed: {e}")
            if res is None and now_ms - int(p["ms"]) < 3 * 86_400_000:
                continue                                            # try again at the next minute
            try:
                os.makedirs(os.path.dirname(SHOCKS), exist_ok=True)
                new_file = not os.path.exists(SHOCKS)
                with open(SHOCKS, "a", newline="", encoding="utf-8") as f:
                    w = csv.writer(f)
                    if new_file:
                        w.writerow(shk.COLS)
                    w.writerow(shk.row(p, res, alerts))
            except OSError as e:
                log(f"shock log not written: {e}")
                return written
            self.state["shock_pending"].remove(p)
            written += 1
        if written:
            self._save_state()
        return written

    def shock_status(self, now_ms):
        S = self.SH
        if not self.shock_ok():
            return "⚡ The shock alarm is switched off in config.yaml (shock_alarm: enabled)."
        on = self.state.get("shock_on", True)
        return (f"⚡ Shock alarm is <b>{'ON' if on else 'OFF'}</b>. "
                + (f"Every minute it checks {', '.join(self.coins)} and sends a note when one moves more than "
                   f"{S['move_atr']}x its normal 1-hour range in {S['window_min']} minutes, trades {S['vol_x']:g}x the "
                   f"normal volume with a real move, or breaks yesterday's high / low. Information only, never a trade "
                   f"signal. One note per coin in {S['cooldown_min']} minutes, at most {S['max_per_day']} a day "
                   f"({shk.sent_today(self.state['shock_sent'], now_ms)} sent today); held by /pause. "
                   "/shock off to stop them." if on else "/shock on to switch it on (shocks are still logged for the "
                   "weekly review)."))

    def sync_shocks(self, now_ms):
        """Upload journal/shocks.csv to the branch `journal` when it changed (with the journal-sync token)."""
        ok, note = self.ssync.push(now_ms)
        if note not in ("off", "unchanged") and not ok and note != getattr(self, "_ssync_err", None):
            log(f"shock log sync failed: {note}")
        self._ssync_err = None if ok else note
        return ok, note

    # ---- forever ----
    POLL_WARN_MS = 15 * 60_000            # Telegram commands failing this long -> one ⚠️ note in Telegram

    def commands_health(self, now_ms):
        """For the GitHub heartbeat (2026-11-18): when Telegram commands were last read, or why they fail."""
        if not self.commands_on():
            return "off"
        if getattr(self, "_poll_err", None):
            return f"failing: {str(self._poll_err)[:120]}"
        last = getattr(self, "last_poll_ms", None)
        return f"read {round((now_ms - last) / 60_000)} min ago" if last else "not read yet"

    def beat(self, now_ms):
        """The hourly "I am running" note for GitHub (Heartbeat). Never raises; a failure is logged once."""
        lt = self.last_tick
        info = dict(maintenance_version=1, started_utc=dt.datetime.fromtimestamp(self.started_ms / 1000, dt.timezone.utc)
                    .strftime("%Y-%m-%d %H:%M"), feed=self.feed.name, coins=list(self.coins),
                    last_check_utc=dt.datetime.fromtimestamp(lt[0] / 1000, dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
                    if lt else None, last_check_ok=bool(lt[1]) if lt else None, fails=self.fails,
                    watching={lab: sum(1 for _, _, x in self.watch if x == lab) for lab in ("LIVE", "PAPER", "TEST")},
                    paused=bool(self.paused(now_ms)),
                    tests_on=bool(self.state.get("tests_on", True)), code_old=bool(self.code_old),
                    shock_on=bool(self.shock_ok() and self.state.get("shock_on", True)),
                    commands=self.commands_health(now_ms))
        ok, note = self.hb.push(now_ms, info)
        if note in ("off", "not due"):
            return ok, note
        if ok and getattr(self, "_hb_err", None):
            log("GitHub heartbeat works again")
        elif not ok and note != getattr(self, "_hb_err", None):
            log(f"GitHub heartbeat failed: {note}")
        self._hb_err = None if ok else note
        return ok, note

    def heartbeat(self, now_ms):
        day = dt.datetime.fromtimestamp(now_ms / 1000, dt.timezone.utc)
        if day.strftime("%H:%M") < self.S["heartbeat_utc"] or self.state.get("heartbeat") == day.strftime("%Y-%m-%d"):
            return
        self.state["heartbeat"] = day.strftime("%Y-%m-%d")
        n = {lab: sum(1 for _, _, l in self.watch if l == lab) for lab in ("LIVE", "PAPER", "TEST")}
        telegram(f"✅ Live watcher running · {day:%Y-%m-%d}\nWatching {n['LIVE']} LIVE, {n['PAPER']} PAPER and "
                 f"{n['TEST']} TEST strategy timeframe(s) on {', '.join(self.coins)}."
                 + ("" if self.state.get("tests_on", True) else "\n🔵 TEST alerts are off (/tests on).")
                 + (f"\nFollowing {len(self.state['trades'])} trade(s) you took." if self.state["trades"] else "")
                 + ("\n⏸ New trade alerts are paused (/resume)." if self.paused(now_ms) else "")
                 + "\nSend /status any time.")
        self._save_state()

    def run(self):
        try:                                         # one watcher per computer: a second copy would double alerts
            self._lock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self._lock.bind(("127.0.0.1", 47613))
        except OSError:
            log("another live watcher is already running on this computer - this copy stops")
            sys.exit(3)
        for note in windows_guard():
            log(note)
        self.refresh_repo()                          # start from GitHub's newest decisions (a ZIP may be days old)
        ok, err = telegram(f"▶️ Live watcher started on {self.feed.name}. Watching {len(self.watch)} strategy "
                           f"timeframe(s) on {', '.join(self.coins)}. Send /help for the commands.") \
            if self.send else (True, "")
        if not ok:
            log(f"Telegram not working: {err}")
        while True:
            now = self.now_fn()
            self.wait_until(lv.boundary(now) + sc.TF_MS["5m"] + int(self.S["poll_delay_s"]) * 1000)
            try:
                if self.now_fn() - self.reloaded_ms >= int(self.S["refresh_minutes"]) * 60_000:
                    self.refresh_repo()
                self.tick()
                self.sync_shocks(self.now_fn())
                self.last_tick = (self.now_fn(), True, "")
                self.beat(self.now_fn())
                for note in self.kick.check(self.now_fn()):              # 2026-10-26: GitHub's schedule ran late
                    log(note)
                self.heartbeat(self.now_fn())
                try:                                                     # 2026-11-03: morning report, trend notes
                    self.candle_notes(self.now_fn())
                except Exception as e:                                   # noqa: BLE001 - never stops a pass
                    log(f"candle notes: {type(e).__name__}: {str(e)[:100]}")
                if self.fails >= int(self.S["error_alert_after"]):
                    telegram("✅ Live watcher recovered.")
                self.fails = 0
            except Exception as e:
                self.fails += 1
                self.last_tick = (self.now_fn(), False, f"{type(e).__name__}: {str(e)[:100]}")
                log(f"pass failed ({self.fails}): {e}\n{traceback.format_exc()}")
                if self.fails == int(self.S["error_alert_after"]):
                    telegram(f"⚠️ Live watcher: {self.fails} passes failed in a row - no alerts until it recovers.\n"
                             f"{type(e).__name__}: {str(e)[:300]}")


# ---------------------------------------------------------------- the Signal Center's safety replay (PR 2, Idea C)
REPLAY_TFS = ["1w", "1d", "4h", "1h", "30m", "15m", "5m"]


def replay(w, days=14, now_ms=None, coins=None, log_fn=print):
    """Replay the last `days` days on real candles with the live rules of the 🔵 TEST alerts: the TEST list, the
    strategy rules, plan_trade, the market-type filter, merging per coin + direction + strategy, the TEST cooldown,
    the 5m confirmation and the daily cap - then follow each alert to its plan result on the 5m candles (stop / TPs /
    time stop; the V4 trail is not replayed). w: a Watcher (feed, cards, TEST list, settings). Returns dict(alerts,
    days, dropped, summary)."""
    now_ms = int(now_ms or w.now_fn())
    start = now_ms - int(days) * 86_400_000
    coins = coins or w.coins
    tests = [(s, tf) for s, tf, lab in w.watch if lab == "TEST"]
    cands = []
    with_tests = [c for c in coins if any(c in (w.tests.get(f"{sspec.key(s)}|{tf}") or {}) for s, tf in tests)]
    # 2026-10-13 fix: every coin gets BTC's closes (btc_ret) and the market-wide break counts (mkt_up / mkt_dn) as in
    # the live watcher - the replay used to give them to BTC only, so cards using them never fired on the others
    extra = [c for c in dict.fromkeys(["BTC"] + list(w.coins) + list(sc.breadth_coins(w.cfg))) if c not in with_tests]
    for coin in with_tests + extra:
        tfs = REPLAY_TFS if coin in with_tests or coin == "BTC" else [t for t in REPLAY_TFS if t in sc.MARKET_TFS]
        for tf in tfs:                               # enough candles: the replay window + the indicators' warm-up
            n = int((now_ms - start) // sc.TF_MS[tf]) + 600
            try:
                w.frames[(coin, tf)] = w.feed.candles(coin, tf, n if tf not in ("1w", "1d") else 600)
            except Exception as e:
                log_fn(f"{coin} {tf}: download failed: {e}")
    allD, allQ = {}, {}
    for coin in dict.fromkeys(with_tests + extra):
        _, d_, q_ = w.coin_data(coin, now_ms)
        allD.update(d_)
        allQ.update(q_)
    quote = w.cfg["market"]["quote"]
    btc = sc.btc_frames(allD, quote, sc.TF_ORDER, sc.market_breadth(allD, quote, w.cfg, allQ))
    for coin in with_tests:
        sym, data, quality = w.coin_data(coin, now_ms)
        try:
            pc = sc.prepare_coin(sym, coin, data, quality, [t for t in sc.TF_ORDER if (sym, t) in data], w.cfg,
                                 None, btc)
        except Exception as e:
            log_fn(f"{coin}: prepare failed: {e}")
            continue
        m5 = sc.m5_arrays(pc["frames"])
        for s, tf in tests:
            stats = (w.tests.get(f"{sspec.key(s)}|{tf}") or {}).get(coin)
            fr = pc["frames"].get(tf)
            if stats is None or fr is None or m5 is None:
                continue
            L, S, _, _, cols = sc.strategy_signals(s, tf, fr, w.cfg)
            df = fr["df"]
            ct = df["close_time"].to_numpy()
            for t in np.flatnonzero((L | S) & (ct >= start) & (ct < now_ms)):
                d = 1 if L[t] else -1
                entry, atr = float(df["close"].iloc[t]), float(df["_atr"].iloc[t])
                plan = sc.plan_trade(s, t, d, entry, atr, cols, w.cfg)
                if plan is None:
                    continue
                reg_t = sc.regime_at(fr["reg"], tf, t)
                if rfit.blocked(w.regime_fit, f"{sspec.key(s)}|{tf}", reg_t):
                    continue
                R, tps, split = plan
                recs = {k: dict(label=v[0][t]) for k, v in fr["reg"].items()}
                prog = s.get("program") or {}
                cands.append(dict(label="TEST", coin=coin, d=d, tf=tf, strategy=s["id"], version=s["version"],
                                  entry=entry, R=float(R), tps=[float(x) for x in tps], split=split,
                                  max_hold=s.get("time_stop_bars"), test=stats, close_ms=int(ct[t]),
                                  program=dict(name=prog.get("name"), version=prog.get("version")),
                                  against=scx.against_daily(d, recs), m5=m5, key=None))
    # in time order, exactly as live: merged per close, cooldown, the 5m candle, the daily cap
    out, dropped, sent, reserved, waves = [], [], [], {}, {}
    for close_ms in sorted({c["close_ms"] for c in cands}):
        now_c = close_ms + 1
        batch = [c for c in cands if c["close_ms"] == close_ms]
        for c in batch:
            c["key"] = scx.group_key(c)
        batch = [c for c in batch if reserved.get(c["key"]) is None
                 or now_c - reserved[c["key"]] >= w.SC["cooldown_minutes"] * 60_000]
        for a in scx.merge(batch):
            a["agree"] = scx.agreement(a, out[-20:], now_c, w.SC, others=batch)
            m5 = a.pop("m5")
            o, h, l, c = (np.asarray(m5[k], dtype=float) for k in ("open", "high", "low", "close"))
            hold = int(a["max_hold"] or 0) * (sc.TF_MS[a["tf"]] // sc.TF_MS["5m"])

            def plan_result(j0, entry):                # the plan's result from 5m bar j0 on (None = still open)
                if j0 >= len(c):
                    return None
                tps = [x + entry - a["entry"] for x in a["tps"]]
                r = sc.simulate_trade(o, h, l, c, j0, a["d"], entry, a["R"], w.cfg, max(1, hold), 5 / 60, tps=tps,
                                      split=a["split"])
                return None if r is None else dict(r=round(float(r["r"]), 2), reason=r["reason"])
            res = c5m.check(m5, now_c, a["d"], a["entry"], a["entry"] - a["d"] * a["R"], w.S5) \
                if scx.needs_5m(a["tf"], w.SC) else dict(state=c5m.CONFIRMED, idx=c5m.first_bar(m5, now_c) - 1)
            if res["state"] != c5m.CONFIRMED:          # what it would have done without the 5m check (next 5m open)
                j0 = c5m.first_bar(m5, now_c)
                dropped.append(dict(a, why=f"5m {res['state']}: {res['why']}",
                                    without_5m=plan_result(j0, float(o[j0])) if j0 < len(o) else None))
                continue
            j = res["idx"]
            shift = float(m5["close"][j]) - a["entry"]
            a.update(entry=float(m5["close"][j]), tps=[x + shift for x in a["tps"]],
                     sent_ms=int(m5["close_time"][j]) + 1)
            if not scx.wave_filter([a], waves, a["sent_ms"], w.SC)[0]:
                reserved[a["key"]] = now_c                # as live: _finish already marked it sent (the cooldown)
                dropped.append(dict(a, why="wave maximum reached"))
                continue
            if scx.sent_today(sent, a["sent_ms"]) >= w.SC["max_per_day"]:
                dropped.append(dict(a, why="daily maximum reached"))
                continue
            reserved[a["key"]] = now_c
            sent.append(a["sent_ms"])
            a["result"] = plan_result(j + 1, a["entry"])
            out.append(a)
    for a in dropped:
        a.pop("m5", None)
    done = [a["result"]["r"] for a in out if a.get("result")]
    unc = [a["without_5m"]["r"] for a in dropped if a.get("without_5m")]
    days_seen = {scx.bj_day(a["sent_ms"]) for a in out}
    summary = dict(alerts=len(out), finished=len(done), open=len(out) - len(done),
                   won=sum(1 for r in done if r > 0), total_r=round(sum(done), 2),
                   max_day=max([scx.sent_today([x["sent_ms"] for x in out], a["sent_ms"]) for a in out] or [0]),
                   days_with_alerts=len(days_seen), not_confirmed=sum(1 for a in dropped if a["why"].startswith("5m")),
                   capped=sum(1 for a in dropped if a["why"] == "daily maximum reached"),
                   waved=sum(1 for a in dropped if a["why"] == "wave maximum reached"),
                   unconfirmed_finished=len(unc), unconfirmed_won=sum(1 for r in unc if r > 0),
                   unconfirmed_total_r=round(sum(unc), 2))
    return dict(alerts=out, dropped=dropped, days=days, summary=summary)


def replay_text(rep):
    s = rep["summary"]
    lines = [f"Replay of the last {rep['days']} days with the 🔵 TEST alert rules (real OKX candles):",
             f"  {s['alerts']} alert(s) on {s['days_with_alerts']} day(s), at most {s['max_day']} in one Beijing day; "
             f"{s['not_confirmed']} setup(s) not confirmed by a 5m candle, {s['capped']} over the daily maximum, "
             f"{s.get('waved', 0)} over the wave maximum",
             f"  plan results: {s['finished']} finished ({s['won']} won, total {s['total_r']:+.2f}R after fees), "
             f"{s['open']} still open",
             f"  the setups the 5m check removed, if entered anyway: {s['unconfirmed_finished']} finished "
             f"({s['unconfirmed_won']} won, total {s['unconfirmed_total_r']:+.2f}R after fees)", ""]
    for a in rep["alerts"]:
        when = dt.datetime.fromtimestamp(a["sent_ms"] / 1000, scx.BJ).strftime("%m-%d %H:%M")
        res = a.get("result")
        lines.append(f"  {when} BJ  {'LONG ' if a['d'] == 1 else 'SHORT'} {a['coin']:<5} {a['tf']:<4} "
                     f"{a['strategy']:<24} " + (f"{res['r']:+.2f}R ({res['reason']})" if res else "open")
                     + (" ⭐" if a.get("agree") else "") + (" ⚠️ vs 1D" if a.get("against") else ""))
    return "\n".join(lines)


def shock_replay(feed, coins, S, days=14, now_ms=None, log_fn=print):
    """⚡ The shock alarm's check before trusting it: the last `days` days replayed minute by minute on real OKX
    1-minute candles with the live rules (the checks, the cooldown, the daily cap; nothing is sent). Each shock gets its
    1h / 4h outcome. Returns dict(shocks, days, summary)."""
    now_ms = int(now_ms or time.time() * 1000)
    start = now_ms - int(days) * 86_400_000
    W, base = int(S["window_min"]), int(S["vol_base_min"])
    data = {}
    for coin in coins:
        try:
            m1 = feed.minutes(coin, int(days) * 1440 + base + W + 60)
            h1 = feed.candles(coin, "1h", int(days) * 24 + 72)
        except Exception as e:
            log_fn(f"{coin}: download failed: {e}")
            continue
        data[coin] = (m1, {k: h1[k].to_numpy() for k in ("open_time", "high", "low", "close")})
        log_fn(f"{coin}: {len(m1['close'])} one-minute candles")
    st = dict(shock_last={}, shock_swept={}, shock_sent=[])
    out, ctx = [], {}
    for t in range(start // shk.M * shk.M, now_ms - shk.M, shk.M):
        found = {}
        for coin, (m1, h1) in data.items():
            i = int(np.searchsorted(m1["open_time"], t - shk.M, side="right"))   # candles closed by t
            if i <= W:
                continue
            s0 = int(m1["open_time"][i - W])
            key = (coin, s0 // shk.H)
            if key not in ctx:
                ctx[key] = shk.context(h1, s0, int(S["atr_n"]))
            f = shk.measure(m1, i, ctx[key], S)
            if f and f["triggers"]:
                found[coin] = f
        new = shk.decide(found, st, t, S)
        why = shk.hold(new, st, t, S) if new else None
        if new and why is None:
            shk.sent(new, st, t)
        for s in new:
            m1 = data[s["coin"]][0]
            res = shk.outcome(m1, int(s["ms"]), s["d"], s["price"], int(S["outcome_hours"]), bar_ms=shk.M)
            out.append(dict(s, sent=why or "sent", result=res, note_ms=t))
    days_n = {}
    for t in sorted({s["note_ms"] for s in out if s["sent"] == "sent"}):                # notes, not coins
        d = dt.datetime.fromtimestamp(t / 1000, scx.BJ).strftime("%m-%d")
        days_n[d] = days_n.get(d, 0) + 1
    done = [s for s in out if s["result"]]
    kinds = {}
    for s in out:
        for k in s["triggers"]:
            kinds[k] = kinds.get(k, 0) + 1
    summary = dict(shocks=len(out), sent=sum(days_n.values()), coins_sent=sum(1 for s in out if s["sent"] == "sent"),
                   capped=sum(1 for s in out if s["sent"] == "daily cap"),
                   wave=sum(1 for s in out if s["sent"] == "same wave"), days_with=len(days_n),
                   max_day=max(days_n.values() or [0]), per_day=round(sum(days_n.values()) / max(1, days), 1),
                   kinds=kinds, finished=len(done), kept=sum(1 for s in done if s["result"]["after_4h"] > 0),
                   bigger=sum(1 for s in out if s.get("bigger")))
    return dict(shocks=out, days=days, summary=summary, per_day=days_n)


def shock_replay_text(rep):
    s = rep["summary"]
    lines = [f"⚡ Shock alarm replay of the last {rep['days']} days (real OKX 1-minute candles, nothing sent):",
             f"  {s['shocks']} shock(s): {s['sent']} note(s) would have been sent ({s['coins_sent']} coin lines), "
             f"{s['wave']} in the same wave as a note just sent, {s['capped']} over the daily cap",
             f"  {s['per_day']} note(s) a day on average, at most {s['max_day']} in one Beijing day",
             "  by kind: " + ", ".join(f"{shk.TRIGGER_NAMES.get(k, k)} {v}" for k, v in sorted(s["kinds"].items())),
             f"  4 hours later: {s['kept']} of {s['finished']} kept going in the shock's direction", ""]
    for x in rep["shocks"]:
        when = dt.datetime.fromtimestamp(x["ms"] / 1000, scx.BJ).strftime("%m-%d %H:%M")
        r = x["result"]
        lines.append(f"  {when} BJ  {x['coin']:<5} {'UP  ' if x['d'] == 1 else 'DOWN'} {x['move_pct']:+5.1f}% "
                     f"({abs(x['move_atr']):.1f}x 1H range) vol {x['vol_x'] or 0:.1f}x  "
                     f"{'+'.join(x['triggers']):<22}"
                     + (f" 1h {r['after_1h']:+.1f}% 4h {r['after_4h']:+.1f}%" if r else " (still running)")
                     + ("  bigger" if x.get("bigger") else "") + ("" if x["sent"] == "sent" else f"  [{x['sent']}]"))
    return "\n".join(lines)


def windows_guard():
    """On Windows: keep the computer awake while the watcher runs (sleep blocked; the screen may still turn off), and
    switch off QuickEdit in its window (a mouse click there would freeze the watcher until a key is pressed). Returns
    what it did; does nothing elsewhere and never stops the watcher."""
    if os.name != "nt":
        return []
    done = []
    try:
        import ctypes
        k = ctypes.windll.kernel32
        if k.SetThreadExecutionState(0x80000000 | 0x00000001):       # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
            done.append("sleep blocked while the watcher runs")
        h, mode = k.GetStdHandle(-10), ctypes.c_uint32()               # the window's keyboard / mouse input
        if k.GetConsoleMode(h, ctypes.byref(mode)):
            k.SetConsoleMode(h, (mode.value & ~0x0040) | 0x0080)      # QuickEdit off (extended flags on)
            done.append("QuickEdit off")
    except Exception as e:
        done.append(f"Windows guard failed: {e}")
    return done


def setup_telegram(path=SETTINGS_FILE, ask=input, wait_s=180):
    """Interactive: bot token -> check it -> the operator presses Start in the bot -> chat id found -> telegram.env
    written -> a test message. Used by windows\\1_setup.bat; works on any computer."""
    print("\nTELEGRAM SETUP\n1. In Telegram, open @BotFather, send /newbot, choose a name and a username ending in 'bot'.\n"
          "2. BotFather answers with a token like 123456789:AAH... - copy it.\n")
    token = ask("Paste the bot token here and press Enter: ").strip()
    try:
        me = requests.get(f"https://api.telegram.org/bot{token}/getMe", timeout=15).json()
    except (requests.RequestException, ValueError):
        me = {}
    if not me.get("ok"):
        print("\nThat token does not work (Telegram refused it). Copy it again from BotFather and run setup again.")
        return False
    user = me["result"].get("username")
    print(f"\nToken OK - your bot is @{user}.\n3. Now open https://t.me/{user} in Telegram and press START "
          "(or send it 'hi').\nWaiting for your message (up to 3 minutes)...")
    chat, end = None, time.time() + wait_s
    while chat is None and time.time() < end:
        try:
            ids = find_chat_ids(token)
        except SystemExit:
            ids = []
        chat = ids[-1][0] if ids else None
        if chat is None:
            time.sleep(3)
    if chat is None:
        print("\nNo message arrived. Press START in your bot, then run the setup again.")
        return False
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Telegram settings for the live watcher. Keep this file private.\n"
                f"TELEGRAM_BOT_TOKEN={token}\nTELEGRAM_CHAT_ID={chat}\n")
    ok, err = telegram("✅ Crypto Signal Agent: Telegram works. Live alerts will arrive here.", token, chat)
    print(f"\nSaved. Chat id {chat}. " + ("Test message sent - check Telegram." if ok else f"Test message NOT sent: {err}"))
    return ok


def setup_github(path=SETTINGS_FILE, ask=input, sync=None):
    """Check GitHub access without uploading any operator data."""
    print("\nOPTIONAL GITHUB SETUP - weekly review decisions, shocks, heartbeat and recovery.\n"
          "Personal alerts, decisions on individual trades, results and fills stay on this PC.\n"
          "1. Open https://github.com/settings/personal-access-tokens/new (signed in to GitHub).\n"
          "2. Name: crypto journal · Expiration: 1 year · Repository access: Only select repositories -> "
          f"{REPO}\n3. Permissions -> Repository permissions -> Contents: Read and write. For recovery, Actions: Read and write.\n"
          "4. Generate token, copy it (it starts with github_pat_).\n")
    token = ask("Paste the token here and press Enter: ").strip()
    if not token:
        print("No token - nothing changed.")
        return False
    old = os.environ.get("JOURNAL_GITHUB_TOKEN")
    os.environ["JOURNAL_GITHUB_TOKEN"] = token
    ok, note = (sync or JournalSync()).check()
    if not ok:
        if old is None:
            os.environ.pop("JOURNAL_GITHUB_TOKEN", None)
        else:
            os.environ["JOURNAL_GITHUB_TOKEN"] = old
        print(f"\nThe access check failed: {note}\nCheck the repository and the Contents: Read and write permission, "
              "then run this again. Nothing was saved.")
        return False
    try:
        with open(path, encoding="utf-8") as f:
            keep = [x for x in f.read().splitlines() if not x.strip().startswith("JOURNAL_GITHUB_TOKEN=")]
    except OSError:
        keep = []
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(keep + [f"JOURNAL_GITHUB_TOKEN={token}"]) + "\n")
    print(f"\nAccess checked ({note}). Write permissions are untested. Token saved in telegram.env "
          "(private, never uploaded).\nRestart the watcher (2_start_watcher.bat) so it uses it.")
    return True


def main():
    for stream in (sys.stdout, sys.stderr):           # Windows consoles: never crash on an emoji or a coin name
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    load_settings()
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--once", action="store_true", help="one pass at the newest candle close, then stop")
    ap.add_argument("--send", action="store_true", help="with --once: send the alerts to Telegram")
    ap.add_argument("--test-telegram", action="store_true", help="send one test message")
    ap.add_argument("--find-chat-id", action="store_true", help="show your Telegram chat id (message the bot first)")
    ap.add_argument("--setup-telegram", action="store_true", help="interactive Telegram setup (writes telegram.env)")
    ap.add_argument("--setup-github", action="store_true",
                    help="optional GitHub access for weekly decisions, shocks, heartbeat and recovery")
    ap.add_argument("--sync", action="store_true", help="download GitHub's newest decision files now (no git)")
    ap.add_argument("--status", action="store_true", help="show which strategies may alert, then stop")
    ap.add_argument("--offline", action="store_true", help="synthetic prices (code test, no internet)")
    ap.add_argument("--no-git", action="store_true", help="do not git pull every hour")
    ap.add_argument("--also", action="append", default=[], metavar="STATUS",
                    help="code test only: also watch strategies with this status (e.g. BACKTESTING), labelled CHECK")
    ap.add_argument("--replay", type=int, default=None, metavar="DAYS",
                    help="the Signal Center's safety check: replay the last DAYS days with the TEST alert rules")
    ap.add_argument("--shock-replay", type=int, default=None, metavar="DAYS",
                    help="the shock alarm's check: replay the last DAYS days minute by minute (sends nothing)")
    args = ap.parse_args()
    if args.setup_telegram:
        sys.exit(0 if setup_telegram() else 1)
    if args.setup_github:
        sys.exit(0 if setup_github() else 1)
    if args.sync:
        updated, problems = sync_files()
        print("updated: " + (", ".join(updated) or "nothing new") + ("" if not problems else "\nproblems: " + "; ".join(problems)))
        return
    if args.find_chat_id:
        ids = find_chat_ids()
        print("\n".join(f"chat id {i}  ({name})" for i, name in ids) if ids else
              "No messages yet: open your bot in Telegram, press Start / send it 'hi', then run this again.")
        return
    if args.test_telegram:
        ok, err = telegram("✅ Crypto Signal Agent: Telegram works. Live alerts will arrive here.")
        print("sent" if ok else f"NOT sent: {err}")
        sys.exit(0 if ok else 1)
    feed = SyntheticSwap() if args.offline else OKXSwap()
    w = Watcher(feed, send=args.send or not args.once, git=not (args.no_git or args.offline or args.once),
                also=args.also)
    if args.status:
        return
    if args.replay:
        print(replay_text(replay(w, args.replay)))
        return
    if args.shock_replay:
        print(shock_replay_text(shock_replay(feed, w.coins, w.SH, args.shock_replay)))
        return
    if args.once:
        now = w.now_fn()
        b = lv.boundary(now)
        alerts = w.tick(now)
        print(f"{len(alerts)} alert(s) at the {lv.bj(b - 1)} close")
        return
    w.run()


if __name__ == "__main__":
    main()
