# Crypto Signal Report

**Updated:** 2026-12-05 14:11 Beijing time (2026-12-05 06:11 UTC) · data: Binance · 7 coins scanned

> Signals only - not financial advice. Paper-trade first. Never risk money you cannot afford to lose.

**Storage:** repository 47.6 MB (GitHub) · large files of this run 9.3 MB, published to branch `live-reports` (replaced every run, no history)

```
POSITION BOOK — 2026-12-05 06:11 UTC / 2026-12-05 14:11 Beijing
Active:    BTC · SHORT · 4h · donchian_breakout-VEXIT v1.0 · entry 45,500.00 · stop 50,156.86 · open +0.29R · HOLD
Awaiting:  none
Limit:     BTC · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 49,771.64 · 2/5 candles waited | SOL · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 63.3139 · 2/5 candles waited | BTC · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 46,664.22 · 1/5 candles waited | ETH · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 1,446.62 · 1/5 candles waited | SOL · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 59.0861 · 1/5 candles waited | XRP · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 0.752614 · 1/5 candles waited | BNB · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 440.3084 · 1/5 candles waited | BNB · SHORT · 4h · donchian_breakout-VEXIT-FDISP-FRETEST (PAPER_TRADING) · limit 440.3084 · 1/5 candles waited | SUI · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 0.570882 · 1/5 candles waited
Paper:     BTC · SHORT · 4h · donchian_breakout-VEXIT-FRETEST v1.0 · entry 51,575.43 · stop 51,575.43 · open +1.96R · HOLD - stop at breakeven (PAPER_TRADING) | BTC · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 50,624.86 · stop 50,624.86 · open +1.71R · HOLD - stop at breakeven (VALIDATION) | BTC · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 48,786.33 · stop 52,727.57 · open +1.18R · HOLD · watch: regime changed STRONG_BEAR -> EXPANSION (VALIDATION) | SOL · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 62.1300 · stop 62.1300 · open +1.24R · HOLD - stop at breakeven · watch: regime changed WEAK_BEAR -> EXPANSION (VALIDATION) | BTC · SHORT · 1h · TRD-H4-BREAKOUT-S3 v1.0 · entry 46,018.56 · stop 48,702.48 · open +0.64R · HOLD (PAPER_TRADING) | BTC · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 45,500.00 · stop 50,156.86 · open +0.29R · HOLD (VALIDATION) | ETH · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 1,414.43 · stop 1,543.20 · open +0.19R · HOLD (VALIDATION) | XRP · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 0.7356 · stop 0.803657 · open +0.23R · HOLD (VALIDATION) | BNB · SHORT · 4h · donchian_breakout-VEXIT-FDISP-S2 v1.0 · entry 430.4700 · stop 469.8235 · open +0.03R · HOLD (PAPER_TRADING) | BNB · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 430.4700 · stop 469.8235 · open +0.03R · HOLD (VALIDATION) | SUI · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 0.5556 · stop 0.616729 · open +0.10R · HOLD · watch: regime changed WEAK_BEAR -> EXPANSION (VALIDATION) | BNB · SHORT · 4h · donchian_breakout-VEXIT-FDISP-S2 v1.0 · entry 429.4800 · stop 468.2197 · open -0.00R · HOLD (PAPER_TRADING) | BTC · SHORT · 4h · donchian_breakout-VEXIT-S4 v1.0 · entry 45,500.00 · stop 50,156.86 · open +0.29R · HOLD (PAPER_TRADING) | ETH · SHORT · 4h · donchian_breakout-VEXIT-S4 v1.0 · entry 1,414.43 · stop 1,543.20 · open +0.19R · HOLD (PAPER_TRADING) | SOL · SHORT · 4h · donchian_breakout-VEXIT-S4 v1.0 · entry 57.6100 · stop 63.5145 · open +0.23R · HOLD (PAPER_TRADING) | BNB · SHORT · 4h · donchian_breakout-VEXIT-S4 v1.0 · entry 430.4800 · stop 469.8335 · open +0.03R · HOLD (PAPER_TRADING) | XRP · SHORT · 4h · donchian_breakout-VEXIT-S4 v1.0 · entry 0.7357 · stop 0.803757 · open +0.24R · HOLD (PAPER_TRADING) | SUI · SHORT · 4h · donchian_breakout-VEXIT-S4 v1.0 · entry 0.5557 · stop 0.616829 · open +0.10R · HOLD · watch: regime changed WEAK_BEAR -> EXPANSION (PAPER_TRADING)
Closed:    none
Day: +0.00R (limit -3R) · Week: +2.48R (limit -6R) · Heat: 1/3
Risk:      no halt · risk per trade 0.5% · NEXT EVENT FOMC decision (Dec 8-9 meeting) + press conference 2026-12-09 19:00 UTC
```
Paper = signals of PAPER_TRADING / VALIDATION versions (tracked; PAPER_TRADING ones get PAPER emails). The day / week limits, heat and event blackout are enforced on live (APPROVED) entries by the risk engine (section 2d). Every state change: `reports/position_events.csv`.

## 0. Data check
- **System: GOOD** - all data passed the checks - signals allowed (all checks passed)
- **Price cross-check** Binance vs OKX: largest difference 0.04% (limit 0.5%)
- All 7 coins passed every check on every timeframe.
- 55 small note(s) (e.g. unfinished candles ignored) - see `reports/data_quality.json`

### 0b. Futures market data (funding, open interest, long/short, taker) - Phase 17 C
Checked 2026-12-05 06:10 UTC. History is saved every hour from now on (exchanges keep only ~30 days).

Every building block reads ONE series, the main source (OKX), in backtests and live; Binance is kept as a separate research series and never mixed in (their levels differ).

| Coin | State | Main source | Main history | Funding now | Long/short | Taker buy/sell | Liquidated 24h (longs / shorts) | Problems |
|---|---|---|---|---|---|---|---|---|
| BTC | GOOD | okx | 2416 h since 2026-08-26 | -0.0012% | 2.68 | 0.91 | $120.1M / $54.6M | - |
| ETH | GOOD | okx | 2416 h since 2026-08-26 | +0.0051% | 3.98 | 0.92 | $50.7M / $22.7M | - |
| SOL | GOOD | okx | 2416 h since 2026-08-26 | -0.0037% | 3.54 | - | $18.6M / $4.2M | - |
| BNB | GOOD | okx | 2416 h since 2026-08-26 | +0.0063% | 1.80 | 0.86 | $3.7M / $9k | - |
| XRP | GOOD | okx | 2416 h since 2026-08-26 | -0.0024% | 2.61 | 1.02 | $9.9M / $973k | - |
| ZEC | GOOD | okx | 2416 h since 2026-08-26 | -0.0037% | 0.89 | - | $11.8M / $13.8M | - |
| SUI | GOOD | okx | 2416 h since 2026-08-26 | -0.0224% | 2.76 | 1.34 | $2.1M / $115k | - |

*Liquidations (2026-10-28): OKX keeps only about a day, so they are recorded every hour from now on (`reports/liquidations.csv.gz`, 5-minute buckets). Record only - no strategy uses them yet.*

*Binance futures API: blocked from GitHub's servers (HTTP 451) - expected, not a problem. The main series (OKX) is complete; Binance research history comes from the data.binance.vision files.*

## 0b. Coins this run
- **Signal coins (7/7)** - only these can give signals: **BTC**, **ETH**, **SOL**, **BNB**, **XRP**, **ZEC**, **SUI**
- **Your coins only:** BTC, ETH, SOL, BNB, XRP, ZEC, SUI - another coin never gives a signal. Each must pass every rule (volume, spread and depth on OKX USDT perpetuals); a coin that failed joins again after 2 runs in a row.
- **Research only** - backtested, never a signal: none
- **Changes this run** (also written to `memory/universe_log.md`):
  - **EXCLUDED** NVDAB - only 177 days of history (need 180); 7-day average volume $40M < $50M; order book too thin: $167k within 1% (need $250k)
  - **EXCLUDED** UNI - 7-day average volume $33M < $50M; order book too thin: $240k within 1% (need $250k)

| Not eligible | 24h volume | Why |
|---|---|---|
| HYPE | $145M | only 72 days of history (need 180) |
| RWUSD | $87M | only 53 days of history (need 180); 7-day average volume $40M < $50M; behaves like a stablecoin (price stayed within ±0.05% for 30 days) |
| NVDAB | $84M | only 177 days of history (need 180); 7-day average volume $40M < $50M; order book too thin: $167k within 1% (need $250k) |
| UNI | $83M | 7-day average volume $33M < $50M; order book too thin: $240k within 1% (need $250k) |
| U | $80M | 7-day average volume $39M < $50M; behaves like a stablecoin (price stayed within ±0.13% for 30 days) |
| SOXLB | $68M | only 151 days of history (need 180); 7-day average volume $47M < $50M; suspended for the rest of the UTC day (moved more than ±25% earlier today) |
| TRX | $66M | 7-day average volume $31M < $50M |
| LINK | $53M | 7-day average volume $22M < $50M |
| ENA | $52M | 7-day average volume $25M < $50M; spread 0.113% > 0.1%; order book too thin: $250k within 1% (need $250k) |
| ADA | $51M | 7-day average volume $22M < $50M; order book too thin: $153k within 1% (need $250k) |

**Flags (not excluded):** BTC: possible wash volume: 24h volume is 7,341x the 1% order-book depth (flag only, not excluded); ETH: possible wash volume: 24h volume is 2,163x the 1% order-book depth (flag only, not excluded); ZEC: possible wash volume: 24h volume is 2,211x the 1% order-book depth (flag only, not excluded)

*Skipped by your exclusion lists:* DOGE, FDUSD, NEAR, PEPE, RLUSD, USD1, USDC, WBTC (see `config.yaml`)

## 0c. Timeframes loaded
- **Timeframe model B (active):** 1W veto → 1D → 4H → 1H → 30m setup → 15m trigger → 5m entry. Higher timeframes give permission, lower ones give timing; a candle only ever uses higher-timeframe candles that had already closed.
- Models to test later: D (needs 2h)

| Coin | 1W | 1D | 7D | 4H | 1H | 30M | 15M | 5M | Weekly history from | Cross-check |
|---|---|---|---|---|---|---|---|---|---|---|
| BTC | 485 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2017-08 | OK (300 candles) |
| ETH | 485 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2017-08 | OK (300 candles) |
| SOL | 329 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2020-08 | OK (300 candles) |
| BNB | 473 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2017-11 | OK (300 candles) |
| XRP | 448 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2018-04 | OK (300 candles) |
| ZEC | 402 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2019-03 | OK (300 candles) |
| SUI | 187 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2023-05 | OK (300 candles) |

*Candle counts per timeframe. 7D = rolling 7-day candles built from the daily candles. Cross-check = do the bigger candles agree with the smaller candles inside them?*

## 0d. Market features now (1H, newest closed candle)
Measurements only - nothing trades on these yet. Structure = the last confirmed swing labels (HH/HL = up, LH/LL = down). Close location: 0 = closed at the low, 1 = at the high.

| Coin | Structure | Last swing high / low | Close location | Volume vs normal | Candle size vs normal | Last 3 candles |
|---|---|---|---|---|---|---|
| BTC | mixed (HH/LL) | 52,762.3 / 42,000 | 0.10 | 0.64x | 2.62x | bear_reject |
| ETH | down (LH/LL) | 1,597.87 / 1,300 | 0.10 | 0.42x | 2.19x | bear_reject |
| SOL | down (LH/LL) | 68.51 / 52 | 0.21 | 0.56x | 2.44x | bear_reject |
| BNB | down (LH/LL) | 512.5 / 398.65 | 0.07 | 0.69x | 2.78x | bear_reject |
| XRP | down (LH/LL) | 0.8347 / 0.6461 | 0.14 | 0.71x | 2.73x | bull_engulf, bear_reject |
| ZEC | mixed (HH/LL) | 984.18 / 775 | 0.17 | 0.41x | 2.41x | bear_reject |
| SUI | down (LH/LL) | 0.648 / 0.498 | 0.10 | 0.44x | 2.42x | bear_reject |

## 0e. Candle evidence - RESEARCH EVIDENCE, NOT A SIGNAL
Patterns: candle patterns (displacement, engulfing, pin bar) and SMC events (smc_*: sweep of sell-side (bull) / buy-side (bear) liquidity, BOS, CHoCH with displacement, first retrace into a fair value gap).

If you had entered at the NEXT candle's open after each pattern, with a stop 1 ATR away: how often did price reach +1R / +2R / +3R **after costs** before the stop (max 30 candles)? **Random** = the same test on random candles (same coins, same direction, 10x as many). **Verdict** compares +1R with random: 'beats chance' only if better by more than 2 standard errors. **Stopped** = the stop was hit within the time limit (it can happen after +1R was reached, so the columns can add up to more than 100%). Many rows are compared at once, so an occasional 'beats chance' can still be luck - and none of this includes the other rules a real strategy needs.

| TF | Pattern | Entries | +1R | +2R | +3R | Stopped | Random +1R | Random +2R | Verdict | Cost per trade |
|---|---|---|---|---|---|---|---|---|---|---|
| 4h | displacement_up | 546 | 47% | 33% | 25% | 82% | 44% | 29% | can't tell from chance | 0.08R |
| 4h | displacement_down | 620 | 51% | 34% | 25% | 74% | 48% | 34% | can't tell from chance | 0.08R |
| 4h | bull_engulf | 1598 | 44% | 29% | 20% | 81% | 44% | 29% | can't tell from chance | 0.09R |
| 4h | bear_engulf | 1748 | 47% | 32% | 24% | 75% | 49% | 34% | can't tell from chance | 0.09R |
| 4h | bull_reject | 1286 | 42% | 28% | 19% | 80% | 43% | 28% | can't tell from chance | 0.08R |
| 4h | bear_reject | 1136 | 50% | 35% | 25% | 73% | 48% | 34% | can't tell from chance | 0.08R |
| 4h | smc_sweep_bull | 896 | 43% | 26% | 18% | 81% | 43% | 28% | can't tell from chance | 0.08R |
| 4h | smc_sweep_bear | 818 | 45% | 31% | 23% | 76% | 49% | 34% | can't tell from chance | 0.09R |
| 4h | smc_bos_up | 300 | 45% | 29% | 22% | 82% | 44% | 30% | can't tell from chance | 0.09R |
| 4h | smc_bos_down | 371 | 51% | 35% | 26% | 74% | 48% | 34% | can't tell from chance | 0.08R |
| 4h | smc_choch_up | 119 | 50% | 35% | 27% | 82% | 44% | 30% | can't tell from chance | 0.09R |
| 4h | smc_choch_down | 122 | 46% | 28% | 20% | 75% | 49% | 34% | can't tell from chance | 0.09R |
| 4h | smc_fvg_retrace_bull | 886 | 44% | 28% | 20% | 80% | 44% | 29% | can't tell from chance | 0.08R |
| 4h | smc_fvg_retrace_bear | 909 | 48% | 33% | 23% | 73% | 48% | 34% | can't tell from chance | 0.08R |
| 1h | displacement_up | 339 | 45% | 32% | 24% | 78% | 40% | 25% | can't tell from chance | 0.15R |
| 1h | displacement_down | 380 | 41% | 31% | 21% | 81% | 45% | 32% | can't tell from chance | 0.16R |
| 1h | bull_engulf | 1237 | 38% | 24% | 16% | 82% | 39% | 24% | can't tell from chance | 0.17R |
| 1h | bear_engulf | 1261 | 45% | 33% | 24% | 75% | 45% | 32% | can't tell from chance | 0.18R |
| 1h | bull_reject | 901 | 38% | 23% | 17% | 82% | 38% | 24% | can't tell from chance | 0.18R |
| 1h | bear_reject | 872 | 44% | 32% | 25% | 73% | 45% | 32% | can't tell from chance | 0.17R |
| 1h | smc_sweep_bull | 526 | 40% | 24% | 18% | 80% | 39% | 24% | can't tell from chance | 0.17R |
| 1h | smc_sweep_bear | 433 | 37% | 26% | 21% | 77% | 44% | 32% | worse than chance | 0.17R |
| 1h | smc_bos_up | 219 | 47% | 33% | 26% | 80% | 38% | 23% | beats chance | 0.18R |
| 1h | smc_bos_down | 256 | 50% | 36% | 29% | 77% | 46% | 32% | can't tell from chance | 0.16R |
| 1h | smc_choch_up | 76 | 57% | 28% | 16% | 83% | 37% | 23% | beats chance | 0.16R |
| 1h | smc_choch_down | 79 | 38% | 27% | 20% | 81% | 45% | 33% | can't tell from chance | 0.17R |
| 1h | smc_fvg_retrace_bull | 611 | 38% | 22% | 14% | 83% | 39% | 24% | can't tell from chance | 0.16R |
| 1h | smc_fvg_retrace_bear | 662 | 45% | 35% | 28% | 71% | 45% | 32% | can't tell from chance | 0.15R |
| 30m | displacement_up | 257 | 37% | 27% | 16% | 85% | 33% | 19% | can't tell from chance | 0.21R |
| 30m | displacement_down | 338 | 43% | 31% | 25% | 79% | 46% | 34% | can't tell from chance | 0.19R |
| 30m | bull_engulf | 1149 | 34% | 20% | 11% | 85% | 34% | 20% | can't tell from chance | 0.23R |
| 30m | bear_engulf | 1218 | 46% | 34% | 26% | 72% | 46% | 34% | can't tell from chance | 0.24R |
| 30m | bull_reject | 969 | 31% | 18% | 12% | 86% | 34% | 20% | can't tell from chance | 0.23R |
| 30m | bear_reject | 1072 | 47% | 33% | 25% | 72% | 47% | 34% | can't tell from chance | 0.23R |
| 30m | smc_sweep_bull | 515 | 37% | 22% | 15% | 83% | 34% | 20% | can't tell from chance | 0.23R |
| 30m | smc_sweep_bear | 432 | 41% | 27% | 19% | 75% | 45% | 33% | can't tell from chance | 0.22R |
| 30m | smc_bos_up | 202 | 29% | 17% | 9% | 88% | 34% | 20% | can't tell from chance | 0.23R |
| 30m | smc_bos_down | 283 | 49% | 39% | 31% | 75% | 45% | 32% | can't tell from chance | 0.22R |
| 30m | smc_choch_up | 56 | 45% | 29% | 11% | 86% | 34% | 22% | can't tell from chance | 0.21R |
| 30m | smc_choch_down | 61 | 38% | 23% | 11% | 87% | 49% | 38% | can't tell from chance | 0.21R |
| 30m | smc_fvg_retrace_bull | 632 | 31% | 17% | 10% | 86% | 34% | 19% | can't tell from chance | 0.22R |
| 30m | smc_fvg_retrace_bear | 691 | 46% | 32% | 26% | 73% | 46% | 34% | can't tell from chance | 0.21R |
| 15m | displacement_up | 299 | 36% | 23% | 16% | 80% | 35% | 22% | can't tell from chance | 0.24R |
| 15m | displacement_down | 352 | 43% | 32% | 24% | 83% | 42% | 30% | can't tell from chance | 0.25R |
| 15m | bull_engulf | 1175 | 38% | 23% | 15% | 80% | 36% | 21% | can't tell from chance | 0.29R |
| 15m | bear_engulf | 1100 | 44% | 31% | 23% | 77% | 43% | 31% | can't tell from chance | 0.30R |
| 15m | bull_reject | 968 | 33% | 18% | 11% | 86% | 35% | 21% | can't tell from chance | 0.29R |
| 15m | bear_reject | 1109 | 42% | 30% | 23% | 76% | 43% | 31% | can't tell from chance | 0.31R |
| 15m | smc_sweep_bull | 483 | 36% | 24% | 15% | 84% | 36% | 22% | can't tell from chance | 0.29R |
| 15m | smc_sweep_bear | 433 | 38% | 30% | 23% | 74% | 43% | 31% | can't tell from chance | 0.29R |
| 15m | smc_bos_up | 194 | 30% | 16% | 8% | 89% | 34% | 20% | can't tell from chance | 0.30R |
| 15m | smc_bos_down | 282 | 43% | 29% | 24% | 84% | 43% | 31% | can't tell from chance | 0.27R |
| 15m | smc_choch_up | 69 | 43% | 36% | 32% | 68% | 35% | 21% | can't tell from chance | 0.26R |
| 15m | smc_choch_down | 65 | 35% | 25% | 20% | 86% | 42% | 30% | can't tell from chance | 0.31R |
| 15m | smc_fvg_retrace_bull | 684 | 42% | 26% | 14% | 81% | 35% | 21% | beats chance | 0.28R |
| 15m | smc_fvg_retrace_bear | 695 | 41% | 30% | 22% | 76% | 43% | 31% | can't tell from chance | 0.27R |
| 5m | displacement_up | 706 | 34% | 25% | 18% | 82% | 31% | 21% | can't tell from chance | 0.48R |
| 5m | displacement_down | 808 | 35% | 26% | 20% | 82% | 36% | 26% | can't tell from chance | 0.46R |
| 5m | bull_engulf | 3019 | 29% | 19% | 12% | 84% | 30% | 20% | can't tell from chance | 0.55R |
| 5m | bear_engulf | 2785 | 35% | 25% | 19% | 80% | 35% | 25% | can't tell from chance | 0.56R |
| 5m | bull_reject | 2438 | 29% | 20% | 13% | 84% | 30% | 20% | can't tell from chance | 0.57R |
| 5m | bear_reject | 2681 | 34% | 25% | 18% | 80% | 35% | 25% | can't tell from chance | 0.55R |
| 5m | smc_sweep_bull | 970 | 31% | 21% | 14% | 84% | 30% | 20% | can't tell from chance | 0.53R |
| 5m | smc_sweep_bear | 957 | 38% | 28% | 20% | 75% | 35% | 25% | beats chance | 0.52R |
| 5m | smc_bos_up | 514 | 32% | 20% | 15% | 84% | 31% | 21% | can't tell from chance | 0.56R |
| 5m | smc_bos_down | 723 | 34% | 23% | 18% | 85% | 35% | 25% | can't tell from chance | 0.53R |
| 5m | smc_choch_up | 144 | 29% | 22% | 13% | 85% | 30% | 21% | can't tell from chance | 0.49R |
| 5m | smc_choch_down | 143 | 36% | 24% | 21% | 82% | 36% | 26% | can't tell from chance | 0.51R |
| 5m | smc_fvg_retrace_bull | 2017 | 35% | 24% | 17% | 79% | 30% | 20% | beats chance | 0.53R |
| 5m | smc_fvg_retrace_bear | 2018 | 37% | 28% | 20% | 78% | 35% | 25% | can't tell from chance | 0.53R |

## 0f. Market regime
The market's 'mood' per timeframe, from closed candles. Confidence = how much of the evidence agrees (strong / moderate / weak - never a %). **Permission:** LONG needs at least 2 of 1D/4H/1H bullish and no STRONG_BEAR on 1W (weekly veto); SHORT is the mirror image. *Regimes now gate every strategy: each trades only in its allowed regimes and with timeframe permission (strategy spec v3).*

| Coin | 1W | 1D | 4H | 1H | Permission |
|---|---|---|---|---|---|
| **BTC** | TRANSITION (weak) | WEAK_BEAR (weak) | EXPANSION down (strong) | WEAK_BEAR (weak) | SHORT allowed (1D/4H/1H bearish, 1W TRANSITION) |
| **ETH** | UNCLEAR (weak) | STRONG_BEAR (strong) | EXPANSION down (moderate) | STRONG_BEAR (moderate) | SHORT allowed (1D/4H/1H bearish, 1W UNCLEAR) |
| **SOL** | UNCLEAR (weak) | TRANSITION (strong) | EXPANSION down (moderate) | STRONG_BEAR (moderate) | SHORT allowed (4H/1H bearish, 1W UNCLEAR) |
| **BNB** | UNCLEAR (weak) | WEAK_BEAR (weak) | EXPANSION down (moderate) | STRONG_BEAR (moderate) | SHORT allowed (1D/4H/1H bearish, 1W UNCLEAR) |
| **XRP** | UNCLEAR (weak) | WEAK_BEAR (moderate) | EXPANSION down (moderate) | STRONG_BEAR (weak) | SHORT allowed (1D/4H/1H bearish, 1W UNCLEAR) |
| **ZEC** | TRANSITION (weak) | TRANSITION (weak) | TRANSITION (weak) | TRANSITION (weak) | NO TRADE (timeframes disagree (1D TRANSITION, 4H TRANSITION, 1H TRANSITION)) |
| **SUI** | RANGE (weak) | WEAK_BEAR (moderate) | EXPANSION down (moderate) | STRONG_BEAR (moderate) | SHORT allowed (1D/4H/1H bearish, 1W RANGE) |

**BTC evidence** (most coins follow BTC):
- **1W TRANSITION (weak)** - for: close below EMA-fast below EMA-slow; swing structure up (HH/HL); ADX 26 = strong trend; candle size 0.81x normal, Bollinger width above 65% of the last 100 candles · against: EMA-fast flat (-0.4 ATR in 10 candles); ADX 26 is close to a threshold
- **1D WEAK_BEAR (weak)** - for: close below EMA-fast below EMA-slow; EMA-fast falling (-1.3 ATR in 10 candles); ADX 51 = strong trend; volume 2.43x normal · against: swing structure mixed (neutral); candle size 1.67x normal, Bollinger width above 78% of the last 100 candles (unusually wild for a trend)
- **4H EXPANSION down (strong)** - for: close below EMA-fast below EMA-slow; EMA-fast falling (-1.4 ATR in 10 candles); swing structure down (LH/LL); ADX 46 = strong trend; candle size 1.98x normal, Bollinger width above 100% of the last 100 candles; volume 2.24x normal; range expansion + displacement / breakout down in the last 3 candles · against: -
- **1H WEAK_BEAR (weak)** - for: close below EMA-fast below EMA-slow; EMA-fast falling (-1.8 ATR in 10 candles); ADX 48 = strong trend; volume 0.92x normal · against: swing structure mixed (neutral); candle size 2.62x normal, Bollinger width above 100% of the last 100 candles (unusually wild for a trend)

*Full evidence for every coin: `reports/regime.json`. Daily history: `memory/market_regime_log.md`.*

## 0g. SMC now (Smart Money Concepts - hypotheses to test, not doctrine)
Killzone right now (New York time): **none**. Nothing trades on SMC yet; every detection is logged live in `memory/smc_events.csv` (signal coins, 4H/1H/30m/15m). Liquidity = where stop-losses likely sit. Discount = lower half of the 1H dealing range.

| Coin | 15m trend (last break) | Last 15m sweep | Newest open 15m gap (FVG) | 4H order block | 1H range position | Liquidity above (1H) | Liquidity below (1H) |
|---|---|---|---|---|---|---|---|
| **BTC** | up (BOS 2 candles ago) | sell-side (bullish idea) 62 candles ago | bear 46,147.92-47,000.00 | bear 58,934.83-59,639.82 | discount (21%) | swing high 52,680.80 (5.62 ATR) | PDL 42,000.00 (1.55 ATR) |
| **ETH** | down (BOS 38 candles ago) | sell-side (bullish idea) 39 candles ago | bear 1,409.09-1,466.71 (retraced) | bear 2,008.92-2,023.33 | discount (33%) | swing high 1,597.87 (4.89 ATR) | PDL 1,300.00 (2.36 ATR) |
| **SOL** | up (BOS 6 candles ago) | sell-side (bullish idea) 31 candles ago | bear 57.120-59.840 (retraced) | bear 71.800-72.940 | discount (31%) | swing high 68.510 (5.79 ATR) | PDL 52.000 (2.57 ATR) |
| **BNB** | down (CHOCH 29 candles ago) | sell-side (bullish idea) 51 candles ago | bear 435.08-460.20 (retraced) | bear 558.82-564.36 | discount (33%) | swing high 512.50 (6.0 ATR) | PDL 398.65 (2.91 ATR) |
| **XRP** | down (BOS 29 candles ago) | buy-side (bearish idea) 3 candles ago | bear 0.72860-0.75240 (retraced) | bear 0.92670-0.93490 | discount (47%) | swing high 0.83470 (4.12 ATR) | PDL 0.64610 (3.64 ATR) |
| **ZEC** | down (BOS 18 candles ago) | sell-side (bullish idea) 28 candles ago | bull 768.82-800.12 (retraced) | bull 694.40-736.60 | discount (26%) | PDH 984.18 (3.33 ATR) | swing low 775.00 (1.18 ATR) |
| **SUI** | down (BOS 29 candles ago) | sell-side (bullish idea) 29 candles ago | bear 0.55760-0.58700 (retraced) | bear 0.76600-0.77780 | discount (41%) | swing high 0.64800 (4.25 ATR) | PDL 0.49800 (2.95 ATR) |

*Full SMC state and the newest events per coin and timeframe: `reports/smc.json`. Definitions: `memory/smc_research.md`.*

