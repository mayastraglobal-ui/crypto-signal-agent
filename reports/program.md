# Forward Test Program - backtest results

Updated 2026-12-20 01:16 UTC. Tested tonight: strategies 1, 3, 5, 10, 12, 13; next night: 1, 2, 3, 11, 12, 13.

10 strategies x 4 versions (strategies_program.yaml). Every number includes OKX fees and funding ('after fees'); 'before fees' shows what the rules alone made. 'Test' = the unseen last 30% of each coin's history. A coin counts as positive with >= 5 trades and an average above 0R after fees.

Versions: V1 base (4H) · V2 faster (1H / 30m / 15m) · V3 + daily agrees · V4 trailing ATR exit.

## 1. Breakout (Donchian + volume + ADX)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 1165 | 40 | +0.19R | +0.22R | +0.13R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-20 01:16 |
| V2 | 1h | FAILED | 2033 | 32 | -0.01R | +0.04R | +0.06R | BTC, SOL, SUI | 2026-12-20 01:16 |
| V2 | 30m | PAPER_TRADING | 1325 | 36 | +0.01R | +0.07R | +0.12R | BTC, ETH, SOL, SUI | 2026-12-20 01:16 |
| V2 | 15m | FAILED | 2076 | 34 | -0.05R | +0.04R | +0.02R | BTC, SUI | 2026-12-20 01:16 |
| V3 | 4h | BACKTESTING | 374 | 41 | +0.22R | +0.25R | +0.23R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-20 01:16 |
| V4 | 4h | BACKTESTING | 986 | 40 | +0.19R | +0.23R | +0.12R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-20 01:16 |
| V5 | 1h | FAILED | 4142 | 33 | -0.02R | +0.03R | +0.00R | BTC, ETH, SUI | 2026-12-20 01:16 |
| V5 | 30m | FAILED | 2909 | 33 | -0.07R | +0.00R | -0.03R | SUI | 2026-12-20 01:16 |
| V5 | 15m | FAILED | 4507 | 32 | -0.12R | -0.02R | -0.12R | - | 2026-12-20 01:16 |

## 2. EMA trend pullback (EMA20/50 + RSI + VWAP)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 325 | 31 | -0.04R | +0.01R | -0.15R | ZEC | 2026-12-17 01:16 |
| V2 | 1h | FAILED | 2524 | 31 | -0.09R | -0.02R | -0.07R | - | 2026-12-17 01:16 |
| V2 | 30m | FAILED | 2672 | 30 | -0.14R | -0.04R | -0.10R | - | 2026-12-17 01:16 |
| V2 | 15m | FAILED | 4998 | 28 | -0.20R | -0.07R | -0.19R | - | 2026-12-17 01:16 |
| V3 | 4h | FAILED | 127 | 23 | -0.26R | -0.21R | -0.31R | BNB | 2026-12-17 01:16 |
| V4 | 4h | BACKTESTING | 323 | 35 | +0.08R | +0.13R | +0.02R | BTC, ETH, XRP | 2026-12-17 01:16 |
| V5 | 1h | FAILED | 5302 | 30 | -0.11R | -0.04R | -0.09R | - | 2026-12-17 01:16 |
| V5 | 30m | FAILED | 5757 | 29 | -0.16R | -0.06R | -0.14R | XRP | 2026-12-17 01:16 |
| V5 | 15m | FAILED | 10784 | 27 | -0.24R | -0.09R | -0.24R | - | 2026-12-17 01:16 |

## 3. Fibonacci pullback (50-61.8% of the last swing)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 263 | 36 | -0.03R | +0.02R | +0.02R | SOL, XRP, ZEC | 2026-12-20 01:16 |
| V2 | 1h | FAILED | 2459 | 35 | -0.08R | -0.01R | -0.10R | SUI | 2026-12-20 01:16 |
| V2 | 30m | FAILED | 2840 | 35 | -0.12R | -0.01R | -0.04R | - | 2026-12-20 01:16 |
| V2 | 15m | FAILED | 4816 | 34 | -0.22R | -0.07R | -0.14R | - | 2026-12-20 01:16 |
| V3 | 4h | FAILED | 90 | 33 | -0.08R | -0.04R | -0.03R | XRP, ZEC | 2026-12-20 01:16 |
| V4 | 4h | BACKTESTING | 260 | 33 | +0.04R | +0.09R | +0.02R | SOL, XRP, ZEC | 2026-12-20 01:16 |
| V5 | 1h | PAPER_TRADING | 5241 | 34 | -0.12R | -0.04R | -0.11R | SOL, SUI | 2026-12-20 01:16 |
| V5 | 30m | FAILED | 6254 | 34 | -0.17R | -0.05R | -0.10R | - | 2026-12-20 01:16 |
| V5 | 15m | FAILED | 10545 | 33 | -0.27R | -0.10R | -0.21R | - | 2026-12-20 01:16 |

