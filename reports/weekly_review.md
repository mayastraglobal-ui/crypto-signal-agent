# Weekly review · 2026-W53

Made 2027-01-02 00:11 UTC by the hourly scan (engine/weekly_review.py). Forward Test Program only. Weekly totals cover 🔵 TEST setups (the GitHub record, no 5m check) and 🟡 PAPER signals, closed, after fees unless it says before fees. Promotion to PAPER needs the operator's tap; LIVE still needs the full pass bar and the approval line.

## System check

- ⚪ nightly research ran on 6 of the last 7 days (last 2027-01-01 01:16 UTC) · today pending
- ✅ hourly scan: last run 2027-01-02 00:11 UTC
- ✅ program rotation: 93 of 93 strategy / timeframe tests re-tested in the last 7 days
- ✅ live watcher: last heartbeat 2027-01-01 22:37 UTC (35 min ago)
- ✅ TEST setups closed this week (GitHub record): 12

## Totals

- **Your alerts** (setups that could reach your Telegram): 75 closed since the start, +0.44R a trade; this week 3 (+2.98R)
- Silent research records (strategies NOT sent to you, kept to check the research): 312 closed, +0.01R a trade; this week 9 (-6.23R)
- TEST: 372 closed setups since the start, +0.08R a trade; this week 12 (-3.25R) (both groups)
- PAPER: 15 closed signals, +0.24R a trade; this week 0 (+0.00R)

## Promote to 🟡 PAPER (your tap)

None this week (each needs 10+ closed live TEST setups, positive after fees, and a positive backtest on that coin).

## In paper
- P01-BREAKOUT-V2@1.0 30m on BTC
- P03-FIB-PULLBACK-V5@1.0 1h on SOL
- TRD-H4-BREAKOUT-S3@1.0 1h on BTC, ETH, XRP

## With vs without the 5m check (before fees)

- watcher alerts (5m-confirmed): 0 plan results, - a trade
- every TEST setup (GitHub, no 5m check - your alerts and the silent records): 372, +0.13R a trade
- the same setups side by side (live watcher twins, `confirm_5m.compare_tfs`):
  - none yet (each 4H setup that waits for its 5m candle adds one)

## 📈 Scanner models and drift monitor

- LIVE · all history · 2 closed · +0.97R average · +1.95R net after modeled costs
- PAPER · all history · 192 closed · +0.21R average · +39.64R net after modeled costs
- VALIDATION · all history · 36 closed · +0.09R average · +3.06R net after modeled costs
- TEST · all history · 372 closed · +0.08R average · +30.84R net after modeled costs

Alert eligibility combines TEST, PAPER and LIVE with overlapping versions counted once.

- **your alerts**: 81 closed, +0.39R a trade, +31.15R, worst drawdown 10.48R (after fees)
- silent research records: 312 closed, +0.01R a trade
- paused by the drift monitor: nothing
- the full table: reports/track_record.md

## Ideas for new versions

- P01-BREAKOUT-V2 30m on SOL: loses in DOWN markets (-0.47R over 11) - test a version that stands down when the coin is DOWN

## Failure Lab (repairs for the loss causes)

- P01-BREAKOUT-V1-FRETEST@1.0 4h (RETEST for false_breakout): +0.23R vs parent +0.19R, unseen +0.12R vs +0.12R - passed
- P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (NOTEXT for overextended_entry): +0.28R vs parent +0.05R, unseen +0.41R vs +0.18R - helped
- P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (RETEST for overextended_entry): +0.14R vs parent +0.05R, unseen +0.29R vs +0.18R - helped
- P01-BREAKOUT-V2-FDISP@1.0 30m (DISP for false_breakout): +0.05R vs parent +0.01R, unseen +0.18R vs +0.12R - helped
- P01-BREAKOUT-V2-FRETEST@1.0 30m (RETEST for false_breakout): +0.07R vs parent +0.01R, unseen +0.17R vs +0.12R - helped
- repair record: RETEST helped 12 of 16, DISP helped 8 of 11, NOTEXT helped 6 of 6, RVOL helped 1 of 2, HTF helped 0 of 1

## ⚡ Shock alarm (sudden moves between candle closes, information only)