## 1. Market mood
- **BTC trend:** daily = **DOWN**, 4H = **DOWN**  (most coins follow BTC - trading against BTC's trend is harder)
- **Fear & Greed index:** 9 (Extreme Fear), yesterday 6  (extreme fear/greed = bigger, faster moves)

## 2. Signals right now
Only **APPROVED** strategy versions (your yes, after paper trading) give signals and emails.

**No trade passes all the checks right now. That is normal - no trade is also a position.**

### 2b. Paper and validation signals - NOT emailed, do not trade
From strategy versions in PAPER_TRADING (their paper record decides approval later) or VALIDATION (passed the long-history bar only). Logged in `reports/signals_log.csv` so their real results can be checked.

| # | Coin | TF | Side | Market | Entry | Stop-loss | Targets | Expected hold | Score |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **BTC** | 4h | SHORT | futures only | 46,664.22 | 51,321.08 | 37,350.49 / 32,693.62 | 66.0 h | 0.57 |
| 2 | **BTC** | 4h | SHORT | futures only | 45,500.00 | 50,156.86 | 36,186.27 / 31,529.41 | 64.0 h | 0.50 |
| 3 | **ETH** | 4h | SHORT | futures only | 1,446.62 | 1,575.39 | 1,189.09 / 1,060.32 | 67.6 h | 0.47 |
| 4 | **BNB** | 4h | SHORT | futures only | 430.48 | 469.83 | 351.77 / 312.42 | 54.4 h | 0.33 |
| 5 | **SUI** | 4h | SHORT | futures only | 0.55570 | 0.61683 | 0.43344 / 0.37231 | 70.8 h | 0.32 |
| 6 | **XRP** | 4h | SHORT | futures only | 0.73570 | 0.80376 | 0.59959 / 0.53153 | 50.4 h | 0.28 |
| 7 | **SOL** | 4h | SHORT | futures only | 57.610 | 63.514 | 45.801 / 39.897 | 65.2 h | 0.26 |
| 8 | **SUI** | 4h | SHORT | futures only | 0.55570 | 0.61683 | 0.43344 / 0.37231 | 54.8 h | 0.24 |
| 9 | **XRP** | 4h | SHORT | futures only | 0.75261 | 0.82067 | 0.61650 / 0.54844 | 60.8 h | 0.23 |
| 10 | **ETH** | 4h | SHORT | futures only | 1,414.43 | 1,543.20 | 1,156.89 / 1,028.12 | 55.2 h | 0.21 |

#### 1. BTC SHORT (futures only) · 4h · `donchian_breakout-VEXIT-FRETEST` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Limit order:** 46,664.22 (cancel it if not filled within 5 4h candles - no fill = no trade)
- **Stop-loss:** 51,321.08 (9.98% away)
- **TP1:** 37,350.49 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 32,693.62 (3.0R) -> close the rest
- **Hold time:** usually ~66.0 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.00107368 BTC** (~50 USDT)
- **Risk engine would block it live:** 14.12 already a position on this coin
- **Why:** Breakouts of a 20-candle range with 1.5x normal volume show new buyers stepping in. ADX > 20 confirms the market is trending, not chopping. This is the family of rules with the best published long-term evidence in crypto (trend following).
- **Rules that were true:** `htf_down`; `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`
- **Context:** regime EXPANSION, SHORT allowed, higher-TF trend DOWN, RSI(14) 21.6, volume 3.46x average, BTC 4H DOWN · 2 strategies agree
- **Backtest proof:** on BTC: 130 trades, 49% win, +0.58R avg · all coins: 750 trades, 40% win, +0.28R avg, PF 1.55

#### 2. BTC SHORT (futures only) · 4h · `P01-BREAKOUT-V3` v1.0 (VALIDATION)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Entry zone:** 44,568.63 - 46,431.37 (don't chase if price already left this zone)
- **Stop-loss:** 50,156.86 (10.23% away)
- **TP1:** 36,186.27 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 31,529.41 (3.0R) -> close the rest
- **Hold time:** usually ~64.0 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.00107368 BTC** (~49 USDT)
- **Risk engine would block it live:** 14.12 already a position on this coin
- **Why:** 
- **Rules that were true:** `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `dir_1d < 0`
- **Context:** regime EXPANSION, SHORT allowed, higher-TF trend DOWN, RSI(14) 21.6, volume 3.46x average, BTC 4H DOWN
- **Backtest proof:** on BTC: 62 trades, 52% win, +0.58R avg · all coins: 364 trades, 41% win, +0.24R avg, PF 1.44

#### 3. ETH SHORT (futures only) · 4h · `donchian_breakout-VEXIT-FRETEST` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Limit order:** 1,446.62 (cancel it if not filled within 5 4h candles - no fill = no trade)
- **Stop-loss:** 1,575.39 (8.90% away)
- **TP1:** 1,189.09 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 1,060.32 (3.0R) -> close the rest
- **Hold time:** usually ~67.6 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.0388294 ETH** (~56 USDT)
- **Risk engine would block it live:** 14.12 already exposed in the same direction through a correlated coin
- **Why:** Breakouts of a 20-candle range with 1.5x normal volume show new buyers stepping in. ADX > 20 confirms the market is trending, not chopping. This is the family of rules with the best published long-term evidence in crypto (trend following).
- **Rules that were true:** `htf_down`; `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`
- **Context:** regime EXPANSION, SHORT allowed, higher-TF trend DOWN, RSI(14) 28.6, volume 4.48x average, BTC 4H DOWN · 2 strategies agree
- **Backtest proof:** on ETH: 135 trades, 48% win, +0.46R avg · all coins: 750 trades, 40% win, +0.28R avg, PF 1.55

#### 4. BNB SHORT (futures only) · 4h · `donchian_breakout-VEXIT-S4` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Entry zone:** 422.61 - 438.35 (don't chase if price already left this zone)
- **Stop-loss:** 469.83 (9.14% away)
- **TP1:** 351.77 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 312.42 (3.0R) -> close the rest
- **Hold time:** usually ~54.4 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.127053 BNB** (~55 USDT)
- **Risk engine would block it live:** 14.12 already exposed in the same direction through a correlated coin
- **Why:** Breakouts of a 20-candle range with 1.5x normal volume show new buyers stepping in. ADX > 20 confirms the market is trending, not chopping. This is the family of rules with the best published long-term evidence in crypto (trend following).
- **Rules that were true:** `htf_down`; `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`
- **Context:** regime EXPANSION, SHORT allowed, higher-TF trend DOWN, RSI(14) 18.4, volume 5.08x average, BTC 4H DOWN · 4 strategies agree
- **Backtest proof:** on BNB: 166 trades, 41% win, +0.24R avg · all coins: 948 trades, 41% win, +0.25R avg, PF 1.47

#### 5. SUI SHORT (futures only) · 4h · `P01-BREAKOUT-V3` v1.0 (VALIDATION)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Entry zone:** 0.54347 - 0.56793 (don't chase if price already left this zone)
- **Stop-loss:** 0.61683 (11.00% away)
- **TP1:** 0.43344 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 0.37231 (3.0R) -> close the rest
- **Hold time:** usually ~70.8 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **81.7945 SUI** (~45 USDT)
- **Risk engine would block it live:** 14.12 already exposed in the same direction through a correlated coin
- **Why:** 
- **Rules that were true:** `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `dir_1d < 0`
- **Context:** regime WEAK_BEAR, SHORT allowed, higher-TF trend DOWN, RSI(14) 28.0, volume 4.6x average, BTC 4H DOWN
- **Backtest proof:** on SUI: 21 trades, 43% win, +0.40R avg · all coins: 364 trades, 41% win, +0.24R avg, PF 1.44

#### 6. XRP SHORT (futures only) · 4h · `P01-BREAKOUT-V3` v1.0 (VALIDATION)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Entry zone:** 0.72209 - 0.74931 (don't chase if price already left this zone)
- **Stop-loss:** 0.80376 (9.25% away)
- **TP1:** 0.59959 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 0.53153 (3.0R) -> close the rest
- **Hold time:** usually ~50.4 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **73.4678 XRP** (~54 USDT)
- **Risk engine would block it live:** 14.12 already exposed in the same direction through a correlated coin
- **Why:** 
- **Rules that were true:** `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `dir_1d < 0`
- **Context:** regime EXPANSION, SHORT allowed, higher-TF trend DOWN, RSI(14) 14.4, volume 4.61x average, BTC 4H DOWN
- **Backtest proof:** on XRP: 67 trades, 40% win, +0.29R avg · all coins: 364 trades, 41% win, +0.24R avg, PF 1.44

#### 7. SOL SHORT (futures only) · 4h · `donchian_breakout-VEXIT-S4` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Entry zone:** 56.429 - 58.791 (don't chase if price already left this zone)
- **Stop-loss:** 63.514 (10.25% away)
- **TP1:** 45.801 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 39.897 (3.0R) -> close the rest
- **Hold time:** usually ~65.2 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.846818 SOL** (~49 USDT)
- **Risk engine would block it live:** 14.12 already exposed in the same direction through a correlated coin
- **Why:** Breakouts of a 20-candle range with 1.5x normal volume show new buyers stepping in. ADX > 20 confirms the market is trending, not chopping. This is the family of rules with the best published long-term evidence in crypto (trend following).
- **Rules that were true:** `htf_down`; `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`
- **Context:** regime EXPANSION, SHORT allowed, higher-TF trend DOWN, RSI(14) 24.7, volume 4.53x average, BTC 4H DOWN · 2 strategies agree
- **Backtest proof:** on SOL: 114 trades, 42% win, +0.22R avg · all coins: 948 trades, 41% win, +0.25R avg, PF 1.47

#### 8. SUI SHORT (futures only) · 4h · `donchian_breakout-VEXIT-S4` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Entry zone:** 0.54347 - 0.56793 (don't chase if price already left this zone)
- **Stop-loss:** 0.61683 (11.00% away)
- **TP1:** 0.43344 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 0.37231 (3.0R) -> close the rest
- **Hold time:** usually ~54.8 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **81.7945 SUI** (~45 USDT)
- **Risk engine would block it live:** 14.12 already exposed in the same direction through a correlated coin
- **Why:** Breakouts of a 20-candle range with 1.5x normal volume show new buyers stepping in. ADX > 20 confirms the market is trending, not chopping. This is the family of rules with the best published long-term evidence in crypto (trend following).
- **Rules that were true:** `htf_down`; `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`
- **Context:** regime WEAK_BEAR, SHORT allowed, higher-TF trend DOWN, RSI(14) 28.0, volume 4.6x average, BTC 4H DOWN · 2 strategies agree
- **Backtest proof:** on SUI: 57 trades, 39% win, +0.20R avg · all coins: 948 trades, 41% win, +0.25R avg, PF 1.47

#### 9. XRP SHORT (futures only) · 4h · `donchian_breakout-VEXIT-FRETEST` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Limit order:** 0.75261 (cancel it if not filled within 5 4h candles - no fill = no trade)
- **Stop-loss:** 0.82067 (9.04% away)
- **TP1:** 0.61650 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 0.54844 (3.0R) -> close the rest
- **Hold time:** usually ~60.8 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **73.4678 XRP** (~55 USDT)
- **Risk engine would block it live:** 14.12 already exposed in the same direction through a correlated coin
- **Why:** Breakouts of a 20-candle range with 1.5x normal volume show new buyers stepping in. ADX > 20 confirms the market is trending, not chopping. This is the family of rules with the best published long-term evidence in crypto (trend following).
- **Rules that were true:** `htf_down`; `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`
- **Context:** regime EXPANSION, SHORT allowed, higher-TF trend DOWN, RSI(14) 14.4, volume 4.61x average, BTC 4H DOWN · 2 strategies agree
- **Backtest proof:** on XRP: 111 trades, 34% win, +0.18R avg · all coins: 750 trades, 40% win, +0.28R avg, PF 1.55

#### 10. ETH SHORT (futures only) · 4h · `P01-BREAKOUT-V3` v1.0 (VALIDATION)
- **Signal candle closed:** 2026-12-04 23:59 UTC (1 candle(s) ago - still valid)
- **Entry zone:** 1,388.68 - 1,440.18 (don't chase if price already left this zone)
- **Stop-loss:** 1,543.20 (9.10% away)
- **TP1:** 1,156.89 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 1,028.12 (3.0R) -> close the rest
- **Hold time:** usually ~55.2 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.0388294 ETH** (~55 USDT)
- **Risk engine would block it live:** 14.12 already exposed in the same direction through a correlated coin
- **Why:** 
- **Rules that were true:** `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `dir_1d < 0`
- **Context:** regime EXPANSION, SHORT allowed, higher-TF trend DOWN, RSI(14) 28.6, volume 4.48x average, BTC 4H DOWN
- **Backtest proof:** on ETH: 69 trades, 44% win, +0.20R avg · all coins: 364 trades, 41% win, +0.24R avg, PF 1.44

### 2c. Watching - no signal yet (report only, never emailed)
WATCH = the strategy's trend / regime filters are open; SETUP_FORMING = all entry rules but one are true.

| Coin | TF | Strategy | Stage | Side | State | Rules true | Still missing |
|---|---|---|---|---|---|---|---|
| BNB | 1h | TRD-H4-BREAKOUT-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 1/2 | `close < prev(lowest(low,20))` |
| BNB | 1h | P03-FIB-PULLBACK-V5 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 4/5 | `high >= fib_500` |
| BNB | 4h | donchian_breakout v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| BNB | 4h | donchian_breakout-VEXIT v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| BNB | 4h | donchian_breakout-VEXIT-FDISP v1.0 | APPROVED | SHORT | SETUP_FORMING | 4/5 | `close < prev(lowest(low,20))` |
| BNB | 4h | donchian_breakout-VEXIT-S4 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `close < prev(lowest(low,20))` |
| BNB | 4h | donchian_breakout-VEXIT-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| BNB | 4h | donchian_breakout-VEXIT-FDISP-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 4/5 | `close < prev(lowest(low,20))` |
| BNB | 4h | P01-BREAKOUT-V3 v1.0 | VALIDATION | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| BTC | 1h | TRD-H4-BREAKOUT-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 1/2 | `close < prev(lowest(low,20))` |
| BTC | 1h | P03-FIB-PULLBACK-V5 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 4/5 | `high >= fib_500` |
| BTC | 4h | donchian_breakout v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| BTC | 4h | donchian_breakout-VEXIT v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| BTC | 4h | donchian_breakout-VEXIT-S4 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `close < prev(lowest(low,20))` |
| BTC | 4h | donchian_breakout-VEXIT-FDISP-S2 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `within(displacement_down, 3)` |
| BTC | 4h | donchian_breakout-VEXIT-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| BTC | 4h | P01-BREAKOUT-V3 v1.0 | VALIDATION | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| ETH | 1h | TRD-H4-BREAKOUT-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 1/2 | `close < prev(lowest(low,20))` |
| ETH | 1h | P03-FIB-PULLBACK-V5 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 4/5 | `high >= fib_500` |
| ETH | 4h | donchian_breakout v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| ETH | 4h | donchian_breakout-VEXIT v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| ETH | 4h | donchian_breakout-VEXIT-S4 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `close < prev(lowest(low,20))` |
| ETH | 4h | donchian_breakout-VEXIT-FDISP-S2 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `within(displacement_down, 3)` |
| ETH | 4h | donchian_breakout-VEXIT-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| ETH | 4h | P01-BREAKOUT-V3 v1.0 | VALIDATION | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| SOL | 1h | TRD-H4-BREAKOUT-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 1/2 | `close < prev(lowest(low,20))` |
| SOL | 4h | donchian_breakout v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| SOL | 4h | donchian_breakout-VEXIT v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `close < prev(lowest(low,20))` |
| SOL | 4h | donchian_breakout-VEXIT-S4 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `close < prev(lowest(low,20))` |
| SOL | 4h | donchian_breakout-VEXIT-FDISP-S2 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `within(displacement_down, 3)` |

### 2d. Risk engine (section 15 - independent of the strategies)
- **Live results:** today +0.00R (limit -3R), this week +2.48R (limit -6R) · **halts:** none
- **Suspended strategies** (live drawdown > 8R): none
- **Risk per trade:** 0.5% · leverage never above 3x (the position is made smaller instead)
- **Heat:** max 3 positions, 1 per coin, 1 per group of correlated coins and direction (1h correlation ≥ 0.7) · groups now: BNB+BTC+ETH+SOL+SUI+XRP+ZEC
- **Every live entry also needs:** reward to TP1 ≥ 2R, no opposing level before TP1, no high-impact event within ±60 min, no duplicate
- **Event calendar (next 7 days):** FOMC decision (Dec 8-9 meeting) + press conference 2026-12-09 19:00 UTC, US CPI (Nov data) 2026-12-10 13:30 UTC
- **NO_TRADE this run** (APPROVED signals the risk engine refused): BTC SHORT 4h donchian_breakout: 14.12 already a position on this coin, 14.9 reward to TP1 below 2R; BTC SHORT 4h donchian_breakout-VEXIT: 14.12 already a position on this coin, 14.13 same strategy / coin / timeframe still open or cooling down; ETH SHORT 4h donchian_breakout: 14.12 already exposed in the same direction through a correlated coin, 14.9 reward to TP1 below 2R; ETH SHORT 4h donchian_breakout-VEXIT: 14.12 already exposed in the same direction through a correlated coin; SOL SHORT 4h donchian_breakout: 14.12 already exposed in the same direction through a correlated coin, 14.9 reward to TP1 below 2R; SOL SHORT 4h donchian_breakout-VEXIT: 14.12 already exposed in the same direction through a correlated coin; BNB SHORT 4h donchian_breakout: 14.12 already exposed in the same direction through a correlated coin, 14.9 reward to TP1 below 2R; BNB SHORT 4h donchian_breakout-VEXIT: 14.12 already exposed in the same direction through a correlated coin; BNB SHORT 4h donchian_breakout-VEXIT-FDISP: 14.12 already exposed in the same direction through a correlated coin; XRP SHORT 4h donchian_breakout: 14.12 already exposed in the same direction through a correlated coin, 14.9 reward to TP1 below 2R; XRP SHORT 4h donchian_breakout-VEXIT: 14.12 already exposed in the same direction through a correlated coin; SUI SHORT 4h donchian_breakout-VEXIT: 14.12 already exposed in the same direction through a correlated coin

## 3. Strategy scoreboard (after fees)
**Status and long-history numbers** come from the daily research run (last run 2026-12-05 03:31 UTC); **Layer A** (the last 15 days) is recalculated every hour. Only trades inside each strategy's allowed regimes and with timeframe permission are counted.

- **VALIDATION** = long history (Layer B): ≥ 30 trades, ≥ +0.10R per trade (+0.02R per re-tuned version), profit factor ≥ 1.2, max drawdown ≤ 10R, profitable in both the develop and the validate part, and cost-viable (fees + slippage ≤ 0.25R, i.e. stop ≥ 4x the round-trip cost).
- **PAPER_TRADING** (automatic) = VALIDATION + walk-forward (≥ 3 of 5 windows profitable and together profitable) + edge on ≥ 3 coins + still profitable with costs +50% + every ±20% change still profitable + no overfitting flag + beats its control twin. Paper signals are logged and get PAPER emails (practice only, at most 3 an hour).
- **BACKTESTING** = not good enough (yet) · **FAILED** = enough trades and losing · **RETIRED** = paper results broke the limits; only a new version can be tested again.

| Strategy | Ver | TF | Status | Trades | Win % | Avg R | PF | Max DD | Develop / validate R | Long / short R | Walk-fwd | Costs +50% | Costs +100% (shown only) | ±20% worst | Coins + | Cost/trade | Layer A: trades, R (days 1-10 / 11-15) | Stood down (regime / permission) | Paper+live signals | Why not |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| donchian_breakout-VEXIT-FDISP | 1.0 | 4h | **APPROVED** | 641 | 42.4 | +0.276 | 1.52 | 22.8R | +0.28 / +0.27 | +0.29 / +0.26 | 4/5 | +0.24 | +0.22 | stable | 7 | 0.04R | 6, +0.47 (-0.54 / +2.48) | 99 / 87 of 313 | 31 (+0.63) |  |
| donchian_breakout-VEXIT | 1.0 | 4h | **APPROVED** | 834 | 41.6 | +0.268 | 1.51 | 19.8R | +0.27 / +0.27 | +0.28 / +0.25 | 5/5 | +0.24 | +0.21 | stable | 7 | 0.04R | 7, +0.26 (-0.63 / +2.48) | 136 / 109 of 437 | 40 (+0.51) |  |
| donchian_breakout | 1.0 | 4h | **APPROVED** | 860 | 56.2 | +0.167 | 1.39 | 16.3R | +0.17 / +0.17 | +0.17 / +0.17 | 4/5 | +0.13 | +0.12 | stable | 6 | 0.04R | 9, +0.60 (+0.06 / +1.68) | 136 / 109 of 437 | 25 (+0.29) |  |
| donchian_breakout-VEXIT-FDISP-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 572 | 42.8 | +0.370 | 1.75 | 17.3R | +0.39 / +0.33 | +0.43 / +0.30 | 5/5 | +0.35 | +0.34 | stable | 7 | 0.02R | 5, +0.38 (-1.02 / +2.48) | 99 / 87 of 313 | 2 (+2.49) |  |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 433 | 40.9 | +0.327 | 1.65 | 14.0R | +0.32 / +0.35 | +0.42 / +0.23 | 5/5 | +0.31 | +0.30 | stable | 6 | 0.02R | 1, -1.01 (-1.01 / +0.00) | 111 / 71 of 279 | 0 |  |
| donchian_breakout-VEXIT-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 750 | 39.7 | +0.281 | 1.55 | 24.3R | +0.30 / +0.24 | +0.31 / +0.24 | 5/5 | +0.26 | +0.25 | stable | 7 | 0.02R | 6, +0.15 (-1.02 / +2.48) | 136 / 109 of 437 | 8 (-0.06) |  |
| donchian_breakout-VEXIT-FDISP-S2 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 816 | 42.0 | +0.264 | 1.51 | 26.3R | +0.28 / +0.24 | +0.28 / +0.24 | 5/5 | +0.23 | +0.20 | stable | 6 | 0.04R | 8, +0.57 (-0.57 / +2.48) | 235 / 174 of 616 | 10 (+0.07) |  |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 948 | 40.7 | +0.253 | 1.47 | 18.6R | +0.26 / +0.23 | +0.25 / +0.26 | 5/5 | +0.22 | +0.20 | stable | 7 | 0.04R | 8, +0.09 (-0.63 / +1.30) | 226 / 140 of 572 | 20 (+0.28) |  |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.1 | 4h | **PAPER_TRADING** | 646 | 40.9 | +0.239 | 1.45 | 16.0R | +0.23 / +0.25 | +0.24 / +0.24 | 4/5 | +0.21 | +0.19 | stable | 6 | 0.04R | 3, -1.03 (-1.03 / +0.00) | 146 / 94 of 386 | 8 (+0.74) |  |
| donchian_breakout-VEXIT-S4-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 579 | 37.5 | +0.239 | 1.46 | 19.1R | +0.25 / +0.22 | +0.30 / +0.18 | 4/5 | +0.22 | +0.21 | stable | 5 | 0.02R | 2, -1.01 (-1.01 / +0.00) | 146 / 94 of 386 | 0 |  |
| donchian_breakout-VEXIT-S4-FRETEST-S3 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 761 | 37.7 | +0.232 | 1.46 | 20.5R | +0.24 / +0.22 | +0.30 / +0.16 | 4/5 | +0.22 | +0.20 | stable | 5 | 0.02R | 2, -1.01 (-1.01 / +0.00) | 223 / 123 of 538 | 0 |  |
| TRD-H4-BREAKOUT-S3 🧪 lab | 1.0 | 1h | **PAPER_TRADING** | 972 | 40.3 | +0.173 | 1.29 | 31.4R | +0.10 / +0.32 | +0.20 / +0.14 | 5/5 | +0.15 | +0.13 | stable | 6 | 0.04R | 10, +0.57 (-0.63 / +1.78) | 10 / 6 of 122 | 68 (+0.53) | Monte Carlo 95% worst drawdown per 100 trades 20.5R - limit 17R |
| P01-BREAKOUT-V2 🧪 lab | 1.0 | 30m | **PAPER_TRADING** | 1310 | 35.8 | +0.014 | 1.02 | 86.0R | -0.07 / +0.12 | +0.00 / +0.03 | 2/5 ✗ | -0.05 | -0.11 | ✗  stop atr 2.0→1.6: -0.02R | 4 | 0.11R | 17, +0.73 (+0.43 / +1.17) | 230 / 126 of 482 | 33 (-0.05) | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.21 (net +18.3R / max drawdown 86.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.1R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5 🧪 lab | 1.0 | 1h | **PAPER_TRADING** | 5215 | 33.7 | -0.120 | 0.83 | 655.2R | -0.12 / -0.11 | -0.14 / -0.10 | 0/5 ✗ | -0.18 | -0.25 | ✗  stop buffer_atr 0.2→0.16: -0.12R | 2 | 0.12R | 25, +0.77 (+0.60 / +1.14) | 585 / 30 of 868 | 17 (+0.17) | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.95 (net -623.3R / max drawdown 655.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.3R - limit 17R; longest drawdown 3111 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P13-TURTLE-V2 🧪 lab | 1.0 | 4h | **VALIDATION** | 124 | 46.0 | +1.999 | 5.17 | 14.9R | +2.03 / +1.92 | +2.00 / +0.00 | 5/5 | +1.93 | +1.87 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 72 | 0 | multiple-testing bar: t-statistic 3.12 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 50% of the profit from window 2 |
| P13-TURTLE-V3-S2 🧪 lab | 1.0 | 4h | **VALIDATION** | 129 | 41.9 | +1.961 | 4.88 | 14.0R | +2.08 / +1.68 | +1.96 / +0.00 | 5/5 | +1.90 | +1.84 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 78 | 0 | multiple-testing bar: t-statistic 3.16 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 50% of the profit from window 2 |
| P13-TURTLE-V3 🧪 lab | 1.0 | 4h | **VALIDATION** | 128 | 40.6 | +1.921 | 4.65 | 16.0R | +2.05 / +1.63 | +1.92 / +0.00 | 5/5 | +1.86 | +1.80 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 75 | 0 | multiple-testing bar: t-statistic 3.08 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 52% of the profit from window 2 |
| P13-TURTLE-V1 🧪 lab | 1.0 | 4h | **VALIDATION** | 157 | 40.8 | +1.834 | 4.42 | 20.5R | +2.04 / +1.35 | +1.83 / +0.00 | 5/5 | +1.77 | +1.71 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 110 | 0 | multiple-testing bar: t-statistic 3.44 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 52% of the profit from window 2 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT 🧪 lab | 1.0 | 30m | **VALIDATION** | 85 | 48.2 | +0.390 | 1.7 | 6.6R | +0.20 / +0.51 | +0.35 / +0.42 | 3/5 | +0.35 | +0.27 | stable | 6 | 0.07R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 7 | 3 (+0.10) | multiple-testing bar: t-statistic 2.24 of the average trade, needs 3.78 after 636 trials |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT 🧪 lab | 1.0 | 30m | **VALIDATION** | 97 | 49.5 | +0.390 | 1.71 | 6.6R | +0.16 / +0.56 | +0.36 / +0.42 | 4/5 | +0.35 | +0.26 | stable | 6 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 8 | 5 (+0.33) | multiple-testing bar: t-statistic 2.43 of the average trade, needs 3.78 after 636 trials |
| R4-HLHB 🧪 lab | 1.0 | 4h | **VALIDATION** | 47 | 51.1 | +0.317 | 1.69 | 4.8R | +0.41 / +0.09 | +0.60 / -0.14 | 4/5 | +0.29 | +0.27 | stable | 4 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 153 / 77 of 239 | 0 | multiple-testing bar: t-statistic 1.59 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 67% of the profit from window 2 |
| donchian_breakout-VEXIT-S4-FDISP 🧪 lab | 1.0 | 4h | **VALIDATION** | 482 | 41.9 | +0.249 | 1.46 | 20.2R | +0.19 / +0.36 | +0.23 / +0.27 | 4/5 | +0.22 | +0.20 | stable | 6 | 0.04R | 2, -1.03 (-1.03 / +0.00) | 111 / 71 of 279 | 5 (+0.72) | multiple-testing bar: t-statistic 3.66 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 52% of the profit from window 5 |
| P01-BREAKOUT-V3 🧪 lab | 1.0 | 4h | **VALIDATION** | 364 | 41.2 | +0.236 | 1.44 | 15.6R | +0.19 / +0.32 | +0.33 / +0.11 | 5/5 | +0.20 | +0.19 | stable | 6 | 0.04R | 6, +0.52 (-0.46 / +2.48) | 56 / 118 of 221 | 20 (+0.40) | multiple-testing bar: t-statistic 3.04 of the average trade, needs 3.78 after 636 trials |
| P13-TURTLE-C 🧪 lab | 1.0 | 4h | **VALIDATION** | 467 | 51.2 | +0.214 | 1.75 | 8.1R | +0.22 / +0.19 | +0.21 / +0.00 | 5/5 | +0.20 | +0.19 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 110 | 0 |  |
| P12-LEADER-V2 🧪 lab | 1.0 | 4h | **VALIDATION** | 500 | 47.0 | +0.184 | 1.4 | 13.4R | +0.16 / +0.35 | +0.18 / +0.00 | 5/5 | +0.16 | +0.13 | ✗  look 3→2: +0.00R | 6 | 0.04R | 2, -1.02 (-1.02 / -1.03) | 0 / 3 of 35 | 3 (-1.03) | multiple-testing bar: t-statistic 3.33 of the average trade, needs 3.78 after 636 trials; ±20% test: look 3→2 gives +0.00R; HIGH OVERFITTING RISK: 53% of the profit from window 2 |
| P10-CROWDING-FADE-V3 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1 | 100.0 | +1.970 | 99.0 | 0.0R | +0.00 / +1.97 | +1.97 / +0.00 | 0/5 ✗ | +1.96 | +1.94 | stable | 0 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 5 | 0 | only 1 trades; only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 4 | 100.0 | +0.960 | 99.0 | 0.0R | +0.00 / +0.96 | +0.96 / +0.00 | 0/5 ✗ | +0.93 | +0.91 | stable | 0 | 0.05R | 1, +0.52 (+0.52 / +0.00) | 1 / 0 of 5 | 0 | only 4 trades; only 4 unseen-test trades; not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 3 | 66.7 | +0.421 | 2.23 | 1.0R | +0.00 / +0.42 | +0.42 / +0.00 | 0/5 ✗ | +0.40 | +0.38 | stable | 0 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 1 / 0 of 8 | 0 | only 3 trades; only 3 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-BREAKOUT-W20 | 1.0 | 5m | **BACKTESTING** | 1 | 100.0 | +0.351 | 99.0 | 0.0R | +0.35 / +0.00 | +0.35 / +0.00 | 0/5 ✗ | +0.30 | +0.25 | stable | 0 | 0.85R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | not cost-viable: fees + slippage 0.85R per trade (stop must be ≥ 4x the round-trip cost); only 1 trades; Monte Carlo 95% worst drawdown per 100 trades - - limit 17R; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-FNOTEXT 🧪 lab | 1.0 | 30m | **BACKTESTING** | 134 | 42.5 | +0.278 | 1.51 | 13.3R | +0.07 / +0.48 | +0.08 / +0.47 | 3/5 | +0.21 | +0.16 | stable | 5 | 0.11R | 1, -1.14 (-1.14 / +0.00) | 23 / 13 of 41 | 0 | recovery factor 2.80 (net +37.3R / max drawdown 13.3R) - needs 3 |
| TRD-H4-BREAKOUT-FDISP 🧪 lab | 1.0 | 30m | **BACKTESTING** | 417 | 42.7 | +0.230 | 1.38 | 30.0R | -0.04 / +0.51 | +0.27 / +0.19 | 4/5 | +0.23 | +0.20 | stable | 7 | 0.06R | 7, +0.97 (+0.36 / +2.49) | 1 / 5 of 77 | 0 | Monte Carlo 95% worst drawdown per 100 trades 19.4R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP 🧪 lab | 1.0 | 30m | **BACKTESTING** | 432 | 43.1 | +0.229 | 1.38 | 33.2R | -0.03 / +0.49 | +0.26 / +0.20 | 4/5 | +0.23 | +0.19 | stable | 7 | 0.06R | 7, +1.26 (+0.76 / +2.49) | 1 / 5 of 79 | 0 | recovery factor 2.98 (net +98.8R / max drawdown 33.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 19.3R - limit 17R; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V4-S1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1373 | 40.2 | +0.219 | 1.35 | 38.6R | +0.27 / +0.11 | +0.26 / +0.17 | 5/5 | +0.18 | +0.15 | stable | 7 | 0.04R | 7, -0.27 (-0.60 / +0.57) | 1026 / 1048 of 2074 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.8R - limit 17R |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT 🧪 lab | 1.0 | 30m | **BACKTESTING** | 185 | 41.1 | +0.214 | 1.38 | 14.6R | +0.05 / +0.39 | +0.06 / +0.38 | 3/5 | +0.14 | +0.09 | stable | 5 | 0.11R | 4, -0.00 (-0.81 / +2.43) | 16 / 0 of 23 | 0 | recovery factor 2.70 (net +39.5R / max drawdown 14.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 19.6R - limit 17R |
| TRD-H4-BREAKOUT-FDISP-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 800 | 41.6 | +0.206 | 1.35 | 31.6R | +0.17 / +0.26 | +0.19 / +0.22 | 5/5 | +0.18 | +0.17 | stable | 6 | 0.04R | 7, -0.46 (-0.37 / -1.04) | 2 / 6 of 112 | 0 | Monte Carlo 95% worst drawdown per 100 trades 19.4R - limit 17R |
| TRD-H4-BREAKOUT-FDISP-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 566 | 41.7 | +0.204 | 1.34 | 26.3R | +0.01 / +0.40 | +0.15 / +0.26 | 4/5 | +0.19 | +0.16 | stable | 6 | 0.06R | 7, +1.47 (+1.07 / +2.49) | 2 / 7 of 143 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.0R - limit 17R |
| P01-BREAKOUT-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1155 | 39.7 | +0.194 | 1.36 | 28.4R | +0.21 / +0.17 | +0.25 / +0.13 | 5/5 | +0.16 | +0.14 | stable | 6 | 0.04R | 7, +0.26 (-0.63 / +2.48) | 340 / 325 of 751 | 23 (+0.38) | Monte Carlo 95% worst drawdown per 100 trades 19.7R - limit 17R |
| P01-BREAKOUT-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 978 | 39.6 | +0.188 | 1.3 | 29.1R | +0.22 / +0.13 | +0.24 / +0.12 | 5/5 | +0.15 | +0.13 | stable | 6 | 0.04R | 6, -0.14 (-0.60 / +2.16) | 340 / 325 of 751 | 11 (+0.47) | Monte Carlo 95% worst drawdown per 100 trades 22.7R - limit 17R |
| TRD-H4-BREAKOUT-S3-FDISP-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 917 | 41.4 | +0.186 | 1.32 | 26.8R | +0.19 / +0.18 | +0.18 / +0.20 | 5/5 | +0.16 | +0.14 | stable | 5 | 0.04R | 8, -0.28 (-0.03 / -1.04) | 2 / 8 of 157 | 0 | Monte Carlo 95% worst drawdown per 100 trades 19.5R - limit 17R |
| P10-CROWDING-FADE-V2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 11 | 45.5 | +0.173 | 1.36 | 3.1R | +0.00 / +0.17 | +0.06 / +0.67 | 1/5 ✗ | +0.14 | +0.11 | ✗  stop atr 2.0→1.6: -0.09R | 1 | 0.07R | 2, -0.52 (-0.01 / -1.02) | 1 / 0 of 9 | 0 | only 11 trades; longest drawdown 69 days = 92% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 649 | 41.4 | +0.165 | 1.27 | 35.1R | +0.03 / +0.31 | +0.09 / +0.24 | 4/5 | +0.14 | +0.12 | stable | 7 | 0.06R | 9, +0.91 (+0.46 / +2.49) | 2 / 9 of 208 | 0 | Monte Carlo 95% worst drawdown per 100 trades 22.4R - limit 17R |
| TRD-H4-PULLBACK-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1625 | 41.9 | +0.165 | 1.29 | 34.2R | +0.13 / +0.24 | +0.14 / +0.19 | 5/5 | +0.14 | +0.12 | stable | 7 | 0.04R | 15, +0.41 (-0.10 / +0.98) | 33 / 55 of 693 | 0 | Monte Carlo 95% worst drawdown per 100 trades 19.6R - limit 17R |
| TRD-H4-BREAKOUT-FDISP 🧪 lab | 1.0 | 1h | **BACKTESTING** | 659 | 39.9 | +0.157 | 1.26 | 26.4R | +0.08 / +0.30 | +0.15 / +0.16 | 4/5 | +0.13 | +0.12 | stable | 6 | 0.04R | 6, -0.03 (+0.17 / -1.03) | 1 / 4 of 63 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.8R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-S6 🧪 lab | 1.0 | 4h | **BACKTESTING** | 409 | 36.2 | +0.152 | 1.23 | 21.1R | +0.16 / +0.14 | +0.20 / +0.10 | 4/5 | +0.12 | +0.06 | stable | 5 | 0.06R | 1, -1.03 (-1.03 / +0.00) | 1391 / 507 of 1909 | 0 | recovery factor 2.95 (net +62.3R / max drawdown 21.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.8R - limit 17R |
| P01-BREAKOUT-V2-FDISP-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 871 | 38.6 | +0.146 | 1.26 | 27.7R | +0.04 / +0.29 | +0.12 / +0.17 | 5/5 | +0.11 | +0.08 | stable | 6 | 0.06R | 14, +0.28 (-0.28 / +1.28) | 137 / 75 of 297 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.1R - limit 17R |
| P03-FIB-PULLBACK-V4-S2-S1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1305 | 38.2 | +0.146 | 1.23 | 44.5R | +0.16 / +0.12 | +0.18 / +0.11 | 4/5 | +0.10 | +0.06 | stable | 7 | 0.05R | 3, +2.10 (+2.55 / +1.19) | 3444 / 2156 of 5881 | 0 | Monte Carlo 95% worst drawdown per 100 trades 25.8R - limit 17R |
| TRD-H4-BREAKOUT-S3-FDISP 🧪 lab | 1.0 | 1h | **BACKTESTING** | 699 | 39.3 | +0.144 | 1.23 | 29.6R | +0.06 / +0.32 | +0.15 / +0.14 | 4/5 | +0.12 | +0.10 | stable | 6 | 0.04R | 6, -0.03 (+0.17 / -1.03) | 1 / 4 of 65 | 0 | Monte Carlo 95% worst drawdown per 100 trades 22.7R - limit 17R |
| P07-SQUEEZE-RETEST-V4-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1906 | 37.5 | +0.143 | 1.22 | 40.2R | +0.16 / +0.11 | +0.16 / +0.13 | 5/5 | +0.11 | +0.06 | stable | 7 | 0.06R | 9, +0.04 (-0.32 / +0.33) | 8604 / 4316 of 13116 | 0 | Monte Carlo 95% worst drawdown per 100 trades 26.0R - limit 17R |
| TRD-H4-BREAKOUT-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1381 | 40.2 | +0.139 | 1.24 | 33.0R | +0.10 / +0.21 | +0.14 / +0.13 | 4/5 | +0.12 | +0.09 | stable | 7 | 0.04R | 13, +0.68 (-0.01 / +1.78) | 26 / 25 of 307 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.7R - limit 17R |
| P02-EMA-PULLBACK-V4-S6 🧪 lab | 1.0 | 4h | **BACKTESTING** | 371 | 35.6 | +0.138 | 1.2 | 19.9R | +0.11 / +0.20 | +0.18 / +0.09 | 5/5 | +0.10 | +0.05 | stable | 4 | 0.06R | 1, -1.03 (-1.03 / +0.00) | 1167 / 345 of 1522 | 0 | recovery factor 2.58 (net +51.3R / max drawdown 19.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.2R - limit 17R |
| TRD-H4-PULLBACK-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1570 | 40.6 | +0.132 | 1.22 | 36.6R | +0.04 / +0.29 | +0.07 / +0.19 | 4/5 | +0.11 | +0.10 | stable | 7 | 0.06R | 21, +0.39 (-0.15 / +1.48) | 59 / 88 of 1077 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.8R - limit 17R |
| TRD-H4-BREAKOUT | 1.0 | 1h | **BACKTESTING** | 852 | 38.8 | +0.131 | 1.21 | 46.2R | +0.04 / +0.30 | +0.17 / +0.09 | 4/5 | +0.11 | +0.09 | stable | 6 | 0.04R | 9, +0.58 (-0.23 / +1.61) | 6 / 6 of 100 | 0 | recovery factor 2.42 (net +111.9R / max drawdown 46.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.1R - limit 17R |
| S5-SWEEP-MSS-FVG-5M | 1.0 | 15m | **BACKTESTING** | 2 | 50.0 | +0.130 | 1.21 | 1.2R | +0.13 / +0.00 | -1.22 / +1.47 | 0/5 ✗ | +0.02 | +0.00 | stable | 0 | 0.27R | 0, +0.00 (+0.00 / +0.00) | 29 / 3 of 35 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); only 2 trades; longest drawdown 59 days = 100% of the tested period (limit 60%); only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 🧪 lab | 1.0 | 4h | **BACKTESTING** | 461 | 35.6 | +0.128 | 1.19 | 25.1R | +0.10 / +0.19 | +0.21 / +0.02 | 3/5 | +0.09 | +0.04 | stable | 6 | 0.06R | 1, -1.03 (-1.03 / +0.00) | 1439 / 440 of 1889 | 0 | profit factor 1.19; recovery factor 2.35 (net +59.0R / max drawdown 25.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.7R - limit 17R |
| donchian_breakout-VEXIT-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1557 | 37.6 | +0.126 | 1.23 | 28.8R | +0.13 / +0.12 | +0.19 / +0.04 | 4/5 | +0.10 | +0.08 | stable | 5 | 0.04R | 20, +0.19 (-0.29 / +1.30) | 41 / 43 of 190 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.7R - limit 17R |
| P03-FIB-PULLBACK-V4-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 596 | 36.6 | +0.123 | 1.19 | 34.4R | +0.13 / +0.11 | +0.10 / +0.14 | 3/5 | +0.09 | +0.05 | stable | 4 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 1918 / 1342 of 3358 | 0 | profit factor 1.19; recovery factor 2.14 (net +73.6R / max drawdown 34.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.1R - limit 17R |
| TRD-H4-BREAKOUT-S3-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1843 | 39.9 | +0.120 | 1.21 | 41.6R | +0.08 / +0.20 | +0.12 / +0.13 | 4/5 | +0.10 | +0.08 | stable | 7 | 0.04R | 16, +0.72 (+0.53 / +0.98) | 135 / 185 of 1592 | 0 | Monte Carlo 95% worst drawdown per 100 trades 22.2R - limit 17R |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 874 | 37.8 | +0.120 | 1.22 | 28.4R | +0.07 / +0.18 | +0.13 / +0.12 | 5/5 | +0.09 | +0.06 | stable | 5 | 0.06R | 12, -0.21 (-0.21 / +0.00) | 42 / 13 of 116 | 0 | Monte Carlo 95% worst drawdown per 100 trades 22.0R - limit 17R |
| TRD-H4-BREAKOUT | 1.0 | 30m | **BACKTESTING** | 596 | 40.1 | +0.119 | 1.19 | 28.0R | -0.07 / +0.31 | +0.18 / +0.07 | 2/5 ✗ | +0.12 | +0.07 | stable | 6 | 0.06R | 12, +0.59 (-0.13 / +1.31) | 6 / 11 of 131 | 0 | profit factor 1.19; recovery factor 2.54 (net +71.0R / max drawdown 28.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.9R - limit 17R; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1361 | 37.3 | +0.119 | 1.22 | 22.3R | +0.11 / +0.13 | +0.19 / +0.04 | 5/5 | +0.10 | +0.07 | stable | 6 | 0.04R | 8, +0.28 (-0.04 / +2.48) | 124 / 90 of 295 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.9R - limit 17R |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1246 | 36.9 | +0.114 | 1.21 | 24.5R | +0.12 / +0.11 | +0.18 / +0.03 | 5/5 | +0.09 | +0.07 | stable | 5 | 0.04R | 9, -0.45 (-0.45 / +0.00) | 66 / 43 of 169 | 0 | Monte Carlo 95% worst drawdown per 100 trades 22.0R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-FHTF-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1768 | 35.9 | +0.110 | 1.16 | 72.5R | +0.12 / +0.10 | +0.11 / +0.12 | 4/5 | +0.08 | +0.04 | stable | 7 | 0.05R | 12, -0.23 (-0.63 / +0.33) | 1897 / 1880 of 4038 | 0 | profit factor 1.16; recovery factor 2.68 (net +194.6R / max drawdown 72.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.9R - limit 17R |
| P12-LEADER-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 578 | 43.4 | +0.103 | 1.22 | 10.0R | +0.09 / +0.17 | +0.10 / +0.00 | 4/5 | +0.07 | +0.05 | ✗  look 6→5: +0.00R | 5 | 0.04R | 4, -0.79 (-0.71 / -1.03) | 0 / 4 of 59 | 4 (-0.74) | Monte Carlo 95% worst drawdown per 100 trades 18.9R - limit 17R |
| P01-BREAKOUT-V5-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2760 | 36.3 | +0.101 | 1.18 | 61.0R | +0.10 / +0.10 | +0.16 / +0.04 | 4/5 | +0.07 | +0.05 | stable | 6 | 0.05R | 20, +0.30 (-0.13 / +1.30) | 124 / 22 of 295 | 0 | profit factor 1.18; Monte Carlo 95% worst drawdown per 100 trades 22.6R - limit 17R |
| R4-HLHB 🧪 lab | 1.0 | 1h | **BACKTESTING** | 260 | 41.5 | +0.099 | 1.18 | 12.4R | +0.14 / +0.01 | -0.01 / +0.20 | 5/5 | +0.05 | +0.00 | ✗  rsi_n 10→8: -0.01R | 4 | 0.08R | 2, -1.14 (-1.14 / +0.00) | 118 / 57 of 182 | 0 | avg +0.10R/trade (needs +0.10R); profit factor 1.18; recovery factor 2.09 (net +25.8R / max drawdown 12.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R |
| P05-RANGE-REVERSAL-V4-S1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 430 | 37.4 | +0.097 | 1.15 | 21.7R | +0.05 / +0.22 | +0.14 / +0.06 | 4/5 | +0.05 | +0.01 | ✗  bb_k 2.0→2.4: -0.02R | 5 | 0.06R | 3, -0.22 (+0.00 / -0.22) | 2539 / 0 of 2628 | 0 | avg +0.10R/trade (needs +0.10R); profit factor 1.15; max drawdown 21.7R |
| donchian_breakout-VEXIT-FDISP-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1059 | 36.4 | +0.095 | 1.17 | 22.4R | +0.05 / +0.16 | +0.07 / +0.12 | 5/5 | +0.06 | +0.03 | stable | 5 | 0.07R | 26, +0.15 (-0.33 / +1.07) | 50 / 17 of 175 | 0 | avg +0.10R/trade (needs +0.10R); profit factor 1.17; Monte Carlo 95% worst drawdown per 100 trades 23.3R - limit 17R |
| P01-BREAKOUT-V2-FDISP-FRETEST 🧪 lab | 1.0 | 15m | **BACKTESTING** | 1310 | 37.3 | +0.085 | 1.15 | 50.6R | +0.03 / +0.15 | +0.05 / +0.12 | 4/5 | +0.04 | -0.00 | stable | 5 | 0.09R | 18, +0.54 (-0.13 / +1.89) | 157 / 84 of 286 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; recovery factor 2.19 (net +110.8R / max drawdown 50.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.3R - limit 17R |
| donchian_breakout-VEXIT-S4-FRETEST-S3 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2035 | 35.8 | +0.085 | 1.16 | 44.6R | +0.07 / +0.12 | +0.13 / +0.03 | 3/5 | +0.06 | +0.04 | stable | 6 | 0.04R | 12, +0.01 (-0.21 / +2.47) | 162 / 83 of 371 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.16; Monte Carlo 95% worst drawdown per 100 trades 21.9R - limit 17R |
| P01-BREAKOUT-V2-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1836 | 35.5 | +0.084 | 1.15 | 41.7R | +0.07 / +0.11 | +0.17 / -0.01 | 3/5 | +0.06 | +0.04 | stable | 6 | 0.04R | 10, +1.00 (+0.37 / +2.48) | 209 / 142 of 469 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 23.3R - limit 17R |
| TRD-H4-BREAKOUT-S3-FDISP-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 1054 | 39.8 | +0.083 | 1.13 | 63.9R | -0.03 / +0.20 | +0.00 / +0.17 | 3/5 | +0.04 | +0.01 | stable | 6 | 0.09R | 21, +0.64 (+0.86 / +0.27) | 4 / 12 of 168 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.13; recovery factor 1.37 (net +87.8R / max drawdown 63.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.0R - limit 17R; longest drawdown 1275 days = 71% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 3754 | 35.3 | +0.082 | 1.15 | 75.4R | +0.08 / +0.09 | +0.13 / +0.03 | 4/5 | +0.06 | +0.03 | stable | 7 | 0.05R | 26, +0.24 (-0.06 / +0.72) | 209 / 29 of 469 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 23.2R - limit 17R |
| donchian_breakout-VEXIT-S4-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1673 | 35.2 | +0.081 | 1.15 | 43.7R | +0.08 / +0.08 | +0.17 / -0.01 | 3/5 | +0.06 | +0.04 | stable | 4 | 0.04R | 12, -0.04 (-0.27 / +2.47) | 112 / 65 of 276 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 22.9R - limit 17R |
| P01-BREAKOUT-V2-FRETEST 🧪 lab | 1.0 | 15m | **BACKTESTING** | 1873 | 36.7 | +0.080 | 1.14 | 62.8R | +0.04 / +0.14 | +0.05 / +0.11 | 3/5 | +0.03 | -0.01 | stable | 6 | 0.09R | 24, +0.64 (+0.13 / +1.36) | 266 / 139 of 478 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.14; recovery factor 2.38 (net +149.5R / max drawdown 62.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.9R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1982 | 35.0 | +0.080 | 1.12 | 94.6R | +0.08 / +0.08 | +0.10 / +0.06 | 4/5 | +0.04 | +0.01 | stable | 6 | 0.05R | 14, -0.34 (-0.72 / +0.33) | 2888 / 2983 of 6268 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.12; recovery factor 1.69 (net +159.4R / max drawdown 94.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.9R - limit 17R |
| P02-EMA-PULLBACK-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 323 | 35.0 | +0.078 | 1.11 | 19.3R | +0.11 / +0.02 | +0.04 / +0.11 | 2/5 ✗ | +0.04 | -0.01 | stable | 3 | 0.06R | 1, -1.03 (-1.03 / +0.00) | 1117 / 329 of 1455 | 1 (+3.77) | avg +0.08R/trade (needs +0.10R); profit factor 1.11; recovery factor 1.30 (net +25.1R / max drawdown 19.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.8R - limit 17R |
| P07-SQUEEZE-RETEST-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 734 | 34.9 | +0.075 | 1.11 | 37.6R | -0.04 / +0.33 | +0.10 / +0.05 | 3/5 | +0.04 | +0.00 | stable | 5 | 0.06R | 3, +0.68 (+0.68 / +0.00) | 319 / 175 of 517 | 2 (+0.48) | avg +0.07R/trade (needs +0.10R); profit factor 1.11; recovery factor 1.45 (net +54.8R / max drawdown 37.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.9R - limit 17R; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1204 | 36.0 | +0.072 | 1.13 | 37.4R | -0.00 / +0.17 | +0.08 / +0.06 | 4/5 | +0.04 | +0.01 | stable | 6 | 0.06R | 16, +0.51 (-0.08 / +1.48) | 230 / 126 of 482 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.13; recovery factor 2.30 (net +86.1R / max drawdown 37.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.7R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FRETEST-S3 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1737 | 35.3 | +0.072 | 1.13 | 35.9R | +0.04 / +0.13 | +0.05 / +0.09 | 4/5 | +0.04 | +0.01 | stable | 5 | 0.06R | 18, -0.08 (-0.23 / +2.48) | 131 / 39 of 292 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.13; Monte Carlo 95% worst drawdown per 100 trades 22.3R - limit 17R |
| P07-SQUEEZE-RETEST-V3 🧪 lab | 1.0 | 4h | **BACKTESTING** | 256 | 36.3 | +0.072 | 1.12 | 19.4R | +0.08 / +0.05 | +0.07 / +0.07 | 3/5 | +0.05 | +0.02 | stable | 5 | 0.05R | 2, +1.72 (+1.72 / +0.00) | 50 / 63 of 127 | 3 (+2.47) | avg +0.07R/trade (needs +0.10R); profit factor 1.12; recovery factor 0.95 (net +18.5R / max drawdown 19.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.0R - limit 17R |
| TRD-H4-BREAKOUT-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1198 | 39.1 | +0.071 | 1.12 | 49.4R | -0.05 / +0.21 | +0.04 / +0.10 | 2/5 ✗ | +0.05 | -0.01 | stable | 6 | 0.06R | 16, +0.69 (-0.02 / +1.87) | 29 / 44 of 455 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.12; recovery factor 1.71 (net +84.7R / max drawdown 49.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.1R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2106 | 35.1 | +0.071 | 1.13 | 57.1R | +0.07 / +0.07 | +0.15 / -0.02 | 3/5 | +0.05 | +0.02 | stable | 6 | 0.04R | 26, +0.15 (-0.21 / +0.72) | 83 / 68 of 314 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.13; recovery factor 2.61 (net +149.0R / max drawdown 57.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.1R - limit 17R |
| TRD-H4-PULLBACK-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2686 | 40.3 | +0.070 | 1.12 | 65.5R | -0.01 / +0.20 | +0.00 / +0.13 | 4/5 | +0.04 | +0.00 | stable | 7 | 0.08R | 29, +0.90 (+0.62 / +1.35) | 47 / 94 of 907 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.12; recovery factor 2.89 (net +189.2R / max drawdown 65.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.6R - limit 17R; longest drawdown 1326 days = 72% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 371 | 36.1 | +0.070 | 1.1 | 25.3R | +0.01 / +0.22 | +0.12 / +0.03 | 4/5 | +0.02 | -0.02 | ✗  bb_k 2.0→2.4: -0.01R | 5 | 0.07R | 3, -0.22 (+0.00 / -0.22) | 615 / 0 of 677 | 1 (-1.06) | avg +0.07R/trade (needs +0.10R); profit factor 1.10; max drawdown 25.3R |
| TRD-H4-BREAKOUT-FDISP-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 990 | 38.8 | +0.062 | 1.1 | 55.0R | -0.04 / +0.17 | -0.03 / +0.15 | 3/5 | +0.01 | -0.03 | stable | 5 | 0.09R | 20, +0.72 (+1.02 / +0.27) | 1 / 7 of 98 | 0 | avg +0.06R/trade (needs +0.10R); profit factor 1.10; recovery factor 1.12 (net +61.4R / max drawdown 55.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.1R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4 🧪 lab | 1.0 | 1h | **BACKTESTING** | 951 | 40.3 | +0.061 | 1.11 | 29.4R | +0.06 / +0.07 | +0.01 / +0.12 | 3/5 | +0.04 | +0.01 | stable | 6 | 0.04R | 8, +0.92 (+0.40 / +2.48) | 15 / 41 of 229 | 0 | avg +0.06R/trade (needs +0.10R); profit factor 1.11; recovery factor 1.96 (net +57.8R / max drawdown 29.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R |
| P01-BREAKOUT-V2-FDISP 🧪 lab | 1.0 | 30m | **BACKTESTING** | 943 | 36.8 | +0.053 | 1.09 | 62.0R | -0.05 / +0.19 | +0.02 / +0.08 | 3/5 | -0.00 | -0.07 | stable | 5 | 0.11R | 15, +0.57 (+0.32 / +0.95) | 137 / 75 of 297 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.09; recovery factor 0.81 (net +50.0R / max drawdown 62.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R; not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 373 | 33.0 | +0.051 | 1.07 | 27.0R | +0.01 / +0.13 | +0.08 / +0.02 | 2/5 ✗ | +0.02 | -0.04 | ✗  stop atr 1.5→1.2: -0.01R | 5 | 0.06R | 1, -1.03 (-1.03 / +0.00) | 831 / 359 of 1198 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.07; recovery factor 0.71 (net +19.2R / max drawdown 27.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.1R - limit 17R |
| donchian_breakout-VEXIT-S4-FDISP 🧪 lab | 1.0 | 30m | **BACKTESTING** | 956 | 36.6 | +0.050 | 1.08 | 43.4R | -0.01 / +0.13 | +0.06 / +0.04 | 3/5 | -0.01 | -0.06 | stable | 5 | 0.10R | 17, +0.04 (-0.10 / +1.11) | 42 / 13 of 116 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 1.10 (net +47.8R / max drawdown 43.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP 🧪 lab | 1.0 | 15m | **BACKTESTING** | 754 | 38.2 | +0.049 | 1.07 | 37.1R | -0.05 / +0.15 | -0.02 / +0.12 | 3/5 | +0.01 | -0.01 | stable | 4 | 0.09R | 19, +0.52 (+0.55 / +0.46) | 1 / 5 of 60 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.07; recovery factor 1.00 (net +36.9R / max drawdown 37.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.7R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-S1 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1365 | 35.6 | +0.048 | 1.08 | 67.0R | -0.04 / +0.17 | +0.02 / +0.08 | 3/5 | -0.01 | -0.08 | stable | 5 | 0.11R | 16, +0.47 (+0.18 / +0.95) | 309 / 181 of 644 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 0.98 (net +65.6R / max drawdown 67.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.6R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 2013 | 38.8 | +0.046 | 1.08 | 70.7R | -0.02 / +0.17 | +0.00 / +0.09 | 3/5 | +0.02 | -0.02 | ✗  stop atr 2.0→1.6: -0.01R | 6 | 0.06R | 27, +0.28 (-0.23 / +1.48) | 182 / 278 of 2630 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 1.31 (net +92.8R / max drawdown 70.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.7R - limit 17R; longest drawdown 1448 days = 79% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-S1 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2000 | 34.5 | +0.046 | 1.08 | 52.9R | +0.03 / +0.09 | +0.05 / +0.04 | 4/5 | +0.00 | -0.04 | stable | 4 | 0.07R | 9, +0.01 (-0.19 / +0.71) | 319 / 237 of 696 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 1.76 (net +92.8R / max drawdown 52.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R |
| donchian_breakout-VEXIT-S4-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1213 | 34.7 | +0.044 | 1.08 | 40.0R | +0.00 / +0.10 | +0.06 / +0.03 | 3/5 | +0.01 | -0.02 | stable | 4 | 0.06R | 17, -0.26 (-0.43 / +2.48) | 79 / 29 of 206 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.08; recovery factor 1.33 (net +53.3R / max drawdown 40.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.8R - limit 17R |
| donchian_breakout-VEXIT-FDISP-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2283 | 34.8 | +0.043 | 1.07 | 72.4R | +0.05 / +0.03 | +0.06 / +0.02 | 4/5 | -0.00 | -0.04 | stable | 5 | 0.07R | 26, +0.14 (-0.55 / +1.09) | 126 / 76 of 410 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 1.34 (net +97.1R / max drawdown 72.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R |
| P03-FIB-PULLBACK-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 259 | 32.8 | +0.039 | 1.05 | 49.6R | +0.02 / +0.08 | +0.04 / +0.04 | 3/5 ✗ | +0.00 | -0.05 | stable | 3 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 747 / 404 of 1163 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.20 (net +10.1R / max drawdown 49.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.7R - limit 17R; longest drawdown 2057 days = 63% of the tested period (limit 55%) |
| TRD-H4-BREAKOUT-FDISP 🧪 lab | 1.0 | 15m | **BACKTESTING** | 733 | 37.7 | +0.038 | 1.06 | 37.0R | -0.08 / +0.16 | -0.03 / +0.11 | 3/5 | +0.00 | -0.03 | stable | 4 | 0.09R | 18, +0.60 (+0.70 / +0.46) | 1 / 4 of 56 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.06; recovery factor 0.75 (net +27.9R / max drawdown 37.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.0R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1455 | 34.5 | +0.035 | 1.06 | 38.9R | +0.01 / +0.07 | +0.03 / +0.04 | 3/5 | -0.00 | -0.04 | stable | 5 | 0.07R | 35, +0.38 (-0.18 / +1.22) | 100 / 31 of 305 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.06; recovery factor 1.30 (net +50.5R / max drawdown 38.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.4R - limit 17R; longest drawdown 1095 days = 61% of the tested period (limit 55%) |
| P07-SQUEEZE-RETEST-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 807 | 35.4 | +0.035 | 1.06 | 35.2R | -0.04 / +0.19 | +0.05 / +0.01 | 2/5 ✗ | +0.01 | -0.04 | ✗  stop atr 1.5→1.2: -0.02R | 5 | 0.06R | 3, +0.90 (+0.90 / +0.00) | 319 / 175 of 517 | 5 (+1.05) | avg +0.03R/trade (needs +0.10R); profit factor 1.06; recovery factor 0.80 (net +28.2R / max drawdown 35.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.7R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2055 | 39.8 | +0.034 | 1.06 | 95.1R | -0.03 / +0.15 | -0.02 / +0.08 | 2/5 ✗ | -0.01 | -0.04 | stable | 5 | 0.09R | 19, +1.10 (+1.33 / +0.71) | 17 / 44 of 350 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.06; recovery factor 0.73 (net +69.8R / max drawdown 95.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.2R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-noT4 | 1.0 | 1h | **BACKTESTING** | 2719 | 36.9 | +0.033 | 1.05 | 77.2R | +0.03 / +0.05 | +0.09 / -0.03 | 4/5 | +0.01 | -0.02 | ✗  stop atr 2.0→1.6: -0.01R | 5 | 0.05R | 30, +0.17 (-0.65 / +1.12) | 121 / 367 of 694 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 1.15 (net +89.0R / max drawdown 77.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.2R - limit 17R |
| TRD-H4-PULLBACK | 1.0 | 1h | **BACKTESTING** | 822 | 37.8 | +0.032 | 1.05 | 44.3R | +0.02 / +0.05 | -0.04 / +0.12 | 3/5 | +0.01 | -0.02 | stable | 3 | 0.04R | 3, +1.57 (+1.11 / +2.49) | 10 / 26 of 152 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.59 (net +26.0R / max drawdown 44.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.5R - limit 17R; longest drawdown 2063 days = 62% of the tested period (limit 55%) |
| TRD-H4-BREAKOUT-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2141 | 39.7 | +0.031 | 1.05 | 113.0R | -0.06 / +0.14 | +0.01 / +0.05 | 2/5 ✗ | +0.00 | -0.03 | ✗  stop atr 2.0→1.6: -0.03R | 7 | 0.09R | 35, +0.54 (+0.13 / +1.92) | 20 / 41 of 400 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.58 (net +65.4R / max drawdown 113.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.0R - limit 17R; longest drawdown 1538 days = 86% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3 🧪 lab | 1.0 | 30m | **BACKTESTING** | 859 | 36.8 | +0.027 | 1.04 | 76.3R | -0.12 / +0.25 | -0.01 / +0.06 | 2/5 ✗ | +0.02 | -0.01 | stable | 5 | 0.06R | 12, +0.76 (+0.20 / +1.31) | 11 / 12 of 169 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.30 (net +23.0R / max drawdown 76.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.1R - limit 17R; longest drawdown 1778 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FDISP-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1908 | 34.6 | +0.027 | 1.05 | 62.0R | +0.02 / +0.04 | +0.02 / +0.03 | 3/5 | -0.01 | -0.05 | ✗  stop atr 2.0→1.6: -0.01R | 5 | 0.07R | 28, +0.23 (-0.17 / +1.07) | 137 / 35 of 297 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.82 (net +50.7R / max drawdown 62.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.9R - limit 17R; longest drawdown 1108 days = 61% of the tested period (limit 55%) |
| TRD-H4-PULLBACK | 1.0 | 15m | **BACKTESTING** | 1975 | 38.9 | +0.024 | 1.04 | 108.9R | -0.06 / +0.17 | -0.04 / +0.08 | 2/5 ✗ | -0.01 | -0.03 | stable | 4 | 0.09R | 19, +1.10 (+1.33 / +0.71) | 14 / 31 of 260 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.44 (net +47.8R / max drawdown 108.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.9R - limit 17R; longest drawdown 1706 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1151 | 37.5 | +0.021 | 1.03 | 69.8R | -0.08 / +0.20 | +0.00 / +0.04 | 3/5 | -0.01 | -0.03 | stable | 4 | 0.06R | 9, +0.45 (-0.05 / +2.20) | 26 / 50 of 403 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.35 (net +24.7R / max drawdown 69.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.8R - limit 17R; longest drawdown 1609 days = 88% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FRETEST 🧪 lab | 1.0 | 15m | **BACKTESTING** | 4082 | 34.7 | +0.020 | 1.03 | 123.4R | +0.02 / +0.02 | +0.01 / +0.03 | 3/5 | -0.03 | -0.09 | ✗  stop atr 2.0→1.6: -0.01R | 5 | 0.10R | 60, +0.40 (+0.05 / +0.93) | 266 / 52 of 478 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.65 (net +80.6R / max drawdown 123.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.7R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-FHTF 🧪 lab | 1.0 | 4h | **BACKTESTING** | 296 | 31.8 | +0.018 | 1.02 | 23.4R | +0.01 / +0.03 | +0.01 / +0.03 | 2/5 ✗ | -0.01 | -0.08 | ✗  fast 20→24: -0.04R | 3 | 0.06R | 1, -1.03 (-1.03 / +0.00) | 676 / 285 of 969 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.23 (net +5.3R / max drawdown 23.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.4R - limit 17R |
| donchian_breakout-VEXIT-FDISP | 1.0 | 1h | **BACKTESTING** | 1721 | 33.8 | +0.014 | 1.02 | 66.6R | +0.01 / +0.03 | +0.04 / -0.01 | 3/5 | -0.03 | -0.07 | ✗  stop atr 2.0→1.6: +0.00R | 4 | 0.07R | 21, -0.39 (-0.56 / -0.05) | 41 / 43 of 190 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.36 (net +23.9R / max drawdown 66.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.1R - limit 17R |
| P01-BREAKOUT-V5-FDISP-FRETEST 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2892 | 34.9 | +0.014 | 1.02 | 111.6R | +0.01 / +0.03 | +0.00 / +0.02 | 2/5 ✗ | -0.04 | -0.09 | ✗  stop atr 2.0→1.6: -0.01R | 4 | 0.10R | 45, +0.35 (-0.07 / +1.10) | 157 / 25 of 286 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.37 (net +41.0R / max drawdown 111.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.2R - limit 17R; longest drawdown 1035 days = 57% of the tested period (limit 55%) |
| donchian_breakout-VEXIT-FDISP | 1.0 | 30m | **BACKTESTING** | 1143 | 35.2 | +0.013 | 1.02 | 75.5R | -0.09 / +0.14 | -0.03 / +0.06 | 2/5 ✗ | -0.05 | -0.12 | ✗  stop atr 2.0→1.6: -0.03R | 3 | 0.11R | 28, +0.31 (-0.18 / +1.20) | 50 / 17 of 175 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.19 (net +14.5R / max drawdown 75.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.4R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1502 | 33.4 | +0.013 | 1.02 | 40.2R | -0.02 / +0.08 | +0.03 / -0.01 | 3/5 | -0.03 | -0.07 | ✗  vol_x 1.5→1.2: -0.00R | 4 | 0.07R | 8, -0.30 (-0.19 / -1.05) | 124 / 90 of 295 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.48 (net +19.4R / max drawdown 40.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.4R - limit 17R; not profitable in BOTH train and unseen test |
| bb_squeeze_breakout | 1.0 | 1h | **BACKTESTING** | 656 | 52.6 | +0.005 | 1.01 | 27.4R | +0.01 / +0.00 | -0.01 / +0.02 | 2/5 ✗ | -0.07 | -0.14 | ✗  bb_k 2→1: -0.04R | 3 | 0.12R | 10, +0.08 (+0.38 / -1.13) | 118 / 15 of 162 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.13 (net +3.5R / max drawdown 27.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R |
| P01-BREAKOUT-V5-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 2622 | 34.0 | +0.004 | 1.01 | 75.6R | +0.00 / +0.01 | +0.02 / -0.01 | 3/5 | -0.03 | -0.07 | ✗  stop atr 2.0→1.6: -0.02R | 4 | 0.07R | 37, +0.52 (+0.10 / +1.22) | 230 / 50 of 482 | 0 | avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.15 (net +11.1R / max drawdown 75.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.8R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%) |
| TRD-H4-BREAKOUT | 1.0 | 15m | **BACKTESTING** | 1049 | 36.2 | +0.003 | 1.0 | 64.8R | -0.09 / +0.10 | -0.05 / +0.06 | 1/5 ✗ | -0.03 | -0.07 | ✗  stop atr 2.0→1.6: -0.01R | 3 | 0.09R | 20, +1.04 (+1.16 / +0.91) | 4 / 12 of 106 | 0 | avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.04 (net +2.8R / max drawdown 64.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.7R - limit 17R; longest drawdown 1630 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S6-OB-FVG | 1.0 | 15m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  ob_bars 20→16: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 2 / 0 of 2 | 0 | only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| S6-OB-FVG-5M | 1.0 | 15m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  ob_bars 20→16: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 2 / 0 of 2 | 0 | only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| S7-SILVER-BULLET-5M | 1.0 | 15m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  sweep_bars 8→6: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 17 / 12 of 32 | 0 | only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-BREAKOUT | 1.0 | 5m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  stop buffer_atr 0.0→0.0: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; recovery factor - (net +0.0R / max drawdown 0.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades - - limit 17R; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-BREAKOUT-noCVD | 1.0 | 5m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  stop buffer_atr 0.0→0.0: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; recovery factor - (net +0.0R / max drawdown 0.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades - - limit 17R; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-APLUS | 1.0 | 5m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  stop buffer_atr 0.0→0.0: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 2 | 0 | only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; recovery factor - (net +0.0R / max drawdown 0.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades - - limit 17R; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V3 🧪 lab | 1.0 | 4h | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  dev 2.0→1.6: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| S7-SILVER-BULLET | 1.0 | 15m | **BACKTESTING** | 7 | 28.6 | -0.001 | 1.0 | 3.6R | +0.89 / -1.19 | +1.65 / -1.24 | 0/5 ✗ | -0.14 | -0.27 | ✗  sweep_bars 8→6: -0.59R | 0 | 0.33R | 0, +0.00 (+0.00 / +0.00) | 17 / 12 of 32 | 0 | not cost-viable: fees + slippage 0.33R per trade (stop must be ≥ 4x the round-trip cost); only 7 trades; avg -0.00R/trade (needs +0.10R); profit factor 1.00; longest drawdown 626 days = 69% of the tested period (limit 60%); only 3 unseen-test trades; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 5 | 40.0 | -0.009 | 0.98 | 3.2R | -0.16 / +0.22 | -0.15 / +0.20 | 0/5 ✗ | -0.03 | -0.06 | ✗  stop max_width_atr 3.0→2.4: -1.04R | 0 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 73 / 29 of 103 | 0 | only 5 trades; avg -0.01R/trade (needs +0.10R); profit factor 0.98; longest drawdown 3186 days = 100% of the tested period (limit 60%); only 2 unseen-test trades; not profitable in BOTH train and unseen test |
| macd_trend_cross | 1.0 | 4h | **BACKTESTING** | 29 | 51.7 | -0.018 | 0.97 | 4.5R | +0.13 / -0.42 | +0.31 / -0.37 | 2/5 ✗ | -0.04 | -0.07 | ✗  time_stop_bars 40→32: -0.04R | 2 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 209 / 11 of 225 | 0 | only 29 trades; avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.11 (net -0.5R / max drawdown 4.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R; only 8 unseen-test trades; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG-noSMC | 1.0 | 30m | **BACKTESTING** | 15 | 46.7 | -0.027 | 0.94 | 2.9R | +0.07 / -0.09 | -0.20 / +0.09 | 0/5 ✗ | -0.19 | -0.26 | ✗  stop buffer_atr 0.2→0.24: -0.11R | 1 | 0.12R | 0, +0.00 (+0.00 / +0.00) | 299 / 115 of 534 | 0 | only 15 trades; avg -0.03R/trade (needs +0.10R); profit factor 0.94; only 9 unseen-test trades; not profitable in BOTH train and unseen test |
| S7-SILVER-BULLET-noSMC | 1.0 | 15m | **BACKTESTING** | 21 | 38.1 | -0.138 | 0.83 | 7.9R | -0.20 / -0.07 | +1.42 / -0.76 | 2/5 ✗ | -0.96 | -0.79 | ✗  stop buffer_atr 0.2→0.24: -0.54R | 0 | 0.28R | 0, +0.00 (+0.00 / +0.00) | 40 / 18 of 64 | 0 | not cost-viable: fees + slippage 0.28R per trade (stop must be ≥ 4x the round-trip cost); only 21 trades; avg -0.14R/trade (needs +0.10R); profit factor 0.83; longest drawdown 1566 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 12 | 33.3 | -0.164 | 0.73 | 3.5R | +0.00 / -0.16 | -0.07 / -1.17 | 0/5 ✗ | -0.20 | -0.24 | ✗  fund_lo 0.01→0.008: -0.29R | 0 | 0.08R | 3, +0.25 (+0.33 / +0.10) | 0 / 0 of 5 | 0 | only 12 trades; avg -0.16R/trade (needs +0.10R); profit factor 0.73; longest drawdown 75 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 3 | 33.3 | -0.173 | 0.75 | 2.1R | +0.00 / -0.17 | -0.17 / +0.00 | 0/5 ✗ | -0.20 | -0.22 | ✗  stop atr 2.0→2.4: -0.20R | 0 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 1 / 0 of 8 | 0 | only 3 trades; avg -0.17R/trade (needs +0.10R); profit factor 0.75; longest drawdown 58 days = 100% of the tested period (limit 60%); only 3 unseen-test trades; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 5 | 40.0 | -0.176 | 0.72 | 3.2R | -0.47 / +0.27 | -0.46 / +0.25 | 0/5 ✗ | -0.20 | -0.23 | ✗  stop max_width_atr 3.0→2.4: -1.04R | 0 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 73 / 29 of 103 | 0 | only 5 trades; avg -0.18R/trade (needs +0.10R); profit factor 0.72; longest drawdown 3186 days = 100% of the tested period (limit 60%); only 2 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-B-APLUS | 1.0 | 15m | **BACKTESTING** | 77 | 40.3 | -0.243 | 0.59 | 18.7R | -0.48 / -0.12 | -0.22 / -0.26 | 0/5 ✗ | -0.51 | -0.37 | ✗  stop buffer_atr 0.0→0.0: -0.24R | 1 | 0.18R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 5 | 0 | only 77 trades; avg -0.24R/trade (needs +0.15R); profit factor 0.59; max drawdown 18.7R; longest drawdown 726 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-B-SWEEP-noCVD | 1.0 | 5m | **BACKTESTING** | 37 | 43.2 | -0.253 | 0.55 | 11.6R | +0.00 / -0.25 | -0.29 / -0.23 | 0/5 ✗ | -0.31 | -0.43 | ✗  stop buffer_atr 0.0→0.0: -0.25R | 1 | 0.51R | 6, +0.01 (-0.10 / +0.22) | 0 / 0 of 23 | 0 | not cost-viable: fees + slippage 0.51R per trade (stop must be ≥ 4x the round-trip cost); only 37 trades; avg -0.25R/trade (needs +0.15R); profit factor 0.55; max drawdown 11.6R; longest drawdown 93 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-A-GRADED | 1.0 | 5m | **BACKTESTING** | 68 | 39.7 | -0.290 | 0.55 | 19.7R | -0.24 / -0.49 | -0.27 / -0.30 | 3/5 ✗ | -0.48 | -0.52 | ✗  time_stop_bars 48→38: -0.31R | 1 | 0.18R | 3, -1.12 (+0.00 / -1.12) | 0 / 0 of 4 | 0 | only 68 trades; avg -0.29R/trade (needs +0.15R); profit factor 0.55; recovery factor -1.00 (net -19.7R / max drawdown 19.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 47.9R - limit 17R; longest drawdown 723 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 11 | 36.4 | -0.308 | 0.51 | 4.3R | -0.57 / +0.15 | -0.79 / +0.27 | 0/5 ✗ | -0.34 | -0.37 | ✗  stop max_width_atr 3.0→2.4: -0.47R | 0 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 63 / 31 of 96 | 0 | only 11 trades; avg -0.31R/trade (needs +0.10R); profit factor 0.51; longest drawdown 3139 days = 100% of the tested period (limit 60%); only 4 unseen-test trades; not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP-5M | 1.0 | 30m | **BACKTESTING** | 6 | 33.3 | -0.331 | 0.61 | 3.2R | +1.21 / -0.64 | -0.30 / -0.36 | 0/5 ✗ | -0.56 | -0.67 | ✗  stop buffer_atr 0.2→0.24: -0.53R | 0 | 0.27R | 1, -1.18 (-1.18 / +0.00) | 39 / 70 of 118 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); only 6 trades; avg -0.33R/trade (needs +0.10R); profit factor 0.61; longest drawdown 365 days = 100% of the tested period (limit 60%); only 5 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-A-APLUS | 1.0 | 5m | **BACKTESTING** | 54 | 35.2 | -0.353 | 0.49 | 19.1R | -0.30 / -0.56 | -0.22 / -0.42 | 2/5 ✗ | -0.42 | -0.52 | ✗  time_stop_bars 48→38: -0.38R | 1 | 0.18R | 1, -1.08 (+0.00 / -1.08) | 0 / 0 of 2 | 0 | only 54 trades; avg -0.35R/trade (needs +0.15R); profit factor 0.49; recovery factor -1.00 (net -19.1R / max drawdown 19.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 53.6R - limit 17R; longest drawdown 723 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-A-PULLBACK-LDN | 1.0 | 5m | **BACKTESTING** | 21 | 38.1 | -0.544 | 0.29 | 11.5R | -0.57 / -0.38 | -0.66 / -0.50 | 0/5 ✗ | -0.57 | -0.67 | ✗  stop buffer_atr 0.0→0.0: -0.54R | 0 | 0.25R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 1 | 0 | not cost-viable: fees + slippage 0.25R per trade (stop must be ≥ 4x the round-trip cost); only 21 trades; avg -0.54R/trade (needs +0.15R); profit factor 0.29; recovery factor -0.99 (net -11.4R / max drawdown 11.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 68.9R - limit 17R; longest drawdown 680 days = 100% of the tested period (limit 55%); only 3 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-A-PULLBACK | 1.0 | 5m | **BACKTESTING** | 13 | 38.5 | -0.558 | 0.24 | 7.2R | -0.50 / -1.29 | -0.62 / -0.54 | 0/5 ✗ | -0.69 | -0.44 | ✗  stop buffer_atr 0.0→0.0: -0.56R | 0 | 0.20R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 1 | 0 | only 13 trades; avg -0.56R/trade (needs +0.15R); profit factor 0.24; recovery factor -1.00 (net -7.2R / max drawdown 7.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 68.8R - limit 17R; longest drawdown 680 days = 100% of the tested period (limit 55%); only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-A-PULLBACK-CVD | 1.0 | 5m | **BACKTESTING** | 11 | 36.4 | -0.589 | 0.22 | 6.5R | -0.52 / -1.29 | -1.16 / -0.46 | 0/5 ✗ | -0.69 | -0.44 | ✗  stop buffer_atr 0.0→0.0: -0.59R | 0 | 0.18R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 11 trades; avg -0.59R/trade (needs +0.15R); profit factor 0.22; recovery factor -1.00 (net -6.5R / max drawdown 6.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 72.8R - limit 17R; longest drawdown 680 days = 100% of the tested period (limit 55%); only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-GRADED | 1.0 | 5m | **BACKTESTING** | 7 | 28.6 | -0.613 | 0.18 | 4.3R | -0.52 / -0.85 | -1.17 / +0.13 | 0/5 ✗ | -0.35 | -1.23 | ✗  stop buffer_atr 0.0→0.0: -0.61R | 0 | 0.18R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 2 | 0 | only 7 trades; avg -0.61R/trade (needs +0.15R); profit factor 0.18; recovery factor -1.00 (net -4.3R / max drawdown 4.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 73.6R - limit 17R; longest drawdown 714 days = 100% of the tested period (limit 55%); only 2 unseen-test trades; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG | 1.0 | 30m | **BACKTESTING** | 9 | 11.1 | -0.653 | 0.38 | 5.9R | -0.24 / -1.17 | -1.22 / -0.37 | 0/5 ✗ | -0.67 | -0.75 | ✗  sweep_bars 20→24: -0.73R | 0 | 0.24R | 0, +0.00 (+0.00 / +0.00) | 23 / 3 of 29 | 0 | only 9 trades; avg -0.65R/trade (needs +0.10R); profit factor 0.38; longest drawdown 916 days = 100% of the tested period (limit 60%); only 4 unseen-test trades; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG | 1.0 | 15m | **BACKTESTING** | 12 | 25.0 | -0.839 | 0.34 | 10.1R | -0.25 / -2.60 | -0.88 / -0.79 | 1/5 ✗ | -0.96 | -1.31 | ✗  stop buffer_atr 0.2→0.16: -3.30R | 0 | 0.34R | 0, +0.00 (+0.00 / +0.00) | 29 / 3 of 35 | 0 | not cost-viable: fees + slippage 0.34R per trade (stop must be ≥ 4x the round-trip cost); only 12 trades; avg -0.84R/trade (needs +0.10R); profit factor 0.34; max drawdown 10.1R; longest drawdown 1063 days = 100% of the tested period (limit 60%); only 3 unseen-test trades; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V3 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1 | 0.0 | -1.020 | 0.0 | 1.0R | -1.02 / +0.00 | -1.02 / +0.00 | 0/5 ✗ | -1.03 | -1.04 | ✗  n 20→16: -1.02R | 0 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 11 / 0 of 11 | 0 | only 1 trades; avg -1.02R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1 | 0.0 | -1.089 | 0.0 | 1.1R | +0.00 / -1.09 | +0.00 / -1.09 | 0/5 ✗ | -1.13 | -1.18 | ✗  stop atr 1.5→1.2: -1.11R | 0 | 0.11R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 1 trades; avg -1.09R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1 | 0.0 | -1.089 | 0.0 | 1.1R | +0.00 / -1.09 | +0.00 / -1.09 | 0/5 ✗ | -1.13 | -1.18 | ✗  stop atr 1.5→1.2: -1.11R | 0 | 0.11R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 1 trades; avg -1.09R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG-5M | 1.0 | 30m | **BACKTESTING** | 1 | 0.0 | -1.208 | 0.0 | 1.2R | -1.21 / +0.00 | -1.21 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  stop buffer_atr 0.2→0.16: -1.21R | 0 | 0.27R | 0, +0.00 (+0.00 / +0.00) | 23 / 3 of 29 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); only 1 trades; avg -1.21R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4-S2 🧪 lab | 1.0 | 1h | **FORMALIZED** | - | - | - | - | - | - / - | - / - | - | - | - | - | - | - | 15, +0.62 (+0.31 / +0.98) | 56 / 86 of 1129 | 0 | waiting for the first daily research run (Layers B/C) |
| TRD-H4-PULLBACK-S4-S2 🧪 lab | 1.0 | 30m | **FORMALIZED** | - | - | - | - | - | - / - | - / - | - | - | - | - | - | - | 22, +0.33 (-0.15 / +1.16) | 91 / 149 of 1751 | 0 | waiting for the first daily research run (Layers B/C) |
| TRD-H4-PULLBACK-S4-S2 🧪 lab | 1.0 | 15m | **FORMALIZED** | - | - | - | - | - | - / - | - / - | - | - | - | - | - | - | 30, +0.72 (+0.51 / +0.98) | 68 / 143 of 1408 | 0 | waiting for the first daily research run (Layers B/C) |
| TRD-H4-PULLBACK-S4-S2 🧪 lab | 1.0 | 5m | **FORMALIZED** | - | - | - | - | - | - / - | - / - | - | - | - | - | - | - | 83, +0.28 (+0.22 / +0.34) | 172 / 124 of 2691 | 0 | waiting for the first daily research run (Layers B/C) |
| P04-MACD-SUPERTREND-V3 🧪 lab | 1.0 | 4h | **FAILED** | 156 | 39.7 | +0.228 | 1.39 | 10.7R | +0.36 / -0.03 | +0.29 / +0.15 | 5/5 | +0.21 | +0.18 | stable | 6 | 0.04R | 2, +0.71 (+0.71 / +0.00) | 61 / 49 of 118 | 1 (-1.03) | Monte Carlo 95% worst drawdown per 100 trades 18.9R - limit 17R; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V4 🧪 lab | 1.0 | 4h | **FAILED** | 384 | 37.8 | +0.143 | 1.22 | 37.2R | +0.31 / -0.25 | +0.28 / -0.01 | 4/5 | +0.11 | +0.08 | stable | 6 | 0.04R | 2, +0.37 (+0.37 / +0.00) | 285 / 113 of 415 | 1 (-1.02) | recovery factor 1.47 (net +54.8R / max drawdown 37.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.3R - limit 17R; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V1 🧪 lab | 1.0 | 4h | **FAILED** | 395 | 36.5 | +0.130 | 1.21 | 37.1R | +0.27 / -0.20 | +0.18 / +0.07 | 3/5 | +0.10 | +0.07 | stable | 5 | 0.04R | 2, +0.71 (+0.71 / +0.00) | 285 / 113 of 415 | 4 (-0.15) | recovery factor 1.38 (net +51.2R / max drawdown 37.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.7R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT 🧪 lab | 1.0 | 4h | **FAILED** | 39 | 41.0 | +0.107 | 1.18 | 8.0R | +0.30 / -0.10 | +0.23 / -0.03 | 2/5 ✗ | +0.08 | +0.06 | ✗  f_ext 2.0→1.6: -0.99R | 3 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 33 / 7 of 50 | 0 | profit factor 1.18; recovery factor 0.52 (net +4.2R / max drawdown 8.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R; not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V4-S2 🧪 lab | 1.0 | 4h | **FAILED** | 1184 | 36.4 | +0.103 | 1.15 | 58.4R | +0.17 / -0.03 | +0.16 / +0.04 | 2/5 ✗ | +0.07 | +0.03 | stable | 5 | 0.06R | 9, -0.36 (-0.63 / +0.60) | 2719 / 1132 of 3941 | 0 | profit factor 1.15; recovery factor 2.09 (net +122.1R / max drawdown 58.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.2R - limit 17R; not profitable in BOTH train and unseen test |
| bb_squeeze_breakout | 1.0 | 4h | **FAILED** | 220 | 51.8 | +0.038 | 1.07 | 27.8R | +0.19 / -0.30 | +0.16 / -0.07 | 2/5 ✗ | -0.01 | -0.04 | ✗  stop atr 1.5→1.8: -0.00R | 5 | 0.07R | 2, -1.05 (+0.00 / -1.05) | 150 / 47 of 224 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 0.30 (net +8.3R / max drawdown 27.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.9R - limit 17R; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG-noSMC | 1.0 | 15m | **FAILED** | 31 | 45.2 | +0.013 | 1.02 | 7.9R | +0.51 / -0.59 | +0.72 / -0.50 | 2/5 ✗ | -0.03 | -0.10 | ✗  stop max_width_atr 3.0→2.4: -0.09R | 3 | 0.16R | 0, +0.00 (+0.00 / +0.00) | 350 / 109 of 571 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V2 🧪 lab | 1.0 | 1h | **FAILED** | 1067 | 34.5 | +0.010 | 1.02 | 62.6R | +0.02 / -0.01 | +0.07 / -0.08 | 2/5 ✗ | -0.04 | -0.09 | ✗  stop atr 1.5→1.2: -0.05R | 4 | 0.10R | 7, +0.22 (+0.03 / +0.69) | 218 / 58 of 312 | 2 (-1.05) | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.17 (net +10.5R / max drawdown 62.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FDISP 🧪 lab | 1.0 | 1h | **FAILED** | 1376 | 33.2 | -0.004 | 0.99 | 55.6R | -0.01 / +0.01 | +0.02 / -0.04 | 2/5 ✗ | -0.04 | -0.08 | ✗  stop atr 2.0→1.6: -0.01R | 3 | 0.07R | 9, -0.46 (-0.46 / +0.00) | 66 / 43 of 169 | 0 | avg -0.00R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.11 (net -5.9R / max drawdown 55.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.9R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3 🧪 lab | 1.0 | 15m | **FAILED** | 1509 | 35.5 | -0.006 | 0.99 | 83.2R | -0.08 / +0.11 | -0.05 / +0.03 | 2/5 ✗ | -0.05 | -0.08 | ✗  stop atr 2.0→1.6: -0.04R | 4 | 0.09R | 21, +0.94 (+0.70 / +1.33) | 8 / 14 of 156 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.10 (net -8.4R / max drawdown 83.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.8R - limit 17R; longest drawdown 1776 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S2 🧪 lab | 1.0 | 5m | **FAILED** | 2805 | 38.5 | -0.006 | 0.99 | 142.3R | -0.04 / +0.07 | -0.06 / +0.03 | 3/5 | -0.04 | -0.08 | ✗  stop atr 2.0→1.6: -0.02R | 4 | 0.14R | 80, +0.24 (+0.21 / +0.28) | 109 / 83 of 1721 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.11 (net -15.7R / max drawdown 142.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.2R - limit 17R; longest drawdown 670 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FDISP 🧪 lab | 1.0 | 1h | **FAILED** | 3036 | 33.5 | -0.006 | 0.99 | 123.9R | -0.01 / -0.00 | +0.01 / -0.02 | 2/5 ✗ | -0.05 | -0.10 | ✗  stop atr 2.0→1.6: -0.03R | 3 | 0.08R | 21, -0.29 (-0.41 / -0.05) | 124 / 22 of 295 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.15 (net -19.0R / max drawdown 123.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.7R - limit 17R; longest drawdown 2114 days = 63% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2 🧪 lab | 1.0 | 1h | **FAILED** | 2022 | 32.6 | -0.006 | 0.99 | 95.3R | -0.05 / +0.08 | +0.03 / -0.05 | 2/5 ✗ | -0.05 | -0.09 | ✗  stop atr 2.0→1.6: -0.03R | 3 | 0.07R | 11, +0.51 (-0.11 / +1.60) | 209 / 142 of 469 | 17 (-0.31) | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.12 (net -11.9R / max drawdown 95.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 3224 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP-S2 🧪 lab | 1.0 | 30m | **FAILED** | 1653 | 34.1 | -0.007 | 0.99 | 117.3R | -0.08 / +0.10 | -0.05 / +0.04 | 2/5 ✗ | -0.07 | -0.14 | ✗  stop atr 2.0→1.6: -0.04R | 3 | 0.11R | 31, +0.42 (-0.12 / +1.28) | 129 / 44 of 377 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.10 (net -11.4R / max drawdown 117.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R; longest drawdown 1778 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P12-LEADER-C 🧪 lab | 1.0 | 4h | **FAILED** | 2838 | 41.4 | -0.007 | 0.99 | 117.3R | +0.03 / -0.10 | -0.01 / +0.00 | 3/5 ✗ | -0.04 | -0.07 | ✗  jump 3→2: -0.04R | 3 | 0.05R | 21, -0.18 (+0.26 / -1.06) | 0 / 39 of 413 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.17 (net -19.7R / max drawdown 117.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.1R - limit 17R; longest drawdown 1849 days = 55% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.1 | 30m | **FAILED** | 1334 | 34.8 | -0.012 | 0.98 | 73.8R | -0.06 / +0.05 | +0.03 / -0.05 | 2/5 ✗ | -0.07 | -0.13 | ✗  stop atr 2.0→1.6: -0.04R | 2 | 0.11R | 23, -0.01 (-0.25 / +1.57) | 79 / 29 of 206 | 0 | avg -0.01R/trade (needs +0.12R); profit factor 0.98; recovery factor -0.21 (net -15.8R / max drawdown 73.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 1775 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-S2 🧪 lab | 1.0 | 15m | **FAILED** | 3503 | 39.2 | -0.012 | 0.98 | 174.7R | -0.06 / +0.06 | -0.06 / +0.03 | 1/5 ✗ | -0.04 | -0.08 | ✗  time_stop_bars 48→38: -0.03R | 1 | 0.08R | 41, +0.35 (+0.10 / +0.97) | 164 / 240 of 2370 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.98; recovery factor -0.25 (net -43.0R / max drawdown 174.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.2R - limit 17R; longest drawdown 1776 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.1 | 1h | **FAILED** | 1846 | 32.6 | -0.014 | 0.98 | 98.1R | -0.04 / +0.04 | +0.03 / -0.06 | 2/5 ✗ | -0.06 | -0.09 | ✗  stop atr 2.0→1.6: -0.03R | 2 | 0.07R | 13, +0.06 (-0.37 / +2.46) | 112 / 65 of 276 | 0 | avg -0.01R/trade (needs +0.12R); profit factor 0.98; recovery factor -0.26 (net -25.6R / max drawdown 98.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 2061 days = 62% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-noT4 | 1.0 | 1h | **FAILED** | 3787 | 37.5 | -0.017 | 0.97 | 182.5R | +0.01 / -0.07 | -0.03 / -0.00 | 1/5 ✗ | -0.05 | -0.08 | ✗  stop atr 2.0→1.6: -0.04R | 3 | 0.05R | 28, -0.49 (-0.79 / +0.27) | 475 / 1846 of 2716 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.36 (net -65.0R / max drawdown 182.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.5R - limit 17R; longest drawdown 1916 days = 57% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.0 | 1h | **FAILED** | 2634 | 32.6 | -0.017 | 0.97 | 141.1R | -0.03 / +0.02 | +0.02 / -0.06 | 2/5 ✗ | -0.06 | -0.11 | ✗  stop atr 2.0→1.6: -0.03R | 2 | 0.08R | 30, +0.24 (-0.42 / +1.00) | 171 / 82 of 436 | 0 | avg -0.02R/trade (needs +0.12R); profit factor 0.97; recovery factor -0.31 (net -43.6R / max drawdown 141.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.3R - limit 17R; longest drawdown 2061 days = 61% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT | 1.0 | 1h | **FAILED** | 2316 | 32.5 | -0.018 | 0.97 | 125.2R | -0.04 / +0.03 | +0.01 / -0.05 | 3/5 ✗ | -0.06 | -0.10 | ✗  stop atr 2.0→1.6: -0.04R | 3 | 0.07R | 29, +0.00 (-0.59 / +0.73) | 83 / 68 of 314 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.34 (net -42.3R / max drawdown 125.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.7R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4 🧪 lab | 1.0 | 5m | **FAILED** | 2260 | 38.2 | -0.018 | 0.97 | 172.1R | -0.08 / +0.10 | -0.09 / +0.03 | 3/5 | -0.02 | -0.08 | ✗  stop atr 2.0→1.6: -0.04R | 1 | 0.14R | 65, +0.22 (+0.08 / +0.37) | 44 / 54 of 673 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.24 (net -40.6R / max drawdown 172.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.4R - limit 17R; longest drawdown 729 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5 🧪 lab | 1.0 | 1h | **FAILED** | 4117 | 32.9 | -0.018 | 0.97 | 212.0R | -0.03 / +0.01 | -0.00 / -0.03 | 2/5 ✗ | -0.07 | -0.11 | ✗  stop atr 2.0→1.6: -0.05R | 3 | 0.08R | 29, +0.07 (-0.46 / +0.73) | 209 / 29 of 469 | 12 (-0.73) | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.35 (net -74.8R / max drawdown 212.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.5R - limit 17R; longest drawdown 2410 days = 71% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT 🧪 lab | 1.0 | 15m | **FAILED** | 237 | 36.3 | -0.019 | 0.97 | 36.9R | -0.31 / +0.26 | -0.16 / +0.13 | 3/5 ✗ | -0.09 | -0.10 | ✗  f_ext 2.0→1.6: -0.12R | 3 | 0.10R | 7, +0.93 (+1.27 / -1.06) | 0 / 0 of 11 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.12 (net -4.6R / max drawdown 36.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.2R - limit 17R; longest drawdown 1671 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| macd_trend_cross | 1.0 | 1h | **FAILED** | 146 | 51.4 | -0.022 | 0.96 | 25.9R | -0.17 / +0.31 | +0.01 / -0.05 | 3/5 ✗ | -0.07 | -0.12 | ✗  stop atr 1.5→1.2: -0.09R | 3 | 0.11R | 3, -1.08 (-1.08 / +0.00) | 175 / 4 of 186 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.12 (net -3.2R / max drawdown 25.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R; longest drawdown 1924 days = 59% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V2 🧪 lab | 1.0 | 1h | **FAILED** | 1224 | 33.8 | -0.022 | 0.97 | 92.4R | -0.05 / +0.05 | -0.08 / +0.05 | 3/5 ✗ | -0.07 | -0.11 | ✗  st_n 10→8: -0.03R | 4 | 0.08R | 7, +1.26 (+0.34 / +2.48) | 211 / 53 of 300 | 5 (+0.35) | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.29 (net -27.0R / max drawdown 92.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.3R - limit 17R; longest drawdown 2051 days = 61% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V3 🧪 lab | 1.0 | 1h | **FAILED** | 434 | 35.9 | -0.023 | 0.96 | 25.8R | -0.08 / +0.08 | -0.03 / -0.01 | 2/5 ✗ | -0.07 | -0.12 | ✗  stop atr 1.5→1.2: -0.09R | 4 | 0.10R | 6, +0.77 (+1.14 / -1.06) | 67 / 26 of 108 | 1 (+1.53) | avg -0.02R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.38 (net -9.9R / max drawdown 25.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.7R - limit 17R; longest drawdown 2060 days = 65% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK | 1.0 | 30m | **FAILED** | 1062 | 36.4 | -0.025 | 0.96 | 100.6R | -0.12 / +0.15 | -0.08 / +0.03 | 1/5 ✗ | -0.04 | -0.07 | ✗  entry offset_atr 0.25→0.3: -0.04R | 2 | 0.06R | 7, +0.47 (-0.34 / +2.48) | 20 / 35 of 284 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.27 (net -26.9R / max drawdown 100.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.0R - limit 17R; longest drawdown 1789 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-noT4 | 1.0 | 30m | **FAILED** | 2035 | 36.0 | -0.025 | 0.96 | 143.0R | -0.10 / +0.07 | -0.04 / -0.00 | 2/5 ✗ | -0.06 | -0.09 | ✗  stop atr 2.0→1.6: -0.04R | 2 | 0.07R | 45, +0.35 (-0.26 / +1.34) | 98 / 313 of 654 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.36 (net -51.8R / max drawdown 143.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.0R - limit 17R; longest drawdown 1670 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V2 🧪 lab | 1.0 | 30m | **FAILED** | 1468 | 35.0 | -0.025 | 0.96 | 113.0R | -0.09 / +0.12 | -0.05 / -0.00 | 3/5 | -0.10 | -0.17 | ✗  stop atr 2.0→1.6: -0.06R | 3 | 0.12R | 14, +0.84 (+0.20 / +2.46) | 177 / 61 of 297 | 7 (+1.53) | avg -0.03R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.33 (net -37.1R / max drawdown 113.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.6R - limit 17R; longest drawdown 1827 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout | 1.0 | 1h | **FAILED** | 2382 | 48.6 | -0.029 | 0.94 | 110.5R | -0.04 / +0.00 | -0.02 / -0.04 | 1/5 ✗ | -0.07 | -0.11 | ✗  adx_min 20→24: -0.04R | 1 | 0.07R | 34, +0.29 (-0.10 / +0.64) | 83 / 68 of 314 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.62 (net -68.7R / max drawdown 110.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.0R - limit 17R; longest drawdown 3224 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V1 🧪 lab | 1.0 | 4h | **FAILED** | 262 | 36.3 | -0.031 | 0.95 | 43.8R | -0.10 / +0.08 | -0.18 / +0.07 | 3/5 ✗ | -0.06 | -0.10 | ✗  stop max_width_atr 3.0→2.4: -0.07R | 3 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 747 / 404 of 1163 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.18 (net -8.0R / max drawdown 43.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.4R - limit 17R; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP 🧪 lab | 1.0 | 15m | **FAILED** | 1419 | 34.9 | -0.032 | 0.95 | 103.7R | -0.10 / +0.06 | -0.04 / -0.03 | 1/5 ✗ | -0.11 | -0.20 | ✗  stop atr 2.0→1.6: -0.07R | 3 | 0.15R | 25, +0.58 (+0.26 / +1.06) | 157 / 84 of 286 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.44 (net -45.7R / max drawdown 103.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.1R - limit 17R; longest drawdown 1778 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK | 1.0 | 5m | **FAILED** | 2163 | 37.7 | -0.033 | 0.95 | 168.2R | -0.09 / +0.08 | -0.10 / +0.01 | 3/5 ✗ | -0.04 | -0.11 | ✗  stop atr 2.0→1.6: -0.04R | 1 | 0.14R | 63, +0.15 (+0.02 / +0.30) | 34 / 41 of 522 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.43 (net -71.8R / max drawdown 168.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.3R - limit 17R; longest drawdown 721 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| R4-AOMACD 🧪 lab | 1.0 | 1h | **FAILED** | 557 | 37.2 | -0.035 | 0.95 | 59.8R | -0.03 / -0.04 | -0.10 / +0.03 | 2/5 ✗ | -0.10 | -0.17 | ✗  ao_fast 5→6: -0.10R | 2 | 0.12R | 1, +0.76 (+0.76 / +0.00) | 291 / 10 of 317 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.33 (net -19.8R / max drawdown 59.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.9R - limit 17R; longest drawdown 2688 days = 81% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P12-LEADER-V3 🧪 lab | 1.0 | 1h | **FAILED** | 842 | 34.8 | -0.036 | 0.95 | 51.3R | -0.03 / -0.07 | -0.04 / +0.00 | 1/5 ✗ | -0.08 | -0.12 | ✗  stop atr 1.5→1.2: -0.09R | 2 | 0.08R | 5, -0.48 (-0.33 / -1.05) | 0 / 4 of 17 | 2 (-1.04) | avg -0.04R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.59 (net -30.5R / max drawdown 51.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.5R - limit 17R; longest drawdown 2721 days = 87% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT | 1.0 | 30m | **FAILED** | 1585 | 33.9 | -0.038 | 0.94 | 140.1R | -0.11 / +0.06 | -0.04 / -0.04 | 1/5 ✗ | -0.11 | -0.17 | ✗  stop atr 2.0→1.6: -0.07R | 3 | 0.12R | 39, +0.26 (-0.19 / +0.92) | 100 / 31 of 305 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.43 (net -60.1R / max drawdown 140.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.7R - limit 17R; longest drawdown 1778 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.0 | 30m | **FAILED** | 1878 | 34.2 | -0.038 | 0.94 | 144.8R | -0.11 / +0.06 | -0.04 / -0.03 | 2/5 ✗ | -0.11 | -0.18 | ✗  stop atr 2.0→1.6: -0.07R | 1 | 0.12R | 50, +0.26 (-0.19 / +0.88) | 153 / 40 of 404 | 0 | avg -0.04R/trade (needs +0.12R); profit factor 0.94; recovery factor -0.49 (net -71.7R / max drawdown 144.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.7R - limit 17R; longest drawdown 1776 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V1 🧪 lab | 1.0 | 4h | **FAILED** | 325 | 31.1 | -0.039 | 0.94 | 29.7R | +0.01 / -0.15 | -0.07 / -0.01 | 1/5 ✗ | -0.07 | -0.10 | ✗  rsi_hi 65→52: -0.29R | 1 | 0.06R | 1, -0.64 (-0.64 / +0.00) | 1117 / 329 of 1455 | 1 (-0.46) | avg -0.04R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.43 (net -12.7R / max drawdown 29.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.5R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-S2 🧪 lab | 1.0 | 5m | **FAILED** | 3708 | 38.2 | -0.044 | 0.93 | 252.1R | -0.09 / +0.05 | -0.06 / -0.04 | 2/5 ✗ | -0.07 | -0.10 | ✗  stop atr 2.0→1.6: -0.06R | 0 | 0.13R | 123, +0.03 (-0.19 / +0.40) | 420 / 258 of 4986 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.64 (net -161.5R / max drawdown 252.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.1R - limit 17R; longest drawdown 670 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2 🧪 lab | 1.0 | 15m | **FAILED** | 2053 | 33.9 | -0.044 | 0.93 | 158.1R | -0.10 / +0.02 | -0.06 / -0.03 | 2/5 ✗ | -0.13 | -0.22 | ✗  stop atr 2.0→1.6: -0.07R | 2 | 0.16R | 33, +0.57 (+0.29 / +0.95) | 266 / 139 of 478 | 16 (-0.12) | avg -0.04R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.57 (net -89.8R / max drawdown 158.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.6R - limit 17R; longest drawdown 1778 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout | 1.0 | 30m | **FAILED** | 1648 | 49.2 | -0.048 | 0.91 | 132.7R | -0.10 / +0.02 | -0.06 / -0.03 | 1/5 ✗ | -0.12 | -0.18 | ✗  stop atr 2.0→1.6: -0.09R | 1 | 0.12R | 44, +0.45 (+0.16 / +0.83) | 100 / 31 of 305 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.91; recovery factor -0.59 (net -78.4R / max drawdown 132.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.0R - limit 17R; longest drawdown 1778 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3 🧪 lab | 1.0 | 5m | **FAILED** | 1612 | 37.0 | -0.049 | 0.93 | 96.5R | -0.07 / -0.00 | -0.00 / -0.08 | 2/5 ✗ | -0.12 | -0.18 | ✗  time_stop_bars 48→58: -0.06R | 3 | 0.14R | 52, +0.28 (+0.17 / +0.40) | 33 / 11 of 325 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.82 (net -78.8R / max drawdown 96.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.1R - limit 17R; longest drawdown 648 days = 89% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V5 🧪 lab | 1.0 | 1h | **FAILED** | 2547 | 32.5 | -0.050 | 0.92 | 217.4R | -0.04 / -0.08 | -0.04 / -0.06 | 1/5 ✗ | -0.11 | -0.17 | ✗  stop atr 1.5→1.2: -0.10R | 1 | 0.11R | 24, -0.01 (-0.52 / +0.69) | 218 / 11 of 312 | 1 (-0.49) | avg -0.05R/trade (needs +0.10R); profit factor 0.92; recovery factor -0.58 (net -126.7R / max drawdown 217.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.2R - limit 17R; longest drawdown 2113 days = 62% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V2 🧪 lab | 1.0 | 15m | **FAILED** | 2335 | 34.9 | -0.051 | 0.93 | 200.0R | -0.10 / +0.04 | -0.12 / +0.01 | 1/5 ✗ | -0.15 | -0.25 | ✗  stop atr 2.0→1.6: -0.12R | 1 | 0.18R | 19, +1.42 (+1.21 / +1.86) | 197 / 88 of 320 | 7 (-0.07) | avg -0.05R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.60 (net -119.3R / max drawdown 200.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.9R - limit 17R; longest drawdown 1617 days = 88% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FDISP 🧪 lab | 1.0 | 30m | **FAILED** | 2076 | 33.0 | -0.055 | 0.92 | 162.8R | -0.09 / -0.00 | -0.09 / -0.02 | 1/5 ✗ | -0.13 | -0.20 | ✗  stop atr 2.0→1.6: -0.09R | 1 | 0.12R | 30, +0.36 (-0.05 / +1.20) | 137 / 35 of 297 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.92; recovery factor -0.70 (net -113.9R / max drawdown 162.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.5R - limit 17R; longest drawdown 1778 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-S2 🧪 lab | 1.0 | 5m | **FAILED** | 1427 | 36.4 | -0.059 | 0.92 | 128.4R | -0.12 / +0.06 | +0.05 / -0.13 | 3/5 ✗ | -0.13 | -0.21 | ✗  stop atr 2.0→1.6: -0.12R | 2 | 0.14R | 40, +0.18 (+0.25 / +0.07) | 22 / 12 of 314 | 0 | avg -0.06R/trade (needs +0.10R); profit factor 0.92; recovery factor -0.65 (net -83.7R / max drawdown 128.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.9R - limit 17R; longest drawdown 420 days = 58% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V1 🧪 lab | 1.0 | 1h | **FAILED** | 1233 | 35.6 | -0.059 | 0.91 | 129.6R | -0.09 / -0.01 | -0.10 / -0.01 | 2/5 ✗ | -0.12 | -0.17 | ✗  stop atr 1.5→1.2: -0.09R | 3 | 0.10R | 6, +0.77 (+1.14 / -1.06) | 262 / 66 of 354 | 4 (-0.14) | avg -0.06R/trade (needs +0.10R); profit factor 0.91; recovery factor -0.57 (net -73.4R / max drawdown 129.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.0R - limit 17R; longest drawdown 3194 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V3 🧪 lab | 1.0 | 4h | **FAILED** | 78 | 53.8 | -0.064 | 0.86 | 14.4R | -0.23 / +0.25 | -0.12 / -0.01 | 1/5 ✗ | -0.10 | -0.13 | ✗  rsi_lo 35→28: -0.31R | 2 | 0.06R | 1, +0.97 (+0.00 / +0.97) | 58 / 0 of 79 | 0 | avg -0.06R/trade (needs +0.10R); profit factor 0.86; max drawdown 14.4R; longest drawdown 2634 days = 83% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V4 🧪 lab | 1.0 | 1h | **FAILED** | 1187 | 33.5 | -0.066 | 0.91 | 142.3R | -0.10 / +0.01 | -0.10 / -0.03 | 2/5 ✗ | -0.12 | -0.18 | ✗  stop atr 1.5→1.2: -0.09R | 3 | 0.10R | 6, +0.63 (+0.97 / -1.06) | 262 / 66 of 354 | 5 (+0.09) | avg -0.07R/trade (needs +0.10R); profit factor 0.91; recovery factor -0.55 (net -77.9R / max drawdown 142.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.3R - limit 17R; longest drawdown 3224 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V2 🧪 lab | 1.0 | 30m | **FAILED** | 30 | 36.7 | -0.066 | 0.88 | 3.4R | -0.21 / +0.12 | +0.46 / -0.37 | 1/5 ✗ | -0.17 | -0.22 | ✗  k 5→6: -0.23R | 1 | 0.10R | 0, +0.00 (+0.00 / +0.00) | 20 / 17 of 41 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.88; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5 🧪 lab | 1.0 | 30m | **FAILED** | 2880 | 33.2 | -0.066 | 0.9 | 244.3R | -0.09 / -0.04 | -0.08 / -0.06 | 1/5 ✗ | -0.14 | -0.21 | ✗  stop atr 2.0→1.6: -0.11R | 1 | 0.12R | 41, +0.39 (+0.05 / +0.92) | 230 / 50 of 482 | 8 (-0.98) | avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.78 (net -191.1R / max drawdown 244.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.7R - limit 17R; longest drawdown 1778 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT 🧪 lab | 1.0 | 15m | **FAILED** | 218 | 34.4 | -0.068 | 0.9 | 40.2R | -0.40 / +0.23 | -0.25 / +0.11 | 3/5 ✗ | -0.15 | -0.18 | ✗  f_ext 2.0→1.6: -0.20R | 1 | 0.10R | 7, +0.93 (+1.27 / -1.06) | 0 / 0 of 11 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.37 (net -14.9R / max drawdown 40.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.7R - limit 17R; longest drawdown 1671 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-noT4 | 1.0 | 15m | **FAILED** | 7371 | 36.6 | -0.071 | 0.89 | 649.4R | -0.10 / -0.00 | -0.10 / -0.04 | 1/5 ✗ | -0.11 | -0.12 | ✗  time_stop_bars 48→38: -0.08R | 0 | 0.10R | 104, +0.40 (+0.44 / +0.29) | 409 / 1667 of 2625 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.81 (net -524.6R / max drawdown 649.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.3R - limit 17R; longest drawdown 1775 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-noT4 | 1.0 | 15m | **FAILED** | 3505 | 34.5 | -0.073 | 0.9 | 326.2R | -0.11 / -0.03 | -0.09 / -0.05 | 0/5 ✗ | -0.12 | -0.17 | ✗  stop atr 2.0→1.6: -0.09R | 1 | 0.10R | 77, +0.40 (+0.16 / +0.78) | 85 / 345 of 654 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.79 (net -256.3R / max drawdown 326.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.5R - limit 17R; longest drawdown 1619 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| trend_pullback | 1.0 | 4h | **FAILED** | 959 | 47.8 | -0.074 | 0.86 | 111.2R | -0.01 / -0.20 | -0.01 / -0.15 | 2/5 ✗ | -0.11 | -0.15 | ✗  long_rsi_hi 65→52: -0.16R | 2 | 0.05R | 10, -0.32 (-1.05 / +0.76) | 911 / 249 of 1429 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.64 (net -71.4R / max drawdown 111.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.8R - limit 17R; longest drawdown 2037 days = 61% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| supertrend_flip | 1.0 | 4h | **FAILED** | 70 | 45.7 | -0.076 | 0.86 | 10.9R | +0.09 / -0.34 | -0.13 / +0.00 | 4/5 ✗ | -0.12 | -0.14 | ✗  time_stop_bars 60→48: -0.07R | 1 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 55 / 10 of 71 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.49 (net -5.3R / max drawdown 10.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.2R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S2 🧪 lab | 1.0 | 5m | **FAILED** | 2926 | 36.6 | -0.077 | 0.89 | 267.6R | -0.12 / +0.02 | -0.12 / -0.04 | 1/5 ✗ | -0.11 | -0.17 | ✗  stop atr 2.0→1.6: -0.10R | 1 | 0.14R | 91, +0.00 (-0.17 / +0.29) | 73 / 39 of 783 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.84 (net -223.9R / max drawdown 267.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.4R - limit 17R; longest drawdown 729 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT | 1.0 | 5m | **FAILED** | 1380 | 36.6 | -0.078 | 0.89 | 119.3R | -0.10 / -0.03 | -0.00 / -0.12 | 1/5 ✗ | -0.16 | -0.17 | ✗  stop atr 2.0→1.6: -0.09R | 2 | 0.14R | 41, +0.37 (+0.40 / +0.34) | 13 / 8 of 178 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.90 (net -107.8R / max drawdown 119.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.5R - limit 17R; longest drawdown 729 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V3 🧪 lab | 1.0 | 4h | **FAILED** | 90 | 33.3 | -0.078 | 0.89 | 16.1R | -0.17 / +0.04 | -0.44 / +0.20 | 1/5 ✗ | -0.12 | -0.17 | ✗  stop max_width_atr 3.0→2.4: -0.16R | 2 | 0.05R | 0, +0.00 (+0.00 / +0.00) | 200 / 169 of 374 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.44 (net -7.0R / max drawdown 16.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.2R - limit 17R; longest drawdown 2163 days = 69% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-noT4 | 1.0 | 30m | **FAILED** | 4284 | 35.0 | -0.079 | 0.88 | 396.4R | -0.12 / +0.00 | -0.10 / -0.06 | 0/5 ✗ | -0.12 | -0.15 | ✗  stop atr 2.0→1.6: -0.11R | 1 | 0.07R | 51, +0.37 (+0.06 / +1.21) | 392 / 1741 of 2711 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.86 (net -340.6R / max drawdown 396.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.9R - limit 17R; longest drawdown 1630 days = 89% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5-S2 🧪 lab | 1.0 | 1h | **FAILED** | 6660 | 35.6 | -0.080 | 0.88 | 600.9R | -0.09 / -0.06 | -0.08 / -0.08 | 0/5 ✗ | -0.14 | -0.20 | ✗  stop max_width_atr 3.0→2.4: -0.10R | 2 | 0.10R | 29, +0.78 (+0.55 / +1.29) | 1482 / 120 of 2506 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.89 (net -533.9R / max drawdown 600.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.9R - limit 17R; longest drawdown 3136 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 173 | 31.8 | -0.081 | 0.87 | 24.5R | -0.18 / +0.12 | -0.12 / -0.04 | 2/5 ✗ | -0.13 | -0.16 | ✗  stop atr 2.0→1.6: -0.12R | 1 | 0.08R | 1, -1.09 (-1.09 / +0.00) | 24 / 2 of 30 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.57 (net -13.9R / max drawdown 24.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.1R - limit 17R; longest drawdown 3216 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V2 🧪 lab | 1.0 | 1h | **FAILED** | 2446 | 34.9 | -0.081 | 0.88 | 222.9R | -0.08 / -0.08 | -0.10 / -0.06 | 1/5 ✗ | -0.14 | -0.20 | ✗  stop buffer_atr 0.2→0.16: -0.09R | 1 | 0.11R | 12, +1.01 (+0.73 / +1.58) | 585 / 156 of 868 | 1 (+2.48) | avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.89 (net -199.2R / max drawdown 222.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.2R - limit 17R; longest drawdown 3318 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-S1 🧪 lab | 1.0 | 15m | **FAILED** | 2092 | 33.3 | -0.082 | 0.87 | 205.0R | -0.13 / -0.02 | -0.10 / -0.07 | 1/5 ✗ | -0.17 | -0.26 | ✗  stop atr 2.0→1.6: -0.12R | 1 | 0.15R | 30, +0.40 (+0.03 / +0.96) | 339 / 194 of 601 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.83 (net -171.0R / max drawdown 205.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.1R - limit 17R; longest drawdown 1778 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V3-FDISP 🧪 lab | 1.0 | 1h | **FAILED** | 1562 | 34.2 | -0.086 | 0.87 | 158.0R | -0.04 / -0.16 | -0.18 / -0.03 | 0/5 ✗ | -0.15 | -0.23 | ✗  max_ext 2.5→2.0: -0.12R | 0 | 0.12R | 10, +0.12 (-0.85 / +1.56) | 0 / 4 of 54 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.85 (net -134.5R / max drawdown 158.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.4R - limit 17R; longest drawdown 3104 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP | 1.0 | 1h | **FAILED** | 239 | 34.3 | -0.088 | 0.88 | 37.5R | +0.06 / -0.41 | -0.23 / +0.08 | 1/5 ✗ | -0.17 | -0.27 | ✗  time_stop_bars 30→36: -0.11R | 2 | 0.16R | 7, -1.14 (-1.12 / -1.19) | 58 / 158 of 230 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.88; max drawdown 37.5R; longest drawdown 2559 days = 82% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V3-FRETEST 🧪 lab | 1.0 | 1h | **FAILED** | 1999 | 32.8 | -0.089 | 0.86 | 218.2R | -0.09 / -0.08 | -0.20 / -0.02 | 0/5 ✗ | -0.13 | -0.18 | ✗  rsi_floor 30→36: -0.12R | 1 | 0.08R | 14, -0.30 (-0.91 / +1.96) | 0 / 9 of 105 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.81 (net -177.5R / max drawdown 218.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.6R - limit 17R; longest drawdown 2992 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V2 🧪 lab | 1.0 | 1h | **FAILED** | 2514 | 31.3 | -0.090 | 0.86 | 266.9R | -0.10 / -0.06 | -0.12 / -0.05 | 0/5 ✗ | -0.15 | -0.21 | ✗  stop atr 1.5→1.2: -0.12R | 0 | 0.11R | 8, +0.30 (+0.17 / +0.71) | 869 / 104 of 1049 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.85 (net -226.0R / max drawdown 266.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.9R - limit 17R; longest drawdown 2715 days = 81% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V1-FRETEST-FDISP 🧪 lab | 1.0 | 30m | **FAILED** | 2002 | 34.3 | -0.092 | 0.86 | 201.0R | -0.04 / -0.16 | -0.12 / -0.07 | 1/5 ✗ | -0.15 | -0.21 | ✗  stop atr 1.5→1.2: -0.11R | 0 | 0.11R | 10, -0.92 (-0.79 / -1.13) | 0 / 16 of 61 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.92 (net -184.6R / max drawdown 201.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.7R - limit 17R; longest drawdown 1670 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V2 🧪 lab | 1.0 | 30m | **FAILED** | 721 | 36.5 | -0.094 | 0.86 | 106.9R | -0.19 / +0.02 | -0.14 / -0.05 | 1/5 ✗ | -0.19 | -0.28 | ✗  stop atr 1.5→1.2: -0.15R | 3 | 0.16R | 9, +1.66 (+1.85 / +1.28) | 149 / 41 of 217 | 3 (+2.45) | avg -0.09R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.64 (net -67.9R / max drawdown 106.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.6R - limit 17R; longest drawdown 1746 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP-noSMC | 1.0 | 1h | **FAILED** | 625 | 33.3 | -0.095 | 0.88 | 101.3R | -0.15 / -0.01 | -0.16 / -0.03 | 2/5 ✗ | -0.18 | -0.27 | ✗  stop buffer_atr 0.2→0.16: -0.15R | 1 | 0.19R | 5, +0.12 (+0.12 / +0.00) | 314 / 835 of 1215 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.88; max drawdown 101.3R; longest drawdown 2762 days = 87% of the tested period (limit 60%); loss clustering: 21 losses in a row as it happened, random orders stay at or below 20 in 95% of cases; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V5 🧪 lab | 1.0 | 30m | **FAILED** | 3386 | 33.3 | -0.095 | 0.86 | 394.7R | -0.15 / +0.03 | -0.16 / -0.04 | 1/5 ✗ | -0.18 | -0.25 | ✗  stop atr 2.0→1.6: -0.13R | 2 | 0.13R | 31, +0.80 (+0.54 / +1.56) | 177 / 9 of 297 | 20 (+0.38) | avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.82 (net -322.6R / max drawdown 394.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.8R - limit 17R; longest drawdown 1812 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-noT4 | 1.0 | 5m | **FAILED** | 6123 | 36.6 | -0.097 | 0.86 | 645.8R | -0.13 / -0.01 | -0.11 / -0.09 | 0/5 ✗ | -0.13 | -0.15 | ✗  stop atr 2.0→2.4: -0.11R | 0 | 0.15R | 189, +0.18 (+0.05 / +0.50) | 1350 / 4474 of 7170 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.92 (net -595.4R / max drawdown 645.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.0R - limit 17R; longest drawdown 728 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| rsi2_dip_buy | 1.0 | 4h | **FAILED** | 1446 | 57.1 | -0.098 | 0.65 | 149.9R | -0.10 / -0.10 | -0.12 / -0.08 | 0/5 ✗ | -0.13 | -0.15 | ✗  stop atr 2.0→1.6: -0.13R | 0 | 0.05R | 13, +0.26 (+0.27 / +0.23) | 1068 / 9 of 1454 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.65; max drawdown 149.9R; longest drawdown 3333 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-FNOTEXT 🧪 lab | 1.0 | 15m | **FAILED** | 228 | 32.5 | -0.098 | 0.85 | 45.1R | -0.30 / +0.18 | -0.12 / -0.08 | 3/5 ✗ | -0.18 | -0.25 | ✗  f_ext 2.0→1.6: -0.15R | 2 | 0.17R | 2, +1.27 (+1.27 / +0.00) | 20 / 11 of 34 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.85; recovery factor -0.50 (net -22.4R / max drawdown 45.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.3R - limit 17R; longest drawdown 1735 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-S2 🧪 lab | 1.0 | 5m | **FAILED** | 1330 | 35.6 | -0.099 | 0.86 | 142.6R | -0.14 / -0.02 | -0.00 / -0.16 | 2/5 ✗ | -0.14 | -0.23 | ✗  stop atr 2.0→1.6: -0.16R | 1 | 0.14R | 40, +0.09 (+0.26 / -0.15) | 11 / 7 of 182 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.93 (net -132.3R / max drawdown 142.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.7R - limit 17R; longest drawdown 729 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V1-FRETEST 🧪 lab | 1.0 | 30m | **FAILED** | 3521 | 34.0 | -0.099 | 0.85 | 379.6R | -0.07 / -0.14 | -0.14 / -0.07 | 0/5 ✗ | -0.16 | -0.23 | ✗  stop atr 1.5→1.2: -0.11R | 0 | 0.12R | 35, -0.20 (-0.06 / -0.46) | 0 / 32 of 151 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.85; recovery factor -0.92 (net -347.7R / max drawdown 379.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.1R - limit 17R; longest drawdown 1758 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V5 🧪 lab | 1.0 | 1h | **FAILED** | 2440 | 31.7 | -0.100 | 0.86 | 286.4R | -0.11 / -0.07 | -0.14 / -0.06 | 1/5 ✗ | -0.15 | -0.19 | ✗  stop atr 2.0→1.6: -0.13R | 0 | 0.08R | 16, +0.21 (-0.55 / +2.47) | 211 / 2 of 300 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.85 (net -243.6R / max drawdown 286.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.8R - limit 17R; longest drawdown 2185 days = 65% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 114 | 31.6 | -0.106 | 0.83 | 16.8R | -0.21 / +0.11 | -0.03 / -0.18 | 2/5 ✗ | -0.14 | -0.19 | ✗  adx_min 20→16: -0.20R | 3 | 0.09R | 1, -1.09 (-1.09 / +0.00) | 28 / 6 of 36 | 0 | avg -0.11R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.72 (net -12.0R / max drawdown 16.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.7R - limit 17R; longest drawdown 3351 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S6-OB-FVG-noSMC | 1.0 | 15m | **FAILED** | 95 | 34.7 | -0.109 | 0.83 | 21.4R | -0.27 / +0.15 | -0.21 / +0.09 | 2/5 ✗ | -0.19 | -0.19 | ✗  time_stop_bars 30→24: -0.17R | 3 | 0.13R | 1, +1.81 (+0.00 / +1.81) | 81 / 24 of 115 | 0 | avg -0.11R/trade (needs +0.10R); profit factor 0.83; max drawdown 21.4R; longest drawdown 1698 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V2 🧪 lab | 1.0 | 30m | **FAILED** | 874 | 32.5 | -0.109 | 0.84 | 117.4R | -0.08 / -0.16 | -0.20 / -0.01 | 0/5 ✗ | -0.20 | -0.29 | ✗  stop atr 1.5→1.2: -0.15R | 2 | 0.16R | 12, -0.39 (-0.51 / +0.88) | 198 / 39 of 293 | 5 (-0.80) | avg -0.11R/trade (needs +0.10R); profit factor 0.84; recovery factor -0.81 (net -95.6R / max drawdown 117.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.8R - limit 17R; longest drawdown 1774 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V5 🧪 lab | 1.0 | 1h | **FAILED** | 5273 | 30.2 | -0.110 | 0.83 | 621.9R | -0.12 / -0.09 | -0.13 / -0.09 | 0/5 ✗ | -0.17 | -0.24 | ✗  stop atr 1.5→1.2: -0.14R | 0 | 0.12R | 18, +0.38 (+0.41 / +0.32) | 869 / 16 of 1049 | 0 | avg -0.11R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.93 (net -577.5R / max drawdown 621.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.2R - limit 17R; longest drawdown 3034 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| rsi2_dip_buy | 1.0 | 1h | **FAILED** | 5353 | 55.3 | -0.115 | 0.58 | 621.3R | -0.09 / -0.17 | -0.10 / -0.13 | 0/5 ✗ | -0.17 | -0.23 | ✗  stop atr 2.0→1.6: -0.14R | 0 | 0.10R | 21, -0.31 (-0.29 / -0.35) | 778 / 14 of 1012 | 0 | avg -0.11R/trade (needs +0.10R); profit factor 0.58; max drawdown 621.3R; longest drawdown 3209 days = 95% of the tested period (limit 60%); loss clustering: 21 losses in a row as it happened, random orders stay at or below 13 in 95% of cases; not profitable in BOTH train and unseen test |
| trend_pullback | 1.0 | 1h | **FAILED** | 4898 | 46.9 | -0.116 | 0.8 | 594.9R | -0.13 / -0.09 | -0.11 / -0.12 | 0/5 ✗ | -0.17 | -0.23 | ✗  stop atr 1.5→1.2: -0.14R | 0 | 0.11R | 32, +0.43 (+0.32 / +0.68) | 908 / 157 of 1338 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.96 (net -569.8R / max drawdown 594.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.9R - limit 17R; longest drawdown 3146 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5 🧪 lab | 1.0 | 15m | **FAILED** | 4472 | 31.9 | -0.119 | 0.83 | 583.3R | -0.12 / -0.11 | -0.14 / -0.10 | 0/5 ✗ | -0.22 | -0.32 | ✗  stop atr 2.0→1.6: -0.16R | 0 | 0.17R | 74, +0.28 (-0.02 / +0.69) | 266 / 52 of 478 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.91 (net -530.3R / max drawdown 583.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.4R - limit 17R; longest drawdown 1778 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V1 🧪 lab | 1.0 | 4h | **FAILED** | 395 | 49.1 | -0.121 | 0.77 | 57.6R | -0.15 / -0.05 | -0.07 / -0.17 | 1/5 ✗ | -0.16 | -0.21 | ✗  bb_k 2.0→2.4: -0.14R | 0 | 0.07R | 3, +0.05 (+0.00 / +0.05) | 615 / 0 of 677 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.77; max drawdown 57.6R; longest drawdown 3312 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V5 🧪 lab | 1.0 | 15m | **FAILED** | 5097 | 33.3 | -0.121 | 0.84 | 676.3R | -0.16 / -0.03 | -0.19 / -0.06 | 1/5 ✗ | -0.23 | -0.34 | ✗  stop atr 2.0→1.6: -0.18R | 0 | 0.20R | 58, +0.26 (+0.19 / +0.44) | 197 / 21 of 320 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.84; recovery factor -0.91 (net -616.8R / max drawdown 676.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.5R - limit 17R; longest drawdown 1629 days = 89% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-noT4 | 1.0 | 5m | **FAILED** | 3744 | 35.2 | -0.122 | 0.83 | 480.4R | -0.14 / -0.07 | -0.10 / -0.14 | 0/5 ✗ | -0.16 | -0.20 | ✗  stop atr 2.0→1.6: -0.13R | 0 | 0.16R | 137, +0.20 (+0.08 / +0.40) | 289 / 1033 of 1766 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.95 (net -455.4R / max drawdown 480.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.4R - limit 17R; longest drawdown 729 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| bb_squeeze_breakout | 1.0 | 30m | **FAILED** | 693 | 49.5 | -0.124 | 0.79 | 107.3R | -0.21 / -0.01 | -0.18 / -0.06 | 1/5 ✗ | -0.24 | -0.36 | ✗  stop atr 1.5→1.2: -0.19R | 2 | 0.19R | 15, +0.58 (+0.58 / +0.00) | 79 / 14 of 142 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.79; recovery factor -0.80 (net -86.0R / max drawdown 107.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.9R - limit 17R; longest drawdown 1775 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FDISP 🧪 lab | 1.0 | 15m | **FAILED** | 3124 | 32.2 | -0.124 | 0.82 | 428.0R | -0.14 / -0.10 | -0.13 / -0.12 | 0/5 ✗ | -0.22 | -0.32 | ✗  stop atr 2.0→1.6: -0.17R | 0 | 0.17R | 55, +0.28 (-0.01 / +0.71) | 157 / 25 of 286 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.82; recovery factor -0.90 (net -386.5R / max drawdown 428.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.5R - limit 17R; longest drawdown 1778 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V2 🧪 lab | 1.0 | 30m | **FAILED** | 2829 | 35.2 | -0.124 | 0.83 | 372.7R | -0.16 / -0.05 | -0.17 / -0.08 | 0/5 ✗ | -0.23 | -0.31 | ✗  slow 50→40: -0.13R | 0 | 0.18R | 12, +0.79 (+0.69 / +1.11) | 572 / 177 of 910 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.94 (net -349.5R / max drawdown 372.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.1R - limit 17R; longest drawdown 1827 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| liquidity_sweep_reversal | 1.0 | 1h | **FAILED** | 248 | 48.4 | -0.135 | 0.77 | 40.8R | -0.15 / -0.10 | -0.14 / -0.13 | 1/5 ✗ | -0.20 | -0.26 | ✗  vol_x 1.2→1.44: -0.28R | 2 | 0.14R | 3, +0.66 (+0.66 / +0.00) | 66 / 143 of 217 | 0 | avg -0.13R/trade (needs +0.10R); profit factor 0.77; max drawdown 40.8R; longest drawdown 3279 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-B-SWEEP-LIMIT | 1.0 | 5m | **FAILED** | 201 | 39.3 | -0.135 | 0.72 | 32.4R | -0.19 / +0.02 | -0.15 / -0.12 | 2/5 ✗ | -0.41 | -0.22 | ✗  stop max_width_atr 3.0→3.6: -0.14R | 3 | 0.19R | 4, -0.12 (+0.00 / -0.12) | 0 / 0 of 31 | 0 | avg -0.13R/trade (needs +0.15R); profit factor 0.72; max drawdown 32.4R; longest drawdown 723 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| R4-CLUC 🧪 lab | 1.0 | 30m | **FAILED** | 249 | 38.6 | -0.135 | 0.79 | 54.6R | -0.09 / -0.20 | +0.08 / -0.35 | 0/5 ✗ | -0.18 | -0.25 | ✗  depth 0.985→1.182: -0.25R | 1 | 0.10R | 4, +0.30 (+0.76 / -1.09) | 90 / 0 of 96 | 0 | avg -0.13R/trade (needs +0.10R); profit factor 0.79; max drawdown 54.6R; longest drawdown 1656 days = 91% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| ema_9_21_cross | 1.0 | 1h | **FAILED** | 281 | 43.1 | -0.141 | 0.75 | 47.7R | -0.16 / -0.11 | -0.18 / -0.10 | 0/5 ✗ | -0.20 | -0.26 | ✗  slow 21→17: -0.21R | 2 | 0.12R | 2, -1.10 (-1.10 / +0.00) | 96 / 6 of 115 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.75; recovery factor -0.83 (net -39.5R / max drawdown 47.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.6R - limit 17R; longest drawdown 2405 days = 73% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5-S2 🧪 lab | 1.0 | 30m | **FAILED** | 7445 | 35.2 | -0.141 | 0.8 | 1088.0R | -0.16 / -0.09 | -0.18 / -0.11 | 0/5 ✗ | -0.24 | -0.33 | ✗  stop max_width_atr 3.0→2.4: -0.16R | 0 | 0.17R | 58, +0.33 (+0.25 / +0.52) | 1517 / 98 of 2449 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.96 (net -1046.1R / max drawdown 1088.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.0R - limit 17R; longest drawdown 1828 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V3 🧪 lab | 1.0 | 1h | **FAILED** | 2569 | 32.3 | -0.141 | 0.8 | 387.1R | -0.10 / -0.21 | -0.23 / -0.09 | 0/5 ✗ | -0.21 | -0.29 | ✗  rsi_floor 30→36: -0.18R | 0 | 0.13R | 19, -0.42 (-1.00 / +1.18) | 0 / 9 of 105 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.93 (net -361.0R / max drawdown 387.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.7R - limit 17R; longest drawdown 2990 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V2 🧪 lab | 1.0 | 30m | **FAILED** | 2641 | 29.4 | -0.143 | 0.78 | 395.6R | -0.15 / -0.13 | -0.16 / -0.13 | 0/5 ✗ | -0.23 | -0.32 | ✗  rsi_hi 65→52: -0.24R | 0 | 0.16R | 18, +1.13 (+0.86 / +1.54) | 681 / 159 of 1007 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.78; recovery factor -0.96 (net -378.5R / max drawdown 395.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.8R - limit 17R; longest drawdown 1816 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| R4-CLUC 🧪 lab | 1.0 | 15m | **FAILED** | 205 | 35.6 | -0.148 | 0.78 | 41.8R | -0.13 / -0.18 | -0.08 / -0.21 | 2/5 ✗ | -0.19 | -0.24 | ✗  depth 0.985→1.182: -0.36R | 1 | 0.11R | 3, +0.07 (+0.07 / +0.00) | 51 / 0 of 55 | 0 | avg -0.15R/trade (needs +0.10R); profit factor 0.78; max drawdown 41.8R; not profitable in BOTH train and unseen test |
| R4-AOMACD 🧪 lab | 1.0 | 30m | **FAILED** | 1051 | 34.3 | -0.153 | 0.79 | 176.6R | -0.21 / -0.01 | -0.14 / -0.17 | 1/5 ✗ | -0.24 | -0.34 | ✗  stop atr 1.5→1.2: -0.16R | 0 | 0.17R | 10, +0.01 (-1.22 / +1.24) | 242 / 17 of 292 | 0 | avg -0.15R/trade (needs +0.10R); profit factor 0.79; recovery factor -0.91 (net -161.0R / max drawdown 176.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.3R - limit 17R; longest drawdown 1793 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-B-APLUS | 1.0 | 5m | **FAILED** | 172 | 36.6 | -0.156 | 0.68 | 29.1R | -0.20 / -0.05 | -0.17 / -0.14 | 1/5 ✗ | -0.37 | -0.11 | ✗  stop max_width_atr 3.0→3.6: -0.16R | 1 | 0.18R | 1, +1.65 (+0.00 / +1.65) | 0 / 0 of 19 | 0 | avg -0.16R/trade (needs +0.15R); profit factor 0.68; max drawdown 29.1R; longest drawdown 724 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V5 🧪 lab | 1.0 | 30m | **FAILED** | 1968 | 31.0 | -0.162 | 0.77 | 341.4R | -0.16 / -0.16 | -0.20 / -0.13 | 0/5 ✗ | -0.26 | -0.35 | ✗  stop atr 1.5→1.2: -0.20R | 0 | 0.17R | 29, -0.01 (-0.28 / +0.52) | 198 / 12 of 293 | 0 | avg -0.16R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.93 (net -318.5R / max drawdown 341.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.2R - limit 17R; longest drawdown 1774 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| trend_pullback | 1.0 | 30m | **FAILED** | 5687 | 46.5 | -0.170 | 0.72 | 994.7R | -0.19 / -0.13 | -0.19 / -0.15 | 0/5 ✗ | -0.27 | -0.36 | ✗  stop atr 1.5→1.2: -0.22R | 0 | 0.17R | 64, +0.37 (+0.24 / +0.72) | 748 / 137 of 1406 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.72; recovery factor -0.97 (net -969.2R / max drawdown 994.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.7R - limit 17R; longest drawdown 1828 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP 🧪 lab | 1.0 | 5m | **FAILED** | 995 | 33.8 | -0.170 | 0.77 | 180.5R | -0.21 / -0.09 | -0.04 / -0.25 | 0/5 ✗ | -0.23 | -0.28 | ✗  stop atr 2.0→1.6: -0.23R | 0 | 0.14R | 32, +0.19 (+0.36 / -0.04) | 8 / 4 of 110 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.94 (net -169.4R / max drawdown 180.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.1R - limit 17R; longest drawdown 729 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V5 🧪 lab | 1.0 | 30m | **FAILED** | 5703 | 29.0 | -0.170 | 0.75 | 994.3R | -0.18 / -0.16 | -0.20 / -0.14 | 0/5 ✗ | -0.27 | -0.37 | ✗  rsi_hi 65→52: -0.23R | 0 | 0.18R | 50, +0.52 (+0.42 / +0.70) | 681 / 37 of 1007 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.75; recovery factor -0.98 (net -971.9R / max drawdown 994.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.4R - limit 17R; longest drawdown 1818 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-B-GRADED | 1.0 | 5m | **FAILED** | 858 | 36.4 | -0.171 | 0.63 | 146.8R | -0.20 / -0.08 | -0.20 / -0.14 | 1/5 ✗ | -0.23 | -0.20 | ✗  stop max_width_atr 3.0→2.4: -0.17R | 0 | 0.18R | 34, -0.25 (-0.02 / -0.51) | 0 / 0 of 396 | 0 | avg -0.17R/trade (needs +0.15R); profit factor 0.63; max drawdown 146.8R; longest drawdown 728 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| rsi2_dip_buy | 1.0 | 30m | **FAILED** | 4659 | 48.0 | -0.172 | 0.44 | 801.1R | -0.16 / -0.21 | -0.17 / -0.17 | 0/5 ✗ | -0.26 | -0.35 | ✗  stop atr 2.0→1.6: -0.22R | 0 | 0.15R | 31, -0.37 (-0.41 / -0.34) | 865 / 13 of 1043 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.44; max drawdown 801.1R; longest drawdown 1826 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V5 🧪 lab | 1.0 | 30m | **FAILED** | 1663 | 34.3 | -0.172 | 0.76 | 319.4R | -0.20 / -0.13 | -0.21 / -0.13 | 0/5 ✗ | -0.27 | -0.36 | ✗  stop atr 1.5→1.2: -0.21R | 1 | 0.18R | 25, +0.58 (+0.74 / +0.38) | 149 / 16 of 217 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.89 (net -285.4R / max drawdown 319.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 43.5R - limit 17R; longest drawdown 1812 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| macd_trend_cross | 1.0 | 30m | **FAILED** | 443 | 48.5 | -0.174 | 0.71 | 82.4R | -0.13 / -0.27 | -0.24 / -0.12 | 0/5 ✗ | -0.26 | -0.35 | ✗  stop atr 1.5→1.2: -0.19R | 0 | 0.18R | 0, +0.00 (+0.00 / +0.00) | 147 / 3 of 160 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.71; recovery factor -0.94 (net -77.2R / max drawdown 82.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.1R - limit 17R; longest drawdown 1759 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5 🧪 lab | 1.0 | 30m | **FAILED** | 6252 | 34.0 | -0.175 | 0.77 | 1130.2R | -0.20 / -0.11 | -0.23 / -0.13 | 0/5 ✗ | -0.28 | -0.38 | ✗  stop max_width_atr 3.0→2.4: -0.18R | 0 | 0.20R | 47, +0.51 (+0.36 / +0.86) | 572 / 40 of 910 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.97 (net -1091.8R / max drawdown 1130.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.0R - limit 17R; longest drawdown 1817 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP 🧪 lab | 1.0 | 5m | **FAILED** | 963 | 33.4 | -0.177 | 0.76 | 177.8R | -0.20 / -0.14 | -0.07 / -0.24 | 0/5 ✗ | -0.23 | -0.27 | ✗  stop atr 2.0→1.6: -0.23R | 0 | 0.14R | 31, +0.12 (+0.46 / -0.29) | 6 / 3 of 93 | 0 | avg -0.18R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.96 (net -170.3R / max drawdown 177.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.7R - limit 17R; longest drawdown 729 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| ema_9_21_cross | 1.0 | 30m | **FAILED** | 565 | 42.3 | -0.180 | 0.68 | 110.5R | -0.21 / -0.11 | -0.26 / -0.12 | 0/5 ✗ | -0.27 | -0.35 | ✗  slow 21→25: -0.28R | 0 | 0.16R | 8, -0.46 (-0.49 / -0.36) | 90 / 5 of 115 | 0 | avg -0.18R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.92 (net -101.8R / max drawdown 110.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.8R - limit 17R; longest drawdown 1778 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-B-GRADED | 1.0 | 15m | **FAILED** | 810 | 39.1 | -0.184 | 0.66 | 149.2R | -0.18 / -0.18 | -0.14 / -0.23 | 0/5 ✗ | -0.22 | -0.12 | ✗  stop max_width_atr 3.0→2.4: -0.19R | 0 | 0.17R | 14, -0.37 (-0.16 / -1.14) | 0 / 0 of 224 | 0 | avg -0.18R/trade (needs +0.15R); profit factor 0.66; max drawdown 149.2R; longest drawdown 1829 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-C 🧪 lab | 1.0 | 30m | **FAILED** | 12023 | 32.6 | -0.190 | 0.74 | 2281.1R | -0.19 / -0.19 | -0.19 / -0.19 | 0/5 ✗ | -0.30 | -0.41 | ✗  stop atr 1.5→1.2: -0.24R | 0 | 0.20R | 133, -0.06 (-0.21 / +0.18) | 0 / 71 of 654 | 0 | avg -0.19R/trade (needs +0.10R); profit factor 0.74; recovery factor -1.00 (net -2279.5R / max drawdown 2281.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.2R - limit 17R; longest drawdown 1819 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT 🧪 lab | 1.0 | 5m | **FAILED** | 289 | 33.6 | -0.191 | 0.74 | 71.0R | -0.33 / +0.08 | -0.19 / -0.19 | 2/5 ✗ | -0.24 | -0.37 | ✗  f_ext 2.0→1.6: -0.22R | 2 | 0.15R | 3, +2.46 (+2.45 / +2.46) | 1 / 1 of 10 | 0 | avg -0.19R/trade (needs +0.10R); profit factor 0.74; recovery factor -0.78 (net -55.3R / max drawdown 71.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.1R - limit 17R; longest drawdown 670 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| supertrend_flip | 1.0 | 30m | **FAILED** | 249 | 44.6 | -0.193 | 0.68 | 55.5R | -0.18 / -0.21 | -0.32 / -0.10 | 0/5 ✗ | -0.24 | -0.30 | ✗  adx_min 20→16: -0.24R | 1 | 0.12R | 3, -1.11 (-1.14 / -1.06) | 44 / 1 of 52 | 0 | avg -0.19R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.87 (net -48.1R / max drawdown 55.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.9R - limit 17R; longest drawdown 1751 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V2 🧪 lab | 1.0 | 15m | **FAILED** | 857 | 33.5 | -0.194 | 0.74 | 188.9R | -0.27 / -0.09 | -0.26 / -0.13 | 0/5 ✗ | -0.32 | -0.44 | ✗  stop atr 1.5→1.2: -0.21R | 1 | 0.22R | 11, +0.92 (+1.50 / +0.21) | 105 / 29 of 146 | 0 | avg -0.19R/trade (needs +0.10R); profit factor 0.74; recovery factor -0.88 (net -166.3R / max drawdown 188.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.8R - limit 17R; longest drawdown 1792 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT 🧪 lab | 1.0 | 5m | **FAILED** | 263 | 33.1 | -0.197 | 0.74 | 66.3R | -0.29 / -0.01 | -0.25 / -0.17 | 1/5 ✗ | -0.26 | -0.35 | ✗  f_ext 2.0→1.6: -0.26R | 2 | 0.15R | 2, +2.46 (+2.45 / +2.46) | 1 / 1 of 8 | 0 | avg -0.20R/trade (needs +0.10R); profit factor 0.74; recovery factor -0.78 (net -51.7R / max drawdown 66.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.0R - limit 17R; longest drawdown 571 days = 79% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 72 | 29.2 | -0.200 | 0.71 | 25.2R | -0.40 / +0.13 | -0.15 / -0.27 | 2/5 ✗ | -0.24 | -0.26 | ✗  f_ext 2.0→1.6: -0.24R | 1 | 0.05R | 0, +0.00 (+0.00 / +0.00) | 1 / 3 of 4 | 0 | avg -0.20R/trade (needs +0.10R); profit factor 0.71; recovery factor -0.57 (net -14.4R / max drawdown 25.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.6R - limit 17R; longest drawdown 2440 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V2 🧪 lab | 1.0 | 1h | **FAILED** | 84 | 42.9 | -0.204 | 0.54 | 19.4R | -0.22 / -0.14 | -0.21 / -0.20 | 1/5 ✗ | -0.27 | -0.33 | ✗  rsi_lo 35→28: -0.82R | 1 | 0.11R | 0, +0.00 (+0.00 / +0.00) | 143 / 0 of 145 | 0 | avg -0.20R/trade (needs +0.10R); profit factor 0.54; max drawdown 19.4R; longest drawdown 3305 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V2 🧪 lab | 1.0 | 15m | **FAILED** | 4943 | 27.8 | -0.209 | 0.7 | 1062.3R | -0.21 / -0.21 | -0.23 / -0.19 | 0/5 ✗ | -0.34 | -0.47 | ✗  stop atr 1.5→1.2: -0.26R | 0 | 0.23R | 39, +0.58 (+0.92 / +0.15) | 669 / 215 of 994 | 0 | avg -0.21R/trade (needs +0.10R); profit factor 0.70; recovery factor -0.97 (net -1032.5R / max drawdown 1062.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.1R - limit 17R; longest drawdown 1816 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V2 🧪 lab | 1.0 | 15m | **FAILED** | 1722 | 29.7 | -0.211 | 0.72 | 413.2R | -0.19 / -0.25 | -0.24 / -0.18 | 0/5 ✗ | -0.35 | -0.50 | ✗  stop atr 1.5→1.2: -0.26R | 0 | 0.23R | 27, -0.03 (-0.28 / +0.29) | 206 / 71 of 329 | 0 | avg -0.21R/trade (needs +0.10R); profit factor 0.72; recovery factor -0.88 (net -363.3R / max drawdown 413.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 47.7R - limit 17R; longest drawdown 1739 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| ema_9_21_cross | 1.0 | 15m | **FAILED** | 1541 | 42.4 | -0.214 | 0.65 | 336.6R | -0.23 / -0.18 | -0.25 / -0.19 | 0/5 ✗ | -0.34 | -0.46 | ✗  stop atr 1.5→1.2: -0.30R | 0 | 0.23R | 20, -0.10 (-0.25 / +0.11) | 67 / 9 of 100 | 0 | avg -0.21R/trade (needs +0.10R); profit factor 0.65; recovery factor -0.98 (net -329.1R / max drawdown 336.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.8R - limit 17R; longest drawdown 1793 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V2 🧪 lab | 1.0 | 30m | **FAILED** | 955 | 40.8 | -0.220 | 0.65 | 234.2R | -0.19 / -0.26 | -0.27 / -0.18 | 0/5 ✗ | -0.33 | -0.43 | ✗  rsi_lo 35→28: -0.28R | 2 | 0.19R | 2, +0.25 (+0.25 / +0.00) | 376 / 1 of 396 | 0 | avg -0.22R/trade (needs +0.10R); profit factor 0.65; max drawdown 234.2R; longest drawdown 1720 days = 95% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V1 🧪 lab | 1.0 | 30m | **FAILED** | 4357 | 31.6 | -0.223 | 0.7 | 974.7R | -0.23 / -0.22 | -0.27 / -0.19 | 0/5 ✗ | -0.34 | -0.46 | ✗  stop atr 1.5→1.2: -0.28R | 0 | 0.20R | 42, -0.15 (-0.25 / +0.00) | 0 / 32 of 151 | 0 | avg -0.22R/trade (needs +0.10R); profit factor 0.70; recovery factor -1.00 (net -970.1R / max drawdown 974.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 46.4R - limit 17R; longest drawdown 1672 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V2 🧪 lab | 1.0 | 15m | **FAILED** | 4801 | 34.0 | -0.224 | 0.71 | 1131.9R | -0.25 / -0.16 | -0.25 / -0.20 | 0/5 ✗ | -0.35 | -0.48 | ✗  stop max_width_atr 3.0→2.4: -0.24R | 0 | 0.26R | 36, +0.32 (+0.12 / +0.85) | 593 / 141 of 836 | 0 | not cost-viable: fees + slippage 0.26R per trade (stop must be ≥ 4x the round-trip cost); avg -0.22R/trade (needs +0.10R); profit factor 0.71; recovery factor -0.95 (net -1074.8R / max drawdown 1131.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.3R - limit 17R; longest drawdown 1827 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| supertrend_flip | 1.0 | 1h | **FAILED** | 217 | 44.2 | -0.227 | 0.61 | 50.2R | -0.22 / -0.25 | -0.27 / -0.19 | 0/5 ✗ | -0.28 | -0.33 | ✗  stop atr 2.0→1.6: -0.26R | 1 | 0.08R | 0, +0.00 (+0.00 / +0.00) | 27 / 2 of 38 | 0 | avg -0.23R/trade (needs +0.10R); profit factor 0.61; recovery factor -0.98 (net -49.3R / max drawdown 50.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.9R - limit 17R; longest drawdown 3152 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V2 🧪 lab | 1.0 | 1h | **FAILED** | 1454 | 45.5 | -0.236 | 0.58 | 343.1R | -0.22 / -0.26 | -0.26 / -0.21 | 0/5 ✗ | -0.32 | -0.39 | ✗  rsi_lo 35→28: -0.45R | 0 | 0.13R | 5, -0.65 (-0.62 / -0.68) | 425 / 1 of 468 | 0 | avg -0.24R/trade (needs +0.10R); profit factor 0.58; max drawdown 343.1R; longest drawdown 3365 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V1-FDISP 🧪 lab | 1.0 | 30m | **FAILED** | 2443 | 30.9 | -0.237 | 0.68 | 588.8R | -0.20 / -0.28 | -0.31 / -0.19 | 0/5 ✗ | -0.35 | -0.45 | ✗  stop atr 1.5→1.2: -0.29R | 0 | 0.19R | 12, -0.39 (-0.35 / -0.44) | 0 / 16 of 61 | 0 | avg -0.24R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.98 (net -577.9R / max drawdown 588.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 48.3R - limit 17R; longest drawdown 1673 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| trend_pullback | 1.0 | 15m | **FAILED** | 9721 | 45.2 | -0.239 | 0.63 | 2343.0R | -0.25 / -0.22 | -0.27 / -0.21 | 0/5 ✗ | -0.37 | -0.51 | ✗  stop atr 1.5→1.2: -0.31R | 0 | 0.24R | 118, +0.10 (+0.10 / +0.10) | 925 / 61 of 1433 | 0 | avg -0.24R/trade (needs +0.10R); profit factor 0.63; recovery factor -0.99 (net -2322.6R / max drawdown 2343.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.8R - limit 17R; longest drawdown 1830 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5-S2 🧪 lab | 1.0 | 15m | **FAILED** | 12173 | 33.7 | -0.239 | 0.68 | 2962.7R | -0.26 / -0.20 | -0.27 / -0.21 | 0/5 ✗ | -0.37 | -0.49 | ✗  stop max_width_atr 3.0→2.4: -0.26R | 0 | 0.24R | 109, +0.31 (+0.20 / +0.55) | 1692 / 128 of 2519 | 0 | avg -0.24R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.98 (net -2914.9R / max drawdown 2962.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.3R - limit 17R; longest drawdown 1830 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V5 🧪 lab | 1.0 | 15m | **FAILED** | 1930 | 32.6 | -0.242 | 0.69 | 502.6R | -0.28 / -0.20 | -0.29 / -0.19 | 0/5 ✗ | -0.38 | -0.52 | ✗  stop atr 1.5→1.2: -0.28R | 0 | 0.25R | 28, +0.63 (+0.83 / +0.31) | 105 / 10 of 146 | 0 | not cost-viable: fees + slippage 0.25R per trade (stop must be ≥ 4x the round-trip cost); avg -0.24R/trade (needs +0.10R); profit factor 0.69; recovery factor -0.93 (net -466.4R / max drawdown 502.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.8R - limit 17R; longest drawdown 1815 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| rsi2_dip_buy | 1.0 | 15m | **FAILED** | 7426 | 39.5 | -0.247 | 0.3 | 1840.3R | -0.22 / -0.31 | -0.26 / -0.23 | 0/5 ✗ | -0.39 | -0.53 | ✗  stop atr 2.0→1.6: -0.32R | 0 | 0.23R | 51, -0.18 (-0.31 / -0.13) | 894 / 36 of 1041 | 0 | avg -0.25R/trade (needs +0.10R); profit factor 0.30; max drawdown 1840.3R; longest drawdown 1830 days = 100% of the tested period (limit 60%); loss clustering: 24 losses in a row as it happened, random orders stay at or below 21 in 95% of cases; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V5 🧪 lab | 1.0 | 1h | **FAILED** | 39 | 35.9 | -0.247 | 0.57 | 11.8R | -0.10 / -0.44 | -0.67 / +0.04 | 1/5 ✗ | -0.23 | -0.34 | ✗  stop max_width_atr 3.0→2.4: -0.51R | 1 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 63 / 29 of 96 | 0 | avg -0.25R/trade (needs +0.10R); profit factor 0.57; max drawdown 11.8R; longest drawdown 3191 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V5 🧪 lab | 1.0 | 15m | **FAILED** | 10686 | 27.2 | -0.248 | 0.66 | 2667.4R | -0.24 / -0.27 | -0.28 / -0.22 | 0/5 ✗ | -0.40 | -0.55 | ✗  stop atr 1.5→1.2: -0.31R | 0 | 0.26R | 120, +0.10 (+0.14 / +0.02) | 669 / 46 of 994 | 0 | not cost-viable: fees + slippage 0.26R per trade (stop must be ≥ 4x the round-trip cost); avg -0.25R/trade (needs +0.10R); profit factor 0.66; recovery factor -1.00 (net -2654.6R / max drawdown 2667.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.6R - limit 17R; longest drawdown 1822 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP | 1.0 | 30m | **FAILED** | 196 | 29.1 | -0.252 | 0.71 | 56.5R | -0.15 / -0.43 | -0.40 / -0.07 | 1/5 ✗ | -0.37 | -0.47 | ✗  time_stop_bars 30→24: -0.30R | 2 | 0.23R | 5, -1.17 (-1.11 / -1.26) | 39 / 70 of 118 | 0 | avg -0.25R/trade (needs +0.10R); profit factor 0.71; max drawdown 56.5R; longest drawdown 1594 days = 88% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V2 🧪 lab | 1.0 | 30m | **FAILED** | 1162 | 30.0 | -0.252 | 0.67 | 297.3R | -0.28 / -0.21 | -0.25 / -0.25 | 0/5 ✗ | -0.36 | -0.47 | ✗  stop atr 1.5→1.2: -0.32R | 0 | 0.19R | 11, +0.34 (+0.69 / -0.27) | 0 / 5 of 31 | 0 | avg -0.25R/trade (needs +0.10R); profit factor 0.67; recovery factor -0.98 (net -292.6R / max drawdown 297.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 50.9R - limit 17R; longest drawdown 1818 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V5 🧪 lab | 1.0 | 15m | **FAILED** | 3781 | 28.7 | -0.253 | 0.67 | 988.2R | -0.25 / -0.26 | -0.27 / -0.23 | 0/5 ✗ | -0.40 | -0.55 | ✗  stop atr 1.5→1.2: -0.31R | 0 | 0.25R | 53, -0.19 (-0.51 / +0.30) | 206 / 28 of 329 | 0 | avg -0.25R/trade (needs +0.10R); profit factor 0.67; recovery factor -0.97 (net -957.0R / max drawdown 988.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 51.6R - limit 17R; longest drawdown 1747 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V3 🧪 lab | 1.0 | 4h | **FAILED** | 127 | 22.8 | -0.257 | 0.62 | 33.0R | -0.22 / -0.31 | -0.28 / -0.22 | 0/5 ✗ | -0.29 | -0.32 | ✗  slow 50→60: -0.28R | 1 | 0.06R | 1, -0.64 (-0.64 / +0.00) | 355 / 160 of 520 | 0 | avg -0.26R/trade (needs +0.10R); profit factor 0.62; recovery factor -0.99 (net -32.6R / max drawdown 33.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 47.6R - limit 17R; longest drawdown 2915 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V2 🧪 lab | 1.0 | 30m | **FAILED** | 4290 | 45.7 | -0.265 | 0.56 | 1164.0R | -0.23 / -0.34 | -0.27 / -0.26 | 0/5 ✗ | -0.39 | -0.51 | ✗  stop atr 1.5→1.2: -0.32R | 0 | 0.20R | 35, -0.58 (-0.69 / -0.45) | 356 / 8 of 447 | 0 | avg -0.26R/trade (needs +0.10R); profit factor 0.56; max drawdown 1164.0R; longest drawdown 1713 days = 94% of the tested period (limit 60%); loss clustering: 18 losses in a row as it happened, random orders stay at or below 17 in 95% of cases; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V5 🧪 lab | 1.0 | 15m | **FAILED** | 204 | 30.9 | -0.269 | 0.6 | 64.8R | -0.13 / -0.42 | -0.41 / -0.16 | 1/5 ✗ | -0.34 | -0.37 | ✗  stop buffer_atr 0.2→0.24: -0.28R | 1 | 0.16R | 3, +0.42 (+0.48 / +0.39) | 53 / 23 of 80 | 0 | avg -0.27R/trade (needs +0.10R); profit factor 0.60; max drawdown 64.8R; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V2 🧪 lab | 1.0 | 15m | **FAILED** | 86 | 31.4 | -0.271 | 0.6 | 32.7R | -0.23 / -0.32 | -0.46 / -0.09 | 1/5 ✗ | -0.37 | -0.41 | ✗  stop buffer_atr 0.2→0.24: -0.32R | 1 | 0.15R | 0, +0.00 (+0.00 / +0.00) | 53 / 26 of 80 | 0 | avg -0.27R/trade (needs +0.10R); profit factor 0.60; max drawdown 32.7R; not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5 🧪 lab | 1.0 | 15m | **FAILED** | 10517 | 32.8 | -0.273 | 0.66 | 2897.2R | -0.29 / -0.23 | -0.30 / -0.25 | 0/5 ✗ | -0.41 | -0.55 | ✗  stop max_width_atr 3.0→2.4: -0.28R | 0 | 0.29R | 93, +0.16 (+0.08 / +0.42) | 593 / 28 of 836 | 0 | not cost-viable: fees + slippage 0.29R per trade (stop must be ≥ 4x the round-trip cost); avg -0.27R/trade (needs +0.10R); profit factor 0.66; recovery factor -0.99 (net -2867.0R / max drawdown 2897.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 53.3R - limit 17R; longest drawdown 1829 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V4 🧪 lab | 1.0 | 30m | **FAILED** | 4023 | 30.5 | -0.275 | 0.64 | 1104.7R | -0.29 / -0.23 | -0.29 / -0.26 | 0/5 ✗ | -0.38 | -0.48 | ✗  rt_bars 8→10: -0.30R | 0 | 0.22R | 34, -0.53 (-1.00 / +0.22) | 0 / 90 of 252 | 0 | avg -0.27R/trade (needs +0.10R); profit factor 0.64; recovery factor -1.00 (net -1104.7R / max drawdown 1104.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 51.8R - limit 17R; longest drawdown 1828 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V5 🧪 lab | 1.0 | 30m | **FAILED** | 88 | 29.5 | -0.280 | 0.58 | 26.5R | -0.27 / -0.30 | -0.12 / -0.46 | 0/5 ✗ | -0.32 | -0.36 | ✗  k 5→6: -0.33R | 1 | 0.12R | 0, +0.00 (+0.00 / +0.00) | 20 / 15 of 41 | 0 | avg -0.28R/trade (needs +0.10R); profit factor 0.58; max drawdown 26.5R; longest drawdown 1740 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| bb_squeeze_breakout | 1.0 | 15m | **FAILED** | 1494 | 43.6 | -0.289 | 0.58 | 439.3R | -0.30 / -0.28 | -0.32 / -0.25 | 0/5 ✗ | -0.43 | -0.56 | ✗  stop atr 1.5→1.2: -0.36R | 0 | 0.27R | 28, +0.23 (+0.13 / +0.58) | 67 / 10 of 120 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); avg -0.29R/trade (needs +0.10R); profit factor 0.58; recovery factor -0.98 (net -431.5R / max drawdown 439.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.1R - limit 17R; longest drawdown 1794 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 59 | 25.4 | -0.290 | 0.59 | 23.4R | -0.58 / +0.08 | -0.35 / -0.21 | 2/5 ✗ | -0.34 | -0.35 | ✗  f_ext 2.0→1.6: -0.41R | 0 | 0.05R | 0, +0.00 (+0.00 / +0.00) | 1 / 3 of 4 | 0 | avg -0.29R/trade (needs +0.10R); profit factor 0.59; recovery factor -0.73 (net -17.1R / max drawdown 23.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 51.2R - limit 17R; longest drawdown 3219 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| R4-BBRSI 🧪 lab | 1.0 | 1h | **FAILED** | 1019 | 29.5 | -0.293 | 0.62 | 303.4R | -0.32 / -0.23 | -0.26 / -0.32 | 0/5 ✗ | -0.36 | -0.43 | ✗  rsi_n 14→17: -0.40R | 1 | 0.13R | 8, -0.22 (+0.07 / -1.09) | 545 / 4 of 592 | 0 | avg -0.29R/trade (needs +0.10R); profit factor 0.62; max drawdown 303.4R; longest drawdown 3369 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| R4-BBRSI 🧪 lab | 1.0 | 30m | **FAILED** | 2692 | 30.9 | -0.309 | 0.61 | 839.8R | -0.31 / -0.31 | -0.33 / -0.29 | 0/5 ✗ | -0.42 | -0.53 | ✗  bb_k 2→3: -0.36R | 0 | 0.20R | 19, -0.02 (+0.88 / -0.44) | 494 / 14 of 562 | 0 | avg -0.31R/trade (needs +0.10R); profit factor 0.61; max drawdown 839.8R; longest drawdown 1813 days = 99% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V2 🧪 lab | 1.0 | 15m | **FAILED** | 3995 | 34.8 | -0.332 | 0.56 | 1337.7R | -0.29 / -0.39 | -0.35 / -0.32 | 0/5 ✗ | -0.50 | -0.67 | ✗  stop atr 1.5→1.2: -0.42R | 0 | 0.28R | 31, -0.47 (-0.49 / -0.43) | 448 / 7 of 530 | 0 | not cost-viable: fees + slippage 0.28R per trade (stop must be ≥ 4x the round-trip cost); avg -0.33R/trade (needs +0.10R); profit factor 0.56; max drawdown 1337.7R; longest drawdown 1714 days = 94% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP-noSMC | 1.0 | 30m | **FAILED** | 863 | 28.3 | -0.373 | 0.58 | 330.7R | -0.30 / -0.51 | -0.48 / -0.27 | 0/5 ✗ | -0.51 | -0.61 | ✗  stop buffer_atr 0.2→0.16: -0.40R | 0 | 0.27R | 15, -0.45 (-0.24 / -1.28) | 350 / 726 of 1214 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); avg -0.37R/trade (needs +0.10R); profit factor 0.58; max drawdown 330.7R; longest drawdown 1626 days = 89% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V2 🧪 lab | 1.0 | 15m | **FAILED** | 10595 | 42.0 | -0.377 | 0.45 | 3997.7R | -0.35 / -0.43 | -0.37 / -0.38 | 0/5 ✗ | -0.56 | -0.74 | ✗  stop atr 1.5→1.2: -0.47R | 0 | 0.29R | 77, -0.33 (-0.45 / -0.24) | 317 / 11 of 451 | 0 | not cost-viable: fees + slippage 0.29R per trade (stop must be ≥ 4x the round-trip cost); avg -0.38R/trade (needs +0.10R); profit factor 0.45; max drawdown 3997.7R; longest drawdown 1830 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| liquidity_sweep_reversal | 1.0 | 30m | **FAILED** | 400 | 40.8 | -0.395 | 0.45 | 159.8R | -0.42 / -0.36 | -0.43 / -0.34 | 1/5 ✗ | -0.52 | -0.64 | ✗  stop atr 1.0→0.8: -0.44R | 0 | 0.25R | 6, -0.94 (-0.89 / -1.19) | 68 / 152 of 234 | 0 | not cost-viable: fees + slippage 0.25R per trade (stop must be ≥ 4x the round-trip cost); avg -0.39R/trade (needs +0.10R); profit factor 0.45; max drawdown 159.8R; longest drawdown 1787 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| liquidity_sweep_reversal | 1.0 | 15m | **FAILED** | 1481 | 38.8 | -0.468 | 0.41 | 696.2R | -0.41 / -0.55 | -0.44 / -0.50 | 0/5 ✗ | -0.67 | -0.88 | ✗  stop atr 1.0→0.8: -0.56R | 0 | 0.37R | 19, -0.55 (-0.52 / -0.66) | 77 / 170 of 276 | 0 | not cost-viable: fees + slippage 0.37R per trade (stop must be ≥ 4x the round-trip cost); avg -0.47R/trade (needs +0.10R); profit factor 0.41; max drawdown 696.2R; longest drawdown 1744 days = 96% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| ema_9_21_cross | 1.0 | 5m | **FAILED** | 1622 | 35.9 | -0.478 | 0.41 | 783.1R | -0.46 / -0.51 | -0.53 / -0.43 | 0/5 ✗ | -0.72 | -0.96 | ✗  stop atr 1.5→1.2: -0.59R | 0 | 0.41R | 48, -0.26 (-0.55 / +0.52) | 172 / 18 of 243 | 0 | not cost-viable: fees + slippage 0.41R per trade (stop must be ≥ 4x the round-trip cost); avg -0.48R/trade (needs +0.10R); profit factor 0.41; recovery factor -0.99 (net -774.9R / max drawdown 783.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 68.1R - limit 17R; longest drawdown 728 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-B-SWEEP-15M | 1.0 | 15m | **FAILED** | 213 | 33.8 | -0.607 | 0.28 | 129.2R | -0.64 / -0.59 | -0.61 / -0.61 | 0/5 ✗ | -0.65 | -0.77 | ✗  time_stop_bars 16→13: -0.61R | 0 | 0.49R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 10 | 0 | not cost-viable: fees + slippage 0.49R per trade (stop must be ≥ 4x the round-trip cost); avg -0.61R/trade (needs +0.15R); profit factor 0.28; max drawdown 129.2R; longest drawdown 726 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-B-SWEEP | 1.0 | 5m | **FAILED** | 890 | 34.5 | -0.643 | 0.25 | 572.2R | -0.69 / -0.53 | -0.62 / -0.66 | 0/5 ✗ | -0.74 | -0.84 | ✗  stop max_width_atr 3.0→2.4: -0.65R | 0 | 0.63R | 11, -0.44 (-0.10 / -0.64) | 0 / 0 of 31 | 0 | not cost-viable: fees + slippage 0.63R per trade (stop must be ≥ 4x the round-trip cost); avg -0.64R/trade (needs +0.15R); profit factor 0.25; max drawdown 572.2R; longest drawdown 727 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| liquidity_sweep_reversal | 1.0 | 5m | **FAILED** | 3098 | 32.4 | -0.736 | 0.27 | 2282.7R | -0.72 / -0.77 | -0.79 / -0.69 | 0/5 ✗ | -1.15 | -1.56 | ✗  stop atr 1.0→0.8: -0.94R | 0 | 0.69R | 45, -0.93 (-1.03 / -0.74) | 155 / 352 of 563 | 0 | not cost-viable: fees + slippage 0.69R per trade (stop must be ≥ 4x the round-trip cost); avg -0.74R/trade (needs +0.10R); profit factor 0.27; max drawdown 2282.7R; longest drawdown 727 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |

### 3b. Strategy lifecycle and control twins
IDEA → FORMALIZED → BACKTESTING → VALIDATION → PAPER_TRADING (automatic) → APPROVED (only with your yes). Strategy versions tested so far: **159** (`memory/experiments.md`); full record per version and timeframe in `memory/strategy_registry.csv`.

**Trials counter:** 636 strategy / version / timeframe tests so far (`memory/trials.csv`). The more ideas are tested, the more one looks good by luck, so PAPER_TRADING now also needs a t-statistic of the average trade ≥ **3.78** (Bonferroni: family-wise false-winner rate 0.05 over 636 trials; with 1 trial it would be 1.65).

**Research run duration:** 42.2 min (budget 90 min).

**Lookahead / recursive check** (on BTC): 122 cards checked - history cut after 6 signal candles, and started 500 candles later; 0 BIASED (268.4 s).

**Monte Carlo** (1000 shuffles of each cell's trades): PAPER_TRADING also needs the 95% worst drawdown ≤ 8R.

| Strategy | TF | Status | Trades | Drawdown as it happened | 95% worst drawdown | Expected worst losing streak |
|---|---|---|---|---|---|---|
| P01-BREAKOUT-V2 v1.0 | 30m | PAPER_TRADING | 1310 | 74.5R | 74.5R ✗ | 20 |
| P01-BREAKOUT-V3 v1.0 | 4h | VALIDATION | 364 | 15.9R | 21.0R ✗ | 14 |
| P03-FIB-PULLBACK-V5 v1.0 | 1h | PAPER_TRADING | 5215 | 659.3R | 662.3R ✗ | 25 |
| P12-LEADER-V2 v1.0 | 4h | VALIDATION | 500 | 10.6R | 19.4R ✗ | 12 |
| P13-TURTLE-C v1.0 | 4h | PAPER_TRADING | 467 | 8.2R | 11.7R ✗ | 11 |
| P13-TURTLE-V1 v1.0 | 4h | VALIDATION | 157 | 10.5R | 15.7R ✗ | 13 |
| P13-TURTLE-V2 v1.0 | 4h | VALIDATION | 124 | 8.9R | 12.5R ✗ | 10 |
| P13-TURTLE-V3-S2 v1.0 | 4h | VALIDATION | 129 | 8.8R | 13.7R ✗ | 11 |
| P13-TURTLE-V3 v1.0 | 4h | VALIDATION | 128 | 9.6R | 14.1R ✗ | 12 |
| R4-HLHB v1.0 | 4h | VALIDATION | 47 | 3.4R | 8.6R ✗ | 7 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 | 30m | VALIDATION | 85 | 5.1R | 11.7R ✗ | 9 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 | 30m | VALIDATION | 97 | 7.2R | 12.1R ✗ | 9 |
| TRD-H4-BREAKOUT-S3 v1.0 | 1h | PAPER_TRADING | 972 | 21.4R | 34.9R ✗ | 17 |
| donchian_breakout-VEXIT-FDISP-FRETEST v1.0 | 4h | PAPER_TRADING | 572 | 10.8R | 17.6R ✗ | 15 |
| donchian_breakout-VEXIT-FDISP-S2 v1.0 | 4h | PAPER_TRADING | 816 | 19.9R | 23.4R ✗ | 15 |
| donchian_breakout-VEXIT-FDISP v1.0 | 4h | APPROVED | 641 | 18.6R | 21.7R ✗ | 14 |
| donchian_breakout-VEXIT-FRETEST v1.0 | 4h | PAPER_TRADING | 750 | 20.3R | 21.8R ✗ | 16 |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 | 4h | PAPER_TRADING | 433 | 11.2R | 17.9R ✗ | 14 |
| donchian_breakout-VEXIT-S4-FDISP v1.0 | 4h | VALIDATION | 482 | 20.2R | 22.1R ✗ | 15 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 | 4h | PAPER_TRADING | 761 | 18.6R | 24.5R ✗ | 18 |
| donchian_breakout-VEXIT-S4-FRETEST v1.0 | 4h | PAPER_TRADING | 579 | 24.6R | 22.4R ✗ | 17 |
| donchian_breakout-VEXIT-S4 v1.0 | 4h | PAPER_TRADING | 948 | 21.8R | 25.4R ✗ | 17 |
| donchian_breakout-VEXIT-S4 v1.1 | 4h | PAPER_TRADING | 646 | 25.9R | 23.7R ✗ | 15 |
| donchian_breakout-VEXIT v1.0 | 4h | APPROVED | 834 | 17.9R | 23.9R ✗ | 16 |
| donchian_breakout v1.0 | 4h | APPROVED | 860 | 10.9R | 22.5R ✗ | 11 |

**Rule significance:** in 163 strategy / timeframe cell(s) an entry rule adds nothing (the card does at least as well without it). Simpler cards queued in the lab: TRD-H4-PULLBACK-S4-S2.

**Family gates (Phase 19 A, rules v1) - active since your yes on 2026-10-10.** The single max-drawdown gate is being replaced by a family table (config.yaml → family_gates). Old and new verdicts side by side; until you say yes after the shadow period, only the OLD verdict moves anything.

20 of 306 strategy / timeframe tests would get a different verdict.

| Strategy | TF | Group | Old verdict | New verdict | Recovery | 95% DD per 100 trades | Longest DD | Why (new rule) |
|---|---|---|---|---|---|---|---|---|
| P01-BREAKOUT-V3 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 5.49 | 16.7R | 545 d (17%) | multiple-testing bar: t-statistic 3.04 of the average trade, needs 3.78 after 636 trials |
| P12-LEADER-V1 v1.0 | 4h | trend | VALIDATION | **BACKTESTING** | 5.97 | 18.9R | 492 d (16%) | Monte Carlo 95% worst drawdown per 100 trades 18.9R - limit 17R |
| P12-LEADER-V2 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 6.85 | 15.3R | 379 d (12%) | multiple-testing bar: t-statistic 3.33 of the average trade, needs 3.78 after 636 trials; ±20% test: look 3→2 gives +0.00R; HIGH OVERFITTING RISK: 53% of the profit from window 2 |
| P13-TURTLE-C v1.0 | 4h | trend | VALIDATION | **PAPER_TRADING** | 12.42 | 9.4R | 486 d (15%) | passes every gate |
| P13-TURTLE-V1 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 14.02 | 15.6R | 800 d (24%) | multiple-testing bar: t-statistic 3.44 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 52% of the profit from window 2 |
| P13-TURTLE-V2 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 16.65 | 13.0R | 800 d (29%) | multiple-testing bar: t-statistic 3.12 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 50% of the profit from window 2 |
| P13-TURTLE-V3-S2 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 18.08 | 14.4R | 800 d (26%) | multiple-testing bar: t-statistic 3.16 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 50% of the profit from window 2 |
| P13-TURTLE-V3 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 15.41 | 14.7R | 800 d (26%) | multiple-testing bar: t-statistic 3.08 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 52% of the profit from window 2 |
| donchian_breakout-VEXIT-FDISP-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 12.26 | 13.3R | 313 d (9%) | passes every gate |
| donchian_breakout-VEXIT-FDISP-S2 v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 8.17 | 15.7R | 616 d (18%) | passes every gate |
| donchian_breakout-VEXIT-FDISP v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 7.77 | 16.4R | 529 d (16%) | passes every gate |
| donchian_breakout-VEXIT-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 8.65 | 15.5R | 510 d (15%) | passes every gate |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 10.1 | 14.9R | 383 d (12%) | passes every gate |
| donchian_breakout-VEXIT-S4-FDISP v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 5.92 | 16.9R | 776 d (24%) | multiple-testing bar: t-statistic 3.66 of the average trade, needs 3.78 after 636 trials; HIGH OVERFITTING RISK: 52% of the profit from window 5 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 8.62 | 16.4R | 500 d (15%) | passes every gate |
| donchian_breakout-VEXIT-S4-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 7.24 | 16.1R | 501 d (15%) | passes every gate |
| donchian_breakout-VEXIT-S4 v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 12.91 | 16.9R | 504 d (15%) | passes every gate |
| donchian_breakout-VEXIT-S4 v1.1 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 9.66 | 16.7R | 478 d (14%) | passes every gate |
| donchian_breakout-VEXIT v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 11.33 | 15.9R | 430 d (13%) | passes every gate |
| donchian_breakout v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 8.86 | 13.9R | 584 d (18%) | passes every gate |

**Near-duplicates** (same timeframe, >= 70% of trades shared - counted as one idea, nothing else changes):

- P01-BREAKOUT-V2-FDISP v1.0 1h = near-duplicate of donchian_breakout-VEXIT-FDISP v1.0 1h (78% of 1,502 trades shared)

- P01-BREAKOUT-V2-FDISP v1.0 30m = near-duplicate of donchian_breakout-VEXIT-FDISP v1.0 30m (76% of 943 trades shared)

- P01-BREAKOUT-V2-FRETEST v1.0 1h = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 1h (77% of 1,836 trades shared)

- P01-BREAKOUT-V2-FRETEST v1.0 30m = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 30m (76% of 1,204 trades shared)

- P01-BREAKOUT-V2 v1.0 1h = near-duplicate of donchian_breakout v1.0 1h (75% of 2,022 trades shared)

- P01-BREAKOUT-V2 v1.0 30m = near-duplicate of donchian_breakout v1.0 30m (71% of 1,310 trades shared)

- P01-BREAKOUT-V4 v1.0 4h = near-duplicate of P01-BREAKOUT-V1 v1.0 4h (83% of 978 trades shared)

- P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (76% of 461 trades shared)

- P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (75% of 373 trades shared)

- P02-EMA-PULLBACK-V4-S6-FHTF v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (80% of 296 trades shared)

- P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (89% of 409 trades shared)

- P03-FIB-PULLBACK-V4 v1.0 4h = near-duplicate of P03-FIB-PULLBACK-V1 v1.0 4h (99% of 259 trades shared)

- P05-RANGE-REVERSAL-V4-S1 v1.0 4h = near-duplicate of P05-RANGE-REVERSAL-V1 v1.0 4h (85% of 430 trades shared)

- P05-RANGE-REVERSAL-V4 v1.0 4h = near-duplicate of P05-RANGE-REVERSAL-V1 v1.0 4h (94% of 371 trades shared)

- P13-TURTLE-V3-S2 v1.0 4h = near-duplicate of P13-TURTLE-V3 v1.0 4h (92% of 129 trades shared)

- PB-A-GRADED v1.0 5m = near-duplicate of PB-A-APLUS v1.0 5m (79% of 68 trades shared)

- PB-B-SWEEP-LIMIT v1.0 5m = near-duplicate of PB-B-APLUS v1.0 5m (79% of 201 trades shared)

- TRD-H4-BREAKOUT-FDISP v1.0 15m = near-duplicate of TRD-H4-BREAKOUT-S3-FDISP v1.0 15m (94% of 733 trades shared)

- TRD-H4-BREAKOUT-FDISP v1.0 1h = near-duplicate of TRD-H4-BREAKOUT-S3-FDISP v1.0 1h (89% of 659 trades shared)

- TRD-H4-BREAKOUT-FDISP v1.0 30m = near-duplicate of TRD-H4-BREAKOUT-S3-FDISP v1.0 30m (93% of 417 trades shared)

- TRD-H4-BREAKOUT-FDISP v1.0 5m = near-duplicate of TRD-H4-BREAKOUT-S3-FDISP v1.0 5m (94% of 963 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m = near-duplicate of TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m (90% of 237 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 1h = near-duplicate of TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 1h (78% of 72 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 30m = near-duplicate of TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 30m (86% of 97 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 5m = near-duplicate of TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 5m (89% of 289 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 15m = near-duplicate of TRD-H4-BREAKOUT-FDISP-S2 v1.0 15m (83% of 1,054 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 1h = near-duplicate of TRD-H4-BREAKOUT-FDISP-S2 v1.0 1h (75% of 917 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m = near-duplicate of TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m (77% of 649 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m = near-duplicate of TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m (83% of 1,427 trades shared)

- TRD-H4-PULLBACK-S4 v1.0 15m = near-duplicate of TRD-H4-PULLBACK v1.0 15m (76% of 2,055 trades shared)

- TRD-H4-PULLBACK-S4 v1.0 5m = near-duplicate of TRD-H4-PULLBACK v1.0 5m (82% of 2,260 trades shared)

- donchian_breakout-VEXIT-FDISP-FRETEST v1.0 1h = near-duplicate of P01-BREAKOUT-V2-FDISP-FRETEST v1.0 1h (78% of 1,557 trades shared)

- donchian_breakout-VEXIT-FDISP-FRETEST v1.0 30m = near-duplicate of P01-BREAKOUT-V2-FDISP-FRETEST v1.0 30m (76% of 1,059 trades shared)

- donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 4h (71% of 572 trades shared)

- donchian_breakout-VEXIT-FDISP-S2 v1.0 1h = near-duplicate of P01-BREAKOUT-V2-FDISP-S1 v1.0 1h (77% of 2,283 trades shared)

- donchian_breakout-VEXIT-FDISP-S2 v1.0 30m = near-duplicate of P01-BREAKOUT-V2-FDISP-S1 v1.0 30m (76% of 1,653 trades shared)

- donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 1h = near-duplicate of donchian_breakout-VEXIT-S4-FRETEST v1.0 1h (72% of 2,035 trades shared)

- donchian_breakout-VEXIT-S4 v1.0 1h = near-duplicate of donchian_breakout v1.0 1h (80% of 2,634 trades shared)

- donchian_breakout-VEXIT-S4 v1.0 30m = near-duplicate of donchian_breakout v1.0 30m (75% of 1,878 trades shared)

- donchian_breakout-VEXIT-S4 v1.0 4h = near-duplicate of donchian_breakout v1.0 4h (80% of 948 trades shared)

- donchian_breakout-VEXIT v1.0 1h = near-duplicate of donchian_breakout v1.0 1h (96% of 2,316 trades shared)

- donchian_breakout-VEXIT v1.0 30m = near-duplicate of donchian_breakout v1.0 30m (94% of 1,585 trades shared)

- donchian_breakout-VEXIT v1.0 4h = near-duplicate of donchian_breakout v1.0 4h (95% of 834 trades shared)

🧪 **Strategy lab:** 114 card(s) from `strategies_lab.yaml` (written by Claude's reviews). They are tested exactly like the library and can reach PAPER_TRADING, but never send emails (not even PAPER ones) and are never APPROVED - to approve one, move the card into `strategies.yaml` by pull request.

**SMC vs control twin** (the same idea without the SMC part; SMC is only kept if it wins overall AND in the validate part, with enough trades on both sides):

| Strategy | TF | Trades | Avg R | Validate R | Twin avg R | Twin validate R | Beats twin? |
|---|---|---|---|---|---|---|---|
| P13-TURTLE-V1 | 4h | 157 | +1.834 | +1.351 | +0.214 | +0.191 | yes |
| TRD-H4-BREAKOUT | 1h | 852 | +0.131 | +0.299 | +0.033 | +0.049 | yes |
| S5-SWEEP-MSS-FVG-5M | 15m | 2 | +0.130 | +0.000 | -1.362 | -4.320 | too few trades to compare |
| TRD-H4-BREAKOUT | 30m | 596 | +0.119 | +0.306 | -0.025 | +0.073 | yes |
| P12-LEADER-V1 | 4h | 578 | +0.103 | +0.175 | -0.007 | -0.103 | yes |
| TRD-H4-PULLBACK | 1h | 822 | +0.032 | +0.049 | -0.017 | -0.071 | yes |
| TRD-H4-PULLBACK | 15m | 1975 | +0.024 | +0.174 | -0.071 | -0.003 | yes |
| TRD-H4-BREAKOUT | 15m | 1049 | +0.003 | +0.098 | -0.073 | -0.029 | yes |
| S6-OB-FVG | 15m | 0 | +0.000 | +0.000 | -0.109 | +0.155 | too few trades to compare |
| S6-OB-FVG-5M | 15m | 0 | +0.000 | +0.000 | +0.000 | +0.000 | too few trades to compare |
| S7-SILVER-BULLET-5M | 15m | 0 | +0.000 | +0.000 | -0.218 | +0.000 | too few trades to compare |
| PB-C-BREAKOUT | 5m | 0 | +0.000 | +0.000 | +0.000 | +0.000 | too few trades to compare |
| S7-SILVER-BULLET | 15m | 7 | -0.001 | -1.190 | -0.138 | -0.065 | too few trades to compare |
| S8-PDH-PDL-SWEEP-5M | 30m | 6 | -0.331 | -0.639 | -0.465 | -0.466 | too few trades to compare |
| PB-A-PULLBACK-CVD | 5m | 11 | -0.589 | -1.286 | -0.558 | -1.286 | too few trades to compare |
| S5-SWEEP-MSS-FVG | 30m | 9 | -0.653 | -1.173 | -0.027 | -0.089 | too few trades to compare |
| S5-SWEEP-MSS-FVG | 15m | 12 | -0.839 | -2.597 | +0.013 | -0.589 | too few trades to compare |
| S5-SWEEP-MSS-FVG-5M | 30m | 1 | -1.208 | +0.000 | -0.487 | +0.000 | too few trades to compare |
| TRD-H4-PULLBACK | 30m | 1062 | -0.025 | +0.154 | -0.079 | +0.004 | yes |
| TRD-H4-PULLBACK | 5m | 2163 | -0.033 | +0.083 | -0.097 | -0.013 | yes |
| TRD-H4-BREAKOUT | 5m | 1380 | -0.078 | -0.034 | -0.122 | -0.074 | yes |
| S8-PDH-PDL-SWEEP | 1h | 239 | -0.088 | -0.408 | -0.095 | -0.005 | no |
| P11-MOMENTUM-V1 | 30m | 4357 | -0.223 | -0.217 | -0.190 | -0.188 | no |
| S8-PDH-PDL-SWEEP | 30m | 196 | -0.252 | -0.430 | -0.373 | -0.508 | yes |
| PB-B-SWEEP | 5m | 890 | -0.643 | -0.533 | -0.253 | -0.253 | no |

- **donchian_breakout-VEXIT-S4 v1.0 4h:** passed every Phase 8 test - paper signals start (logged, PAPER emails)
- **TRD-H4-BREAKOUT-S3 v1.0 1h:** promoted to PAPER by the operator (weekly review): PAPER only on BTC, ETH
- **P01-BREAKOUT-V2 v1.0 30m:** failed the long-history test (1 of 2 runs)
- **P03-FIB-PULLBACK-V5 v1.0 1h:** failed the long-history test (1 of 2 runs)
**Status changes in the last research run** (all of them in `memory/strategy_lifecycle.md`): P01-BREAKOUT-V5-FRETEST@1.0 30m FAILED → BACKTESTING; TRD-H4-BREAKOUT@1.0 15m FAILED → BACKTESTING; donchian_breakout-VEXIT-S4@1.0 4h BACKTESTING → PAPER_TRADING
- 🗳 **Approval pack ready: donchian_breakout-VEXIT-S4 v1.0 4h** - 20 paper signals, average +0.28R. Approve for live emails? (yes/no) - read `reports/approval/donchian_breakout-VEXIT-S4_v1.0_4h.md`; to say yes, copy its line into `config.yaml` → `approvals:`.
- 📈 **TradingView script (donchian_breakout-VEXIT-FDISP@1.0|4h):** `reports/pine/donchian_breakout-VEXIT-FDISP_v1.0_4h.pine` (REPLAY mode) - paste it into TradingView's Pine Editor to check it with your own eyes
- 📈 **TradingView script (donchian_breakout-VEXIT@1.0|4h):** `reports/pine/donchian_breakout-VEXIT_v1.0_4h.pine` (RULES mode) - paste it into TradingView's Pine Editor to check it with your own eyes
- 📈 **TradingView script (donchian_breakout@1.0|4h):** `reports/pine/donchian_breakout_v1.0_4h.pine` (RULES mode) - paste it into TradingView's Pine Editor to check it with your own eyes
- **Not tested (IDEA / RETIRED):** donchian_breakout-VEXIT-VRVOL v1.0 (RETIRED); donchian_breakout-VEXIT-VRVOL-S4 v1.0 (RETIRED); donchian_breakout-VEXIT-VRVOL-S4-S4 v1.0 (RETIRED); donchian_breakout-VEXIT-VRVOL-S5 v1.0 (RETIRED)

### 3c. Research layers (daily run)
Last run: **2026-12-05 03:31 UTC**. History used per timeframe (all research coins pooled; develop = first 70% of each coin, validate = last 30%; walk-forward = the history cut into equal time windows, the first one only warms up):

| TF | Coins | From | To | Candles (largest coin) | Note |
|---|---|---|---|---|---|
| 4h | 7 | 2017-08-17 | 2026-12-04 | 20365 |  |
| 1h | 7 | 2017-08-17 | 2026-12-05 | 81399 |  |
| 30m | 7 | 2021-11-27 | 2026-12-05 | 87600 |  |
| 15m | 7 | 2021-11-27 | 2026-12-05 | 175200 |  |
| 5m | 7 | 2024-12-05 | 2026-12-05 | 210240 |  |

*Everything per strategy (walk-forward windows, every ±20% variant, results per coin): `reports/research.json`.*

### 3d. Why trades lose (failure attribution)
Every backtest trade gets reason tags by fixed rules (section 17; rules and numbers in `config.yaml` → `attribution`). A tag is **systematic** (✓) only if it is clearly more common among losing trades than among winning ones (more than 2 standard errors, at least 30 losses) - or, for tags that only exist for losers, if it is in at least 25% of them. **Best point of losers** (MFE) = how far the typical loser was in profit first; **worst point of winners** (MAE) = how much heat the typical winner took. Only strategy / timeframe tests with 30+ trades are shown.

| Strategy | TF | Status | Trades (losers) | Systematic causes ✓ | Common in losers (more than in winners) | Losers' best point | Winners' worst point | R before / after costs |
|---|---|---|---|---|---|---|---|---|
| donchian_breakout-VEXIT-FDISP | 4h | APPROVED | 641 (369) | false_breakout, trend_reversal | false_breakout 62% | +0.48R | -0.40R | +0.33 / +0.28 |
| donchian_breakout-VEXIT | 4h | APPROVED | 834 (487) | false_breakout, trend_reversal | false_breakout 64%, no_displacement 32% | +0.47R | -0.37R | +0.33 / +0.27 |
| donchian_breakout | 4h | APPROVED | 860 (377) | false_breakout, trend_reversal, regime_mismatch, stop_too_tight | false_breakout 66%, stop_too_tight 34%, no_displacement 33% | +0.32R | -0.37R | +0.22 / +0.17 |
| donchian_breakout-VEXIT-FDISP-FRETEST | 4h | PAPER_TRADING | 572 (327) | false_breakout, trend_reversal | false_breakout 56% | +0.65R | -0.28R | +0.41 / +0.37 |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST | 4h | PAPER_TRADING | 433 (256) | false_breakout | false_breakout 56% | +0.62R | -0.28R | +0.36 / +0.33 |
| donchian_breakout-VEXIT-FRETEST | 4h | PAPER_TRADING | 750 (452) | no_displacement, false_breakout, trend_reversal | false_breakout 58%, no_displacement 33% | +0.65R | -0.30R | +0.32 / +0.28 |
| donchian_breakout-VEXIT-FDISP-S2 | 4h | PAPER_TRADING | 816 (473) | false_breakout, trend_reversal | false_breakout 50% | +0.51R | -0.38R | +0.32 / +0.26 |
| donchian_breakout-VEXIT-S4 | 4h | PAPER_TRADING | 948 (562) | false_breakout, trend_reversal | false_breakout 62% | +0.48R | -0.37R | +0.31 / +0.25 |
| donchian_breakout-VEXIT-S4 | 4h | PAPER_TRADING | 646 (382) | no_displacement, false_breakout | false_breakout 64%, no_displacement 36% | +0.46R | -0.36R | +0.29 / +0.24 |
| donchian_breakout-VEXIT-S4-FRETEST | 4h | PAPER_TRADING | 579 (362) | no_displacement, false_breakout, trend_reversal | false_breakout 56%, no_displacement 35%, regime_mismatch 32% | +0.61R | -0.30R | +0.28 / +0.24 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 | 4h | PAPER_TRADING | 761 (474) | no_displacement, false_breakout, trend_reversal, regime_mismatch | false_breakout 62%, no_displacement 46%, regime_mismatch 36% | +0.63R | -0.28R | +0.27 / +0.23 |
| TRD-H4-BREAKOUT-S3 | 1h | PAPER_TRADING | 972 (580) | false_breakout | false_breakout 70% | +0.51R | -0.42R | +0.23 / +0.17 |
| P01-BREAKOUT-V2 | 30m | PAPER_TRADING | 1310 (841) | false_breakout | false_breakout 72%, no_displacement 39% | +0.48R | -0.42R | +0.15 / +0.01 |
| P03-FIB-PULLBACK-V5 | 1h | PAPER_TRADING | 5215 (3456) | regime_mismatch, indicator_lag | regime_mismatch 69%, indicator_lag 35% | +0.42R | -0.46R | +0.04 / -0.12 |
| P13-TURTLE-V2 | 4h | VALIDATION | 124 (67) | indicator_lag | indicator_lag 25% | +0.68R | -0.23R | +2.13 / +2.00 |
| P13-TURTLE-V3-S2 | 4h | VALIDATION | 129 (75) | indicator_lag | indicator_lag 27% | +0.67R | -0.28R | +2.09 / +1.96 |
| P13-TURTLE-V3 | 4h | VALIDATION | 128 (76) | indicator_lag | late_entry 72%, indicator_lag 26% | +0.64R | -0.26R | +2.04 / +1.92 |
| P13-TURTLE-V1 | 4h | VALIDATION | 157 (93) | indicator_lag | late_entry 70%, indicator_lag 26% | +0.67R | -0.31R | +1.96 / +1.83 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT | 30m | VALIDATION | 85 (44) | range_market, false_breakout | false_breakout 86%, range_market 55% | +0.37R | -0.39R | +0.48 / +0.39 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT | 30m | VALIDATION | 97 (49) | range_market, false_breakout | false_breakout 86%, range_market 53% | +0.33R | -0.39R | +0.47 / +0.39 |
| R4-HLHB | 4h | VALIDATION | 47 (23) | none | regime_mismatch 100%, low_relative_volume 30%, indicator_lag 26% | +0.40R | -0.45R | +0.37 / +0.32 |
| donchian_breakout-VEXIT-S4-FDISP | 4h | VALIDATION | 482 (280) | false_breakout | false_breakout 61% | +0.45R | -0.37R | +0.30 / +0.25 |
| P01-BREAKOUT-V3 | 4h | VALIDATION | 364 (214) | no_displacement, false_breakout | false_breakout 67%, no_displacement 34% | +0.43R | -0.37R | +0.29 / +0.24 |
| P13-TURTLE-C | 4h | VALIDATION | 467 (228) | indicator_lag | indicator_lag 51% | +0.24R | -0.23R | +0.24 / +0.21 |
| P12-LEADER-V2 | 4h | VALIDATION | 500 (265) | low_relative_volume, false_breakout, indicator_lag | indicator_lag 34%, false_breakout 32% | +0.45R | -0.37R | +0.23 / +0.18 |
| P01-BREAKOUT-V2-FDISP-FNOTEXT | 30m | BACKTESTING | 134 (77) | false_breakout, stop_too_tight | false_breakout 87%, stop_too_tight 26% | +0.56R | -0.33R | +0.43 / +0.28 |
| TRD-H4-BREAKOUT-FDISP | 30m | BACKTESTING | 417 (239) | late_entry, false_breakout | overextended_entry 85%, false_breakout 72%, late_entry 58% | +0.52R | -0.42R | +0.31 / +0.23 |
| TRD-H4-BREAKOUT-S3-FDISP | 30m | BACKTESTING | 432 (246) | late_entry, false_breakout | overextended_entry 83%, false_breakout 72%, late_entry 56% | +0.50R | -0.42R | +0.30 / +0.23 |
| P01-BREAKOUT-V4-S1 | 4h | BACKTESTING | 1373 (821) | false_breakout, regime_mismatch, stop_too_tight | regime_mismatch 49%, false_breakout 42%, stop_too_tight 36% | +0.49R | -0.43R | +0.28 / +0.22 |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT | 30m | BACKTESTING | 185 (109) | false_breakout | false_breakout 86% | +0.56R | -0.34R | +0.35 / +0.21 |
| TRD-H4-BREAKOUT-FDISP-S2 | 1h | BACKTESTING | 800 (467) | false_breakout | false_breakout 53% | +0.50R | -0.46R | +0.26 / +0.21 |
| TRD-H4-BREAKOUT-FDISP-S2 | 30m | BACKTESTING | 566 (330) | false_breakout | false_breakout 48%, late_entry 43% | +0.45R | -0.43R | +0.28 / +0.20 |
| P01-BREAKOUT-V1 | 4h | BACKTESTING | 1155 (697) | htf_conflict, false_breakout, trend_reversal | false_breakout 62%, no_displacement 32% | +0.51R | -0.41R | +0.25 / +0.19 |
| P01-BREAKOUT-V4 | 4h | BACKTESTING | 978 (591) | htf_conflict, false_breakout, regime_mismatch, stop_too_tight | false_breakout 64%, regime_mismatch 39%, stop_too_tight 38% | +0.52R | -0.42R | +0.25 / +0.19 |
| TRD-H4-BREAKOUT-S3-FDISP-S2 | 1h | BACKTESTING | 917 (537) | false_breakout | false_breakout 49% | +0.50R | -0.42R | +0.24 / +0.19 |
| TRD-H4-BREAKOUT-S3-FDISP-S2 | 30m | BACKTESTING | 649 (380) | false_breakout | false_breakout 44%, late_entry 43% | +0.41R | -0.45R | +0.24 / +0.17 |
| TRD-H4-PULLBACK-S2 | 1h | BACKTESTING | 1625 (944) | none | - | +0.52R | -0.41R | +0.22 / +0.17 |
| TRD-H4-BREAKOUT-FDISP | 1h | BACKTESTING | 659 (396) | false_breakout | false_breakout 62% | +0.54R | -0.50R | +0.21 / +0.16 |
| P02-EMA-PULLBACK-V4-S6-S6 | 4h | BACKTESTING | 409 (261) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 78%, indicator_lag 33%, stop_too_tight 28% | +0.48R | -0.49R | +0.24 / +0.15 |
| P01-BREAKOUT-V2-FDISP-FRETEST | 30m | BACKTESTING | 871 (535) | false_breakout, trend_reversal | false_breakout 64% | +0.61R | -0.29R | +0.22 / +0.15 |
| P03-FIB-PULLBACK-V4-S2-S1 | 4h | BACKTESTING | 1305 (807) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 45%, indicator_lag 30%, stop_too_tight 28% | +0.46R | -0.42R | +0.23 / +0.15 |
| TRD-H4-BREAKOUT-S3-FDISP | 1h | BACKTESTING | 699 (424) | false_breakout | false_breakout 63% | +0.54R | -0.48R | +0.20 / +0.14 |
| P07-SQUEEZE-RETEST-V4-S2 | 4h | BACKTESTING | 1906 (1192) | regime_mismatch, stop_too_tight | regime_mismatch 54%, stop_too_tight 39% | +0.49R | -0.46R | +0.23 / +0.14 |
| TRD-H4-BREAKOUT-S2 | 1h | BACKTESTING | 1381 (826) | false_breakout, trend_reversal | false_breakout 36% | +0.47R | -0.40R | +0.19 / +0.14 |
| P02-EMA-PULLBACK-V4-S6 | 4h | BACKTESTING | 371 (239) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 77%, indicator_lag 33%, stop_too_tight 28% | +0.45R | -0.50R | +0.23 / +0.14 |
| TRD-H4-PULLBACK-S2 | 30m | BACKTESTING | 1570 (933) | none | - | +0.54R | -0.39R | +0.21 / +0.13 |
| TRD-H4-BREAKOUT | 1h | BACKTESTING | 852 (521) | false_breakout | false_breakout 66% | +0.54R | -0.44R | +0.19 / +0.13 |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 | 4h | BACKTESTING | 461 (297) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 78%, indicator_lag 33%, stop_too_tight 28% | +0.45R | -0.50R | +0.21 / +0.13 |
| donchian_breakout-VEXIT-FDISP-FRETEST | 1h | BACKTESTING | 1557 (971) | false_breakout, regime_mismatch | false_breakout 55%, regime_mismatch 30% | +0.68R | -0.37R | +0.18 / +0.13 |
| P03-FIB-PULLBACK-V4-S2 | 4h | BACKTESTING | 596 (378) | regime_mismatch, indicator_lag | regime_mismatch 66%, indicator_lag 31% | +0.48R | -0.38R | +0.20 / +0.12 |
| TRD-H4-BREAKOUT-S3-S2 | 1h | BACKTESTING | 1843 (1107) | no_displacement | - | +0.48R | -0.40R | +0.17 / +0.12 |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST | 30m | BACKTESTING | 874 (544) | false_breakout, trend_reversal | false_breakout 62% | +0.63R | -0.34R | +0.19 / +0.12 |
| TRD-H4-BREAKOUT | 30m | BACKTESTING | 596 (357) | no_displacement, false_breakout | false_breakout 75%, no_displacement 48% | +0.49R | -0.43R | +0.20 / +0.12 |
| P01-BREAKOUT-V2-FDISP-FRETEST | 1h | BACKTESTING | 1361 (854) | htf_conflict, false_breakout | false_breakout 57% | +0.68R | -0.36R | +0.17 / +0.12 |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST | 1h | BACKTESTING | 1246 (786) | false_breakout, regime_mismatch | false_breakout 53%, regime_mismatch 33% | +0.66R | -0.37R | +0.17 / +0.11 |
| P02-EMA-PULLBACK-V4-S6-FHTF-S2 | 4h | BACKTESTING | 1768 (1133) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 52%, stop_too_tight 31%, indicator_lag 31% | +0.51R | -0.47R | +0.19 / +0.11 |
| P12-LEADER-V1 | 4h | BACKTESTING | 578 (327) | indicator_lag | indicator_lag 35% | +0.40R | -0.40R | +0.16 / +0.10 |
| P01-BREAKOUT-V5-FDISP-FRETEST | 1h | BACKTESTING | 2760 (1759) | htf_conflict, false_breakout, regime_mismatch | false_breakout 54% | +0.66R | -0.36R | +0.16 / +0.10 |
| R4-HLHB | 1h | BACKTESTING | 260 (152) | indicator_lag | low_relative_volume 36%, indicator_lag 36% | +0.38R | -0.40R | +0.21 / +0.10 |
| P05-RANGE-REVERSAL-V4-S1 | 4h | BACKTESTING | 430 (269) | stop_too_tight | stop_too_tight 29% | +0.47R | -0.42R | +0.19 / +0.10 |
| donchian_breakout-VEXIT-FDISP-FRETEST | 30m | BACKTESTING | 1059 (673) | false_breakout, trend_reversal | false_breakout 62% | +0.63R | -0.32R | +0.18 / +0.10 |
| P01-BREAKOUT-V2-FDISP-FRETEST | 15m | BACKTESTING | 1310 (822) | false_breakout | false_breakout 65% | +0.64R | -0.33R | +0.19 / +0.09 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 | 1h | BACKTESTING | 2035 (1306) | no_displacement, false_breakout, regime_mismatch | false_breakout 64%, regime_mismatch 41% | +0.63R | -0.35R | +0.14 / +0.09 |
| P01-BREAKOUT-V2-FRETEST | 1h | BACKTESTING | 1836 (1184) | no_displacement, false_breakout | false_breakout 62%, no_displacement 34% | +0.67R | -0.35R | +0.14 / +0.08 |
| TRD-H4-BREAKOUT-S3-FDISP-S2 | 15m | BACKTESTING | 1054 (635) | false_breakout | false_breakout 44% | +0.42R | -0.44R | +0.19 / +0.08 |
| P01-BREAKOUT-V5-FRETEST | 1h | BACKTESTING | 3754 (2428) | no_displacement, false_breakout, regime_mismatch | false_breakout 59%, regime_mismatch 39% | +0.66R | -0.34R | +0.14 / +0.08 |
| donchian_breakout-VEXIT-S4-FRETEST | 1h | BACKTESTING | 1673 (1084) | no_displacement, false_breakout, regime_mismatch | false_breakout 60%, regime_mismatch 38%, no_displacement 33% | +0.64R | -0.36R | +0.13 / +0.08 |
| P01-BREAKOUT-V2-FRETEST | 15m | BACKTESTING | 1873 (1186) | false_breakout | false_breakout 68% | +0.61R | -0.34R | +0.19 / +0.08 |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 | 4h | BACKTESTING | 1982 (1288) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 56%, indicator_lag 31%, stop_too_tight 31% | +0.50R | -0.48R | +0.16 / +0.08 |
| P02-EMA-PULLBACK-V4 | 4h | BACKTESTING | 323 (210) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 84%, indicator_lag 37%, stop_too_tight 28% | +0.42R | -0.50R | +0.16 / +0.08 |
| P07-SQUEEZE-RETEST-V4 | 4h | BACKTESTING | 734 (478) | false_breakout, stop_too_tight | false_breakout 53%, stop_too_tight 41% | +0.49R | -0.47R | +0.15 / +0.07 |
| P01-BREAKOUT-V2-FRETEST | 30m | BACKTESTING | 1204 (770) | no_displacement, false_breakout, trend_reversal, regime_mismatch | false_breakout 68%, no_displacement 37% | +0.60R | -0.30R | +0.15 / +0.07 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 | 30m | BACKTESTING | 1737 (1123) | no_displacement, false_breakout, trend_reversal, regime_mismatch | false_breakout 67%, no_displacement 56% | +0.61R | -0.35R | +0.15 / +0.07 |
| P07-SQUEEZE-RETEST-V3 | 4h | BACKTESTING | 256 (163) | false_breakout | no_displacement 61%, false_breakout 57% | +0.42R | -0.33R | +0.14 / +0.07 |
| TRD-H4-BREAKOUT-S2 | 30m | BACKTESTING | 1198 (730) | false_breakout | - | +0.41R | -0.39R | +0.15 / +0.07 |
| donchian_breakout-VEXIT-FRETEST | 1h | BACKTESTING | 2106 (1367) | no_displacement, false_breakout, regime_mismatch | false_breakout 61%, regime_mismatch 35%, no_displacement 34% | +0.66R | -0.36R | +0.13 / +0.07 |
| TRD-H4-PULLBACK-S2 | 15m | BACKTESTING | 2686 (1603) | none | - | +0.54R | -0.42R | +0.17 / +0.07 |
| P05-RANGE-REVERSAL-V4 | 4h | BACKTESTING | 371 (237) | stop_too_tight | stop_too_tight 30% | +0.49R | -0.43R | +0.17 / +0.07 |
| TRD-H4-BREAKOUT-FDISP-S2 | 15m | BACKTESTING | 990 (606) | false_breakout | false_breakout 48% | +0.43R | -0.45R | +0.17 / +0.06 |
| TRD-H4-PULLBACK-S4 | 1h | BACKTESTING | 951 (568) | none | - | +0.46R | -0.40R | +0.12 / +0.06 |
| P01-BREAKOUT-V2-FDISP | 30m | BACKTESTING | 943 (596) | false_breakout | false_breakout 69% | +0.52R | -0.41R | +0.18 / +0.05 |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4 | 4h | BACKTESTING | 373 (250) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 79%, indicator_lag 34%, stop_too_tight 28% | +0.43R | -0.50R | +0.13 / +0.05 |
| donchian_breakout-VEXIT-S4-FDISP | 30m | BACKTESTING | 956 (606) | false_breakout | false_breakout 66% | +0.50R | -0.41R | +0.17 / +0.05 |
| TRD-H4-BREAKOUT-S3-FDISP | 15m | BACKTESTING | 754 (466) | false_breakout | false_breakout 72% | +0.43R | -0.48R | +0.15 / +0.05 |
| P01-BREAKOUT-V2-FDISP-S1 | 30m | BACKTESTING | 1365 (879) | false_breakout | false_breakout 48% | +0.52R | -0.41R | +0.18 / +0.05 |
| TRD-H4-BREAKOUT-S3-S2 | 30m | BACKTESTING | 2013 (1231) | range_market | - | +0.44R | -0.40R | +0.12 / +0.05 |
| P01-BREAKOUT-V2-FDISP-S1 | 1h | BACKTESTING | 2000 (1310) | false_breakout | false_breakout 46% | +0.52R | -0.37R | +0.13 / +0.05 |
| donchian_breakout-VEXIT-S4-FRETEST | 30m | BACKTESTING | 1213 (792) | no_displacement, false_breakout, trend_reversal | false_breakout 66%, no_displacement 36% | +0.62R | -0.34R | +0.12 / +0.04 |
| donchian_breakout-VEXIT-FDISP-S2 | 1h | BACKTESTING | 2283 (1489) | false_breakout | false_breakout 45% | +0.51R | -0.39R | +0.13 / +0.04 |
| P03-FIB-PULLBACK-V4 | 4h | BACKTESTING | 259 (174) | late_entry, stop_too_tight, indicator_lag | regime_mismatch 58%, stop_too_tight 33%, indicator_lag 28% | +0.48R | -0.44R | +0.13 / +0.04 |
| TRD-H4-BREAKOUT-FDISP | 15m | BACKTESTING | 733 (457) | false_breakout | false_breakout 70% | +0.43R | -0.48R | +0.14 / +0.04 |
| donchian_breakout-VEXIT-FRETEST | 30m | BACKTESTING | 1455 (953) | no_displacement, false_breakout, trend_reversal, regime_mismatch | false_breakout 66%, no_displacement 36% | +0.61R | -0.33R | +0.12 / +0.04 |
| P07-SQUEEZE-RETEST-V1 | 4h | BACKTESTING | 807 (521) | false_breakout, trend_reversal | false_breakout 52% | +0.45R | -0.41R | +0.11 / +0.04 |
| TRD-H4-PULLBACK-S4 | 15m | BACKTESTING | 2055 (1237) | none | - | +0.51R | -0.40R | +0.14 / +0.03 |
| TRD-H4-BREAKOUT-noT4 | 1h | BACKTESTING | 2719 (1717) | false_breakout | false_breakout 65% | +0.51R | -0.44R | +0.10 / +0.03 |
| TRD-H4-PULLBACK | 1h | BACKTESTING | 822 (511) | low_relative_volume, indicator_lag | low_relative_volume 56%, indicator_lag 25% | +0.45R | -0.41R | +0.09 / +0.03 |
| TRD-H4-BREAKOUT-S2 | 15m | BACKTESTING | 2141 (1292) | none | - | +0.45R | -0.43R | +0.14 / +0.03 |
| TRD-H4-BREAKOUT-S3 | 30m | BACKTESTING | 859 (543) | no_displacement, false_breakout | false_breakout 78%, no_displacement 67% | +0.44R | -0.43R | +0.10 / +0.03 |
| P01-BREAKOUT-V5-FDISP-FRETEST | 30m | BACKTESTING | 1908 (1248) | false_breakout | false_breakout 60% | +0.63R | -0.34R | +0.12 / +0.03 |
| TRD-H4-PULLBACK | 15m | BACKTESTING | 1975 (1206) | none | - | +0.50R | -0.40R | +0.13 / +0.02 |
| TRD-H4-PULLBACK-S4 | 30m | BACKTESTING | 1151 (719) | none | - | +0.49R | -0.41R | +0.10 / +0.02 |
| P01-BREAKOUT-V5-FRETEST | 15m | BACKTESTING | 4082 (2667) | false_breakout | false_breakout 66% | +0.63R | -0.32R | +0.14 / +0.02 |
| P02-EMA-PULLBACK-V4-S6-FHTF | 4h | BACKTESTING | 296 (202) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 80%, indicator_lag 33%, stop_too_tight 29% | +0.45R | -0.50R | +0.10 / +0.02 |
| donchian_breakout-VEXIT-FDISP | 1h | BACKTESTING | 1721 (1140) | false_breakout | false_breakout 58% | +0.53R | -0.40R | +0.10 / +0.01 |
| P01-BREAKOUT-V5-FDISP-FRETEST | 15m | BACKTESTING | 2892 (1884) | false_breakout | false_breakout 62% | +0.64R | -0.33R | +0.14 / +0.01 |
| donchian_breakout-VEXIT-FDISP | 30m | BACKTESTING | 1143 (741) | false_breakout | false_breakout 66% | +0.51R | -0.41R | +0.15 / +0.01 |
| P01-BREAKOUT-V2-FDISP | 1h | BACKTESTING | 1502 (1001) | false_breakout | false_breakout 59% | +0.53R | -0.38R | +0.10 / +0.01 |
| bb_squeeze_breakout | 1h | BACKTESTING | 656 (311) | false_breakout, regime_mismatch, stop_too_tight | false_breakout 64%, no_displacement 50%, stop_too_tight 39%, regime_mismatch 34% | +0.35R | -0.47R | +0.16 / +0.01 |
| P01-BREAKOUT-V5-FRETEST | 30m | BACKTESTING | 2622 (1731) | no_displacement, false_breakout, trend_reversal | false_breakout 64% | +0.61R | -0.32R | +0.10 / +0.00 |
| TRD-H4-BREAKOUT | 15m | BACKTESTING | 1049 (669) | false_breakout | false_breakout 75% | +0.43R | -0.47R | +0.11 / +0.00 |
| PB-B-APLUS | 15m | BACKTESTING | 77 (46) | stop_too_tight | stop_too_tight 39% | +0.30R | -0.34R | -0.07 / -0.24 |
| PB-B-SWEEP-noCVD | 5m | BACKTESTING | 37 (21) | none | wrong_session 62%, regime_mismatch 57%, low_relative_volume 33% | +0.27R | -0.44R | +0.29 / -0.25 |
| PB-A-GRADED | 5m | BACKTESTING | 68 (41) | stop_too_tight | stop_too_tight 39% | +0.45R | -0.23R | -0.12 / -0.29 |
| PB-A-APLUS | 5m | BACKTESTING | 54 (35) | stop_too_tight, indicator_lag | stop_too_tight 43%, indicator_lag 29% | +0.44R | -0.24R | -0.18 / -0.35 |
| P04-MACD-SUPERTREND-V3 | 4h | FAILED | 156 (94) | false_breakout, indicator_lag, structural_change | regime_mismatch 50%, false_breakout 48%, indicator_lag 30% | +0.37R | -0.33R | +0.29 / +0.23 |
| P04-MACD-SUPERTREND-V4 | 4h | FAILED | 384 (239) | false_breakout, regime_mismatch, stop_too_tight, indicator_lag, structural_change | regime_mismatch 50%, overextended_entry 47%, false_breakout 46%, stop_too_tight 38% | +0.42R | -0.38R | +0.21 / +0.14 |
| P04-MACD-SUPERTREND-V1 | 4h | FAILED | 395 (251) | overextended_entry, false_breakout, indicator_lag, structural_change | regime_mismatch 50%, overextended_entry 48%, false_breakout 47%, indicator_lag 30% | +0.43R | -0.37R | +0.19 / +0.13 |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT | 4h | FAILED | 39 (23) | structural_change | false_breakout 78% | +0.44R | -0.26R | +0.17 / +0.11 |
| P02-EMA-PULLBACK-V4-S2 | 4h | FAILED | 1184 (753) | regime_mismatch, stop_too_tight, indicator_lag, structural_change | regime_mismatch 73%, indicator_lag 33%, stop_too_tight 29% | +0.45R | -0.45R | +0.19 / +0.10 |
| bb_squeeze_breakout | 4h | FAILED | 220 (106) | false_breakout, stop_too_tight, structural_change | false_breakout 59%, range_market 46%, stop_too_tight 43%, regime_mismatch 31% | +0.32R | -0.36R | +0.12 / +0.04 |
| S5-SWEEP-MSS-FVG-noSMC | 15m | FAILED | 31 (17) | structural_change | - | +0.42R | -0.46R | +0.21 / +0.01 |
| P07-SQUEEZE-RETEST-V2 | 1h | FAILED | 1067 (699) | false_breakout, regime_mismatch, structural_change | no_displacement 64%, false_breakout 53% | +0.47R | -0.47R | +0.13 / +0.01 |
| donchian_breakout-VEXIT-S4-FDISP | 1h | FAILED | 1376 (919) | false_breakout | false_breakout 57% | +0.54R | -0.40R | +0.08 / -0.00 |
| TRD-H4-BREAKOUT-S3 | 15m | FAILED | 1509 (973) | false_breakout | false_breakout 78% | +0.45R | -0.49R | +0.10 / -0.01 |
| TRD-H4-PULLBACK-S2 | 5m | FAILED | 2805 (1724) | none | - | +0.54R | -0.44R | +0.14 / -0.01 |
| P01-BREAKOUT-V5-FDISP | 1h | FAILED | 3036 (2019) | false_breakout | false_breakout 56% | +0.52R | -0.42R | +0.09 / -0.01 |
| P01-BREAKOUT-V2 | 1h | FAILED | 2022 (1362) | false_breakout | false_breakout 64% | +0.53R | -0.38R | +0.08 / -0.01 |
| donchian_breakout-VEXIT-FDISP-S2 | 30m | FAILED | 1653 (1090) | false_breakout | false_breakout 46% | +0.50R | -0.41R | +0.13 / -0.01 |
| P12-LEADER-C | 4h | FAILED | 2838 (1663) | trend_reversal, indicator_lag, structural_change | indicator_lag 38% | +0.36R | -0.37R | +0.06 / -0.01 |
| donchian_breakout-VEXIT-S4 | 30m | FAILED | 1334 (870) | no_displacement, false_breakout | false_breakout 70%, no_displacement 39% | +0.48R | -0.39R | +0.11 / -0.01 |
| TRD-H4-BREAKOUT-S3-S2 | 15m | FAILED | 3503 (2131) | trend_reversal | - | +0.45R | -0.42R | +0.09 / -0.01 |
| donchian_breakout-VEXIT-S4 | 1h | FAILED | 1846 (1245) | false_breakout, regime_mismatch | false_breakout 62%, regime_mismatch 31% | +0.51R | -0.39R | +0.07 / -0.01 |
| TRD-H4-PULLBACK-noT4 | 1h | FAILED | 3787 (2366) | structural_change | - | +0.50R | -0.42R | +0.05 / -0.02 |
| donchian_breakout-VEXIT-S4 | 1h | FAILED | 2634 (1774) | false_breakout, regime_mismatch | false_breakout 64%, regime_mismatch 32% | +0.51R | -0.40R | +0.08 / -0.02 |
| donchian_breakout-VEXIT | 1h | FAILED | 2316 (1563) | false_breakout | false_breakout 63% | +0.52R | -0.39R | +0.07 / -0.02 |
| TRD-H4-PULLBACK-S4 | 5m | FAILED | 2260 (1396) | none | - | +0.54R | -0.41R | +0.13 / -0.02 |
| P01-BREAKOUT-V5 | 1h | FAILED | 4117 (2761) | false_breakout | false_breakout 61% | +0.51R | -0.40R | +0.08 / -0.02 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT | 15m | FAILED | 237 (151) | false_breakout | false_breakout 82%, range_market 61%, wrong_session 59% | +0.43R | -0.44R | +0.10 / -0.02 |
| macd_trend_cross | 1h | FAILED | 146 (71) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 90%, indicator_lag 45%, stop_too_tight 34% | +0.28R | -0.40R | +0.12 / -0.02 |
| P04-MACD-SUPERTREND-V2 | 1h | FAILED | 1224 (810) | false_breakout, regime_mismatch, indicator_lag | regime_mismatch 51%, false_breakout 42%, indicator_lag 34% | +0.46R | -0.39R | +0.08 / -0.02 |
| P08-SESSION-BREAKOUT-V3 | 1h | FAILED | 434 (278) | overextended_entry, false_breakout | false_breakout 60%, overextended_entry 59% | +0.45R | -0.48R | +0.10 / -0.02 |
| TRD-H4-PULLBACK | 30m | FAILED | 1062 (675) | none | - | +0.48R | -0.42R | +0.06 / -0.03 |
| TRD-H4-BREAKOUT-noT4 | 30m | FAILED | 2035 (1303) | false_breakout | false_breakout 70% | +0.49R | -0.44R | +0.06 / -0.03 |
| P04-MACD-SUPERTREND-V2 | 30m | FAILED | 1468 (954) | no_displacement, false_breakout, regime_mismatch, indicator_lag | no_displacement 74%, false_breakout 35%, indicator_lag 34%, regime_mismatch 30% | +0.48R | -0.45R | +0.12 / -0.03 |
| donchian_breakout | 1h | FAILED | 2382 (1225) | no_displacement, false_breakout, regime_mismatch, stop_too_tight | false_breakout 66%, no_displacement 36%, stop_too_tight 32%, regime_mismatch 26% | +0.37R | -0.40R | +0.06 / -0.03 |
| P03-FIB-PULLBACK-V1 | 4h | FAILED | 262 (167) | htf_conflict, indicator_lag | indicator_lag 30% | +0.43R | -0.45R | +0.06 / -0.03 |
| P01-BREAKOUT-V2-FDISP | 15m | FAILED | 1419 (924) | false_breakout | false_breakout 67% | +0.49R | -0.43R | +0.15 / -0.03 |
| TRD-H4-PULLBACK | 5m | FAILED | 2163 (1347) | none | - | +0.53R | -0.43R | +0.11 / -0.03 |
| R4-AOMACD | 1h | FAILED | 557 (350) | regime_mismatch, indicator_lag | regime_mismatch 81%, indicator_lag 33% | +0.47R | -0.46R | +0.11 / -0.04 |
| P12-LEADER-V3 | 1h | FAILED | 842 (549) | trend_reversal, indicator_lag | false_breakout 32%, indicator_lag 32% | +0.50R | -0.46R | +0.06 / -0.04 |
| donchian_breakout-VEXIT | 30m | FAILED | 1585 (1048) | no_displacement, false_breakout | false_breakout 70%, no_displacement 38% | +0.48R | -0.42R | +0.10 / -0.04 |
| donchian_breakout-VEXIT-S4 | 30m | FAILED | 1878 (1236) | false_breakout | false_breakout 70% | +0.47R | -0.41R | +0.11 / -0.04 |
| P02-EMA-PULLBACK-V1 | 4h | FAILED | 325 (224) | regime_mismatch, indicator_lag, structural_change | regime_mismatch 85%, indicator_lag 39% | +0.41R | -0.41R | +0.04 / -0.04 |
| TRD-H4-BREAKOUT-S3-S2 | 5m | FAILED | 3708 (2293) | overextended_entry, late_entry | - | +0.48R | -0.42R | +0.10 / -0.04 |
| P01-BREAKOUT-V2 | 15m | FAILED | 2053 (1357) | false_breakout | false_breakout 70% | +0.46R | -0.41R | +0.14 / -0.04 |
| donchian_breakout | 30m | FAILED | 1648 (838) | no_displacement, false_breakout, stop_too_tight | false_breakout 74%, stop_too_tight 33% | +0.29R | -0.40R | +0.09 / -0.05 |
| TRD-H4-BREAKOUT-S3 | 5m | FAILED | 1612 (1015) | false_breakout | false_breakout 79% | +0.44R | -0.43R | +0.10 / -0.05 |
| P07-SQUEEZE-RETEST-V5 | 1h | FAILED | 2547 (1720) | low_relative_volume, no_displacement, false_breakout, regime_mismatch | no_displacement 66%, false_breakout 52% | +0.48R | -0.46R | +0.09 / -0.05 |
| P04-MACD-SUPERTREND-V2 | 15m | FAILED | 2335 (1519) | indicator_lag | indicator_lag 35% | +0.45R | -0.44R | +0.16 / -0.05 |
| P01-BREAKOUT-V5-FDISP | 30m | FAILED | 2076 (1390) | htf_conflict, false_breakout | false_breakout 65% | +0.49R | -0.40R | +0.09 / -0.06 |
| TRD-H4-BREAKOUT-S3-FDISP-S2 | 5m | FAILED | 1427 (908) | late_entry, false_breakout | overextended_entry 45%, false_breakout 44%, late_entry 33% | +0.48R | -0.46R | +0.09 / -0.06 |
| P08-SESSION-BREAKOUT-V1 | 1h | FAILED | 1233 (794) | false_breakout | false_breakout 60%, overextended_entry 59% | +0.48R | -0.45R | +0.07 / -0.06 |
| P05-RANGE-REVERSAL-V3 | 4h | FAILED | 78 (36) | regime_mismatch | regime_mismatch 58%, htf_conflict 39% | +0.34R | -0.48R | +0.01 / -0.06 |
| P08-SESSION-BREAKOUT-V4 | 1h | FAILED | 1187 (789) | false_breakout | false_breakout 60% | +0.50R | -0.49R | +0.06 / -0.07 |
| P09-SWEEP-MSS-V2 | 30m | FAILED | 30 (19) | none | stop_too_wide 58%, range_market 37% | +0.56R | -0.32R | +0.06 / -0.07 |
| P01-BREAKOUT-V5 | 30m | FAILED | 2880 (1925) | false_breakout | false_breakout 69% | +0.47R | -0.40R | +0.08 / -0.07 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT | 15m | FAILED | 218 (143) | false_breakout | false_breakout 80%, range_market 62%, wrong_session 58% | +0.43R | -0.44R | +0.05 / -0.07 |
| TRD-H4-PULLBACK-noT4 | 15m | FAILED | 7371 (4674) | none | - | +0.50R | -0.40R | +0.05 / -0.07 |
| TRD-H4-BREAKOUT-noT4 | 15m | FAILED | 3505 (2296) | false_breakout | false_breakout 74% | +0.45R | -0.45R | +0.04 / -0.07 |
| trend_pullback | 4h | FAILED | 959 (501) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 81%, indicator_lag 39%, stop_too_tight 26% | +0.36R | -0.43R | +0.00 / -0.07 |
| supertrend_flip | 4h | FAILED | 70 (38) | indicator_lag, structural_change | regime_mismatch 63%, indicator_lag 40% | +0.39R | -0.43R | -0.01 / -0.08 |
| TRD-H4-BREAKOUT-S2 | 5m | FAILED | 2926 (1854) | overextended_entry, false_breakout | - | +0.48R | -0.43R | +0.07 / -0.08 |
| TRD-H4-BREAKOUT | 5m | FAILED | 1380 (875) | false_breakout | false_breakout 74% | +0.43R | -0.43R | +0.07 / -0.08 |
| P03-FIB-PULLBACK-V3 | 4h | FAILED | 90 (60) | indicator_lag | indicator_lag 32% | +0.49R | -0.42R | -0.01 / -0.08 |
| TRD-H4-PULLBACK-noT4 | 30m | FAILED | 4284 (2786) | none | - | +0.51R | -0.40R | +0.01 / -0.08 |
| P03-FIB-PULLBACK-V5-S2 | 1h | FAILED | 6660 (4291) | regime_mismatch, indicator_lag | regime_mismatch 74%, indicator_lag 35% | +0.43R | -0.43R | +0.06 / -0.08 |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT | 1h | FAILED | 173 (118) | regime_mismatch | false_breakout 72%, regime_mismatch 58%, range_market 46% | +0.62R | -0.36R | +0.02 / -0.08 |
| P03-FIB-PULLBACK-V2 | 1h | FAILED | 2446 (1593) | regime_mismatch, indicator_lag | regime_mismatch 66%, indicator_lag 36% | +0.42R | -0.45R | +0.06 / -0.08 |
| P01-BREAKOUT-V2-FDISP-S1 | 15m | FAILED | 2092 (1395) | false_breakout | false_breakout 44% | +0.45R | -0.42R | +0.10 / -0.08 |
| P11-MOMENTUM-V3-FDISP | 1h | FAILED | 1562 (1028) | false_breakout, trend_reversal, indicator_lag | false_breakout 64%, indicator_lag 31% | +0.49R | -0.42R | +0.07 / -0.09 |
| S8-PDH-PDL-SWEEP | 1h | FAILED | 239 (157) | stop_too_tight, sweep_continued, structural_change | sweep_continued 96%, range_market 57%, stop_too_tight 32% | +0.54R | -0.41R | +0.12 / -0.09 |
| P11-MOMENTUM-V3-FRETEST | 1h | FAILED | 1999 (1344) | no_displacement, wrong_session, false_breakout | false_breakout 69%, no_displacement 44% | +0.66R | -0.36R | +0.01 / -0.09 |
| P02-EMA-PULLBACK-V2 | 1h | FAILED | 2514 (1728) | low_relative_volume, regime_mismatch, indicator_lag | regime_mismatch 82%, low_relative_volume 52%, indicator_lag 37% | +0.40R | -0.42R | +0.04 / -0.09 |
| P11-MOMENTUM-V1-FRETEST-FDISP | 30m | FAILED | 2002 (1316) | false_breakout, trend_reversal | false_breakout 74% | +0.68R | -0.40R | +0.05 / -0.09 |
| P08-SESSION-BREAKOUT-V2 | 30m | FAILED | 721 (458) | late_entry, false_breakout | false_breakout 61%, late_entry 29% | +0.43R | -0.44R | +0.10 / -0.09 |
| S8-PDH-PDL-SWEEP-noSMC | 1h | FAILED | 625 (417) | range_market, stop_too_tight | range_market 47%, stop_too_tight 36% | +0.59R | -0.51R | +0.13 / -0.10 |
| P04-MACD-SUPERTREND-V5 | 30m | FAILED | 3386 (2259) | false_breakout, regime_mismatch, indicator_lag | false_breakout 34%, regime_mismatch 33%, indicator_lag 33% | +0.48R | -0.42R | +0.07 / -0.10 |
| TRD-H4-PULLBACK-noT4 | 5m | FAILED | 6123 (3881) | overextended_entry | - | +0.51R | -0.42R | +0.06 / -0.10 |
| rsi2_dip_buy | 4h | FAILED | 1446 (620) | trend_reversal, regime_mismatch, volatility_spike | regime_mismatch 46% | +0.16R | -0.21R | -0.04 / -0.10 |
| P01-BREAKOUT-V2-FDISP-FNOTEXT | 15m | FAILED | 228 (154) | false_breakout | false_breakout 80% | +0.48R | -0.39R | +0.10 / -0.10 |
| TRD-H4-BREAKOUT-FDISP-S2 | 5m | FAILED | 1330 (857) | late_entry, false_breakout | false_breakout 46%, late_entry 35% | +0.46R | -0.48R | +0.05 / -0.10 |
| P11-MOMENTUM-V1-FRETEST | 30m | FAILED | 3521 (2324) | false_breakout | false_breakout 74% | +0.67R | -0.39R | +0.05 / -0.10 |
| P04-MACD-SUPERTREND-V5 | 1h | FAILED | 2440 (1667) | false_breakout, regime_mismatch, indicator_lag | regime_mismatch 57%, false_breakout 40%, indicator_lag 35% | +0.46R | -0.42R | +0.01 / -0.10 |
| P01-BREAKOUT-V2-FDISP-FNOTEXT | 1h | FAILED | 114 (78) | false_breakout | false_breakout 74% | +0.72R | -0.23R | -0.00 / -0.11 |
| S6-OB-FVG-noSMC | 15m | FAILED | 95 (62) | none | stop_too_wide 89%, range_market 52% | +0.35R | -0.26R | +0.05 / -0.11 |
| P07-SQUEEZE-RETEST-V2 | 30m | FAILED | 874 (590) | htf_conflict, false_breakout | false_breakout 52% | +0.44R | -0.37R | +0.08 / -0.11 |
| P02-EMA-PULLBACK-V5 | 1h | FAILED | 5273 (3679) | low_relative_volume, regime_mismatch, indicator_lag | regime_mismatch 84%, indicator_lag 38% | +0.39R | -0.41R | +0.04 / -0.11 |
| rsi2_dip_buy | 1h | FAILED | 5353 (2395) | trend_reversal, regime_mismatch, volatility_spike | regime_mismatch 42% | +0.15R | -0.21R | -0.00 / -0.12 |
| trend_pullback | 1h | FAILED | 4898 (2600) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 76%, indicator_lag 44%, stop_too_tight 28% | +0.30R | -0.43R | +0.02 / -0.12 |
| P01-BREAKOUT-V5 | 15m | FAILED | 4472 (3045) | false_breakout | false_breakout 69% | +0.44R | -0.42R | +0.09 / -0.12 |
| P05-RANGE-REVERSAL-V1 | 4h | FAILED | 395 (201) | regime_mismatch | regime_mismatch 43% | +0.32R | -0.40R | -0.04 / -0.12 |
| P04-MACD-SUPERTREND-V5 | 15m | FAILED | 5097 (3399) | range_market, false_breakout, indicator_lag | indicator_lag 36% | +0.45R | -0.45R | +0.11 / -0.12 |
| TRD-H4-BREAKOUT-noT4 | 5m | FAILED | 3744 (2427) | false_breakout | false_breakout 72% | +0.48R | -0.44R | +0.04 / -0.12 |
| bb_squeeze_breakout | 30m | FAILED | 693 (350) | false_breakout, stop_too_tight | false_breakout 61%, stop_too_tight 36% | +0.28R | -0.46R | +0.11 / -0.12 |
| P01-BREAKOUT-V5-FDISP | 15m | FAILED | 3124 (2119) | false_breakout | false_breakout 66% | +0.44R | -0.43R | +0.08 / -0.12 |
| P03-FIB-PULLBACK-V2 | 30m | FAILED | 2829 (1834) | regime_mismatch, indicator_lag | indicator_lag 37% | +0.41R | -0.45R | +0.10 / -0.12 |
| liquidity_sweep_reversal | 1h | FAILED | 248 (128) | stop_too_tight | stop_too_tight 50% | +0.27R | -0.49R | +0.03 / -0.14 |
| PB-B-SWEEP-LIMIT | 5m | FAILED | 201 (122) | none | - | +0.24R | -0.19R | +0.04 / -0.14 |
| R4-CLUC | 30m | FAILED | 249 (153) | none | - | +0.32R | -0.42R | -0.03 / -0.14 |
| ema_9_21_cross | 1h | FAILED | 281 (160) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 81%, wrong_session 69%, indicator_lag 48%, stop_too_tight 27% | +0.26R | -0.36R | -0.01 / -0.14 |
| P03-FIB-PULLBACK-V5-S2 | 30m | FAILED | 7445 (4824) | range_market, regime_mismatch, indicator_lag | regime_mismatch 38%, indicator_lag 38% | +0.40R | -0.44R | +0.08 / -0.14 |
| P11-MOMENTUM-V3 | 1h | FAILED | 2569 (1739) | false_breakout, indicator_lag | false_breakout 70%, indicator_lag 33% | +0.45R | -0.42R | +0.02 / -0.14 |
| P02-EMA-PULLBACK-V2 | 30m | FAILED | 2641 (1864) | range_market, low_relative_volume, indicator_lag | low_relative_volume 58%, indicator_lag 39%, range_market 38% | +0.41R | -0.41R | +0.05 / -0.14 |
| R4-CLUC | 15m | FAILED | 205 (132) | none | wrong_session 69% | +0.38R | -0.31R | -0.03 / -0.15 |
| R4-AOMACD | 30m | FAILED | 1051 (690) | indicator_lag | indicator_lag 36% | +0.42R | -0.47R | +0.05 / -0.15 |
| PB-B-APLUS | 5m | FAILED | 172 (109) | none | - | +0.23R | -0.22R | +0.02 / -0.16 |
| P07-SQUEEZE-RETEST-V5 | 30m | FAILED | 1968 (1358) | htf_conflict, false_breakout | false_breakout 51% | +0.43R | -0.39R | +0.04 / -0.16 |
| trend_pullback | 30m | FAILED | 5687 (3041) | regime_mismatch, stop_too_tight, indicator_lag | indicator_lag 46%, stop_too_tight 29% | +0.28R | -0.43R | +0.03 / -0.17 |
| TRD-H4-BREAKOUT-S3-FDISP | 5m | FAILED | 995 (659) | false_breakout | false_breakout 70% | +0.49R | -0.51R | -0.02 / -0.17 |
| P02-EMA-PULLBACK-V5 | 30m | FAILED | 5703 (4051) | range_market, low_relative_volume, indicator_lag | indicator_lag 39%, range_market 35% | +0.39R | -0.42R | +0.04 / -0.17 |
| PB-B-GRADED | 5m | FAILED | 858 (546) | wrong_session | wrong_session 55% | +0.21R | -0.22R | +0.00 / -0.17 |
| rsi2_dip_buy | 30m | FAILED | 4659 (2421) | trend_reversal, volatility_spike, fees_slippage | fees_slippage 33% | +0.16R | -0.20R | +0.01 / -0.17 |
| P08-SESSION-BREAKOUT-V5 | 30m | FAILED | 1663 (1092) | late_entry, false_breakout | false_breakout 57%, late_entry 27% | +0.42R | -0.46R | +0.04 / -0.17 |
| macd_trend_cross | 30m | FAILED | 443 (228) | stop_too_tight, indicator_lag | regime_mismatch 71%, indicator_lag 44%, stop_too_tight 37%, low_relative_volume 37% | +0.30R | -0.46R | +0.04 / -0.17 |
| P03-FIB-PULLBACK-V5 | 30m | FAILED | 6252 (4128) | range_market, regime_mismatch, indicator_lag | indicator_lag 38% | +0.40R | -0.47R | +0.08 / -0.17 |
| TRD-H4-BREAKOUT-FDISP | 5m | FAILED | 963 (641) | false_breakout | false_breakout 69% | +0.48R | -0.51R | -0.03 / -0.18 |
| ema_9_21_cross | 30m | FAILED | 565 (326) | indicator_lag | indicator_lag 47% | +0.27R | -0.38R | +0.01 / -0.18 |
| PB-B-GRADED | 15m | FAILED | 810 (493) | stop_too_tight | stop_too_tight 35% | +0.31R | -0.32R | -0.02 / -0.18 |
| P11-MOMENTUM-C | 30m | FAILED | 12023 (8100) | false_breakout, trend_reversal, indicator_lag | false_breakout 72%, indicator_lag 36% | +0.43R | -0.46R | +0.05 / -0.19 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT | 5m | FAILED | 289 (192) | none | false_breakout 79%, range_market 64% | +0.49R | -0.49R | -0.04 / -0.19 |
| supertrend_flip | 30m | FAILED | 249 (138) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 45%, stop_too_tight 38%, indicator_lag 36%, late_entry 31% | +0.42R | -0.41R | -0.04 / -0.19 |
| P08-SESSION-BREAKOUT-V2 | 15m | FAILED | 857 (570) | wrong_session, false_breakout | false_breakout 56%, wrong_session 39% | +0.41R | -0.47R | +0.07 / -0.19 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT | 5m | FAILED | 263 (176) | none | range_market 65%, wrong_session 62% | +0.48R | -0.50R | -0.04 / -0.20 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT | 1h | FAILED | 72 (51) | stop_too_tight | false_breakout 63%, regime_mismatch 51%, range_market 41%, stop_too_tight 26% | +0.75R | -0.39R | -0.14 / -0.20 |
| P06-VWAP-REVERSION-V2 | 1h | FAILED | 84 (48) | volatility_spike | trend_reversal 48%, regime_mismatch 46% | +0.22R | -0.21R | -0.06 / -0.20 |
| P02-EMA-PULLBACK-V2 | 15m | FAILED | 4943 (3569) | range_market, htf_conflict, indicator_lag | range_market 48%, indicator_lag 42% | +0.35R | -0.40R | +0.07 / -0.21 |
| P07-SQUEEZE-RETEST-V2 | 15m | FAILED | 1722 (1210) | false_breakout | false_breakout 56% | +0.44R | -0.42R | +0.07 / -0.21 |
| ema_9_21_cross | 15m | FAILED | 1541 (888) | stop_too_tight, indicator_lag | indicator_lag 49%, stop_too_tight 26% | +0.25R | -0.44R | +0.06 / -0.21 |
| P06-VWAP-REVERSION-V2 | 30m | FAILED | 955 (565) | regime_mismatch | regime_mismatch 37% | +0.31R | -0.35R | +0.01 / -0.22 |
| P11-MOMENTUM-V1 | 30m | FAILED | 4357 (2980) | false_breakout, trend_reversal, indicator_lag | false_breakout 77%, indicator_lag 37% | +0.42R | -0.47R | +0.02 / -0.22 |
| P03-FIB-PULLBACK-V2 | 15m | FAILED | 4801 (3168) | indicator_lag | indicator_lag 39% | +0.39R | -0.47R | +0.09 / -0.22 |
| supertrend_flip | 1h | FAILED | 217 (121) | regime_mismatch, stop_too_tight, indicator_lag | wrong_session 72%, regime_mismatch 71%, stop_too_tight 39%, indicator_lag 32% | +0.39R | -0.37R | -0.13 / -0.23 |
| P05-RANGE-REVERSAL-V2 | 1h | FAILED | 1454 (792) | regime_mismatch, volatility_spike | regime_mismatch 43% | +0.27R | -0.38R | -0.08 / -0.24 |
| P11-MOMENTUM-V1-FDISP | 30m | FAILED | 2443 (1687) | false_breakout, trend_reversal, indicator_lag | false_breakout 76%, indicator_lag 36% | +0.43R | -0.46R | -0.01 / -0.24 |
| trend_pullback | 15m | FAILED | 9721 (5326) | range_market, stop_too_tight, indicator_lag | indicator_lag 48%, stop_too_tight 30% | +0.27R | -0.43R | +0.06 / -0.24 |
| P03-FIB-PULLBACK-V5-S2 | 15m | FAILED | 12173 (8066) | range_market, indicator_lag | indicator_lag 40% | +0.37R | -0.45R | +0.07 / -0.24 |
| P08-SESSION-BREAKOUT-V5 | 15m | FAILED | 1930 (1301) | false_breakout | false_breakout 53% | +0.43R | -0.48R | +0.06 / -0.24 |
| rsi2_dip_buy | 15m | FAILED | 7426 (4492) | wrong_session, trend_reversal, regime_mismatch, volatility_spike, fees_slippage | fees_slippage 42% | +0.16R | -0.20R | +0.03 / -0.25 |
| P09-SWEEP-MSS-V5 | 1h | FAILED | 39 (25) | none | stop_too_wide 56%, range_market 40% | +0.20R | -0.39R | -0.17 / -0.25 |
| P02-EMA-PULLBACK-V5 | 15m | FAILED | 10686 (7776) | range_market, indicator_lag | range_market 48%, indicator_lag 43% | +0.34R | -0.41R | +0.06 / -0.25 |
| S8-PDH-PDL-SWEEP | 30m | FAILED | 196 (139) | stop_too_tight, sweep_continued | sweep_continued 99%, stop_too_tight 27% | +0.45R | -0.50R | +0.04 / -0.25 |
| P11-MOMENTUM-V2 | 30m | FAILED | 1162 (813) | false_breakout, indicator_lag | false_breakout 77%, indicator_lag 38% | +0.40R | -0.44R | -0.01 / -0.25 |
| P07-SQUEEZE-RETEST-V5 | 15m | FAILED | 3781 (2695) | false_breakout | false_breakout 55% | +0.43R | -0.43R | +0.05 / -0.25 |
| P02-EMA-PULLBACK-V3 | 4h | FAILED | 127 (98) | indicator_lag | indicator_lag 38% | +0.40R | -0.39R | -0.18 / -0.26 |
| P05-RANGE-REVERSAL-V2 | 30m | FAILED | 4290 (2328) | regime_mismatch, volatility_spike | - | +0.27R | -0.41R | -0.01 / -0.27 |
| P09-SWEEP-MSS-V5 | 15m | FAILED | 204 (141) | none | range_market 48% | +0.35R | -0.42R | -0.07 / -0.27 |
| P09-SWEEP-MSS-V2 | 15m | FAILED | 86 (59) | none | range_market 51% | +0.35R | -0.48R | -0.09 / -0.27 |
| P03-FIB-PULLBACK-V5 | 15m | FAILED | 10517 (7065) | indicator_lag | indicator_lag 39% | +0.39R | -0.48R | +0.08 / -0.27 |
| P11-MOMENTUM-V4 | 30m | FAILED | 4023 (2797) | no_displacement, indicator_lag | indicator_lag 38% | +0.41R | -0.43R | +0.00 / -0.28 |
| P09-SWEEP-MSS-V5 | 30m | FAILED | 88 (62) | none | stop_too_wide 64% | +0.36R | -0.34R | -0.15 / -0.28 |
| bb_squeeze_breakout | 15m | FAILED | 1494 (842) | false_breakout, stop_too_tight | false_breakout 62%, stop_too_tight 37% | +0.31R | -0.46R | +0.04 / -0.29 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT | 1h | FAILED | 59 (44) | regime_mismatch, stop_too_tight | wrong_session 66%, false_breakout 61%, regime_mismatch 57%, range_market 41% | +0.71R | -0.58R | -0.22 / -0.29 |
| R4-BBRSI | 1h | FAILED | 1019 (718) | none | - | +0.45R | -0.45R | -0.13 / -0.29 |
| R4-BBRSI | 30m | FAILED | 2692 (1859) | none | - | +0.43R | -0.46R | -0.07 / -0.31 |
| P06-VWAP-REVERSION-V2 | 15m | FAILED | 3995 (2605) | none | - | +0.37R | -0.43R | +0.01 / -0.33 |
| S8-PDH-PDL-SWEEP-noSMC | 30m | FAILED | 863 (619) | stop_too_tight | stop_too_tight 35% | +0.56R | -0.49R | -0.03 / -0.37 |
| P05-RANGE-REVERSAL-V2 | 15m | FAILED | 10595 (6142) | volatility_spike | - | +0.26R | -0.41R | -0.01 / -0.38 |
| liquidity_sweep_reversal | 30m | FAILED | 400 (237) | stop_too_tight | stop_too_tight 41% | +0.30R | -0.52R | -0.11 / -0.40 |
| liquidity_sweep_reversal | 15m | FAILED | 1481 (906) | range_market, stop_too_tight | stop_too_tight 39%, range_market 34% | +0.29R | -0.48R | -0.02 / -0.47 |
| ema_9_21_cross | 5m | FAILED | 1622 (1040) | stop_too_tight, indicator_lag | indicator_lag 52%, stop_too_tight 31% | +0.23R | -0.45R | +0.04 / -0.48 |
| PB-B-SWEEP-15M | 15m | FAILED | 213 (141) | stop_too_tight | stop_too_tight 35% | +0.23R | -0.41R | -0.08 / -0.61 |
| PB-B-SWEEP | 5m | FAILED | 890 (583) | stop_too_tight | regime_mismatch 55%, stop_too_tight 34%, range_market 27% | +0.14R | -0.37R | +0.08 / -0.64 |
| liquidity_sweep_reversal | 5m | FAILED | 3098 (2093) | stop_too_tight | stop_too_tight 40% | +0.24R | -0.53R | +0.10 / -0.74 |

**Candidate lessons** (systematic in 2+ tests - NOT yet lessons: they need a review before anything changes, and any change is a new version): `false_breakout` (systematic in 116 strategy/timeframe tests); `regime_mismatch` (systematic in 52 strategy/timeframe tests); `indicator_lag` (systematic in 51 strategy/timeframe tests); `stop_too_tight` (systematic in 50 strategy/timeframe tests); `trend_reversal` (systematic in 29 strategy/timeframe tests); `no_displacement` (systematic in 23 strategy/timeframe tests); `range_market` (systematic in 9 strategy/timeframe tests); `volatility_spike` (systematic in 7 strategy/timeframe tests); `htf_conflict` (systematic in 6 strategy/timeframe tests); `late_entry` (systematic in 6 strategy/timeframe tests); `wrong_session` (systematic in 3 strategy/timeframe tests); `overextended_entry` (systematic in 3 strategy/timeframe tests); `low_relative_volume` (systematic in 2 strategy/timeframe tests); `sweep_continued` (systematic in 2 strategy/timeframe tests); `fees_slippage` (systematic in 2 strategy/timeframe tests)

**Missed moves** (last 24h, ≥ 5x the 1H ATR within 12 hours; also in `memory/missed_trades.md`). Never change a rule just because a missed move became large:
- BTC down -16.4% (2026-12-04 13:00 → 2026-12-05 02:00 UTC): identifiable: at least one strategy had a valid signal before the move
- ETH down -13.6% (2026-12-04 13:00 → 2026-12-05 02:00 UTC): identifiable: at least one strategy had a valid signal before the move
- SOL down -16.5% (2026-12-04 13:00 → 2026-12-05 02:00 UTC): identifiable: at least one strategy had a valid signal before the move
- BNB down -16.8% (2026-12-04 13:00 → 2026-12-05 02:00 UTC): identifiable: at least one strategy had a valid signal before the move
- XRP down -14.0% (2026-12-04 13:00 → 2026-12-05 02:00 UTC): identifiable: at least one strategy had a valid signal before the move
- SUI down -16.2% (2026-12-04 13:00 → 2026-12-05 02:00 UTC): identifiable: at least one strategy had a valid signal before the move

*The 8 questions of section 17.3 (wrong strategy? wrong regime? timing? stop / target? sample size? costs? other timeframe? systematic or random?) are answered per test in `reports/research.json` → `cells` → `attribution` → `diagnosis`. Losing paper / live signals: `memory/failure_journal.md`.*

### 3e. Memory (section 22)
| File | Size | Records | Newest record |
|---|---|---|---|
| `memory/README.md` | 4.6 KB | - | - |
| `memory/beginner_course.md` | 5.1 KB | - | - |
| `memory/changelog.md` | 192.7 KB | - | - |
| `memory/cleanup_log.md` | 9.1 KB | - | - |
| `memory/coin_notes.md` | 60.2 KB | 57 | 2026-11-29 00:11 UTC |
| `memory/curriculum.md` | 12.6 KB | - | - |
| `memory/execution_notes.md` | 32.1 KB | 78 | 2026-11-29 09:11 UTC |
| `memory/experiments.md` | 187.9 KB | 104 | 2026-11-18 15:45 UTC |
| `memory/failure_journal.md` | 168.9 KB | 266 | 2026-12-04 11:11 UTC |
| `memory/family_gates_calibration.md` | 14.4 KB | - | - |
| `memory/family_gates_shadow.csv` | 4100.1 KB | - | - |
| `memory/feature_notes.md` | 3.6 KB | - | - |
| `memory/lessons.md` | 3.7 KB | 2 | 2026-11-01 15:50 UTC |
| `memory/market_mechanics.md` | 20.7 KB | 20 | 2026-11-01 04:30 UTC |
| `memory/market_regime_log.md` | 71.1 KB | - | - |
| `memory/missed_trades.md` | 286.7 KB | 288 | 2026-12-05 03:31 UTC |
| `memory/playbook.md` | 13.5 KB | - | - |
| `memory/research_sources.md` | 293.4 KB | 217 | 2026-12-01 16:35 UTC |
| `memory/retired_cards.csv` | 8.8 KB | - | - |
| `memory/smc_events.csv` | 5088.9 KB | - | - |
| `memory/smc_research.md` | 14.2 KB | 5 | 2026-11-01 04:30 UTC |
| `memory/strategy_lifecycle.md` | 111.0 KB | - | - |
| `memory/strategy_registry.csv` | 238.5 KB | - | - |
| `memory/trials.csv` | 44.2 KB | - | - |
| `memory/universe_log.md` | 84.6 KB | - | - |

**Reviews due** (review date passed; for the reviews): `missed_trades.md` LTC up +14.2% (8.0x ATR), 2026-09-24 01:00 -> 2026-09-24 14:00 (2026-10-02); `missed_trades.md` SOL up +4.8% (5.5x ATR), 2026-09-25 07:00 -> 2026-09-25 19:00 (2026-10-03); `missed_trades.md` SUI up +13.4% (7.3x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00 (2026-10-03); `missed_trades.md` ENA up +18.4% (7.5x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00 (2026-10-03); `missed_trades.md` UNI up +8.2% (5.3x ATR), 2026-09-25 07:00 -> 2026-09-25 13:00 (2026-10-03); `missed_trades.md` SOL and ENA 2026-09-25 moves: "identifiable" only through failing cells (2026-10-03); `missed_trades.md` SOL up +4.8% (5.5x ATR), 2026-09-25 07:00 -> 2026-09-25 19:00 (2026-10-03); `missed_trades.md` SUI up +13.4% (7.3x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00 (2026-10-03); `missed_trades.md` ENA up +18.4% (7.5x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00 (2026-10-03); `missed_trades.md` UNI up +8.2% (5.3x ATR), 2026-09-25 07:00 -> 2026-09-25 13:00 (2026-10-03) … and 596 more
Append-only files may only grow: `memory_guard.py` stops the run before anything else is saved.

## 4. Live track record (real signals, checked after they happened)
- 559 signals logged · 471 finished · 51 still open
- Win rate **44%**, average **+0.28R** per trade, total **+133.9R** (at 0.5% risk, +1R = +0.5% of account)

**Costs used in every backtest:** LONG and SHORT = OKX futures fees + funding (always charged, never received). Details in `config.yaml` → `costs`.

**Full data** (branch `live-reports`, newest copy only): [latest.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/latest.json) · [smc.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/smc.json) · [features.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/features.json) · [regime.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/regime.json) · [feature_evidence.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/feature_evidence.json) · [data_quality.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/data_quality.json) · [research.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/research.json) · [dashboard_data.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/dashboard_data.json) · [derivs_hourly.csv.gz](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/derivs_hourly.csv.gz) · [funding.csv.gz](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/funding.csv.gz) · [liquidations.csv.gz](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/liquidations.csv.gz)

---
*R = your risk on the trade. +2R means you made twice what you risked. Full explanation in the beginner guide.*