## 4. Trend momentum (MACD + Supertrend)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 395 | 36 | +0.13R | +0.17R | -0.21R | BNB, ETH, SOL, SUI, ZEC | 2026-12-19 01:15 |
| V2 | 1h | FAILED | 1234 | 34 | -0.02R | +0.03R | +0.03R | BNB, BTC, SOL, XRP | 2026-12-19 01:15 |
| V2 | 30m | FAILED | 1481 | 35 | -0.02R | +0.05R | +0.12R | BTC, SOL, SUI, XRP | 2026-12-19 01:15 |
| V2 | 15m | FAILED | 2347 | 35 | -0.04R | +0.06R | +0.07R | ETH, XRP | 2026-12-19 01:15 |
| V3 | 4h | FAILED | 156 | 40 | +0.23R | +0.26R | -0.07R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-19 01:15 |
| V4 | 4h | FAILED | 384 | 38 | +0.14R | +0.18R | -0.25R | BNB, BTC, ETH, SOL, SUI, ZEC | 2026-12-19 01:15 |
| V5 | 1h | FAILED | 2456 | 32 | -0.10R | -0.04R | -0.08R | - | 2026-12-19 01:15 |
| V5 | 30m | FAILED | 3396 | 33 | -0.09R | -0.01R | +0.04R | SUI, XRP | 2026-12-19 01:15 |
| V5 | 15m | FAILED | 5113 | 34 | -0.12R | -0.01R | -0.01R | - | 2026-12-19 01:15 |

## 5. Range reversal (RSI + Bollinger)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 395 | 49 | -0.12R | -0.07R | -0.06R | - | 2026-12-20 01:16 |
| V2 | 1h | FAILED | 1458 | 46 | -0.23R | -0.15R | -0.26R | - | 2026-12-20 01:16 |
| V2 | 30m | FAILED | 4290 | 46 | -0.27R | -0.14R | -0.33R | - | 2026-12-20 01:16 |
| V2 | 15m | FAILED | 10596 | 42 | -0.38R | -0.19R | -0.41R | - | 2026-12-20 01:16 |
| V3 | 4h | FAILED | 78 | 54 | -0.06R | -0.02R | +0.25R | BTC, XRP | 2026-12-20 01:16 |
| V4 | 4h | BACKTESTING | 372 | 36 | +0.07R | +0.12R | +0.22R | BNB, BTC, ETH, SOL, XRP | 2026-12-20 01:16 |

## 6. VWAP reversion

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 1 | 0 | -1.09R | -1.03R | +0.00R | - | 2026-12-18 01:15 |
| V2 | 1h | FAILED | 84 | 43 | -0.20R | -0.13R | -0.14R | SOL | 2026-12-18 01:15 |
| V2 | 30m | FAILED | 964 | 41 | -0.22R | -0.10R | -0.23R | SUI, ZEC | 2026-12-18 01:15 |
| V2 | 15m | FAILED | 4031 | 35 | -0.33R | -0.16R | -0.37R | - | 2026-12-18 01:15 |
| V3 | 4h | BACKTESTING | 0 | 0 | +0.00R | +0.00R | +0.00R | - | 2026-12-18 01:15 |
| V4 | 4h | BACKTESTING | 1 | 0 | -1.09R | -1.03R | +0.00R | - | 2026-12-18 01:15 |

## 7. Squeeze breakout & retest

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 810 | 35 | +0.03R | +0.07R | +0.18R | BNB, BTC, ETH, SOL, XRP | 2026-12-17 01:16 |
| V2 | 1h | FAILED | 1069 | 34 | +0.01R | +0.07R | -0.03R | BNB, BTC, SOL, XRP | 2026-12-17 01:16 |
| V2 | 30m | FAILED | 875 | 32 | -0.12R | -0.03R | -0.17R | ETH, SUI | 2026-12-17 01:16 |
| V2 | 15m | FAILED | 1750 | 30 | -0.21R | -0.08R | -0.24R | - | 2026-12-17 01:16 |
| V3 | 4h | BACKTESTING | 258 | 36 | +0.07R | +0.11R | +0.05R | BNB, BTC, ETH, SOL, XRP | 2026-12-17 01:16 |
| V4 | 4h | BACKTESTING | 737 | 35 | +0.07R | +0.12R | +0.31R | BNB, BTC, ETH, SOL, XRP | 2026-12-17 01:16 |
| V5 | 1h | FAILED | 2557 | 32 | -0.05R | +0.02R | -0.08R | ZEC | 2026-12-17 01:16 |
| V5 | 30m | FAILED | 1965 | 31 | -0.16R | -0.06R | -0.15R | - | 2026-12-17 01:16 |
| V5 | 15m | FAILED | 3810 | 29 | -0.25R | -0.11R | -0.24R | - | 2026-12-17 01:16 |

