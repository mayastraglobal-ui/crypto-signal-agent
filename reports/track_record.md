# 📈 Signal performance

Updated 2026-12-17 21:11 UTC by the hourly scan.

**Scanner models · all history**. LIVE counts approved signals at entry. These results do not establish account profit. See the journal for Telegram records and /fills on your PC.

| Stage | Logged | Open | Pending | Blocked | Unfilled | Unresolved | Closed | Win % | Avg R | Net R | Max DD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LIVE | 34 | 0 | 0 | 32 | 0 | 0 | 2 | 50.0% | +0.97R | +1.95R | 0.53R |
| PAPER | 199 | 0 | 0 | 0 | 8 | 0 | 191 | 44.5% | +0.21R | +40.23R | 36.59R |
| VALIDATION | 33 | 0 | 0 | 0 | 0 | 0 | 33 | 42.4% | +0.09R | +2.95R | 6.48R |
| TEST | 377 | 2 | 0 | 0 | 26 | 0 | 349 | 36.7% | +0.10R | +35.37R | 47.91R |

643 raw rows · 575 closed across stages · 0 duplicate rows · 0 conflicting rows · 0 unknown stage rows. The last three groups are excluded.
Only closed results count. Net R includes modeled costs. Drawdown uses close order within each stage.

## Drift monitor coverage

The drift monitor covers TEST, PAPER and LIVE. VALIDATION is tracked separately. 'Your alerts' = the setups that could reach your Telegram (versions of one setup counted once); the silent research records are the other positive program pairs GitHub keeps for the research. The alerts actually sent and your ✅ / ❌ are in the journal review.

| Scope | Closed | Win % | Average | Total | Worst drawdown | Longest losing run |
|---|---:|---:|---:|---:|---:|---:|
| **Your alerts** (could reach your Telegram) | 77 | 49 | +0.33R | +25.71R | 10.48R | 11 |
| Silent research records (never sent to you) | 287 | 36 | +0.04R | +12.02R | 42.06R | 17 |
| Monitor universe (excludes VALIDATION) | 542 | 40 | +0.14R | +77.55R | 59.47R | 30 |

## 🚨 Drift monitor

- nothing paused: every strategy's live results are inside what its backtest calls normal.

Warning signs (no pause yet):
- TRD-H4-BREAKOUT-S3@1.0 1h on XRP: 3 losses in a row - in its backtest (45% won) a run that long shows up in 96% of 20-trade periods
- P01-BREAKOUT-V2@1.0 15m on BTC: 3 losses in a row - in its backtest (40% won) a run that long shows up in 97% of 17-trade periods
- TRD-H4-BREAKOUT-S3@1.0 1h on ETH: 4 losses in a row - in its backtest (36% won) a run that long shows up in 90% of 15-trade periods
- P01-BREAKOUT-V2@1.0 1h on BTC: 4 losses in a row - in its backtest (36% won) a run that long shows up in 81% of 12-trade periods
- P01-BREAKOUT-V2@1.0 30m on SOL: 4 losses in a row - in its backtest (37% won) a run that long shows up in 74% of 11-trade periods
- donchian_breakout-VEXIT@1.0 4h on BTC: 4 losses in a row - in its backtest (47% won) a run that long shows up in 44% of 10-trade periods
- donchian_breakout-VEXIT-FDISP@1.0 4h on BTC: 3 losses in a row - in its backtest (48% won) a run that long shows up in 67% of 9-trade periods
- donchian_breakout-VEXIT-S4@1.0 4h on BTC: 5 losses in a row - in its backtest (46% won) a run that long shows up in 21% of 9-trade periods
- P07-SQUEEZE-RETEST-V2@1.0 30m on ETH: 7 losses in a row - in its backtest (34% won) a run that long shows up in 11% of 8-trade periods
- P01-BREAKOUT-V1@1.0 4h on SUI: 3 losses in a row - in its backtest (36% won) a run that long shows up in 59% of 5-trade periods
- P01-BREAKOUT-V5@1.0 1h on ETH: 5 losses in a row - in its backtest (33% won) a run that long shows up in 13% of 5-trade periods
- P12-LEADER-V3@1.0 1h on ZEC: 5 losses in a row - in its backtest (45% won) a run that long shows up in 5% of 5-trade periods
- donchian_breakout-VEXIT-S4@1.0 4h on SUI: 3 losses in a row - in its backtest (38% won) a run that long shows up in 56% of 5-trade periods
- P01-BREAKOUT-V2@1.0 1h on SOL: 4 losses in a row - in its backtest (34% won) a run that long shows up in 19% of 4-trade periods
- P01-BREAKOUT-V2@1.0 30m on SUI: 4 losses in a row - in its backtest (38% won) a run that long shows up in 15% of 4-trade periods
- donchian_breakout-VEXIT-FDISP-S2@1.0 4h on ETH: 4 losses in a row - in its backtest (46% won) a run that long shows up in 8% of 4-trade periods
- donchian_breakout-VEXIT-FRETEST@1.0 4h on ETH: 4 losses in a row - in its backtest (48% won) a run that long shows up in 7% of 4-trade periods
- P01-BREAKOUT-V3@1.0 4h on BTC: 3 losses in a row - in its backtest (51% won) a run that long shows up in 12% of 3-trade periods
- P01-BREAKOUT-V3@1.0 4h on ETH: 3 losses in a row - in its backtest (43% won) a run that long shows up in 19% of 3-trade periods
- donchian_breakout-VEXIT-FDISP-S2@1.0 4h on SUI: 3 losses in a row - in its backtest (38% won) a run that long shows up in 24% of 3-trade periods
- donchian_breakout-VEXIT-FRETEST@1.0 4h on SUI: 3 losses in a row - in its backtest (28% won) a run that long shows up in 37% of 3-trade periods

