# Forward Test Program - backtest results

Updated 2026-12-30 01:15 UTC. Tested tonight: strategies 1, 3, 6, 10, 12, 13; next night: 1, 3, 4, 11, 12, 13.

10 strategies x 4 versions (strategies_program.yaml). Every number includes OKX fees and funding ('after fees'); 'before fees' shows what the rules alone made. 'Test' = the unseen last 30% of each coin's history. A coin counts as positive with >= 5 trades and an average above 0R after fees.

Versions: V1 base (4H) · V2 faster (1H / 30m / 15m) · V3 + daily agrees · V4 trailing ATR exit.

## 1. Breakout (Donchian + volume + ADX)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 1165 | 40 | +0.19R | +0.22R | +0.12R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-30 01:15 |
| V2 | 1h | FAILED | 2034 | 32 | -0.01R | +0.03R | +0.06R | BTC, SOL, SUI | 2026-12-30 01:15 |
| V2 | 30m | PAPER_TRADING | 1325 | 36 | +0.01R | +0.07R | +0.12R | BTC, ETH, SOL, SUI | 2026-12-30 01:15 |
| V2 | 15m | FAILED | 2077 | 34 | -0.05R | +0.04R | +0.01R | BTC, SUI | 2026-12-30 01:15 |
| V3 | 4h | BACKTESTING | 374 | 41 | +0.22R | +0.25R | +0.23R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-30 01:15 |
| V4 | 4h | BACKTESTING | 986 | 40 | +0.19R | +0.23R | +0.11R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-30 01:15 |
| V5 | 1h | FAILED | 4153 | 33 | -0.02R | +0.03R | -0.00R | BTC, ETH, SUI | 2026-12-30 01:15 |
| V5 | 30m | FAILED | 2920 | 33 | -0.07R | +0.00R | -0.03R | SUI | 2026-12-30 01:15 |
| V5 | 15m | FAILED | 4534 | 32 | -0.12R | -0.02R | -0.12R | - | 2026-12-30 01:15 |

## 2. EMA trend pullback (EMA20/50 + RSI + VWAP)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 325 | 31 | -0.04R | +0.01R | -0.17R | ZEC | 2026-12-29 01:21 |
| V2 | 1h | FAILED | 2530 | 31 | -0.09R | -0.02R | -0.08R | - | 2026-12-29 01:21 |
| V2 | 30m | FAILED | 2677 | 30 | -0.14R | -0.04R | -0.11R | - | 2026-12-29 01:21 |
| V2 | 15m | FAILED | 5001 | 28 | -0.20R | -0.07R | -0.19R | - | 2026-12-29 01:21 |
| V3 | 4h | FAILED | 127 | 23 | -0.26R | -0.21R | -0.37R | BNB | 2026-12-29 01:21 |
| V4 | 4h | BACKTESTING | 323 | 35 | +0.08R | +0.13R | +0.00R | BTC, ETH, XRP | 2026-12-29 01:21 |
| V5 | 1h | FAILED | 5325 | 30 | -0.11R | -0.04R | -0.10R | - | 2026-12-29 01:21 |
| V5 | 30m | FAILED | 5778 | 29 | -0.16R | -0.06R | -0.14R | - | 2026-12-29 01:21 |
| V5 | 15m | FAILED | 10817 | 28 | -0.24R | -0.09R | -0.24R | - | 2026-12-29 01:21 |

## 3. Fibonacci pullback (50-61.8% of the last swing)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 263 | 36 | -0.03R | +0.02R | -0.01R | SOL, XRP, ZEC | 2026-12-30 01:15 |
| V2 | 1h | FAILED | 2461 | 35 | -0.08R | -0.01R | -0.10R | SUI | 2026-12-30 01:15 |
| V2 | 30m | FAILED | 2838 | 35 | -0.12R | -0.01R | -0.04R | - | 2026-12-30 01:15 |
| V2 | 15m | FAILED | 4818 | 34 | -0.22R | -0.07R | -0.14R | - | 2026-12-30 01:15 |
| V3 | 4h | FAILED | 90 | 33 | -0.08R | -0.04R | -0.10R | XRP, ZEC | 2026-12-30 01:15 |
| V4 | 4h | BACKTESTING | 260 | 33 | +0.04R | +0.09R | +0.01R | SOL, XRP, ZEC | 2026-12-30 01:15 |
| V5 | 1h | PAPER_TRADING | 5257 | 34 | -0.12R | -0.04R | -0.11R | SOL, SUI | 2026-12-30 01:15 |
| V5 | 30m | FAILED | 6251 | 34 | -0.17R | -0.05R | -0.10R | - | 2026-12-30 01:15 |
| V5 | 15m | FAILED | 10543 | 33 | -0.27R | -0.10R | -0.21R | - | 2026-12-30 01:15 |