## 8. Session open breakout (Asia range -> London / New York)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 1h | FAILED | 1241 | 35 | -0.07R | -0.01R | -0.02R | BNB, BTC, XRP | 2026-12-18 01:15 |
| V2 | 30m | FAILED | 735 | 36 | -0.10R | -0.01R | +0.01R | ETH, SOL, SUI, XRP | 2026-12-18 01:15 |
| V2 | 15m | FAILED | 871 | 34 | -0.19R | -0.07R | -0.08R | SUI | 2026-12-18 01:15 |
| V3 | 1h | FAILED | 439 | 36 | -0.04R | +0.02R | +0.07R | BNB, SOL, SUI, XRP | 2026-12-18 01:15 |
| V4 | 1h | FAILED | 1194 | 33 | -0.07R | -0.01R | -0.00R | BNB, BTC, XRP | 2026-12-18 01:15 |
| V5 | 30m | FAILED | 1688 | 34 | -0.17R | -0.07R | -0.14R | SUI | 2026-12-18 01:15 |
| V5 | 15m | FAILED | 1958 | 32 | -0.24R | -0.10R | -0.20R | - | 2026-12-18 01:15 |

## 9. Liquidity sweep + structure shift

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 5 | 40 | -0.18R | -0.14R | +0.27R | - | 2026-12-19 01:15 |
| V2 | 1h | BACKTESTING | 11 | 36 | -0.31R | -0.27R | +0.15R | - | 2026-12-19 01:15 |
| V2 | 30m | FAILED | 30 | 37 | -0.07R | -0.00R | +0.12R | SOL | 2026-12-19 01:15 |
| V2 | 15m | FAILED | 86 | 33 | -0.25R | -0.16R | -0.27R | XRP | 2026-12-19 01:15 |
| V3 | 4h | BACKTESTING | 1 | 0 | -1.02R | -1.00R | +0.00R | - | 2026-12-19 01:15 |
| V4 | 4h | BACKTESTING | 5 | 40 | -0.01R | +0.03R | +0.22R | - | 2026-12-19 01:15 |
| V5 | 1h | FAILED | 39 | 36 | -0.25R | -0.20R | -0.44R | XRP | 2026-12-19 01:15 |
| V5 | 30m | FAILED | 89 | 30 | -0.28R | -0.21R | -0.28R | SOL | 2026-12-19 01:15 |
| V5 | 15m | FAILED | 207 | 31 | -0.27R | -0.18R | -0.42R | XRP | 2026-12-19 01:15 |

## 10. Crowding fade (funding + open interest)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 3 | 67 | +0.42R | +0.45R | +0.42R | - | 2026-12-20 01:16 |
| V2 | 1h | BACKTESTING | 4 | 100 | +0.96R | +0.99R | +0.96R | - | 2026-12-20 01:16 |
| V2 | 30m | BACKTESTING | 13 | 38 | -0.01R | +0.03R | -0.01R | ZEC | 2026-12-20 01:16 |
| V2 | 15m | BACKTESTING | 13 | 38 | -0.14R | -0.10R | -0.14R | - | 2026-12-20 01:16 |
| V3 | 4h | BACKTESTING | 1 | 100 | +1.97R | +1.99R | +1.97R | - | 2026-12-20 01:16 |
| V4 | 4h | BACKTESTING | 3 | 33 | -0.17R | -0.14R | -0.17R | - | 2026-12-20 01:16 |

## 11. Early momentum (market-wide break, early steps only)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 30m | FAILED | 12126 | 33 | -0.19R | -0.07R | -0.19R | - | 2026-12-16 08:26 |
| V1 | 30m | FAILED | 4378 | 32 | -0.22R | -0.11R | -0.21R | - | 2026-12-16 08:26 |
| V2 | 30m | FAILED | 1177 | 30 | -0.26R | -0.14R | -0.24R | - | 2026-12-16 08:26 |
| V3 | 1h | FAILED | 2578 | 32 | -0.14R | -0.06R | -0.21R | - | 2026-12-16 08:26 |
| V4 | 30m | FAILED | 4034 | 31 | -0.27R | -0.14R | -0.23R | - | 2026-12-16 08:26 |

## 12. Follow the leader (buy the strongest coin when BTC jumps)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 4h | FAILED | 2855 | 41 | -0.01R | +0.03R | -0.12R | BTC, ZEC | 2026-12-20 01:16 |
| V1 | 4h | BACKTESTING | 580 | 43 | +0.10R | +0.13R | +0.18R | ETH, SOL, SUI, XRP, ZEC | 2026-12-20 01:16 |
| V2 | 4h | VALIDATION | 503 | 47 | +0.18R | +0.21R | +0.28R | ETH, SOL, SUI, XRP, ZEC | 2026-12-20 01:16 |
| V3 | 1h | FAILED | 846 | 35 | -0.04R | +0.01R | -0.07R | XRP, ZEC | 2026-12-20 01:16 |

## 13. Daily Turtle (55-day breakout, ride the trend)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 4h | PAPER_TRADING | 467 | 51 | +0.21R | +0.23R | +0.17R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-20 01:16 |
| V1 | 4h | VALIDATION | 157 | 41 | +1.83R | +1.95R | +1.40R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-20 01:16 |
| V2 | 4h | VALIDATION | 124 | 46 | +2.00R | +2.12R | +2.00R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-20 01:16 |
| V3 | 4h | VALIDATION | 128 | 41 | +1.92R | +2.04R | +1.70R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-20 01:16 |

