# Forward Test Program - backtest results

Updated 2026-12-15 01:20 UTC. Tested tonight: strategies 1, 3, 4, 10, 12, 13; next night: 1, 3, 5, 11, 12, 13.

10 strategies x 4 versions (strategies_program.yaml). Every number includes OKX fees and funding ('after fees'); 'before fees' shows what the rules alone made. 'Test' = the unseen last 30% of each coin's history. A coin counts as positive with >= 5 trades and an average above 0R after fees.

Versions: V1 base (4H) · V2 faster (1H / 30m / 15m) · V3 + daily agrees · V4 trailing ATR exit.

## 1. Breakout (Donchian + volume + ADX)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 1176 | 39 | +0.18R | +0.21R | +0.12R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-15 01:20 |
| V2 | 1h | FAILED | 2051 | 32 | -0.01R | +0.03R | +0.07R | BTC, SOL, SUI | 2026-12-15 01:20 |
| V2 | 30m | PAPER_TRADING | 1356 | 35 | -0.01R | +0.06R | +0.12R | BTC, ETH, SOL, SUI | 2026-12-15 01:20 |
| V2 | 15m | FAILED | 2116 | 34 | -0.06R | +0.03R | +0.02R | BTC, SUI | 2026-12-15 01:20 |
| V3 | 4h | VALIDATION | 370 | 41 | +0.23R | +0.26R | +0.27R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-15 01:20 |
| V4 | 4h | BACKTESTING | 996 | 39 | +0.18R | +0.22R | +0.11R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-15 01:20 |
| V5 | 1h | FAILED | 4170 | 33 | -0.02R | +0.03R | +0.01R | BTC, ETH, SUI | 2026-12-15 01:20 |
| V5 | 30m | FAILED | 2959 | 33 | -0.08R | -0.00R | -0.03R | SUI | 2026-12-15 01:20 |
| V5 | 15m | FAILED | 4580 | 32 | -0.13R | -0.03R | -0.11R | - | 2026-12-15 01:20 |

## 2. EMA trend pullback (EMA20/50 + RSI + VWAP)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 325 | 31 | -0.04R | +0.01R | -0.15R | ZEC | 2026-12-13 05:51 |
| V2 | 1h | FAILED | 2521 | 31 | -0.09R | -0.03R | -0.07R | - | 2026-12-13 05:51 |
| V2 | 30m | FAILED | 2660 | 30 | -0.14R | -0.04R | -0.11R | - | 2026-12-13 05:51 |
| V2 | 15m | FAILED | 4978 | 28 | -0.20R | -0.07R | -0.19R | - | 2026-12-13 05:51 |
| V3 | 4h | FAILED | 127 | 23 | -0.26R | -0.21R | -0.31R | BNB | 2026-12-13 05:51 |
| V4 | 4h | BACKTESTING | 323 | 35 | +0.08R | +0.13R | +0.02R | BTC, ETH, XRP | 2026-12-13 05:51 |
| V5 | 1h | FAILED | 5286 | 30 | -0.11R | -0.04R | -0.10R | - | 2026-12-13 05:51 |
| V5 | 30m | FAILED | 5736 | 29 | -0.16R | -0.06R | -0.14R | - | 2026-12-13 05:51 |
| V5 | 15m | FAILED | 10754 | 27 | -0.24R | -0.10R | -0.25R | - | 2026-12-13 05:51 |

## 3. Fibonacci pullback (50-61.8% of the last swing)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 266 | 36 | -0.02R | +0.03R | +0.08R | SOL, XRP, ZEC | 2026-12-15 01:20 |
| V2 | 1h | FAILED | 2474 | 35 | -0.09R | -0.01R | -0.09R | SUI | 2026-12-15 01:20 |
| V2 | 30m | FAILED | 2882 | 35 | -0.13R | -0.02R | -0.06R | - | 2026-12-15 01:20 |
| V2 | 15m | FAILED | 4876 | 34 | -0.23R | -0.07R | -0.15R | - | 2026-12-15 01:20 |
| V3 | 4h | FAILED | 90 | 33 | -0.08R | -0.04R | -0.03R | XRP, ZEC | 2026-12-15 01:20 |
| V4 | 4h | BACKTESTING | 263 | 33 | +0.04R | +0.10R | +0.07R | SOL, XRP, ZEC | 2026-12-15 01:20 |
| V5 | 1h | PAPER_TRADING | 5264 | 34 | -0.12R | -0.04R | -0.11R | SOL, SUI | 2026-12-15 01:20 |
| V5 | 30m | FAILED | 6345 | 34 | -0.18R | -0.06R | -0.10R | - | 2026-12-15 01:20 |
| V5 | 15m | FAILED | 10701 | 33 | -0.28R | -0.11R | -0.22R | - | 2026-12-15 01:20 |