## 4. Trend momentum (MACD + Supertrend)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 395 | 36 | +0.13R | +0.17R | -0.24R | BNB, ETH, SOL, SUI, ZEC | 2026-12-27 01:26 |
| V2 | 1h | FAILED | 1235 | 34 | -0.02R | +0.03R | +0.02R | BNB, BTC, SOL, XRP | 2026-12-27 01:26 |
| V2 | 30m | FAILED | 1482 | 35 | -0.02R | +0.05R | +0.12R | BTC, SOL, SUI, XRP | 2026-12-27 01:26 |
| V2 | 15m | FAILED | 2346 | 35 | -0.04R | +0.06R | +0.07R | ETH, XRP | 2026-12-27 01:26 |
| V3 | 4h | FAILED | 156 | 40 | +0.23R | +0.26R | -0.12R | BNB, BTC, ETH, SOL, SUI, XRP | 2026-12-27 01:26 |
| V4 | 4h | FAILED | 384 | 38 | +0.14R | +0.18R | -0.27R | BNB, BTC, ETH, SOL, SUI, ZEC | 2026-12-27 01:26 |
| V5 | 1h | FAILED | 2461 | 32 | -0.10R | -0.04R | -0.08R | - | 2026-12-27 01:26 |
| V5 | 30m | FAILED | 3395 | 33 | -0.09R | -0.01R | +0.03R | SUI, XRP | 2026-12-27 01:26 |
| V5 | 15m | FAILED | 5124 | 34 | -0.12R | -0.01R | -0.02R | - | 2026-12-27 01:26 |

## 5. Range reversal (RSI + Bollinger)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | FAILED | 396 | 49 | -0.12R | -0.08R | -0.08R | - | 2026-12-28 01:26 |
| V2 | 1h | FAILED | 1467 | 46 | -0.23R | -0.15R | -0.25R | - | 2026-12-28 01:26 |
| V2 | 30m | FAILED | 4304 | 46 | -0.27R | -0.14R | -0.31R | - | 2026-12-28 01:26 |
| V2 | 15m | FAILED | 10598 | 42 | -0.38R | -0.19R | -0.41R | - | 2026-12-28 01:26 |
| V3 | 4h | FAILED | 78 | 54 | -0.06R | -0.02R | +0.22R | BTC, XRP | 2026-12-28 01:26 |
| V4 | 4h | BACKTESTING | 373 | 36 | +0.06R | +0.12R | +0.18R | BNB, BTC, ETH, SOL, XRP | 2026-12-28 01:26 |

## 6. VWAP reversion

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 1 | 0 | -1.09R | -1.03R | +0.00R | - | 2026-12-30 01:15 |
| V2 | 1h | FAILED | 84 | 43 | -0.20R | -0.13R | -0.14R | SOL | 2026-12-30 01:15 |
| V2 | 30m | FAILED | 962 | 41 | -0.22R | -0.10R | -0.21R | SUI, ZEC | 2026-12-30 01:15 |
| V2 | 15m | FAILED | 4055 | 35 | -0.33R | -0.16R | -0.35R | - | 2026-12-30 01:15 |
| V3 | 4h | BACKTESTING | 0 | 0 | +0.00R | +0.00R | +0.00R | - | 2026-12-30 01:15 |
| V4 | 4h | BACKTESTING | 1 | 0 | -1.09R | -1.03R | +0.00R | - | 2026-12-30 01:15 |

## 7. Squeeze breakout & retest

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 811 | 35 | +0.03R | +0.07R | +0.17R | BNB, BTC, ETH, SOL, XRP | 2026-12-27 01:26 |
| V2 | 1h | FAILED | 1069 | 34 | +0.01R | +0.07R | -0.03R | BNB, BTC, SOL, XRP | 2026-12-27 01:26 |
| V2 | 30m | FAILED | 875 | 32 | -0.12R | -0.03R | -0.18R | ETH, SUI | 2026-12-27 01:26 |
| V2 | 15m | FAILED | 1752 | 30 | -0.21R | -0.08R | -0.24R | - | 2026-12-27 01:26 |
| V3 | 4h | BACKTESTING | 259 | 36 | +0.07R | +0.11R | +0.02R | BNB, BTC, ETH, SOL, XRP | 2026-12-27 01:26 |
| V4 | 4h | BACKTESTING | 738 | 35 | +0.07R | +0.12R | +0.30R | BNB, BTC, ETH, SOL, XRP | 2026-12-27 01:26 |
| V5 | 1h | FAILED | 2566 | 33 | -0.05R | +0.02R | -0.07R | ZEC | 2026-12-27 01:26 |
| V5 | 30m | FAILED | 1966 | 31 | -0.16R | -0.06R | -0.16R | - | 2026-12-27 01:26 |
| V5 | 15m | FAILED | 3815 | 29 | -0.25R | -0.11R | -0.25R | - | 2026-12-27 01:26 |

## 8. Session open breakout (Asia range -> London / New York)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 1h | FAILED | 1241 | 35 | -0.07R | -0.01R | -0.03R | BNB, BTC, XRP | 2026-12-28 01:26 |
| V2 | 30m | FAILED | 735 | 36 | -0.10R | -0.01R | -0.01R | ETH, SOL, SUI, XRP | 2026-12-28 01:26 |
| V2 | 15m | FAILED | 871 | 34 | -0.19R | -0.07R | -0.10R | SUI | 2026-12-28 01:26 |
| V3 | 1h | FAILED | 439 | 36 | -0.04R | +0.02R | +0.06R | BNB, SOL, SUI, XRP | 2026-12-28 01:26 |
| V4 | 1h | FAILED | 1194 | 33 | -0.07R | -0.01R | -0.01R | BNB, BTC, XRP | 2026-12-28 01:26 |
| V5 | 30m | FAILED | 1696 | 34 | -0.17R | -0.07R | -0.14R | SUI | 2026-12-28 01:26 |
| V5 | 15m | FAILED | 1966 | 32 | -0.25R | -0.11R | -0.21R | - | 2026-12-28 01:26 |