## Per strategy and coin (pooled drift sample vs 5-year backtest)

| Strategy | TF | Coin | Latest stage | Eligible | Closed | Win % | Model avg | Backtest avg | Total | Worst DD | Check |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---|
| TRD-H4-BREAKOUT-S3 | 1h | XRP | 🟡 PAPER | ✅ yes | 20 | 50 | +0.64R | +0.31R | +12.87R | 4.20R | ⚠️ watch |
| donchian_breakout-VEXIT | 4h | BTC | 🟢 LIVE | ✅ yes | 10 | 50 | +0.78R | +0.53R | +7.82R | 3.33R | ⚠️ watch |
| donchian_breakout-VEXIT-FDISP | 4h | BTC | 🟡 PAPER | ✅ yes | 9 | 56 | +0.93R | +0.55R | +8.35R | 2.80R | ⚠️ watch |
| donchian_breakout-VEXIT-S4 | 4h | BTC | 🟡 PAPER | ✅ yes | 9 | 44 | +0.60R | +0.46R | +5.40R | 4.38R | ⚠️ watch |
| P01-BREAKOUT-V1 | 4h | SUI | 🔵 TEST | ✅ yes | 5 | 20 | -0.31R | +0.19R | -1.56R | 1.85R | ⚠️ watch |
| donchian_breakout-VEXIT-S4 | 4h | SUI | 🟡 PAPER | ✅ yes | 5 | 20 | -0.40R | +0.18R | -2.02R | 2.23R | ⚠️ watch |
| donchian_breakout-VEXIT-FDISP-S2 | 4h | ETH | 🟡 PAPER | ✅ yes | 4 | 0 | -1.03R | +0.43R | -4.11R | 4.11R | ⚠️ watch |
| donchian_breakout-VEXIT-FRETEST | 4h | ETH | 🟡 PAPER | ✅ yes | 4 | 0 | -1.02R | +0.45R | -4.10R | 4.10R | ⚠️ watch |
| P01-BREAKOUT-V3 | 4h | BTC | 🔵 TEST | ✅ yes | 3 | 0 | -0.84R | +0.56R | -2.51R | 2.51R | ⚠️ watch |
| donchian_breakout-VEXIT-FDISP-S2 | 4h | SUI | 🟡 PAPER | ✅ yes | 3 | 0 | -0.86R | +0.14R | -2.59R | 2.59R | ⚠️ watch |
| donchian_breakout-VEXIT-FRETEST | 4h | SUI | 🟡 PAPER | ✅ yes | 3 | 0 | -0.74R | +0.09R | -2.22R | 2.22R | ⚠️ watch |
| TRD-H4-BREAKOUT-S3 | 1h | BTC | 🟡 PAPER | ✅ yes | 27 | 52 | +0.52R | +0.34R | +13.92R | 5.32R | ✅ |
| P01-BREAKOUT-V2 | 30m | BTC | 🟡 PAPER | ✅ yes | 13 | 46 | +0.41R | +0.10R | +5.28R | 2.31R | ✅ |
| P01-BREAKOUT-V1 | 4h | BTC | 🔵 TEST | ✅ yes | 12 | 50 | +0.69R | +0.38R | +8.24R | 2.51R | ✅ |
| donchian_breakout-VEXIT | 4h | XRP | 🟡 PAPER | ✅ yes | 10 | 70 | +0.96R | +0.14R | +9.57R | 1.03R | ✅ |
| donchian_breakout | 4h | BTC | 🟡 PAPER | ✅ yes | 9 | 78 | +0.64R | +0.27R | +5.78R | 1.08R | ✅ |
| P01-BREAKOUT-V1 | 4h | ETH | 🔵 TEST | ✅ yes | 8 | 25 | -0.35R | +0.24R | -2.77R | 4.18R | ✅ |
| P01-BREAKOUT-V3 | 4h | XRP | 🔵 TEST | ✅ yes | 8 | 62 | +1.17R | +0.27R | +9.39R | 1.02R | ✅ |
| donchian_breakout-VEXIT | 4h | ETH | 🟡 PAPER | ✅ yes | 8 | 50 | +0.52R | +0.32R | +4.14R | 3.10R | ✅ |
| donchian_breakout | 4h | ETH | 🟡 PAPER | ✅ yes | 8 | 62 | +0.18R | +0.19R | +1.42R | 2.06R | ✅ |
| donchian_breakout-VEXIT-FDISP | 4h | ETH | 🟡 PAPER | ✅ yes | 7 | 43 | +0.24R | +0.37R | +1.68R | 3.10R | ✅ |
| donchian_breakout-VEXIT-FDISP | 4h | XRP | 🟢 LIVE | ✅ yes | 7 | 86 | +1.65R | +0.26R | +11.51R | 1.03R | ✅ |
| donchian_breakout-VEXIT-S4 | 4h | ETH | 🟡 PAPER | ✅ yes | 7 | 29 | -0.17R | +0.37R | -1.18R | 3.62R | ✅ |
| donchian_breakout-VEXIT | 4h | SOL | 🟡 PAPER | ✅ yes | 7 | 43 | -0.05R | +0.23R | -0.37R | 2.08R | ✅ |
| donchian_breakout | 4h | SOL | 🟡 PAPER | ✅ yes | 7 | 57 | -0.16R | +0.21R | -1.10R | 2.08R | ✅ |
| donchian_breakout-VEXIT-FRETEST | 4h | BTC | 🟡 PAPER | ✅ yes | 5 | 40 | +0.22R | +0.58R | +1.12R | 1.80R | ✅ |
| P01-BREAKOUT-V3 | 4h | SUI | 🔵 TEST | ✅ yes | 4 | 25 | -0.20R | +0.34R | -0.80R | 1.08R | ✅ |
| donchian_breakout-VEXIT-FDISP | 4h | SUI | 🟡 PAPER | ✅ yes | 4 | 25 | -0.28R | +0.19R | -1.13R | 1.35R | ✅ |
| donchian_breakout-VEXIT | 4h | SUI | 🟡 PAPER | ✅ yes | 4 | 25 | -0.28R | +0.13R | -1.13R | 1.35R | ✅ |
| P01-BREAKOUT-V4 | 4h | SUI | 🔵 TEST | ✅ yes | 3 | 33 | -0.18R | +0.25R | -0.54R | 2.06R | ✅ |
| P07-SQUEEZE-RETEST-V1 | 4h | BTC | 🔵 TEST | ✅ yes | 3 | 67 | +1.28R | +0.26R | +3.83R | 1.11R | ✅ |
| donchian_breakout-VEXIT-FDISP-S2 | 4h | BTC | 🟡 PAPER | ✅ yes | 3 | 33 | +0.14R | +0.50R | +0.41R | 2.07R | ✅ |
| donchian_breakout-VEXIT-FDISP | 4h | SOL | 🟡 PAPER | ✅ yes | 3 | 33 | -0.58R | +0.19R | -1.75R | 2.08R | ✅ |
| donchian_breakout-VEXIT-FRETEST | 4h | XRP | 🟡 PAPER | ✅ yes | 3 | 33 | +0.30R | +0.18R | +0.89R | 1.60R | ✅ |
| donchian_breakout-VEXIT-S4 | 4h | SOL | 🟡 PAPER | ✅ yes | 3 | 33 | -0.45R | +0.23R | -1.35R | 1.69R | ✅ |
| donchian_breakout-VEXIT-S4 | 4h | SOL | 🟡 PAPER | ✅ yes | 3 | 33 | +0.12R | +0.29R | +0.37R | 2.08R | ✅ |
| donchian_breakout-VEXIT-S4 | 4h | XRP | 🟡 PAPER | ✅ yes | 3 | 100 | +1.38R | +0.12R | +4.14R | 0.00R | ✅ |
| P01-BREAKOUT-V1 | 4h | SOL | 🔵 TEST | ✅ yes | 2 | 50 | -0.09R | +0.32R | -0.18R | 0.65R | ✅ |
| P01-BREAKOUT-V4 | 4h | SOL | 🔵 TEST | ✅ yes | 2 | 50 | +0.23R | +0.33R | +0.47R | 1.03R | ✅ |
| P07-SQUEEZE-RETEST-V3 | 4h | BTC | 🔵 TEST | ✅ yes | 2 | 100 | +2.47R | +0.46R | +4.94R | 0.00R | ✅ |
| P12-LEADER-V1 | 4h | ZEC | 🔵 TEST | ✅ yes | 2 | 0 | -1.02R | +0.40R | -2.05R | 2.05R | ✅ |
| donchian_breakout-VEXIT-FDISP-FRETEST | 4h | BTC | 🟡 PAPER | ✅ yes | 2 | 50 | +0.73R | +0.70R | +1.46R | 1.03R | ✅ |
| donchian_breakout-VEXIT-FDISP-FRETEST | 4h | ETH | 🟡 PAPER | ✅ yes | 2 | 0 | -1.02R | +0.57R | -2.04R | 2.04R | ✅ |
| donchian_breakout-VEXIT-FDISP-S2 | 4h | BNB | 🟡 PAPER | ✅ yes | 2 | 0 | -0.60R | +0.10R | -1.19R | 1.19R | ✅ |
| donchian_breakout-VEXIT-FDISP-S2 | 4h | XRP | 🟡 PAPER | ✅ yes | 2 | 100 | +2.48R | +0.21R | +4.96R | 0.00R | ✅ |
| donchian_breakout-VEXIT-S4 | 4h | BNB | 🟡 PAPER | ✅ yes | 2 | 50 | +0.38R | +0.24R | +0.76R | 0.17R | ✅ |
| donchian_breakout-VEXIT-S4 | 4h | ETH | 🟡 PAPER | ✅ yes | 2 | 50 | +0.70R | +0.43R | +1.40R | 1.05R | ✅ |
| P01-BREAKOUT-V1-FRETEST | 4h | BTC | 🟡 PAPER | ✅ yes | 1 | 0 | -1.03R | +0.47R | -1.03R | 1.03R | ✅ |
| P01-BREAKOUT-V1-FRETEST | 4h | ETH | 🟡 PAPER | ✅ yes | 1 | 0 | -1.03R | +0.27R | -1.03R | 1.03R | ✅ |
| P01-BREAKOUT-V1-FRETEST | 4h | XRP | 🟡 PAPER | ✅ yes | 1 | 0 | -1.04R | +0.14R | -1.04R | 1.04R | ✅ |
| P01-BREAKOUT-V1 | 4h | BNB | 🔵 TEST | ✅ yes | 1 | 0 | -0.00R | +0.16R | -0.00R | 0.00R | ✅ |
| P01-BREAKOUT-V4 | 4h | BNB | 🔵 TEST | ✅ yes | 1 | 100 | +1.80R | +0.19R | +1.80R | 0.00R | ✅ |
| P02-EMA-PULLBACK-V4 | 4h | BTC | 🔵 TEST | ✅ yes | 1 | 100 | +3.77R | +0.21R | +3.77R | 0.00R | ✅ |
| P05-RANGE-REVERSAL-V4 | 4h | SOL | 🔵 TEST | ✅ yes | 1 | 0 | -1.06R | +0.24R | -1.06R | 1.06R | ✅ |
| P07-SQUEEZE-RETEST-V1 | 4h | SOL | 🔵 TEST | ✅ yes | 1 | 0 | -1.05R | +0.12R | -1.05R | 1.05R | ✅ |
| P07-SQUEEZE-RETEST-V3 | 4h | XRP | 🔵 TEST | ✅ yes | 1 | 100 | +2.47R | +0.18R | +2.47R | 0.00R | ✅ |
| P07-SQUEEZE-RETEST-V4 | 4h | BNB | 🔵 TEST | ✅ yes | 1 | 100 | +2.07R | +0.15R | +2.07R | 0.00R | ✅ |
| P07-SQUEEZE-RETEST-V4 | 4h | BTC | 🔵 TEST | ✅ yes | 1 | 0 | -1.11R | +0.43R | -1.11R | 1.11R | ✅ |
| donchian_breakout-VEXIT-FDISP-FRETEST | 4h | BNB | 🟡 PAPER | ✅ yes | 1 | 100 | +0.12R | +0.17R | +0.12R | 0.00R | ✅ |
| donchian_breakout-VEXIT-FDISP-FRETEST | 4h | XRP | 🟡 PAPER | ✅ yes | 1 | 100 | +2.49R | +0.40R | +2.49R | 0.00R | ✅ |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST | 4h | BTC | 🟡 PAPER | ✅ yes | 1 | 0 | -1.03R | +0.55R | -1.03R | 1.03R | ✅ |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST | 4h | ETH | 🟡 PAPER | ✅ yes | 1 | 0 | -1.03R | +0.41R | -1.03R | 1.03R | ✅ |
| donchian_breakout-VEXIT-FDISP-S1 | 4h | BTC | 🟡 PAPER | ✅ yes | 1 | 0 | -1.03R | +0.43R | -1.03R | 1.03R | ✅ |
| donchian_breakout-VEXIT-FDISP-S1 | 4h | ETH | 🟡 PAPER | ✅ yes | 1 | 0 | -1.03R | +0.29R | -1.03R | 1.03R | ✅ |
| donchian_breakout-VEXIT-FDISP | 4h | BNB | 🟡 PAPER | ✅ yes | 1 | 100 | +0.93R | +0.15R | +0.93R | 0.00R | ✅ |
| donchian_breakout-VEXIT-FRETEST | 4h | BNB | 🟡 PAPER | ✅ yes | 1 | 100 | +0.12R | +0.21R | +0.12R | 0.00R | ✅ |
| donchian_breakout-VEXIT-S4-FRETEST-S4 | 4h | BTC | 🟡 PAPER | ✅ yes | 1 | 0 | -1.03R | +0.49R | -1.03R | 1.03R | ✅ |
| donchian_breakout-VEXIT-S4-FRETEST-S4 | 4h | ETH | 🟡 PAPER | ✅ yes | 1 | 0 | -1.03R | +0.46R | -1.03R | 1.03R | ✅ |
| donchian_breakout-VEXIT-S4-FRETEST-S4 | 4h | XRP | 🟡 PAPER | ✅ yes | 1 | 0 | -1.04R | +0.16R | -1.04R | 1.04R | ✅ |
| donchian_breakout-VEXIT-S4 | 4h | XRP | 🟡 PAPER | ✅ yes | 1 | 0 | -0.81R | +0.12R | -0.81R | 0.81R | ✅ |
| donchian_breakout-VEXIT | 4h | BNB | 🟡 PAPER | ✅ yes | 1 | 100 | +0.93R | +0.29R | +0.93R | 0.00R | ✅ |
| donchian_breakout-VEXIT | 4h | ZEC | 🟡 PAPER | ✅ yes | 1 | 0 | -1.01R | +0.06R | -1.01R | 1.01R | ✅ |
| donchian_breakout | 4h | BNB | 🟡 PAPER | ✅ yes | 1 | 100 | +1.24R | +0.21R | +1.24R | 0.00R | ✅ |
| P01-BREAKOUT-V5 | 30m | SUI | 🔵 TEST | silent | 8 | 0 | -0.98R | +0.01R | -7.86R | 7.86R | 🚨 paused |
| P01-BREAKOUT-V2 | 15m | BTC | 🔵 TEST | silent | 17 | 35 | -0.15R | +0.11R | -2.54R | 7.88R | ⚠️ watch |
| TRD-H4-BREAKOUT-S3 | 1h | ETH | 🔵 TEST | silent | 15 | 33 | +0.11R | +0.06R | +1.61R | 3.17R | ⚠️ watch |
| P01-BREAKOUT-V2 | 1h | BTC | 🔵 TEST | silent | 12 | 33 | -0.18R | +0.11R | -2.21R | 4.24R | ⚠️ watch |
| P01-BREAKOUT-V2 | 30m | SOL | 🔵 TEST | silent | 11 | 18 | -0.47R | +0.08R | -5.14R | 5.14R | ⚠️ watch |
| P07-SQUEEZE-RETEST-V2 | 30m | ETH | 🔵 TEST | silent | 8 | 12 | -0.85R | +0.03R | -6.80R | 7.35R | ⚠️ watch |
| P01-BREAKOUT-V5 | 1h | ETH | 🔵 TEST | silent | 5 | 0 | -0.92R | +0.01R | -4.59R | 4.59R | ⚠️ watch |
| P12-LEADER-V3 | 1h | ZEC | 🔵 TEST | silent | 5 | 0 | -1.04R | +0.27R | -5.22R | 5.22R | ⚠️ watch |
| P01-BREAKOUT-V2 | 1h | SOL | 🔵 TEST | silent | 4 | 0 | -0.92R | +0.03R | -3.68R | 3.68R | ⚠️ watch |
| P01-BREAKOUT-V2 | 30m | SUI | 🔵 TEST | silent | 4 | 0 | -1.06R | +0.11R | -4.23R | 4.23R | ⚠️ watch |
| P01-BREAKOUT-V3 | 4h | ETH | 🔵 TEST | silent | 3 | 0 | -1.03R | +0.19R | -3.08R | 3.08R | ⚠️ watch |
| P04-MACD-SUPERTREND-V5 | 30m | XRP | 🔵 TEST | silent | 20 | 40 | +0.20R | +0.03R | +3.93R | 5.69R | ✅ |
| P01-BREAKOUT-V2 | 30m | ETH | 🔵 TEST | silent | 11 | 36 | -0.04R | +0.14R | -0.45R | 4.22R | ✅ |
| P03-FIB-PULLBACK-V5 | 1h | SOL | 🔵 TEST | silent | 10 | 40 | +0.13R | +0.04R | +1.30R | 3.63R | ✅ |
| P04-MACD-SUPERTREND-V2 | 15m | ETH | 🔵 TEST | silent | 10 | 40 | +0.18R | +0.04R | +1.78R | 4.43R | ✅ |
| TRD-H4-BREAKOUT-S3 | 1h | SOL | 🔵 TEST | silent | 9 | 33 | -0.04R | +0.19R | -0.32R | 2.15R | ✅ |
| P01-BREAKOUT-V5 | 1h | SUI | 🔵 TEST | silent | 7 | 14 | -0.57R | +0.06R | -4.01R | 5.05R | ✅ |
| P03-FIB-PULLBACK-V5 | 1h | SUI | 🔵 TEST | silent | 7 | 43 | +0.23R | +0.03R | +1.57R | 4.31R | ✅ |
| P04-MACD-SUPERTREND-V2 | 30m | XRP | 🔵 TEST | silent | 5 | 80 | +1.19R | +0.17R | +5.95R | 1.04R | ✅ |
| P04-MACD-SUPERTREND-V5 | 30m | SUI | 🔵 TEST | silent | 5 | 60 | +0.73R | +0.01R | +3.65R | 2.16R | ✅ |
| P08-SESSION-BREAKOUT-V1 | 1h | BTC | 🔵 TEST | silent | 5 | 20 | -0.32R | +0.04R | -1.60R | 2.08R | ✅ |
| P08-SESSION-BREAKOUT-V4 | 1h | BTC | 🔵 TEST | silent | 5 | 40 | +0.10R | +0.03R | +0.49R | 1.12R | ✅ |
| P01-BREAKOUT-V4 | 4h | ETH | 🔵 TEST | silent | 4 | 50 | +0.31R | +0.21R | +1.25R | 1.05R | ✅ |
| TRD-H4-BREAKOUT-S3 | 1h | SUI | 🔵 TEST | silent | 4 | 50 | +0.35R | +0.05R | +1.39R | 2.07R | ✅ |
| P01-BREAKOUT-V1 | 4h | XRP | 🔵 TEST | silent | 3 | 33 | +0.26R | +0.09R | +0.77R | 1.72R | ✅ |
| P01-BREAKOUT-V4 | 4h | XRP | 🔵 TEST | silent | 3 | 33 | +0.06R | +0.07R | +0.18R | 2.06R | ✅ |
| P04-MACD-SUPERTREND-V2 | 1h | SOL | 🔵 TEST | silent | 3 | 33 | +0.10R | +0.04R | +0.31R | 1.07R | ✅ |
| P04-MACD-SUPERTREND-V2 | 30m | BTC | 🔵 TEST | silent | 3 | 67 | +1.25R | +0.02R | +3.76R | 0.08R | ✅ |
| P04-MACD-SUPERTREND-V2 | 30m | SUI | 🔵 TEST | silent | 3 | 67 | +0.82R | +0.18R | +2.45R | 0.90R | ✅ |
| P08-SESSION-BREAKOUT-V2 | 30m | SOL | 🔵 TEST | silent | 3 | 67 | +0.81R | +0.06R | +2.43R | 1.04R | ✅ |
| P01-BREAKOUT-V2 | 15m | SUI | 🔵 TEST | silent | 2 | 0 | -1.12R | +0.00R | -2.24R | 2.24R | ✅ |
| P01-BREAKOUT-V2 | 1h | SUI | 🔵 TEST | silent | 2 | 50 | +0.01R | +0.13R | +0.02R | 1.03R | ✅ |
| P04-MACD-SUPERTREND-V1 | 4h | ETH | 🔵 TEST | silent | 2 | 50 | +0.72R | +0.17R | +1.44R | 1.03R | ✅ |
| P04-MACD-SUPERTREND-V1 | 4h | ZEC | 🔵 TEST | silent | 2 | 0 | -1.02R | +0.12R | -2.04R | 2.04R | ✅ |
| P08-SESSION-BREAKOUT-V2 | 30m | SUI | 🔵 TEST | silent | 2 | 50 | +0.71R | +0.11R | +1.42R | 1.04R | ✅ |
| P12-LEADER-V1 | 4h | SUI | 🔵 TEST | silent | 2 | 50 | -0.45R | +0.01R | -0.90R | 1.03R | ✅ |
| P12-LEADER-V3 | 1h | XRP | 🔵 TEST | silent | 2 | 100 | +1.96R | +0.07R | +3.92R | 0.00R | ✅ |
| P01-BREAKOUT-V2 | 15m | XRP | 🔵 TEST | silent | 1 | 0 | -1.19R | -0.02R | -1.19R | 1.19R | ✅ |
| P01-BREAKOUT-V5 | 1h | BTC | 🔵 TEST | silent | 1 | 0 | -1.15R | +0.02R | -1.15R | 1.15R | ✅ |
| P02-EMA-PULLBACK-V1 | 4h | ZEC | 🔵 TEST | silent | 1 | 0 | -0.46R | +0.04R | -0.46R | 0.46R | ✅ |
| P03-FIB-PULLBACK-V2 | 1h | SUI | 🔵 TEST | silent | 1 | 100 | +2.48R | +0.04R | +2.48R | 0.00R | ✅ |
| P04-MACD-SUPERTREND-V2 | 1h | BTC | 🔵 TEST | silent | 1 | 100 | +2.49R | +0.01R | +2.49R | 0.00R | ✅ |
| P04-MACD-SUPERTREND-V2 | 1h | XRP | 🔵 TEST | silent | 1 | 0 | -1.05R | +0.06R | -1.05R | 1.05R | ✅ |
| P04-MACD-SUPERTREND-V3 | 4h | ETH | 🔵 TEST | silent | 1 | 0 | -1.03R | +0.27R | -1.03R | 1.03R | ✅ |
| P04-MACD-SUPERTREND-V4 | 4h | ZEC | 🔵 TEST | silent | 1 | 0 | -1.02R | +0.22R | -1.02R | 1.02R | ✅ |
| P07-SQUEEZE-RETEST-V1 | 4h | ETH | 🔵 TEST | silent | 1 | 100 | +2.48R | +0.09R | +2.48R | 0.00R | ✅ |
| P07-SQUEEZE-RETEST-V2 | 1h | BTC | 🔵 TEST | silent | 1 | 0 | -1.05R | +0.06R | -1.05R | 1.05R | ✅ |
| P07-SQUEEZE-RETEST-V2 | 1h | XRP | 🔵 TEST | silent | 1 | 0 | -1.05R | +0.04R | -1.05R | 1.05R | ✅ |
| P07-SQUEEZE-RETEST-V5 | 1h | ZEC | 🔵 TEST | silent | 1 | 0 | -0.49R | +0.01R | -0.49R | 0.49R | ✅ |
| P08-SESSION-BREAKOUT-V2 | 15m | SUI | 🔵 TEST | silent | 1 | 0 | -1.06R | +0.05R | -1.06R | 1.06R | ✅ |
| P08-SESSION-BREAKOUT-V2 | 30m | XRP | 🔵 TEST | silent | 1 | 100 | +2.44R | +0.07R | +2.44R | 0.00R | ✅ |
| P08-SESSION-BREAKOUT-V3 | 1h | SOL | 🔵 TEST | silent | 1 | 100 | +1.53R | +0.19R | +1.53R | 0.00R | ✅ |
| P08-SESSION-BREAKOUT-V4 | 1h | XRP | 🔵 TEST | silent | 1 | 0 | -1.07R | +0.08R | -1.07R | 1.07R | ✅ |

## Monitor sample (excludes VALIDATION, modeled R)

| Closed | Running total |
|---|---:|
| 2026-11-23 11:59 | +62.59R |
| 2026-11-23 11:59 | +59.33R |
| 2026-11-23 15:59 | +61.30R |
| 2026-12-01 03:59 | +61.09R |
| 2026-12-03 14:59 | +55.13R |
| 2026-12-04 22:59 | +56.22R |
| 2026-12-04 22:59 | +78.53R |
| 2026-12-04 23:59 | +99.34R |
| 2026-12-04 23:59 | +121.73R |
| 2026-12-05 14:29 | +122.65R |
| 2026-12-05 17:59 | +114.39R |
| 2026-12-06 15:59 | +108.02R |
| 2026-12-07 07:59 | +106.36R |
| 2026-12-09 15:59 | +104.81R |
| 2026-12-14 23:59 | +100.32R |
| 2026-12-16 19:59 | +98.78R |
| 2026-12-17 03:59 | +97.12R |
| 2026-12-17 07:59 | +87.86R |
| 2026-12-17 11:59 | +78.58R |
| 2026-12-17 11:59 | +77.55R |