## 4. Trend momentum (MACD + Supertrend)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 401 | 36 | +0.13R | +0.16R | -0.21R | BNB, ETH, SOL, SUI, ZEC | 2026-12-15 01:20 |
| V2 | 1h | FAILED | 1243 | 34 | -0.02R | +0.03R | +0.05R | BNB, BTC, SOL, XRP | 2026-12-15 01:20 |
| V2 | 30m | FAILED | 1502 | 35 | -0.03R | +0.04R | +0.11R | BTC, SUI, XRP | 2026-12-15 01:20 |
| V2 | 15m | FAILED | 2382 | 35 | -0.06R | +0.04R | +0.05R | ETH | 2026-12-15 01:20 |
| V3 | 4h | FAILED | 156 | 40 | +0.23R | +0.26R | -0.07R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-15 01:20 |
| V4 | 4h | FAILED | 390 | 38 | +0.14R | +0.18R | -0.26R | BNB, BTC, ETH, SOL, SUI, ZEC | 2026-12-15 01:20 |
| V5 | 1h | FAILED | 2477 | 32 | -0.10R | -0.04R | -0.07R | - | 2026-12-15 01:20 |
| V5 | 30m | FAILED | 3442 | 33 | -0.10R | -0.01R | +0.04R | SUI, XRP | 2026-12-15 01:20 |
| V5 | 15m | FAILED | 5192 | 33 | -0.12R | -0.01R | -0.01R | - | 2026-12-15 01:20 |

## 5. Range reversal (RSI + Bollinger)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 395 | 49 | -0.12R | -0.07R | -0.05R | - | 2026-12-12 15:02 |
| V2 | 1h | FAILED | 1456 | 46 | -0.23R | -0.15R | -0.26R | - | 2026-12-12 15:02 |
| V2 | 30m | FAILED | 4294 | 46 | -0.26R | -0.14R | -0.32R | - | 2026-12-12 15:02 |
| V2 | 15m | FAILED | 10613 | 42 | -0.37R | -0.19R | -0.42R | - | 2026-12-12 15:02 |
| V3 | 4h | FAILED | 78 | 54 | -0.06R | -0.02R | +0.25R | BTC, XRP | 2026-12-12 15:02 |
| V4 | 4h | BACKTESTING | 372 | 36 | +0.07R | +0.12R | +0.21R | BNB, BTC, ETH, SOL, XRP | 2026-12-12 15:02 |

## 6. VWAP reversion

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 1 | 0 | -1.09R | -1.03R | -1.09R | - | 2026-12-14 01:16 |
| V2 | 1h | FAILED | 84 | 43 | -0.20R | -0.13R | -0.14R | SOL | 2026-12-14 01:16 |
| V2 | 30m | FAILED | 962 | 41 | -0.22R | -0.10R | -0.24R | SUI, ZEC | 2026-12-14 01:16 |
| V2 | 15m | FAILED | 4027 | 35 | -0.33R | -0.16R | -0.37R | - | 2026-12-14 01:16 |
| V3 | 4h | BACKTESTING | 0 | 0 | +0.00R | +0.00R | +0.00R | - | 2026-12-14 01:16 |
| V4 | 4h | BACKTESTING | 1 | 0 | -1.09R | -1.03R | -1.09R | - | 2026-12-14 01:16 |

## 7. Squeeze breakout & retest

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 809 | 36 | +0.04R | +0.07R | +0.19R | BNB, BTC, ETH, SOL, XRP | 2026-12-12 15:02 |
| V2 | 1h | FAILED | 1067 | 34 | +0.01R | +0.07R | -0.01R | BNB, BTC, SOL, XRP | 2026-12-12 15:02 |
| V2 | 30m | FAILED | 872 | 32 | -0.12R | -0.03R | -0.17R | ETH, SUI | 2026-12-12 15:02 |
| V2 | 15m | FAILED | 1741 | 30 | -0.21R | -0.08R | -0.23R | - | 2026-12-12 15:02 |
| V3 | 4h | BACKTESTING | 257 | 37 | +0.08R | +0.11R | +0.06R | BNB, BTC, ETH, SOL, XRP | 2026-12-12 15:02 |
| V4 | 4h | BACKTESTING | 736 | 35 | +0.07R | +0.12R | +0.31R | BNB, BTC, ETH, SOL, XRP | 2026-12-12 15:02 |
| V5 | 1h | FAILED | 2548 | 32 | -0.05R | +0.02R | -0.08R | ZEC | 2026-12-12 15:02 |
| V5 | 30m | FAILED | 1965 | 31 | -0.16R | -0.07R | -0.16R | - | 2026-12-12 15:02 |
| V5 | 15m | FAILED | 3800 | 29 | -0.25R | -0.11R | -0.24R | - | 2026-12-12 15:02 |

