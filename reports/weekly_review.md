# Weekly review · 2026-W51

Made 2026-12-16 23:11 UTC by the hourly scan (engine/weekly_review.py). Forward Test Program only. Weekly totals cover 🔵 TEST setups (the GitHub record, no 5m check) and 🟡 PAPER signals, closed, after fees unless it says before fees. Promotion to PAPER needs the operator's tap; LIVE still needs the full pass bar and the approval line.

## System check

- ✅ nightly research ran on 7 of the last 7 days (last 2026-12-16 08:26 UTC) · today's run started late
- ✅ hourly scan: last run 2026-12-16 23:11 UTC
- ✅ program rotation: 93 of 93 strategy / timeframe tests re-tested in the last 7 days
- ✅ live watcher: last heartbeat 2026-12-16 21:20 UTC (52 min ago)
- ✅ TEST setups closed this week (GitHub record): 16

## Totals

- **Your alerts** (setups that could reach your Telegram): 75 closed since the start, +0.39R a trade; this week 4 (-3.18R)
- Silent research records (strategies NOT sent to you, kept to check the research): 285 closed, +0.05R a trade; this week 15 (-0.54R)
- TEST: 345 closed setups since the start, +0.11R a trade; this week 16 (-0.54R) (both groups)
- PAPER: 15 closed signals, +0.24R a trade; this week 3 (-3.18R)

## Promote to 🟡 PAPER (your tap)

None this week (each needs 10+ closed live TEST setups, positive after fees, and a positive backtest on that coin).

## In paper
- P01-BREAKOUT-V2@1.0 30m on BTC
- P03-FIB-PULLBACK-V5@1.0 1h on SOL
- TRD-H4-BREAKOUT-S3@1.0 1h on BTC, ETH, XRP

## With vs without the 5m check (before fees)

- watcher alerts (5m-confirmed): 19 plan results, +0.93R a trade
- every TEST setup (GitHub, no 5m check - your alerts and the silent records): 345, +0.16R a trade
- the same setups side by side (live watcher twins, `confirm_5m.compare_tfs`):
  - 4h: every setup without the 5m check -1.00R over 2 · the ones the 5m check passed none yet · the ones it rejected -1.00R over 2 · alerts sent (5m entry) +0.72R over 61 (plan results, before fees)

## 📈 Scanner models and drift monitor

- LIVE · all history · 2 closed · +0.97R average · +1.95R net after modeled costs
- PAPER · all history · 175 closed · +0.32R average · +56.71R net after modeled costs
- VALIDATION · all history · 30 closed · +0.20R average · +6.05R net after modeled costs
- TEST · all history · 345 closed · +0.11R average · +39.49R net after modeled costs

Alert eligibility combines TEST, PAPER and LIVE with overlapping versions counted once.

- **your alerts**: 76 closed, +0.35R a trade, +26.74R, worst drawdown 9.45R (after fees)
- silent research records: 285 closed, +0.05R a trade
- paused by the drift monitor: nothing
- the full table: reports/track_record.md

## Ideas for new versions

- P01-BREAKOUT-V2 30m on SOL: loses in DOWN markets (-0.47R over 11) - test a version that stands down when the coin is DOWN

## Failure Lab (repairs for the loss causes)

- P01-BREAKOUT-V1-FRETEST@1.0 4h (RETEST for false_breakout): +0.23R vs parent +0.19R, unseen +0.15R vs +0.14R - passed
- P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (NOTEXT for overextended_entry): +0.28R vs parent +0.05R, unseen +0.47R vs +0.19R - helped
- P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (RETEST for overextended_entry): +0.14R vs parent +0.05R, unseen +0.29R vs +0.19R - helped
- P01-BREAKOUT-V2-FDISP@1.0 30m (DISP for false_breakout): +0.05R vs parent +0.01R, unseen +0.19R vs +0.12R - helped
- P01-BREAKOUT-V2-FRETEST@1.0 30m (RETEST for false_breakout): +0.07R vs parent +0.01R, unseen +0.17R vs +0.12R - helped
- repair record: RETEST helped 13 of 14, DISP helped 6 of 9, NOTEXT helped 5 of 5, HTF helped 0 of 1
- 1 repair(s) waiting for their first test

## ⚡ Shock alarm (sudden moves between candle closes, information only)

