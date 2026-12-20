"""Run the planted-lookahead test in its temporary, offline research directory."""
import datetime as dt
import sys
from types import SimpleNamespace
from unittest.mock import patch

import research
import scanner as sc

# Removing 500 of 6,000 five-minute bars cuts through December 1 at this time.
NOW = dt.datetime(2026, 12, 20, 7, 30, tzinfo=dt.timezone.utc)
original_namespace = sc.make_namespace


def planted_namespace(df, feats):
    ns = original_namespace(df, feats)
    ns["peek"] = df["close"].shift(-2)
    return ns


class ConsistentFeed(sc.Synthetic):
    def klines(self, symbol, tf, n):
        candles = super().klines(symbol, tf, n)
        if tf != "1d":
            return candles
        # The playbook uses daily fallback levels when a complete day of intraday bars is unavailable.
        # Use the same OHLC on both sides of the history cut, including the month open.
        bars = super().klines(symbol, "5m", self.intraday_bars)
        day = sc.TF_MS["1d"]
        groups = bars.groupby(bars.open_time // day * day)
        ohlc = groups.agg({"open": "first", "high": "max", "low": "min", "close": "last"})
        complete = ohlc[groups.size() == day // sc.TF_MS["5m"]]
        candles = candles.set_index("open_time")
        candles.update(complete)
        return candles.reset_index()


if __name__ == "__main__":
    import yaml
    if "--offline" not in sys.argv:
        raise SystemExit("This fixture requires --offline")
    with open("config.yaml") as f:
        cfg = yaml.safe_load(f)["research"]
    ConsistentFeed.intraday_bars = min(cfg["history_bars"]["5m"], cfg["offline_history_bars"])
    # Freeze the research date and the synthetic feed only. Elapsed timers still run.
    clock = SimpleNamespace(**vars(dt))
    with patch.object(research, "dt", clock), patch.object(clock, "datetime", wraps=dt.datetime) as date, \
            patch.object(sc, "time", wraps=sc.time) as feed_time:
        date.now.return_value = NOW
        feed_time.time.return_value = NOW.timestamp()
        sc.make_namespace = planted_namespace
        sc.Synthetic = ConsistentFeed
        research.main()