## 8. Session open breakout (Asia range -> London / New York)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 1h | FAILED | 1237 | 36 | -0.06R | -0.00R | -0.01R | BNB, BTC, XRP | 2026-12-13 05:51 |
| V2 | 30m | FAILED | 729 | 36 | -0.09R | -0.00R | +0.02R | ETH, SOL, SUI, XRP | 2026-12-13 05:51 |
| V2 | 15m | FAILED | 865 | 33 | -0.20R | -0.07R | -0.09R | SUI | 2026-12-13 05:51 |
| V3 | 1h | FAILED | 437 | 36 | -0.03R | +0.03R | +0.06R | BNB, SOL, SUI, XRP | 2026-12-13 05:51 |
| V4 | 1h | FAILED | 1191 | 33 | -0.07R | -0.01R | +0.00R | BNB, BTC, XRP | 2026-12-13 05:51 |
| V5 | 30m | FAILED | 1682 | 34 | -0.17R | -0.07R | -0.14R | SUI | 2026-12-13 05:51 |
| V5 | 15m | FAILED | 1950 | 32 | -0.25R | -0.11R | -0.20R | - | 2026-12-13 05:51 |

## 9. Liquidity sweep + structure shift

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 5 | 40 | -0.18R | -0.14R | +0.27R | - | 2026-12-14 01:16 |
| V2 | 1h | BACKTESTING | 11 | 36 | -0.31R | -0.27R | +0.15R | - | 2026-12-14 01:16 |
| V2 | 30m | FAILED | 30 | 37 | -0.07R | -0.00R | +0.12R | SOL | 2026-12-14 01:16 |
| V2 | 15m | FAILED | 85 | 32 | -0.26R | -0.17R | -0.30R | XRP | 2026-12-14 01:16 |
| V3 | 4h | BACKTESTING | 1 | 0 | -1.02R | -1.00R | +0.00R | - | 2026-12-14 01:16 |
| V4 | 4h | BACKTESTING | 5 | 40 | -0.01R | +0.03R | +0.22R | - | 2026-12-14 01:16 |
| V5 | 1h | FAILED | 39 | 36 | -0.25R | -0.20R | -0.44R | XRP | 2026-12-14 01:16 |
| V5 | 30m | FAILED | 88 | 30 | -0.28R | -0.21R | -0.30R | SOL | 2026-12-14 01:16 |
| V5 | 15m | FAILED | 205 | 31 | -0.27R | -0.18R | -0.43R | XRP | 2026-12-14 01:16 |

## 10. Crowding fade (funding + open interest)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 3 | 67 | +0.42R | +0.45R | +0.42R | - | 2026-12-15 01:20 |
| V2 | 1h | BACKTESTING | 4 | 100 | +0.96R | +0.99R | +0.96R | - | 2026-12-15 01:20 |
| V2 | 30m | BACKTESTING | 13 | 38 | -0.01R | +0.03R | -0.01R | ZEC | 2026-12-15 01:20 |
| V2 | 15m | BACKTESTING | 13 | 38 | -0.14R | -0.10R | -0.14R | - | 2026-12-15 01:20 |
| V3 | 4h | BACKTESTING | 1 | 100 | +1.97R | +1.99R | +1.97R | - | 2026-12-15 01:20 |
| V4 | 4h | BACKTESTING | 3 | 33 | -0.17R | -0.14R | -0.17R | - | 2026-12-15 01:20 |

## 11. Early momentum (market-wide break, early steps only)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 30m | FAILED | 12308 | 33 | -0.19R | -0.08R | -0.18R | - | 2026-12-11 15:42 |
| V1 | 30m | FAILED | 4389 | 32 | -0.22R | -0.11R | -0.20R | NVDAB | 2026-12-11 15:42 |
| V2 | 30m | FAILED | 1179 | 30 | -0.25R | -0.14R | -0.21R | - | 2026-12-11 15:42 |
| V3 | 1h | FAILED | 2577 | 32 | -0.14R | -0.06R | -0.20R | - | 2026-12-11 15:42 |
| V4 | 30m | FAILED | 4064 | 31 | -0.27R | -0.13R | -0.23R | NVDAB | 2026-12-11 15:42 |

## 12. Follow the leader (buy the strongest coin when BTC jumps)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 4h | FAILED | 2861 | 41 | -0.01R | +0.03R | -0.12R | BTC, SOL, ZEC | 2026-12-15 01:20 |
| V1 | 4h | BACKTESTING | 580 | 43 | +0.10R | +0.13R | +0.18R | ETH, SOL, SUI, XRP, ZEC | 2026-12-15 01:20 |
| V2 | 4h | VALIDATION | 502 | 47 | +0.18R | +0.21R | +0.30R | BNB, ETH, SOL, SUI, XRP, ZEC | 2026-12-15 01:20 |
| V3 | 1h | FAILED | 846 | 35 | -0.04R | +0.01R | -0.08R | XRP, ZEC | 2026-12-15 01:20 |

## 13. Daily Turtle (55-day breakout, ride the trend)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 4h | PAPER_TRADING | 471 | 51 | +0.21R | +0.23R | +0.17R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-15 01:20 |
| V1 | 4h | VALIDATION | 160 | 40 | +1.78R | +1.89R | +1.40R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-15 01:20 |
| V2 | 4h | VALIDATION | 124 | 46 | +2.00R | +2.12R | +2.00R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-15 01:20 |
| V3 | 4h | VALIDATION | 128 | 41 | +1.92R | +2.04R | +1.70R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-15 01:20 |