- 31 shock(s) this week, 20 sent to Telegram (the rest: over the daily cap, paused or /shock off)
- by kind: fast move 7, broke yesterday's high 5, broke yesterday's low 9, volume spike 17
- by coin: ZEC 8, BTC 7, ETH 6, SOL 5, XRP 5
- 4 hours later: 6 kept going, 25 reversed (average -0.50% in the shock's direction)
- followed by a strategy alert in the same direction within 4h: 2 of 31 - the strategies missed most shocks: material for the research (a reversal or sweep version)
-   2026-12-14 22:34 UTC ZEC DOWN -4.8% -> 4h later -1.1% (no strategy alert)
-   2026-12-10 03:26 UTC ZEC UP +3.4% -> 4h later -3.1% (no strategy alert)
-   2026-12-14 20:16 UTC ZEC DOWN -2.9% -> 4h later +6.4% (no strategy alert)
-   2026-12-16 16:02 UTC ZEC DOWN -2.7% -> 4h later -6.0% (no strategy alert)
-   2026-12-11 07:59 UTC ZEC DOWN -2.3% -> 4h later -1.1% (no strategy alert)

## 🧭 Location at the entry (4H structure, information only)

- at a zone or edge that fits the direction: 8 setup(s), +0.18R a trade after fees, 3 won
- middle of the 4H range: 7 setup(s), -0.27R a trade after fees, 2 won
- at a zone or edge against the direction: 191 setup(s), +0.29R a trade after fees, 89 won
- outside the 4H range (breakout): 311 setup(s), +0.14R a trade after fees, 119 won
- a difference counts only with 30+ setups in a group; then it is tested on 5 years before any rule

## Every live strategy / version / coin

| Strategy | TF | Coin | Stage | Sent to you | Live | Win % | After fees | Before fees | This week | Backtest | Confidence |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| TRD-H4-BREAKOUT-S3 | 1h | BTC | PAPER | ✅ yes | 12 | 58 | +0.56R | +0.58R | 1 (-1.1R) | +0.34R | +0.56R over 12 trades: promising, not proven |
| TRD-H4-BREAKOUT-S3 | 1h | XRP | PAPER | ✅ yes | 2 | 0 | -1.06R | -1.02R | 2 (-2.1R) | +0.32R | -1.06R over 2 trades: too early to say anything |
| P01-BREAKOUT-V2 | 30m | BTC | PAPER | ✅ yes | 1 | 0 | -1.03R | -1.01R | 0 (+0.0R) | +0.11R | -1.03R over 1 trade: too early to say anything |
| P01-BREAKOUT-V1 | 4h | BTC | TEST | ✅ yes | 11 | 54 | +0.84R | +0.89R | 0 (+0.0R) | +0.38R | +0.84R over 11 trades: promising, not proven |
| P01-BREAKOUT-V3 | 4h | XRP | TEST | ✅ yes | 8 | 62 | +1.17R | +1.21R | 0 (+0.0R) | +0.27R | +1.17R over 8 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | ETH | TEST | ✅ yes | 7 | 29 | -0.25R | -0.22R | 0 (+0.0R) | +0.24R | -0.25R over 7 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | SUI | TEST | ✅ yes | 5 | 20 | -0.31R | -0.29R | 0 (+0.0R) | +0.19R | -0.31R over 5 trades: too early to say anything |
| P01-BREAKOUT-V3 | 4h | SUI | TEST | ✅ yes | 4 | 25 | -0.20R | -0.17R | 0 (+0.0R) | +0.34R | -0.20R over 4 trades: too early to say anything |
| P01-BREAKOUT-V3 | 4h | BTC | TEST | ✅ yes | 3 | 0 | -0.84R | -0.81R | 0 (+0.0R) | +0.56R | -0.84R over 3 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | SUI | TEST | ✅ yes | 3 | 33 | -0.18R | -0.15R | 0 (+0.0R) | +0.25R | -0.18R over 3 trades: too early to say anything |
| P07-SQUEEZE-RETEST-V1 | 4h | BTC | TEST | ✅ yes | 3 | 67 | +1.28R | +1.32R | 0 (+0.0R) | +0.26R | +1.28R over 3 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | SOL | TEST | ✅ yes | 2 | 50 | -0.09R | -0.06R | 0 (+0.0R) | +0.32R | -0.09R over 2 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | SOL | TEST | ✅ yes | 2 | 50 | +0.23R | +0.27R | 0 (+0.0R) | +0.33R | +0.23R over 2 trades: too early to say anything |
| P07-SQUEEZE-RETEST-V3 | 4h | BTC | TEST | ✅ yes | 2 | 100 | +2.47R | +2.50R | 0 (+0.0R) | +0.46R | +2.47R over 2 trades: too early to say anything |
| P12-LEADER-V1 | 4h | ZEC | TEST | ✅ yes | 2 | 0 | -1.02R | -1.01R | 0 (+0.0R) | +0.40R | -1.02R over 2 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | BNB | TEST | ✅ yes | 1 | 0 | -0.00R | +0.04R | 1 (-0.0R) | +0.16R | -0.00R over 1 trade: too early to say anything |
| P01-BREAKOUT-V4 | 4h | BNB | TEST | ✅ yes | 1 | 100 | +1.80R | +1.86R | 0 (+0.0R) | +0.19R | +1.80R over 1 trade: too early to say anything |
| P02-EMA-PULLBACK-V4 | 4h | BTC | TEST | ✅ yes | 1 | 100 | +3.77R | +3.89R | 0 (+0.0R) | +0.21R | +3.77R over 1 trade: too early to say anything |
| P05-RANGE-REVERSAL-V4 | 4h | SOL | TEST | ✅ yes | 1 | 0 | -1.06R | -1.01R | 0 (+0.0R) | +0.24R | -1.06R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V1 | 4h | SOL | TEST | ✅ yes | 1 | 0 | -1.05R | -1.02R | 0 (+0.0R) | +0.12R | -1.05R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V3 | 4h | XRP | TEST | ✅ yes | 1 | 100 | +2.47R | +2.50R | 0 (+0.0R) | +0.18R | +2.47R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V4 | 4h | BNB | TEST | ✅ yes | 1 | 100 | +2.07R | +2.14R | 0 (+0.0R) | +0.15R | +2.07R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V4 | 4h | BTC | TEST | ✅ yes | 1 | 0 | -1.11R | -1.03R | 0 (+0.0R) | +0.43R | -1.11R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V5 | 30m | XRP | TEST | silent | 20 | 40 | +0.20R | +0.27R | 4 (+1.0R) | +0.03R | +0.20R over 20 trades: still uncertain - could be luck |
| TRD-H4-BREAKOUT-S3 | 1h | XRP | TEST | silent | 18 | 56 | +0.83R | +0.85R | 0 (+0.0R) | +0.32R | +0.83R over 18 trades: strong so far (live results can still change) |
| P01-BREAKOUT-V2 | 15m | BTC | TEST | silent | 17 | 35 | -0.15R | -0.06R | 2 (-2.0R) | +0.12R | -0.15R over 17 trades: not working so far |
| TRD-H4-BREAKOUT-S3 | 1h | BTC | TEST | silent | 15 | 47 | +0.48R | +0.52R | 0 (+0.0R) | +0.34R | +0.48R over 15 trades: promising, not proven |
| TRD-H4-BREAKOUT-S3 | 1h | ETH | TEST | silent | 15 | 33 | +0.11R | +0.14R | 0 (+0.0R) | +0.06R | +0.11R over 15 trades: still uncertain - could be luck |
| P01-BREAKOUT-V2 | 1h | BTC | TEST | silent | 12 | 33 | -0.18R | -0.13R | 0 (+0.0R) | +0.12R | -0.18R over 12 trades: not working so far |
| P01-BREAKOUT-V2 | 30m | BTC | TEST | silent | 12 | 50 | +0.53R | +0.60R | 0 (+0.0R) | +0.11R | +0.53R over 12 trades: promising, not proven |
| P01-BREAKOUT-V2 | 30m | ETH | TEST | silent | 11 | 36 | -0.04R | +0.01R | 0 (+0.0R) | +0.14R | -0.04R over 11 trades: not working so far |
| P01-BREAKOUT-V2 | 30m | SOL | TEST | silent | 11 | 18 | -0.47R | -0.40R | 0 (+0.0R) | +0.08R | -0.47R over 11 trades: not working so far |
| P03-FIB-PULLBACK-V5 | 1h | SOL | TEST | silent | 10 | 40 | +0.13R | +0.22R | 0 (+0.0R) | +0.03R | +0.13R over 10 trades: still uncertain - could be luck |
| P04-MACD-SUPERTREND-V2 | 15m | ETH | TEST | silent | 10 | 40 | +0.18R | +0.24R | 1 (+0.9R) | +0.04R | +0.18R over 10 trades: still uncertain - could be luck |
| TRD-H4-BREAKOUT-S3 | 1h | SOL | TEST | silent | 9 | 33 | -0.04R | -0.01R | 0 (+0.0R) | +0.19R | -0.04R over 9 trades: too early to say anything |
| P01-BREAKOUT-V5 | 30m | SUI | TEST | silent | 8 | 0 | -0.98R | -0.93R | 0 (+0.0R) | +0.01R | -0.98R over 8 trades: too early to say anything |
| P07-SQUEEZE-RETEST-V2 | 30m | ETH | TEST | silent | 8 | 12 | -0.85R | -0.78R | 2 (-1.9R) | +0.04R | -0.85R over 8 trades: too early to say anything |
| P01-BREAKOUT-V5 | 1h | SUI | TEST | silent | 7 | 14 | -0.57R | -0.55R | 0 (+0.0R) | +0.06R | -0.57R over 7 trades: too early to say anything |
| P03-FIB-PULLBACK-V5 | 1h | SUI | TEST | silent | 7 | 43 | +0.23R | +0.27R | 0 (+0.0R) | +0.03R | +0.23R over 7 trades: too early to say anything |
| P01-BREAKOUT-V5 | 1h | ETH | TEST | silent | 5 | 0 | -0.92R | -0.88R | 0 (+0.0R) | +0.01R | -0.92R over 5 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 30m | XRP | TEST | silent | 5 | 80 | +1.19R | +1.25R | 1 (+1.2R) | +0.17R | +1.19R over 5 trades: too early to say anything |
| P04-MACD-SUPERTREND-V5 | 30m | SUI | TEST | silent | 5 | 60 | +0.73R | +0.79R | 0 (+0.0R) | +0.01R | +0.73R over 5 trades: too early to say anything |
| P08-SESSION-BREAKOUT-V1 | 1h | BTC | TEST | silent | 5 | 20 | -0.32R | -0.28R | 0 (+0.0R) | +0.04R | -0.32R over 5 trades: too early to say anything |
| P08-SESSION-BREAKOUT-V4 | 1h | BTC | TEST | silent | 5 | 40 | +0.10R | +0.15R | 0 (+0.0R) | +0.03R | +0.10R over 5 trades: too early to say anything |
| P12-LEADER-V3 | 1h | ZEC | TEST | silent | 5 | 0 | -1.04R | -1.02R | 2 (-2.1R) | +0.27R | -1.04R over 5 trades: too early to say anything |
| P01-BREAKOUT-V2 | 1h | SOL | TEST | silent | 4 | 0 | -0.92R | -0.89R | 0 (+0.0R) | +0.03R | -0.92R over 4 trades: too early to say anything |
| P01-BREAKOUT-V2 | 30m | SUI | TEST | silent | 4 | 0 | -1.06R | -1.02R | 0 (+0.0R) | +0.11R | -1.06R over 4 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | ETH | TEST | silent | 4 | 50 | +0.31R | +0.35R | 0 (+0.0R) | +0.21R | +0.31R over 4 trades: too early to say anything |
| TRD-H4-BREAKOUT-S3 | 1h | SUI | TEST | silent | 4 | 50 | +0.35R | +0.37R | 0 (+0.0R) | +0.05R | +0.35R over 4 trades: too early to say anything |
| P01-BREAKOUT-V3 | 4h | ETH | TEST | silent | 3 | 0 | -1.03R | -1.01R | 0 (+0.0R) | +0.19R | -1.03R over 3 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 1h | SOL | TEST | silent | 3 | 33 | +0.10R | +0.15R | 0 (+0.0R) | +0.04R | +0.10R over 3 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 30m | BTC | TEST | silent | 3 | 67 | +1.25R | +1.31R | 2 (+1.3R) | +0.02R | +1.25R over 3 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 30m | SUI | TEST | silent | 3 | 67 | +0.82R | +0.87R | 0 (+0.0R) | +0.18R | +0.82R over 3 trades: too early to say anything |
| P08-SESSION-BREAKOUT-V2 | 30m | SOL | TEST | silent | 3 | 67 | +0.81R | +0.86R | 1 (+1.0R) | +0.06R | +0.81R over 3 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | XRP | TEST | silent | 2 | 50 | +0.90R | +0.92R | 0 (+0.0R) | +0.09R | +0.90R over 2 trades: too early to say anything |
| P01-BREAKOUT-V2 | 15m | SUI | TEST | silent | 2 | 0 | -1.12R | -1.04R | 0 (+0.0R) | -0.00R | -1.12R over 2 trades: too early to say anything |
| P01-BREAKOUT-V2 | 1h | SUI | TEST | silent | 2 | 50 | +0.01R | +0.03R | 0 (+0.0R) | +0.13R | +0.01R over 2 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | XRP | TEST | silent | 2 | 50 | +0.61R | +0.62R | 0 (+0.0R) | +0.07R | +0.61R over 2 trades: too early to say anything |
| P04-MACD-SUPERTREND-V1 | 4h | ETH | TEST | silent | 2 | 50 | +0.72R | +0.74R | 0 (+0.0R) | +0.17R | +0.72R over 2 trades: too early to say anything |
| P04-MACD-SUPERTREND-V1 | 4h | ZEC | TEST | silent | 2 | 0 | -1.02R | -1.01R | 0 (+0.0R) | +0.12R | -1.02R over 2 trades: too early to say anything |
| P08-SESSION-BREAKOUT-V2 | 30m | SUI | TEST | silent | 2 | 50 | +0.71R | +0.74R | 0 (+0.0R) | +0.11R | +0.71R over 2 trades: too early to say anything |
| P12-LEADER-V1 | 4h | SUI | TEST | silent | 2 | 50 | -0.45R | -0.43R | 0 (+0.0R) | +0.01R | -0.45R over 2 trades: too early to say anything |
| P12-LEADER-V3 | 1h | XRP | TEST | silent | 2 | 100 | +1.96R | +2.00R | 0 (+0.0R) | +0.07R | +1.96R over 2 trades: too early to say anything |
| P01-BREAKOUT-V2 | 15m | XRP | TEST | silent | 1 | 0 | -1.19R | -1.06R | 0 (+0.0R) | -0.02R | -1.19R over 1 trade: too early to say anything |
| P01-BREAKOUT-V5 | 1h | BTC | TEST | silent | 1 | 0 | -1.15R | -1.05R | 0 (+0.0R) | +0.02R | -1.15R over 1 trade: too early to say anything |
| P02-EMA-PULLBACK-V1 | 4h | ZEC | TEST | silent | 1 | 0 | -0.46R | -0.44R | 0 (+0.0R) | +0.04R | -0.46R over 1 trade: too early to say anything |
| P03-FIB-PULLBACK-V2 | 1h | SUI | TEST | silent | 1 | 100 | +2.48R | +2.50R | 0 (+0.0R) | +0.04R | +2.48R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 1h | BTC | TEST | silent | 1 | 100 | +2.49R | +2.50R | 0 (+0.0R) | +0.01R | +2.49R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 1h | XRP | TEST | silent | 1 | 0 | -1.05R | -1.02R | 0 (+0.0R) | +0.06R | -1.05R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V3 | 4h | ETH | TEST | silent | 1 | 0 | -1.03R | -1.01R | 0 (+0.0R) | +0.27R | -1.03R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V4 | 4h | ZEC | TEST | silent | 1 | 0 | -1.02R | -1.01R | 0 (+0.0R) | +0.22R | -1.02R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V1 | 4h | ETH | TEST | silent | 1 | 100 | +2.48R | +2.50R | 0 (+0.0R) | +0.09R | +2.48R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V2 | 1h | BTC | TEST | silent | 1 | 0 | -1.05R | -1.02R | 0 (+0.0R) | +0.06R | -1.05R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V2 | 1h | XRP | TEST | silent | 1 | 0 | -1.05R | -1.02R | 0 (+0.0R) | +0.04R | -1.05R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V5 | 1h | ZEC | TEST | silent | 1 | 0 | -0.49R | -0.46R | 0 (+0.0R) | +0.01R | -0.49R over 1 trade: too early to say anything |
| P08-SESSION-BREAKOUT-V2 | 15m | SUI | TEST | silent | 1 | 0 | -1.06R | -1.02R | 0 (+0.0R) | +0.05R | -1.06R over 1 trade: too early to say anything |
| P08-SESSION-BREAKOUT-V2 | 30m | XRP | TEST | silent | 1 | 100 | +2.44R | +2.50R | 0 (+0.0R) | +0.07R | +2.44R over 1 trade: too early to say anything |
| P08-SESSION-BREAKOUT-V3 | 1h | SOL | TEST | silent | 1 | 100 | +1.53R | +1.58R | 0 (+0.0R) | +0.19R | +1.53R over 1 trade: too early to say anything |
| P08-SESSION-BREAKOUT-V4 | 1h | XRP | TEST | silent | 1 | 0 | -1.07R | -1.03R | 0 (+0.0R) | +0.08R | -1.07R over 1 trade: too early to say anything |