## 9. Liquidity sweep + structure shift

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 5 | 40 | -0.18R | -0.14R | +0.27R | - | 2026-12-29 01:21 |
| V2 | 1h | BACKTESTING | 11 | 36 | -0.31R | -0.27R | +0.15R | - | 2026-12-29 01:21 |
| V2 | 30m | FAILED | 30 | 37 | -0.07R | -0.00R | +0.23R | SOL | 2026-12-29 01:21 |
| V2 | 15m | FAILED | 86 | 33 | -0.25R | -0.16R | -0.27R | XRP | 2026-12-29 01:21 |
| V3 | 4h | BACKTESTING | 1 | 0 | -1.02R | -1.00R | +0.00R | - | 2026-12-29 01:21 |
| V4 | 4h | BACKTESTING | 5 | 40 | -0.01R | +0.03R | +0.22R | - | 2026-12-29 01:21 |
| V5 | 1h | FAILED | 39 | 36 | -0.25R | -0.20R | -0.44R | XRP | 2026-12-29 01:21 |
| V5 | 30m | FAILED | 89 | 30 | -0.28R | -0.21R | -0.23R | SOL | 2026-12-29 01:21 |
| V5 | 15m | FAILED | 208 | 31 | -0.26R | -0.17R | -0.40R | XRP | 2026-12-29 01:21 |

## 10. Crowding fade (funding + open interest)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| V1 | 4h | BACKTESTING | 3 | 67 | +0.42R | +0.45R | +0.42R | - | 2026-12-30 01:15 |
| V2 | 1h | BACKTESTING | 5 | 80 | +0.56R | +0.59R | +0.56R | - | 2026-12-30 01:15 |
| V2 | 30m | BACKTESTING | 14 | 36 | -0.09R | -0.05R | -0.09R | ZEC | 2026-12-30 01:15 |
| V2 | 15m | BACKTESTING | 14 | 36 | -0.21R | -0.17R | -0.21R | - | 2026-12-30 01:15 |
| V3 | 4h | BACKTESTING | 1 | 100 | +1.97R | +1.99R | +1.97R | - | 2026-12-30 01:15 |
| V4 | 4h | BACKTESTING | 3 | 33 | -0.17R | -0.14R | -0.17R | - | 2026-12-30 01:15 |

## 11. Early momentum (market-wide break, early steps only)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 30m | FAILED | 12190 | 33 | -0.19R | -0.07R | -0.18R | - | 2026-12-26 01:17 |
| V1 | 30m | FAILED | 4407 | 32 | -0.22R | -0.11R | -0.21R | - | 2026-12-26 01:17 |
| V2 | 30m | FAILED | 1182 | 30 | -0.25R | -0.14R | -0.23R | - | 2026-12-26 01:17 |
| V3 | 1h | FAILED | 2589 | 32 | -0.14R | -0.06R | -0.19R | - | 2026-12-26 01:17 |
| V4 | 30m | FAILED | 4034 | 31 | -0.27R | -0.14R | -0.23R | - | 2026-12-26 01:17 |

## 12. Follow the leader (buy the strongest coin when BTC jumps)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 4h | FAILED | 2872 | 41 | -0.01R | +0.03R | -0.14R | BTC, ZEC | 2026-12-30 01:15 |
| V1 | 4h | BACKTESTING | 583 | 43 | +0.10R | +0.13R | +0.16R | SOL, SUI, XRP, ZEC | 2026-12-30 01:15 |
| V2 | 4h | VALIDATION | 506 | 47 | +0.18R | +0.20R | +0.26R | ETH, SOL, SUI, XRP, ZEC | 2026-12-30 01:15 |
| V3 | 1h | FAILED | 850 | 35 | -0.03R | +0.01R | -0.06R | XRP, ZEC | 2026-12-30 01:15 |

## 13. Daily Turtle (55-day breakout, ride the trend)

| Version | TF | Status | Trades | Win % | After fees | Before fees | Test | Positive coins | Tested |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| C | 4h | PAPER_TRADING | 467 | 51 | +0.21R | +0.23R | +0.19R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-30 01:15 |
| V1 | 4h | VALIDATION | 157 | 41 | +1.83R | +1.95R | +1.40R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-30 01:15 |
| V2 | 4h | VALIDATION | 124 | 46 | +2.00R | +2.12R | +2.00R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-30 01:15 |
| V3 | 4h | VALIDATION | 128 | 41 | +1.92R | +2.04R | +1.70R | BNB, BTC, ETH, SOL, SUI, XRP, ZEC | 2026-12-30 01:15 |