- 46 shock(s) this week, 40 sent to Telegram (the rest: over the daily cap, paused or /shock off)
- by kind: fast move 14, broke yesterday's high 8, broke yesterday's low 7, volume spike 28
- by coin: SOL 11, BTC 10, XRP 9, ZEC 9, ETH 7
- 4 hours later: 22 kept going, 24 reversed (average +0.20% in the shock's direction)
- followed by a strategy alert in the same direction within 4h: 1 of 46 - the strategies missed most shocks: material for the research (a reversal or sweep version)
-   2026-12-30 05:16 UTC ZEC UP +6.0% -> 4h later +2.0% (no strategy alert)
-   2026-12-31 05:00 UTC ZEC UP +3.8% -> 4h later +0.6% (a strategy alerted)
-   2026-12-30 05:10 UTC ZEC UP +3.0% -> 4h later +5.8% (no strategy alert)
-   2026-12-29 16:17 UTC ZEC UP +2.9% -> 4h later -3.0% (no strategy alert)
-   2026-12-31 00:57 UTC ZEC UP +2.5% -> 4h later +3.9% (no strategy alert)

## 🧭 Location at the entry (4H structure, information only)

- at a zone or edge that fits the direction: 9 setup(s), +0.39R a trade after fees, 4 won
- middle of the 4H range: 10 setup(s), -0.02R a trade after fees, 4 won
- at a zone or edge against the direction: 202 setup(s), +0.23R a trade after fees, 90 won
- outside the 4H range (breakout): 340 setup(s), +0.07R a trade after fees, 122 won
- a difference counts only with 30+ setups in a group; then it is tested on 5 years before any rule

## Every live strategy / version / coin

| Strategy | TF | Coin | Stage | Sent to you | Live | Win % | After fees | Before fees | This week | Backtest | Confidence |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| TRD-H4-BREAKOUT-S3 | 1h | BTC | PAPER | ✅ yes | 12 | 58 | +0.56R | +0.58R | 0 (+0.0R) | +0.34R | +0.56R over 12 trades: promising, not proven |
| TRD-H4-BREAKOUT-S3 | 1h | XRP | PAPER | ✅ yes | 2 | 0 | -1.06R | -1.02R | 0 (+0.0R) | +0.31R | -1.06R over 2 trades: too early to say anything |
| P01-BREAKOUT-V2 | 30m | BTC | PAPER | ✅ yes | 1 | 0 | -1.03R | -1.01R | 0 (+0.0R) | +0.10R | -1.03R over 1 trade: too early to say anything |
| P01-BREAKOUT-V1 | 4h | BTC | TEST | ✅ yes | 12 | 50 | +0.69R | +0.73R | 0 (+0.0R) | +0.38R | +0.69R over 12 trades: promising, not proven |
| P01-BREAKOUT-V3 | 4h | XRP | TEST | ✅ yes | 8 | 62 | +1.17R | +1.21R | 0 (+0.0R) | +0.25R | +1.17R over 8 trades: too early to say anything |
| P12-LEADER-V1 | 4h | ZEC | TEST | ✅ yes | 6 | 67 | +0.49R | +0.50R | 3 (+3.0R) | +0.40R | +0.49R over 6 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | SUI | TEST | ✅ yes | 5 | 20 | -0.31R | -0.29R | 0 (+0.0R) | +0.18R | -0.31R over 5 trades: too early to say anything |
| P01-BREAKOUT-V3 | 4h | SUI | TEST | ✅ yes | 4 | 25 | -0.20R | -0.17R | 0 (+0.0R) | +0.30R | -0.20R over 4 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | SUI | TEST | ✅ yes | 4 | 25 | -0.40R | -0.37R | 0 (+0.0R) | +0.23R | -0.40R over 4 trades: too early to say anything |
| P01-BREAKOUT-V3 | 4h | BTC | TEST | ✅ yes | 3 | 0 | -0.84R | -0.81R | 0 (+0.0R) | +0.54R | -0.84R over 3 trades: too early to say anything |
| P07-SQUEEZE-RETEST-V1 | 4h | BTC | TEST | ✅ yes | 3 | 67 | +1.28R | +1.32R | 0 (+0.0R) | +0.26R | +1.28R over 3 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | SOL | TEST | ✅ yes | 2 | 50 | -0.09R | -0.06R | 0 (+0.0R) | +0.32R | -0.09R over 2 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | BNB | TEST | ✅ yes | 2 | 50 | +0.48R | +0.54R | 0 (+0.0R) | +0.19R | +0.48R over 2 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | SOL | TEST | ✅ yes | 2 | 50 | +0.23R | +0.27R | 0 (+0.0R) | +0.33R | +0.23R over 2 trades: too early to say anything |
| P07-SQUEEZE-RETEST-V3 | 4h | BTC | TEST | ✅ yes | 2 | 100 | +2.47R | +2.50R | 0 (+0.0R) | +0.46R | +2.47R over 2 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | BNB | TEST | ✅ yes | 1 | 0 | -0.00R | +0.04R | 0 (+0.0R) | +0.16R | -0.00R over 1 trade: too early to say anything |
| P02-EMA-PULLBACK-V4 | 4h | BTC | TEST | ✅ yes | 1 | 100 | +3.77R | +3.89R | 0 (+0.0R) | +0.21R | +3.77R over 1 trade: too early to say anything |
| P05-RANGE-REVERSAL-V4 | 4h | SOL | TEST | ✅ yes | 1 | 0 | -1.06R | -1.01R | 0 (+0.0R) | +0.24R | -1.06R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V1 | 4h | SOL | TEST | ✅ yes | 1 | 0 | -1.05R | -1.02R | 0 (+0.0R) | +0.12R | -1.05R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V3 | 4h | XRP | TEST | ✅ yes | 1 | 100 | +2.47R | +2.50R | 0 (+0.0R) | +0.18R | +2.47R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V4 | 4h | BNB | TEST | ✅ yes | 1 | 100 | +2.07R | +2.14R | 0 (+0.0R) | +0.15R | +2.07R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V4 | 4h | BTC | TEST | ✅ yes | 1 | 0 | -1.11R | -1.03R | 0 (+0.0R) | +0.43R | -1.11R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V5 | 30m | XRP | TEST | silent | 25 | 32 | -0.03R | +0.05R | 0 (+0.0R) | +0.02R | -0.03R over 25 trades: not working so far |
| TRD-H4-BREAKOUT-S3 | 1h | XRP | TEST | silent | 18 | 56 | +0.83R | +0.85R | 0 (+0.0R) | +0.31R | +0.83R over 18 trades: strong so far (live results can still change) |
| P01-BREAKOUT-V2 | 15m | BTC | TEST | silent | 17 | 35 | -0.15R | -0.06R | 0 (+0.0R) | +0.11R | -0.15R over 17 trades: not working so far |
| TRD-H4-BREAKOUT-S3 | 1h | BTC | TEST | silent | 15 | 47 | +0.48R | +0.52R | 0 (+0.0R) | +0.34R | +0.48R over 15 trades: promising, not proven |
| TRD-H4-BREAKOUT-S3 | 1h | ETH | TEST | silent | 15 | 33 | +0.11R | +0.14R | 0 (+0.0R) | +0.06R | +0.11R over 15 trades: still uncertain - could be luck |
| P01-BREAKOUT-V2 | 1h | BTC | TEST | silent | 12 | 33 | -0.18R | -0.13R | 0 (+0.0R) | +0.11R | -0.18R over 12 trades: not working so far |
| P01-BREAKOUT-V2 | 30m | BTC | TEST | silent | 12 | 50 | +0.53R | +0.60R | 0 (+0.0R) | +0.10R | +0.53R over 12 trades: promising, not proven |
| P01-BREAKOUT-V2 | 30m | ETH | TEST | silent | 11 | 36 | -0.04R | +0.01R | 0 (+0.0R) | +0.14R | -0.04R over 11 trades: not working so far |
| P01-BREAKOUT-V2 | 30m | SOL | TEST | silent | 11 | 18 | -0.47R | -0.40R | 0 (+0.0R) | +0.08R | -0.47R over 11 trades: not working so far |
| P03-FIB-PULLBACK-V5 | 1h | SOL | TEST | silent | 10 | 40 | +0.13R | +0.22R | 0 (+0.0R) | +0.04R | +0.13R over 10 trades: still uncertain - could be luck |
| P04-MACD-SUPERTREND-V2 | 15m | ETH | TEST | silent | 10 | 40 | +0.18R | +0.24R | 0 (+0.0R) | +0.04R | +0.18R over 10 trades: still uncertain - could be luck |
| TRD-H4-BREAKOUT-S3 | 1h | SOL | TEST | silent | 9 | 33 | -0.04R | -0.01R | 0 (+0.0R) | +0.19R | -0.04R over 9 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | ETH | TEST | silent | 8 | 25 | -0.35R | -0.32R | 0 (+0.0R) | +0.23R | -0.35R over 8 trades: too early to say anything |
| P01-BREAKOUT-V5 | 30m | SUI | TEST | silent | 8 | 0 | -0.98R | -0.93R | 0 (+0.0R) | +0.01R | -0.98R over 8 trades: too early to say anything |
| P07-SQUEEZE-RETEST-V2 | 30m | ETH | TEST | silent | 8 | 12 | -0.85R | -0.78R | 0 (+0.0R) | +0.03R | -0.85R over 8 trades: too early to say anything |
| P12-LEADER-V3 | 1h | ZEC | TEST | silent | 8 | 38 | +0.09R | +0.12R | 1 (+2.0R) | +0.29R | +0.09R over 8 trades: too early to say anything |
| P01-BREAKOUT-V5 | 1h | SUI | TEST | silent | 7 | 14 | -0.57R | -0.55R | 0 (+0.0R) | +0.06R | -0.57R over 7 trades: too early to say anything |
| P03-FIB-PULLBACK-V5 | 1h | SUI | TEST | silent | 7 | 43 | +0.23R | +0.27R | 0 (+0.0R) | +0.03R | +0.23R over 7 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 30m | XRP | TEST | silent | 6 | 67 | +0.89R | +0.95R | 0 (+0.0R) | +0.17R | +0.89R over 6 trades: too early to say anything |
| P01-BREAKOUT-V5 | 1h | ETH | TEST | silent | 5 | 0 | -0.92R | -0.88R | 0 (+0.0R) | +0.01R | -0.92R over 5 trades: too early to say anything |
| P04-MACD-SUPERTREND-V5 | 30m | SUI | TEST | silent | 5 | 60 | +0.73R | +0.79R | 0 (+0.0R) | +0.00R | +0.73R over 5 trades: too early to say anything |
| P08-SESSION-BREAKOUT-V1 | 1h | BTC | TEST | silent | 5 | 20 | -0.32R | -0.28R | 0 (+0.0R) | +0.04R | -0.32R over 5 trades: too early to say anything |
| P08-SESSION-BREAKOUT-V4 | 1h | BTC | TEST | silent | 5 | 40 | +0.10R | +0.15R | 0 (+0.0R) | +0.03R | +0.10R over 5 trades: too early to say anything |
| P01-BREAKOUT-V2 | 1h | SOL | TEST | silent | 4 | 0 | -0.92R | -0.89R | 0 (+0.0R) | +0.02R | -0.92R over 4 trades: too early to say anything |
| P01-BREAKOUT-V2 | 30m | SUI | TEST | silent | 4 | 0 | -1.06R | -1.02R | 0 (+0.0R) | +0.11R | -1.06R over 4 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | ETH | TEST | silent | 4 | 50 | +0.31R | +0.35R | 0 (+0.0R) | +0.21R | +0.31R over 4 trades: too early to say anything |
| TRD-H4-BREAKOUT-S3 | 1h | SUI | TEST | silent | 4 | 50 | +0.35R | +0.37R | 0 (+0.0R) | +0.03R | +0.35R over 4 trades: too early to say anything |
| P01-BREAKOUT-V1 | 4h | XRP | TEST | silent | 3 | 33 | +0.26R | +0.27R | 0 (+0.0R) | +0.08R | +0.26R over 3 trades: too early to say anything |
| P01-BREAKOUT-V3 | 4h | ETH | TEST | silent | 3 | 0 | -1.03R | -1.01R | 0 (+0.0R) | +0.17R | -1.03R over 3 trades: too early to say anything |
| P01-BREAKOUT-V4 | 4h | XRP | TEST | silent | 3 | 33 | +0.06R | +0.08R | 0 (+0.0R) | +0.06R | +0.06R over 3 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 1h | SOL | TEST | silent | 3 | 33 | +0.10R | +0.15R | 0 (+0.0R) | +0.04R | +0.10R over 3 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 30m | BTC | TEST | silent | 3 | 67 | +1.25R | +1.31R | 0 (+0.0R) | +0.03R | +1.25R over 3 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 30m | SUI | TEST | silent | 3 | 67 | +0.82R | +0.87R | 0 (+0.0R) | +0.16R | +0.82R over 3 trades: too early to say anything |
| P08-SESSION-BREAKOUT-V2 | 30m | SOL | TEST | silent | 3 | 67 | +0.81R | +0.86R | 0 (+0.0R) | +0.07R | +0.81R over 3 trades: too early to say anything |
| P01-BREAKOUT-V2 | 15m | SUI | TEST | silent | 2 | 0 | -1.12R | -1.04R | 0 (+0.0R) | +0.00R | -1.12R over 2 trades: too early to say anything |
| P01-BREAKOUT-V2 | 1h | SUI | TEST | silent | 2 | 50 | +0.01R | +0.03R | 0 (+0.0R) | +0.12R | +0.01R over 2 trades: too early to say anything |
| P04-MACD-SUPERTREND-V1 | 4h | ETH | TEST | silent | 2 | 50 | +0.72R | +0.74R | 0 (+0.0R) | +0.17R | +0.72R over 2 trades: too early to say anything |
| P04-MACD-SUPERTREND-V1 | 4h | ZEC | TEST | silent | 2 | 0 | -1.02R | -1.01R | 0 (+0.0R) | +0.12R | -1.02R over 2 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 15m | XRP | TEST | silent | 2 | 0 | -1.07R | -0.94R | 2 (-2.1R) | +0.01R | -1.07R over 2 trades: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 1h | XRP | TEST | silent | 2 | 0 | -0.86R | -0.82R | 1 (-0.7R) | +0.06R | -0.86R over 2 trades: too early to say anything |
| P07-SQUEEZE-RETEST-V1 | 4h | XRP | TEST | silent | 2 | 0 | -1.06R | -1.02R | 2 (-2.1R) | +0.03R | -1.06R over 2 trades: too early to say anything |
| P07-SQUEEZE-RETEST-V4 | 4h | XRP | TEST | silent | 2 | 0 | -1.06R | -1.02R | 2 (-2.1R) | +0.07R | -1.06R over 2 trades: too early to say anything |
| P08-SESSION-BREAKOUT-V2 | 30m | SUI | TEST | silent | 2 | 50 | +0.71R | +0.74R | 0 (+0.0R) | +0.10R | +0.71R over 2 trades: too early to say anything |
| P12-LEADER-V1 | 4h | SUI | TEST | silent | 2 | 50 | -0.45R | -0.43R | 0 (+0.0R) | +0.01R | -0.45R over 2 trades: too early to say anything |
| P12-LEADER-V3 | 1h | XRP | TEST | silent | 2 | 100 | +1.96R | +2.00R | 0 (+0.0R) | +0.07R | +1.96R over 2 trades: too early to say anything |
| P01-BREAKOUT-V2 | 15m | XRP | TEST | silent | 1 | 0 | -1.19R | -1.06R | 0 (+0.0R) | -0.03R | -1.19R over 1 trade: too early to say anything |
| P01-BREAKOUT-V5 | 1h | BTC | TEST | silent | 1 | 0 | -1.15R | -1.05R | 0 (+0.0R) | +0.02R | -1.15R over 1 trade: too early to say anything |
| P02-EMA-PULLBACK-V1 | 4h | ZEC | TEST | silent | 1 | 0 | -0.46R | -0.44R | 0 (+0.0R) | +0.04R | -0.46R over 1 trade: too early to say anything |
| P03-FIB-PULLBACK-V2 | 1h | SUI | TEST | silent | 1 | 100 | +2.48R | +2.50R | 0 (+0.0R) | +0.03R | +2.48R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 1h | BTC | TEST | silent | 1 | 100 | +2.49R | +2.50R | 0 (+0.0R) | +0.01R | +2.49R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V2 | 30m | SOL | TEST | silent | 1 | 0 | -1.13R | -1.04R | 1 (-1.1R) | -0.00R | -1.13R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V3 | 4h | ETH | TEST | silent | 1 | 0 | -1.03R | -1.01R | 0 (+0.0R) | +0.27R | -1.03R over 1 trade: too early to say anything |
| P04-MACD-SUPERTREND-V4 | 4h | ZEC | TEST | silent | 1 | 0 | -1.02R | -1.01R | 0 (+0.0R) | +0.22R | -1.02R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V1 | 4h | ETH | TEST | silent | 1 | 100 | +2.48R | +2.50R | 0 (+0.0R) | +0.09R | +2.48R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V2 | 1h | BTC | TEST | silent | 1 | 0 | -1.05R | -1.02R | 0 (+0.0R) | +0.06R | -1.05R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V2 | 1h | XRP | TEST | silent | 1 | 0 | -1.05R | -1.02R | 0 (+0.0R) | +0.04R | -1.05R over 1 trade: too early to say anything |
| P07-SQUEEZE-RETEST-V5 | 1h | ZEC | TEST | silent | 1 | 0 | -0.49R | -0.46R | 0 (+0.0R) | +0.02R | -0.49R over 1 trade: too early to say anything |
| P08-SESSION-BREAKOUT-V2 | 15m | SUI | TEST | silent | 1 | 0 | -1.06R | -1.02R | 0 (+0.0R) | +0.06R | -1.06R over 1 trade: too early to say anything |
| P08-SESSION-BREAKOUT-V2 | 30m | XRP | TEST | silent | 1 | 100 | +2.44R | +2.50R | 0 (+0.0R) | +0.07R | +2.44R over 1 trade: too early to say anything |
| P08-SESSION-BREAKOUT-V3 | 1h | SOL | TEST | silent | 1 | 100 | +1.53R | +1.58R | 0 (+0.0R) | +0.17R | +1.53R over 1 trade: too early to say anything |
| P08-SESSION-BREAKOUT-V4 | 1h | XRP | TEST | silent | 1 | 0 | -1.07R | -1.03R | 0 (+0.0R) | +0.08R | -1.07R over 1 trade: too early to say anything |

## Independent strategy review

Closed scanner outcomes after modeled costs. Advisory only. LIVE is monitoring only.
TEST proposals match the numbered buttons. Other TEST rows are research.
See docs/WINDOWS_WATCHER.md for the day weighting, cost shock and bootstrap assumptions.

### TEST · P01-BREAKOUT-V1@1.0 / 4h BTC

**Challenge** · 12 closes across 10 UTC signal days.
Model 10th percentile at or below zero

Net per close +0.687R · Mean across days +0.654R · Without best day +0.451R · Recent third +0.458R · Extra 0.05R cost +0.604R · Model 10th percentile -0.100R · Unseen backtest +0.027R

### TEST · P01-BREAKOUT-V2@1.0 / 15m BTC

**Challenge** · 17 closes across 8 UTC signal days.
Net per close at or below zero · Mean across days at or below zero · Without best day at or below zero · Recent third at or below zero · Extra 0.05R cost at or below zero · Model 10th percentile at or below zero

Net per close -0.149R · Mean across days -0.460R · Without best day -0.734R · Recent third -0.191R · Extra 0.05R cost -0.510R · Model 10th percentile -0.837R · Unseen backtest +0.134R

### TEST · P01-BREAKOUT-V2@1.0 / 1h BTC

**Challenge** · 12 closes across 8 UTC signal days.
Net per close at or below zero · Without best day at or below zero · Recent third at or below zero · Extra 0.05R cost at or below zero · Model 10th percentile at or below zero

Net per close -0.184R · Mean across days +0.017R · Without best day -0.332R · Recent third -0.371R · Extra 0.05R cost -0.033R · Model 10th percentile -0.548R · Unseen backtest +0.064R

### TEST · P01-BREAKOUT-V2@1.0 / 30m BTC

**Challenge** · 12 closes across 9 UTC signal days.
Recent third at or below zero · Model 10th percentile at or below zero

Net per close +0.526R · Mean across days +0.424R · Without best day +0.173R · Recent third -0.173R · Extra 0.05R cost +0.374R · Model 10th percentile -0.254R · Unseen backtest +0.221R

### TEST · P01-BREAKOUT-V2@1.0 / 30m ETH

**Challenge** · 11 closes across 8 UTC signal days.
Net per close at or below zero · Mean across days at or below zero · Without best day at or below zero · Recent third at or below zero · Extra 0.05R cost at or below zero · Model 10th percentile at or below zero

Net per close -0.041R · Mean across days -0.272R · Without best day -0.501R · Recent third -0.282R · Extra 0.05R cost -0.322R · Model 10th percentile -0.707R · Unseen backtest +0.207R

### TEST · P01-BREAKOUT-V2@1.0 / 30m SOL

**Challenge** · 11 closes across 9 UTC signal days.
Net per close at or below zero · Mean across days at or below zero · Without best day at or below zero · Recent third at or below zero · Extra 0.05R cost at or below zero · Model 10th percentile at or below zero

Net per close -0.467R · Mean across days -0.670R · Without best day -0.877R · Recent third -0.738R · Extra 0.05R cost -0.720R · Model 10th percentile -0.944R · Unseen backtest +0.174R

### TEST · P03-FIB-PULLBACK-V5@1.0 / 1h SOL

**Challenge** · 10 closes across 7 UTC signal days.
Model 10th percentile at or below zero

Net per close +0.130R · Mean across days +0.476R · Without best day +0.145R · Recent third +1.240R · Extra 0.05R cost +0.426R · Model 10th percentile -0.406R · Unseen backtest +0.072R

### TEST · P04-MACD-SUPERTREND-V2@1.0 / 15m ETH

**Challenge** · 10 closes across 8 UTC signal days.
Without best day at or below zero · Model 10th percentile at or below zero

Net per close +0.178R · Mean across days +0.275R · Without best day -0.037R · Recent third +1.358R · Extra 0.05R cost +0.225R · Model 10th percentile -0.427R · Unseen backtest +0.149R

### TEST · P04-MACD-SUPERTREND-V5@1.0 / 30m XRP

**Challenge** · 25 closes across 17 UTC signal days.
Net per close at or below zero · Without best day at or below zero · Recent third at or below zero · Extra 0.05R cost at or below zero · Model 10th percentile at or below zero

Net per close -0.032R · Mean across days +0.037R · Without best day -0.115R · Recent third -0.658R · Extra 0.05R cost -0.013R · Model 10th percentile -0.425R · Unseen backtest +0.069R

### TEST · TRD-H4-BREAKOUT-S3@1.0 / 1h BTC

**Challenge** · 15 closes across 6 UTC signal days.
Without best day at or below zero · Recent third at or below zero · Model 10th percentile at or below zero · Unseen backtest missing

Net per close +0.480R · Mean across days +0.099R · Without best day -0.373R · Recent third -1.063R · Extra 0.05R cost +0.049R · Model 10th percentile -0.610R · Unseen backtest unavailable

### TEST · TRD-H4-BREAKOUT-S3@1.0 / 1h ETH

**Challenge** · 15 closes across 7 UTC signal days.
Mean across days at or below zero · Without best day at or below zero · Extra 0.05R cost at or below zero · Model 10th percentile at or below zero · Unseen backtest missing

Net per close +0.107R · Mean across days -0.104R · Without best day -0.533R · Recent third +0.582R · Extra 0.05R cost -0.154R · Model 10th percentile -0.674R · Unseen backtest unavailable

### TEST · TRD-H4-BREAKOUT-S3@1.0 / 1h XRP

**Challenge** · 18 closes across 5 UTC signal days.
Mean across days at or below zero · Without best day at or below zero · Extra 0.05R cost at or below zero · Model 10th percentile at or below zero · Unseen backtest missing

Net per close +0.833R · Mean across days -0.126R · Without best day -0.670R · Recent third +1.258R · Extra 0.05R cost -0.176R · Model 10th percentile -0.771R · Unseen backtest unavailable

### PAPER · P01-BREAKOUT-V1-FRETEST@1.0 / 4h

**Collecting** · 3 closes across 1 UTC signal day.
20 closes across 10 UTC days required

Net per close -1.031R · Mean across days -1.031R · Without best day unavailable · Recent third unavailable · Extra 0.05R cost -1.081R · Model 10th percentile unavailable · Unseen backtest +0.124R · Cost stress backtest +0.209R

### PAPER · P01-BREAKOUT-V2@1.0 / 30m

**Challenge** · 1 close across 1 UTC signal day.
Cost stress backtest at or below zero · 20 closes across 10 UTC days required

Net per close -1.029R · Mean across days -1.029R · Without best day unavailable · Recent third unavailable · Extra 0.05R cost -1.079R · Model 10th percentile unavailable · Unseen backtest +0.119R · Cost stress backtest -0.056R

### PAPER · P03-FIB-PULLBACK-V5@1.0 / 1h

**Challenge** · 0 closes across 0 UTC signal days.
Unseen backtest at or below zero · Cost stress backtest at or below zero · 20 closes across 10 UTC days required

Net per close unavailable · Mean across days unavailable · Without best day unavailable · Recent third unavailable · Extra 0.05R cost unavailable · Model 10th percentile unavailable · Unseen backtest -0.105R · Cost stress backtest -0.178R

### PAPER · P13-TURTLE-C@1.0 / 4h

**Collecting** · 0 closes across 0 UTC signal days.
20 closes across 10 UTC days required

Net per close unavailable · Mean across days unavailable · Without best day unavailable · Recent third unavailable · Extra 0.05R cost unavailable · Model 10th percentile unavailable · Unseen backtest +0.190R · Cost stress backtest +0.200R

### PAPER · TRD-H4-BREAKOUT-S3@1.0 / 1h

**Collecting** · 14 closes across 7 UTC signal days.
20 closes across 10 UTC days required

Net per close +0.328R · Mean across days +0.165R · Without best day -0.219R · Recent third -0.066R · Extra 0.05R cost +0.115R · Model 10th percentile unavailable · Unseen backtest +0.294R · Cost stress backtest +0.140R

### PAPER · donchian_breakout-VEXIT-FDISP-FRETEST@1.0 / 4h

**Collecting** · 6 closes across 4 UTC signal days.
20 closes across 10 UTC days required

Net per close +0.337R · Mean across days +0.141R · Without best day -0.641R · Recent third -1.022R · Extra 0.05R cost +0.091R · Model 10th percentile unavailable · Unseen backtest +0.268R · Cost stress backtest +0.341R

### PAPER · donchian_breakout-VEXIT-FDISP-S1-FRETEST@1.0 / 4h

**Collecting** · 2 closes across 1 UTC signal day.
20 closes across 10 UTC days required

Net per close -1.028R · Mean across days -1.028R · Without best day unavailable · Recent third unavailable · Extra 0.05R cost -1.078R · Model 10th percentile unavailable · Unseen backtest +0.226R · Cost stress backtest +0.308R

### PAPER · donchian_breakout-VEXIT-FDISP-S1-S1@1.0 / 4h

**Collecting** · 0 closes across 0 UTC signal days.
20 closes across 10 UTC days required

Net per close unavailable · Mean across days unavailable · Without best day unavailable · Recent third unavailable · Extra 0.05R cost unavailable · Model 10th percentile unavailable · Unseen backtest +0.149R · Cost stress backtest +0.198R

### PAPER · donchian_breakout-VEXIT-FDISP-S2@1.0 / 4h

**Collecting** · 14 closes across 6 UTC signal days.
20 closes across 10 UTC days required

Net per close -0.180R · Mean across days -0.218R · Without best day -0.757R · Recent third -1.026R · Extra 0.05R cost -0.268R · Model 10th percentile unavailable · Unseen backtest +0.182R · Cost stress backtest +0.222R

### LIVE · donchian_breakout-VEXIT-FDISP@1.0 / 4h

**Collecting** · 1 close across 1 UTC signal day.
20 closes across 10 UTC days required

Net per close +2.481R · Mean across days +2.481R · Without best day unavailable · Recent third unavailable · Extra 0.05R cost +2.431R · Model 10th percentile unavailable · Unseen backtest +0.226R · Cost stress backtest +0.231R

### PAPER · donchian_breakout-VEXIT-FRETEST@1.0 / 4h

**Collecting** · 16 closes across 6 UTC signal days.
20 closes across 10 UTC days required

Net per close -0.261R · Mean across days -0.136R · Without best day -0.661R · Recent third -1.023R · Extra 0.05R cost -0.186R · Model 10th percentile unavailable · Unseen backtest +0.189R · Cost stress backtest +0.251R

### PAPER · donchian_breakout-VEXIT-S4-FDISP-FRETEST@1.0 / 4h

**Collecting** · 0 closes across 0 UTC signal days.
20 closes across 10 UTC days required

Net per close unavailable · Mean across days unavailable · Without best day unavailable · Recent third unavailable · Extra 0.05R cost unavailable · Model 10th percentile unavailable · Unseen backtest +0.324R · Cost stress backtest +0.309R

### PAPER · donchian_breakout-VEXIT-S4-FDISP-S3@1.0 / 4h

**Collecting** · 0 closes across 0 UTC signal days.
20 closes across 10 UTC days required

Net per close unavailable · Mean across days unavailable · Without best day unavailable · Recent third unavailable · Extra 0.05R cost unavailable · Model 10th percentile unavailable · Unseen backtest +0.313R · Cost stress backtest +0.234R

### PAPER · donchian_breakout-VEXIT-S4-FRETEST-S3@1.0 / 4h

**Collecting** · 1 close across 1 UTC signal day.
20 closes across 10 UTC days required

Net per close -0.586R · Mean across days -0.586R · Without best day unavailable · Recent third unavailable · Extra 0.05R cost -0.636R · Model 10th percentile unavailable · Unseen backtest +0.208R · Cost stress backtest +0.214R

### PAPER · donchian_breakout-VEXIT-S4-FRETEST-S4@1.0 / 4h

**Collecting** · 3 closes across 1 UTC signal day.
20 closes across 10 UTC days required

Net per close -1.031R · Mean across days -1.031R · Without best day unavailable · Recent third unavailable · Extra 0.05R cost -1.081R · Model 10th percentile unavailable · Unseen backtest +0.154R · Cost stress backtest +0.229R

### PAPER · donchian_breakout-VEXIT-S4-FRETEST@1.0 / 4h

**Collecting** · 0 closes across 0 UTC signal days.
20 closes across 10 UTC days required

Net per close unavailable · Mean across days unavailable · Without best day unavailable · Recent third unavailable · Extra 0.05R cost unavailable · Model 10th percentile unavailable · Unseen backtest +0.207R · Cost stress backtest +0.222R

### PAPER · donchian_breakout-VEXIT-S4@1.1 / 4h

**Collecting** · 8 closes across 3 UTC signal days.
20 closes across 10 UTC days required

Net per close +0.739R · Mean across days +1.142R · Without best day +1.001R · Recent third +0.868R · Extra 0.05R cost +1.092R · Model 10th percentile unavailable · Unseen backtest +0.241R · Cost stress backtest +0.209R

### LIVE · donchian_breakout-VEXIT@1.0 / 4h

**Collecting** · 1 close across 1 UTC signal day.
20 closes across 10 UTC days required

Net per close -0.533R · Mean across days -0.533R · Without best day unavailable · Recent third unavailable · Extra 0.05R cost -0.583R · Model 10th percentile unavailable · Unseen backtest +0.235R · Cost stress backtest +0.230R

### LIVE · donchian_breakout@1.0 / 4h

**Collecting** · 0 closes across 0 UTC signal days.
20 closes across 10 UTC days required

Net per close unavailable · Mean across days unavailable · Without best day unavailable · Recent third unavailable · Extra 0.05R cost unavailable · Model 10th percentile unavailable · Unseen backtest +0.144R · Cost stress backtest +0.128R

