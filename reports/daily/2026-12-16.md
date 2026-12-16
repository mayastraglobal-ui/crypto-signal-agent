# Crypto Signal Report

**Updated:** 2026-12-17 02:16 Beijing time (2026-12-16 18:16 UTC) · data: Binance · 7 coins scanned

> Signals only - not financial advice. Paper-trade first. Never risk money you cannot afford to lose.

**Storage:** repository 61.8 MB (GitHub) · large files of this run 9.9 MB, published to branch `live-reports` (replaced every run, no history)

```
POSITION BOOK — 2026-12-16 18:16 UTC / 2026-12-17 02:16 Beijing
Active:    none
Awaiting:  none
Limit:     BTC · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 43,413.42 · 0/5 candles waited | BTC · SHORT · 4h · donchian_breakout-VEXIT-FDISP-FRETEST (PAPER_TRADING) · limit 43,413.42 · 0/5 candles waited | BTC · SHORT · 4h · donchian_breakout-VEXIT-S4-FRETEST-S4 (PAPER_TRADING) · limit 43,413.42 · 0/5 candles waited | BTC · SHORT · 4h · donchian_breakout-VEXIT-FDISP-S1-FRETEST (PAPER_TRADING) · limit 43,413.42 · 0/5 candles waited | BTC · SHORT · 4h · P01-BREAKOUT-V1-FRETEST (PAPER_TRADING) · limit 43,413.42 · 0/5 candles waited | ETH · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 1,333.19 · 0/5 candles waited | ETH · SHORT · 4h · donchian_breakout-VEXIT-FDISP-FRETEST (PAPER_TRADING) · limit 1,333.19 · 0/5 candles waited | ETH · SHORT · 4h · donchian_breakout-VEXIT-S4-FRETEST-S4 (PAPER_TRADING) · limit 1,333.19 · 0/5 candles waited | ETH · SHORT · 4h · donchian_breakout-VEXIT-FDISP-S1-FRETEST (PAPER_TRADING) · limit 1,333.19 · 0/5 candles waited | ETH · SHORT · 4h · P01-BREAKOUT-V1-FRETEST (PAPER_TRADING) · limit 1,333.19 · 0/5 candles waited | XRP · SHORT · 4h · donchian_breakout-VEXIT-FRETEST (PAPER_TRADING) · limit 0.728391 · 0/5 candles waited | XRP · SHORT · 4h · donchian_breakout-VEXIT-S4-FRETEST-S4 (PAPER_TRADING) · limit 0.728391 · 0/5 candles waited | XRP · SHORT · 4h · P01-BREAKOUT-V1-FRETEST (PAPER_TRADING) · limit 0.728391 · 0/5 candles waited | XRP · SHORT · 1h · TRD-H4-BREAKOUT-S3 (PAPER_TRADING) · limit 0.7169 · 0/2 candles waited
Paper:     BTC · SHORT · 4h · donchian_breakout-VEXIT-FDISP-S1 v1.0 · entry 42,846.71 · stop 45,113.56 · open -0.00R · HOLD (PAPER_TRADING) | BTC · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 42,846.71 · stop 45,113.56 · open -0.00R · HOLD (VALIDATION) | BTC · SHORT · 1h · TRD-H4-BREAKOUT-S3 v1.0 · entry 42,846.71 · stop 43,951.58 · open +0.13R · HOLD (PAPER_TRADING) | ETH · SHORT · 4h · donchian_breakout-VEXIT-FDISP-S2 v1.0 · entry 1,315.10 · stop 1,387.47 · open -0.00R · HOLD (PAPER_TRADING) | ETH · SHORT · 4h · donchian_breakout-VEXIT-FDISP-S1 v1.0 · entry 1,315.10 · stop 1,387.47 · open -0.00R · HOLD (PAPER_TRADING) | ETH · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 1,315.10 · stop 1,387.47 · open -0.00R · HOLD (VALIDATION) | XRP · SHORT · 4h · P01-BREAKOUT-V3 v1.0 · entry 0.7208 · stop 0.751165 · open -0.00R · HOLD (VALIDATION) | XRP · SHORT · 1h · TRD-H4-BREAKOUT-S3 v1.0 · entry 0.7208 · stop 0.735225 · open +0.27R · HOLD · watch: regime changed WEAK_BEAR -> STRONG_BEAR (PAPER_TRADING)
Closed:    none
Day: +0.00R (limit -3R) · Week: +0.00R (limit -6R) · Heat: 0/3
Risk:      no halt · risk per trade 0.5% · NEXT EVENT US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC
```
Paper = signals of PAPER_TRADING / VALIDATION versions (tracked; PAPER_TRADING ones get PAPER emails). The day / week limits, heat and event blackout are enforced on live (APPROVED) entries by the risk engine (section 2d). Every state change: `reports/position_events.csv`.

## 0. Data check
- **System: GOOD** - all data passed the checks - signals allowed (all checks passed)
- **Price cross-check** Binance vs OKX: largest difference 0.04% (limit 0.5%)
- All 7 coins passed every check on every timeframe.
- 49 small note(s) (e.g. unfinished candles ignored) - see `reports/data_quality.json`

### 0b. Futures market data (funding, open interest, long/short, taker) - Phase 17 C
Checked 2026-12-16 18:16 UTC. History is saved every hour from now on (exchanges keep only ~30 days).

Every building block reads ONE series, the main source (OKX), in backtests and live; Binance is kept as a separate research series and never mixed in (their levels differ).

| Coin | State | Main source | Main history | Funding now | Long/short | Taker buy/sell | Liquidated 24h (longs / shorts) | Problems |
|---|---|---|---|---|---|---|---|---|
| BTC | GOOD | okx | 2692 h since 2026-08-26 | +0.0063% | 2.98 | 0.86 | $30.4M / $7.3M | - |
| ETH | GOOD | okx | 2692 h since 2026-08-26 | +0.0043% | 4.38 | 0.68 | $21.5M / $3.1M | - |
| SOL | GOOD | okx | 2692 h since 2026-08-26 | +0.0039% | 3.70 | 0.95 | $3.2M / $267k | - |
| XRP | GOOD | okx | 2692 h since 2026-08-26 | +0.0018% | 2.61 | 0.24 | $1.0M / $27k | - |
| ZEC | GOOD | okx | 2692 h since 2026-08-26 | +0.0100% | 2.16 | 1.15 | $2.9M / $997k | - |
| BNB | GOOD | okx | 2692 h since 2026-08-26 | +0.0100% | 2.52 | 1.19 | $85k / $0k | - |
| SUI | GOOD | okx | 2692 h since 2026-08-26 | -0.0305% | 2.63 | 0.24 | $183k / $2k | - |

*Liquidations (2026-10-28): OKX keeps only about a day, so they are recorded every hour from now on (`reports/liquidations.csv.gz`, 5-minute buckets). Record only - no strategy uses them yet.*

*Binance futures API: blocked from GitHub's servers (HTTP 451) - expected, not a problem. The main series (OKX) is complete; Binance research history comes from the data.binance.vision files.*

## 0b. Coins this run
- **Signal coins (5/7)** - only these can give signals: **BTC**, **ETH**, **SOL**, **XRP**, **ZEC**
- **Your coins only:** BTC, ETH, SOL, BNB, XRP, ZEC, SUI - another coin never gives a signal. Each must pass every rule (volume, spread and depth on OKX USDT perpetuals); a coin that failed joins again after 2 runs in a row.
- **Your coins out this run:** BNB, SUI
- **Research only** - backtested, never a signal: BNB, SUI

**Flags (not excluded):** BTC: possible wash volume: 24h volume is 1,285x the 1% order-book depth (flag only, not excluded)

*Skipped by your exclusion lists:* USD1, USDC (see `config.yaml`)

## 0c. Timeframes loaded
- **Timeframe model B (active):** 1W veto → 1D → 4H → 1H → 30m setup → 15m trigger → 5m entry. Higher timeframes give permission, lower ones give timing; a candle only ever uses higher-timeframe candles that had already closed.
- Models to test later: D (needs 2h)

| Coin | 1W | 1D | 7D | 4H | 1H | 30M | 15M | 5M | Weekly history from | Cross-check |
|---|---|---|---|---|---|---|---|---|---|---|
| BTC | 487 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2017-08 | OK (300 candles) |
| ETH | 487 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2017-08 | OK (300 candles) |
| SOL | 331 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2020-08 | OK (300 candles) |
| XRP | 450 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2018-04 | OK (300 candles) |
| ZEC | 404 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2019-03 | OK (300 candles) |
| BNB | 475 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2017-11 | OK (300 candles) |
| SUI | 189 | 999 | 993 | 2699 | 1999 | 1999 | 1999 | 4999 | 2023-05 | OK (300 candles) |

*Candle counts per timeframe. 7D = rolling 7-day candles built from the daily candles. Cross-check = do the bigger candles agree with the smaller candles inside them?*

## 0d. Market features now (1H, newest closed candle)
Measurements only - nothing trades on these yet. Structure = the last confirmed swing labels (HH/HL = up, LH/LL = down). Close location: 0 = closed at the low, 1 = at the high.

| Coin | Structure | Last swing high / low | Close location | Volume vs normal | Candle size vs normal | Last 3 candles |
|---|---|---|---|---|---|---|
| BTC | down (LH/LL) | 44,436 / 43,411 | 0.05 | 1.15x | 1.39x | bear_engulf, bull_reject, breakout_down, retest_down |
| ETH | down (LH/LL) | 1,414.79 / 1,352.11 | 0.30 | 1.10x | 1.37x | displacement_down, bull_engulf, bear_reject, breakout_down |
| SOL | down (LH/LL) | 55.69 / 54.66 | 0.01 | 1.16x | 1.22x | displacement_down, bear_engulf, bull_reject, breakout_down, retest_down |
| XRP | down (LH/LL) | 0.7502 / 0.7304 | 0.16 | 1.55x | 1.23x | bear_engulf, breakout_down, retest_down |
| ZEC | down (LH/LL) | 623.8 / 600.42 | 0.35 | 0.78x | 1.14x | bear_reject |

## 0e. Candle evidence - RESEARCH EVIDENCE, NOT A SIGNAL
Patterns: candle patterns (displacement, engulfing, pin bar) and SMC events (smc_*: sweep of sell-side (bull) / buy-side (bear) liquidity, BOS, CHoCH with displacement, first retrace into a fair value gap).

If you had entered at the NEXT candle's open after each pattern, with a stop 1 ATR away: how often did price reach +1R / +2R / +3R **after costs** before the stop (max 30 candles)? **Random** = the same test on random candles (same coins, same direction, 10x as many). **Verdict** compares +1R with random: 'beats chance' only if better by more than 2 standard errors. **Stopped** = the stop was hit within the time limit (it can happen after +1R was reached, so the columns can add up to more than 100%). Many rows are compared at once, so an occasional 'beats chance' can still be luck - and none of this includes the other rules a real strategy needs.

| TF | Pattern | Entries | +1R | +2R | +3R | Stopped | Random +1R | Random +2R | Verdict | Cost per trade |
|---|---|---|---|---|---|---|---|---|---|---|
| 4h | displacement_up | 551 | 46% | 31% | 23% | 83% | 45% | 30% | can't tell from chance | 0.08R |
| 4h | displacement_down | 626 | 51% | 34% | 24% | 74% | 47% | 33% | can't tell from chance | 0.08R |
| 4h | bull_engulf | 1588 | 44% | 29% | 19% | 80% | 44% | 28% | can't tell from chance | 0.08R |
| 4h | bear_engulf | 1747 | 46% | 32% | 23% | 75% | 48% | 33% | can't tell from chance | 0.09R |
| 4h | bull_reject | 1282 | 42% | 27% | 19% | 80% | 44% | 28% | can't tell from chance | 0.08R |
| 4h | bear_reject | 1124 | 49% | 34% | 24% | 73% | 48% | 33% | can't tell from chance | 0.08R |
| 4h | smc_sweep_bull | 884 | 43% | 26% | 18% | 81% | 44% | 28% | can't tell from chance | 0.08R |
| 4h | smc_sweep_bear | 812 | 45% | 31% | 23% | 76% | 48% | 33% | can't tell from chance | 0.09R |
| 4h | smc_bos_up | 289 | 44% | 29% | 21% | 82% | 44% | 29% | can't tell from chance | 0.09R |
| 4h | smc_bos_down | 371 | 52% | 36% | 26% | 73% | 49% | 35% | can't tell from chance | 0.08R |
| 4h | smc_choch_up | 124 | 47% | 31% | 23% | 85% | 44% | 29% | can't tell from chance | 0.08R |
| 4h | smc_choch_down | 123 | 48% | 30% | 22% | 73% | 48% | 33% | can't tell from chance | 0.09R |
| 4h | smc_fvg_retrace_bull | 877 | 44% | 28% | 20% | 80% | 44% | 29% | can't tell from chance | 0.08R |
| 4h | smc_fvg_retrace_bear | 908 | 48% | 33% | 23% | 73% | 48% | 34% | can't tell from chance | 0.08R |
| 1h | displacement_up | 314 | 42% | 29% | 18% | 82% | 37% | 22% | can't tell from chance | 0.14R |
| 1h | displacement_down | 399 | 40% | 30% | 21% | 81% | 47% | 34% | worse than chance | 0.15R |
| 1h | bull_engulf | 1209 | 36% | 21% | 13% | 84% | 37% | 22% | can't tell from chance | 0.16R |
| 1h | bear_engulf | 1264 | 46% | 35% | 25% | 73% | 48% | 35% | can't tell from chance | 0.17R |
| 1h | bull_reject | 824 | 34% | 19% | 14% | 85% | 38% | 22% | can't tell from chance | 0.17R |
| 1h | bear_reject | 941 | 48% | 35% | 27% | 69% | 48% | 34% | can't tell from chance | 0.15R |
| 1h | smc_sweep_bull | 493 | 41% | 24% | 17% | 82% | 38% | 22% | can't tell from chance | 0.17R |
| 1h | smc_sweep_bear | 404 | 40% | 29% | 22% | 76% | 48% | 35% | worse than chance | 0.17R |
| 1h | smc_bos_up | 163 | 43% | 28% | 20% | 87% | 37% | 21% | can't tell from chance | 0.17R |
| 1h | smc_bos_down | 290 | 47% | 36% | 29% | 77% | 47% | 35% | can't tell from chance | 0.16R |
| 1h | smc_choch_up | 77 | 55% | 29% | 14% | 84% | 37% | 20% | beats chance | 0.15R |
| 1h | smc_choch_down | 78 | 36% | 26% | 21% | 82% | 48% | 33% | worse than chance | 0.16R |
| 1h | smc_fvg_retrace_bull | 584 | 37% | 20% | 12% | 85% | 38% | 22% | can't tell from chance | 0.15R |
| 1h | smc_fvg_retrace_bear | 696 | 45% | 36% | 27% | 69% | 48% | 36% | can't tell from chance | 0.15R |
| 30m | displacement_up | 236 | 38% | 26% | 14% | 83% | 34% | 19% | can't tell from chance | 0.17R |
| 30m | displacement_down | 343 | 37% | 27% | 22% | 81% | 48% | 37% | worse than chance | 0.18R |
| 30m | bull_engulf | 1194 | 34% | 20% | 10% | 85% | 35% | 20% | can't tell from chance | 0.20R |
| 30m | bear_engulf | 1147 | 50% | 38% | 29% | 69% | 48% | 36% | can't tell from chance | 0.20R |
| 30m | bull_reject | 899 | 35% | 19% | 11% | 87% | 35% | 20% | can't tell from chance | 0.20R |
| 30m | bear_reject | 1042 | 48% | 34% | 26% | 71% | 48% | 36% | can't tell from chance | 0.20R |
| 30m | smc_sweep_bull | 483 | 36% | 20% | 10% | 87% | 35% | 20% | can't tell from chance | 0.20R |
| 30m | smc_sweep_bear | 415 | 41% | 29% | 22% | 74% | 49% | 37% | worse than chance | 0.20R |
| 30m | smc_bos_up | 147 | 33% | 18% | 10% | 92% | 35% | 20% | can't tell from chance | 0.19R |
| 30m | smc_bos_down | 368 | 49% | 39% | 32% | 71% | 47% | 36% | can't tell from chance | 0.20R |
| 30m | smc_choch_up | 53 | 53% | 38% | 15% | 77% | 34% | 20% | beats chance | 0.19R |
| 30m | smc_choch_down | 52 | 27% | 15% | 6% | 92% | 50% | 37% | worse than chance | 0.18R |
| 30m | smc_fvg_retrace_bull | 594 | 38% | 23% | 14% | 82% | 36% | 21% | can't tell from chance | 0.19R |
| 30m | smc_fvg_retrace_bear | 707 | 48% | 36% | 28% | 70% | 49% | 37% | can't tell from chance | 0.19R |
| 15m | displacement_up | 254 | 34% | 21% | 16% | 82% | 38% | 24% | can't tell from chance | 0.24R |
| 15m | displacement_down | 295 | 35% | 21% | 16% | 88% | 42% | 31% | worse than chance | 0.28R |
| 15m | bull_engulf | 1173 | 41% | 24% | 15% | 82% | 38% | 24% | can't tell from chance | 0.29R |
| 15m | bear_engulf | 1131 | 39% | 28% | 21% | 78% | 41% | 30% | can't tell from chance | 0.28R |
| 15m | bull_reject | 897 | 33% | 20% | 12% | 86% | 38% | 23% | worse than chance | 0.29R |
| 15m | bear_reject | 1202 | 43% | 33% | 25% | 74% | 42% | 31% | can't tell from chance | 0.30R |
| 15m | smc_sweep_bull | 445 | 38% | 25% | 17% | 84% | 38% | 24% | can't tell from chance | 0.30R |
| 15m | smc_sweep_bear | 450 | 40% | 32% | 26% | 74% | 42% | 31% | can't tell from chance | 0.30R |
| 15m | smc_bos_up | 185 | 38% | 21% | 14% | 88% | 37% | 24% | can't tell from chance | 0.25R |
| 15m | smc_bos_down | 280 | 45% | 30% | 22% | 78% | 42% | 32% | can't tell from chance | 0.32R |
| 15m | smc_choch_up | 60 | 35% | 27% | 22% | 70% | 39% | 25% | can't tell from chance | 0.27R |
| 15m | smc_choch_down | 57 | 35% | 26% | 21% | 86% | 46% | 36% | can't tell from chance | 0.29R |
| 15m | smc_fvg_retrace_bull | 703 | 38% | 25% | 15% | 83% | 38% | 23% | can't tell from chance | 0.28R |
| 15m | smc_fvg_retrace_bear | 711 | 40% | 30% | 22% | 75% | 42% | 31% | can't tell from chance | 0.28R |
| 5m | displacement_up | 725 | 34% | 22% | 15% | 83% | 33% | 23% | can't tell from chance | 0.41R |
| 5m | displacement_down | 748 | 36% | 28% | 21% | 84% | 36% | 26% | can't tell from chance | 0.46R |
| 5m | bull_engulf | 2854 | 32% | 22% | 15% | 81% | 32% | 23% | can't tell from chance | 0.49R |
| 5m | bear_engulf | 2889 | 35% | 25% | 19% | 80% | 36% | 26% | can't tell from chance | 0.50R |
| 5m | bull_reject | 2421 | 32% | 23% | 15% | 81% | 32% | 23% | can't tell from chance | 0.52R |
| 5m | bear_reject | 2929 | 34% | 24% | 17% | 80% | 36% | 26% | can't tell from chance | 0.49R |
| 5m | smc_sweep_bull | 990 | 31% | 23% | 15% | 84% | 33% | 23% | can't tell from chance | 0.48R |
| 5m | smc_sweep_bear | 961 | 37% | 26% | 18% | 78% | 35% | 26% | can't tell from chance | 0.48R |
| 5m | smc_bos_up | 616 | 36% | 24% | 17% | 82% | 32% | 23% | can't tell from chance | 0.48R |
| 5m | smc_bos_down | 588 | 41% | 33% | 26% | 78% | 38% | 27% | can't tell from chance | 0.50R |
| 5m | smc_choch_up | 142 | 30% | 20% | 16% | 84% | 33% | 23% | can't tell from chance | 0.41R |
| 5m | smc_choch_down | 149 | 36% | 28% | 23% | 83% | 35% | 24% | can't tell from chance | 0.50R |
| 5m | smc_fvg_retrace_bull | 2011 | 35% | 24% | 16% | 79% | 33% | 23% | can't tell from chance | 0.48R |
| 5m | smc_fvg_retrace_bear | 2010 | 37% | 27% | 20% | 78% | 36% | 26% | can't tell from chance | 0.48R |

## 0f. Market regime
The market's 'mood' per timeframe, from closed candles. Confidence = how much of the evidence agrees (strong / moderate / weak - never a %). **Permission:** LONG needs at least 2 of 1D/4H/1H bullish and no STRONG_BEAR on 1W (weekly veto); SHORT is the mirror image. *Regimes now gate every strategy: each trades only in its allowed regimes and with timeframe permission (strategy spec v3).*

| Coin | 1W | 1D | 4H | 1H | Permission |
|---|---|---|---|---|---|
| **BTC** | EXPANSION down (moderate) | STRONG_BEAR (weak) | STRONG_BEAR (strong) | STRONG_BEAR (moderate) | SHORT allowed (1D/4H/1H bearish, 1W EXPANSION) |
| **ETH** | WEAK_BEAR (weak) | STRONG_BEAR (moderate) | WEAK_BEAR (weak) | EXPANSION down (strong) | SHORT allowed (1D/4H/1H bearish, 1W WEAK_BEAR) |
| **SOL** | TRANSITION (moderate) | STRONG_BEAR (strong) | WEAK_BEAR (moderate) | EXPANSION down (moderate) | SHORT allowed (1D/4H/1H bearish, 1W TRANSITION) |
| **XRP** | WEAK_BEAR (weak) | STRONG_BEAR (moderate) | WEAK_BEAR (weak) | STRONG_BEAR (strong) | SHORT allowed (1D/4H/1H bearish, 1W WEAK_BEAR) |
| **ZEC** | TRANSITION (weak) | UNCLEAR (weak) | STRONG_BEAR (strong) | STRONG_BEAR (strong) | SHORT allowed (4H/1H bearish, 1W TRANSITION) |
| **BNB** | WEAK_BEAR (moderate) | WEAK_BEAR (weak) | STRONG_BEAR (strong) | WEAK_BEAR (weak) | SHORT allowed (1D/4H/1H bearish, 1W WEAK_BEAR) |
| **SUI** | RANGE (weak) | STRONG_BEAR (moderate) | STRONG_BEAR (strong) | STRONG_BEAR (strong) | SHORT allowed (1D/4H/1H bearish, 1W RANGE) |

**BTC evidence** (most coins follow BTC):
- **1W EXPANSION down (moderate)** - for: close below EMA-fast below EMA-slow; EMA-fast falling (-1.9 ATR in 10 candles); ADX 30 = strong trend; candle size 0.90x normal, Bollinger width above 95% of the last 100 candles; volume 2.06x normal; range expansion + displacement / breakout down in the last 3 candles · against: swing structure up (HH/HL)
- **1D STRONG_BEAR (weak)** - for: close below EMA-fast below EMA-slow; EMA-fast falling (-2.0 ATR in 10 candles); swing structure down (LH/LL); ADX 49 = strong trend · against: candle size 1.42x normal, Bollinger width above 100% of the last 100 candles (unusually wild for a trend); volume only 0.62x normal (weak participation)
- **4H STRONG_BEAR (strong)** - for: close below EMA-fast below EMA-slow; EMA-fast falling (-1.1 ATR in 10 candles); swing structure down (LH/LL); ADX 30 = strong trend; candle size 0.89x normal, Bollinger width above 67% of the last 100 candles; volume 1.11x normal · against: -
- **1H STRONG_BEAR (moderate)** - for: close below EMA-fast below EMA-slow; EMA-fast falling (-1.3 ATR in 10 candles); swing structure down (LH/LL); ADX 36 = strong trend; volume 2.03x normal · against: candle size 1.39x normal, Bollinger width above 90% of the last 100 candles (unusually wild for a trend)

*Full evidence for every coin: `reports/regime.json`. Daily history: `memory/market_regime_log.md`.*

## 0g. SMC now (Smart Money Concepts - hypotheses to test, not doctrine)
Killzone right now (New York time): **none**. Nothing trades on SMC yet; every detection is logged live in `memory/smc_events.csv` (signal coins, 4H/1H/30m/15m). Liquidity = where stop-losses likely sit. Discount = lower half of the 1H dealing range.

| Coin | 15m trend (last break) | Last 15m sweep | Newest open 15m gap (FVG) | 4H order block | 1H range position | Liquidity above (1H) | Liquidity below (1H) |
|---|---|---|---|---|---|---|---|
| **BTC** | down (BOS 15 candles ago) | sell-side (bullish idea) 15 candles ago | bear 43,985.66-44,078.38 | bear 44,127.26-44,962.41 | below the range (-69%) | swing high 44,435.99 (3.23 ATR) | swing low 42,540.02 (0.3 ATR) |
| **ETH** | up (CHOCH 62 candles ago) | sell-side (bullish idea) 10 candles ago | bear 1,322.46-1,327.22 (retraced) | bear 1,376.17-1,404.39 | below the range (-58%) | swing high 1,414.79 (5.58 ATR) | swing low 1,243.20 (4.06 ATR) |
| **SOL** | up (BOS 62 candles ago) | sell-side (bullish idea) 10 candles ago | bear 54.830-54.920 | bear 54.750-55.960 | below the range (-152%) | swing high 55.690 (3.99 ATR) | swing low 53.020 (0.11 ATR) |
| **XRP** | down (BOS 1 candles ago) | sell-side (bullish idea) 2 candles ago | bear 0.74970-0.75110 (retraced) | bear 0.92670-0.93490 | below the range (-68%) | swing high 0.75020 (4.53 ATR) | swing low 0.69960 (2.35 ATR) |
| **ZEC** | down (CHOCH 18 candles ago) | sell-side (bullish idea) 8 candles ago | bear 623.32-625.07 (retraced) | bear 1,205.85-1,235.99 | discount (19%) | swing high 623.80 (1.59 ATR) | - |

*Full SMC state and the newest events per coin and timeframe: `reports/smc.json`. Definitions: `memory/smc_research.md`.*

## 1. Market mood
- **BTC trend:** daily = **DOWN**, 4H = **DOWN**  (most coins follow BTC - trading against BTC's trend is harder)
- **Fear & Greed index:** 6 (Extreme Fear), yesterday 5  (extreme fear/greed = bigger, faster moves)

## 2. Signals right now
Only **APPROVED** strategy versions (your yes, after paper trading) give signals and emails.

**No trade passes all the checks right now. That is normal - no trade is also a position.**

### 2b. Paper and validation signals - NOT emailed, do not trade
From strategy versions in PAPER_TRADING (their paper record decides approval later) or VALIDATION (passed the long-history bar only). Logged in `reports/signals_log.csv` so their real results can be checked.

| # | Coin | TF | Side | Market | Entry | Stop-loss | Targets | Expected hold | Score |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **BTC** | 4h | SHORT | futures only | 43,413.42 | 45,680.27 | 38,879.73 / 36,612.88 | 68.8 h | 0.79 |
| 2 | **ETH** | 4h | SHORT | futures only | 1,333.19 | 1,405.57 | 1,188.45 / 1,116.07 | 69.6 h | 0.72 |
| 3 | **BTC** | 4h | SHORT | futures only | 42,846.71 | 45,113.56 | 38,313.02 / 36,046.17 | 63.6 h | 0.48 |
| 4 | **XRP** | 1h | SHORT | futures only | 0.71690 | 0.73159 | 0.68751 / 0.67282 | 16.7 h | 0.39 |
| 5 | **XRP** | 4h | SHORT | futures only | 0.72080 | 0.75116 | 0.66007 / 0.62971 | 50.4 h | 0.26 |
| 6 | **ETH** | 4h | SHORT | futures only | 1,315.10 | 1,387.47 | 1,170.35 / 1,097.98 | 55.2 h | 0.20 |

#### 1. BTC SHORT (futures only) · 4h · `donchian_breakout-VEXIT-FDISP-FRETEST` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-16 15:59 UTC
- **Limit order:** 43,413.42 (cancel it if not filled within 5 4h candles - no fill = no trade)
- **Stop-loss:** 45,680.27 (5.22% away)
- **TP1:** 38,879.73 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 36,612.88 (3.0R) -> close the rest
- **Hold time:** usually ~68.8 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.00220571 BTC** (~96 USDT)
- **Risk engine would block it live:** 14.10 opposing level between entry and TP1
- **Why:** Breakouts of a 20-candle range with 1.5x normal volume show new buyers stepping in. ADX > 20 confirms the market is trending, not chopping. This is the family of rules with the best published long-term evidence in crypto (trend following).
- **Rules that were true:** `htf_down`; `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `within(displacement_down, 3)`
- **Context:** regime STRONG_BEAR, SHORT allowed, higher-TF trend DOWN, RSI(14) 29.8, volume 1.58x average, BTC 4H DOWN · 6 strategies agree
- **Backtest proof:** on BTC: 104 trades, 53% win, +0.70R avg · all coins: 574 trades, 43% win, +0.37R avg, PF 1.74

#### 2. ETH SHORT (futures only) · 4h · `donchian_breakout-VEXIT-FDISP-FRETEST` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-16 15:59 UTC
- **Limit order:** 1,333.19 (cancel it if not filled within 5 4h candles - no fill = no trade)
- **Stop-loss:** 1,405.57 (5.43% away)
- **TP1:** 1,188.45 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 1,116.07 (3.0R) -> close the rest
- **Hold time:** usually ~69.6 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.0690861 ETH** (~92 USDT)
- **Risk engine would block it live:** 14.10 opposing level between entry and TP1
- **Why:** Breakouts of a 20-candle range with 1.5x normal volume show new buyers stepping in. ADX > 20 confirms the market is trending, not chopping. This is the family of rules with the best published long-term evidence in crypto (trend following).
- **Rules that were true:** `htf_down`; `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `within(displacement_down, 3)`
- **Context:** regime WEAK_BEAR, SHORT allowed, higher-TF trend DOWN, RSI(14) 30.0, volume 1.83x average, BTC 4H DOWN · 7 strategies agree
- **Backtest proof:** on ETH: 109 trades, 51% win, +0.57R avg · all coins: 574 trades, 43% win, +0.37R avg, PF 1.74

#### 3. BTC SHORT (futures only) · 4h · `P01-BREAKOUT-V3` v1.0 (VALIDATION)
- **Signal candle closed:** 2026-12-16 15:59 UTC
- **Entry zone:** 42,393.34 - 43,300.08 (don't chase if price already left this zone)
- **Stop-loss:** 45,113.56 (5.29% away)
- **TP1:** 38,313.02 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 36,046.17 (3.0R) -> close the rest
- **Hold time:** usually ~63.6 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.00220571 BTC** (~95 USDT)
- **Risk engine would block it live:** 14.10 opposing level between entry and TP1
- **Why:** 
- **Rules that were true:** `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `dir_1d < 0`
- **Context:** regime STRONG_BEAR, SHORT allowed, higher-TF trend DOWN, RSI(14) 29.8, volume 1.58x average, BTC 4H DOWN
- **Backtest proof:** on BTC: 63 trades, 51% win, +0.56R avg · all coins: 370 trades, 41% win, +0.23R avg, PF 1.43

#### 4. XRP SHORT (futures only) · 1h · `TRD-H4-BREAKOUT-S3` v1.0 (PAPER_TRADING)
- **Signal candle closed:** 2026-12-16 17:59 UTC
- **Limit order:** 0.71690 (cancel it if not filled within 2 1h candles - no fill = no trade)
- **Stop-loss:** 0.73159 (2.05% away)
- **TP1:** 0.68751 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 0.67282 (3.0R) -> close the rest
- **Hold time:** usually ~16.7 h; close anyway after 48.0 h
- **Early exit if:** trend4h_short != 1
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **340.254 XRP** (~244 USDT)
- **Risk engine would block it live:** 14.10 opposing level between entry and TP1
- **Why:** trend4h_long, then on the trade timeframe a close above the previous 20-candle high with volume above 1.5 x its 20-candle average. Limit at the close for 2 candles (maker fee). Stop 2 ATR; targets 2R and 3R; exit when the 4H window closes. No trade when fees + slippage would cost more than 0.25R.
- **Rules that were true:** `trend4h_short == 1`; `close < prev(lowest(low,20))`
- **Context:** regime STRONG_BEAR, SHORT allowed, higher-TF trend DOWN, RSI(14) 27.0, volume 1.47x average, BTC 4H DOWN · 4 strategies agree
- **Backtest proof:** on XRP: 121 trades, 46% win, +0.32R avg · all coins: 976 trades, 40% win, +0.17R avg, PF 1.28

#### 5. XRP SHORT (futures only) · 4h · `P01-BREAKOUT-V3` v1.0 (VALIDATION)
- **Signal candle closed:** 2026-12-16 15:59 UTC
- **Entry zone:** 0.71473 - 0.72687 (don't chase if price already left this zone)
- **Stop-loss:** 0.75116 (4.21% away)
- **TP1:** 0.66007 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 0.62971 (3.0R) -> close the rest
- **Hold time:** usually ~50.4 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **164.664 XRP** (~119 USDT)
- **Risk engine would block it live:** 14.10 opposing level between entry and TP1
- **Why:** 
- **Rules that were true:** `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `dir_1d < 0`
- **Context:** regime WEAK_BEAR, SHORT allowed, higher-TF trend DOWN, RSI(14) 29.6, volume 1.63x average, BTC 4H DOWN
- **Backtest proof:** on XRP: 68 trades, 40% win, +0.27R avg · all coins: 370 trades, 41% win, +0.23R avg, PF 1.43

#### 6. ETH SHORT (futures only) · 4h · `P01-BREAKOUT-V3` v1.0 (VALIDATION)
- **Signal candle closed:** 2026-12-16 15:59 UTC
- **Entry zone:** 1,300.63 - 1,329.57 (don't chase if price already left this zone)
- **Stop-loss:** 1,387.47 (5.50% away)
- **TP1:** 1,170.35 (2.0R) -> close 50%, move stop to entry (breakeven)
- **TP2:** 1,097.98 (3.0R) -> close the rest
- **Hold time:** usually ~55.2 h; close anyway after 240.0 h
- **Early exit if:** close > prev(highest(high,10))
- **Position size** (account 1000 USDT, risk 0.5% = 5.00 USDT): buy **0.0690861 ETH** (~91 USDT)
- **Risk engine would block it live:** 14.10 opposing level between entry and TP1
- **Why:** 
- **Rules that were true:** `close < prev(lowest(low,20))`; `volume > vol_sma(20) * 1.5`; `adx(14) > 20`; `dir_1d < 0`
- **Context:** regime WEAK_BEAR, SHORT allowed, higher-TF trend DOWN, RSI(14) 30.0, volume 1.83x average, BTC 4H DOWN
- **Backtest proof:** on ETH: 70 trades, 43% win, +0.19R avg · all coins: 370 trades, 41% win, +0.23R avg, PF 1.43

### 2c. Watching - no signal yet (report only, never emailed)
WATCH = the strategy's trend / regime filters are open; SETUP_FORMING = all entry rules but one are true.

| Coin | TF | Strategy | Stage | Side | State | Rules true | Still missing |
|---|---|---|---|---|---|---|---|
| BTC | 1h | TRD-H4-BREAKOUT-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 1/2 | `close < prev(lowest(low,20))` |
| BTC | 4h | donchian_breakout-VEXIT-S4 v1.1 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| BTC | 4h | donchian_breakout-VEXIT-S4-FDISP v1.0 | VALIDATION | SHORT | SETUP_FORMING | 4/5 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| BTC | 4h | donchian_breakout-VEXIT-S4-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| BTC | 4h | donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| BTC | 4h | donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 4/5 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| BTC | 4h | donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 | VALIDATION | SHORT | SETUP_FORMING | 4/5 | `ema(close,20) - close < 2.0 * atr(14)` |
| ETH | 1h | TRD-H4-BREAKOUT-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 1/2 | `close < prev(lowest(low,20))` |
| ETH | 4h | donchian_breakout-VEXIT-S4 v1.1 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| ETH | 4h | donchian_breakout-VEXIT-S4-FDISP v1.0 | VALIDATION | SHORT | SETUP_FORMING | 4/5 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| ETH | 4h | donchian_breakout-VEXIT-S4-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| ETH | 4h | donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| ETH | 4h | donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 4/5 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| ETH | 4h | donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 | VALIDATION | SHORT | SETUP_FORMING | 4/5 | `ema(close,20) - close < 2.0 * atr(14)` |
| SOL | 1h | TRD-H4-BREAKOUT-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 1/2 | `trend4h_short == 1` |
| SOL | 30m | P01-BREAKOUT-V2 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT v1.0 | APPROVED | SHORT | SETUP_FORMING | 3/4 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT-FDISP v1.0 | APPROVED | SHORT | SETUP_FORMING | 4/5 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT-FDISP-S2 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `(close / shift(close,126) - 1) * 100 < btc_ret(126)` |
| SOL | 4h | donchian_breakout-VEXIT-FDISP-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 4/5 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT-FDISP-S1 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 3/4 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 | VALIDATION | SHORT | SETUP_FORMING | 4/5 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | P01-BREAKOUT-V1-FRETEST v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 2/3 | `volume > vol_sma(20) * 1.5` |
| SOL | 4h | P01-BREAKOUT-V3 v1.0 | VALIDATION | SHORT | SETUP_FORMING | 3/4 | `volume > vol_sma(20) * 1.5` |
| XRP | 1h | P03-FIB-PULLBACK-V5 v1.0 | PAPER_TRADING | SHORT | SETUP_FORMING | 4/5 | `high >= fib_500` |

### 2d. Risk engine (section 15 - independent of the strategies)
- **Live results:** today +0.00R (limit -3R), this week +0.00R (limit -6R) · **halts:** none
- **Suspended strategies** (live drawdown > 8R): none
- **Risk per trade:** 0.5% · leverage never above 3x (the position is made smaller instead)
- **Heat:** max 3 positions, 1 per coin, 1 per group of correlated coins and direction (1h correlation ≥ 0.7) · groups now: BTC+ETH+SOL+XRP
- **Every live entry also needs:** reward to TP1 ≥ 2R, no opposing level before TP1, no high-impact event within ±60 min, no duplicate
- **Event calendar (next 7 days):** US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC, US PCE / Personal Income and Outlays (Nov data) 2026-12-23 13:30 UTC
- **NO_TRADE this run** (APPROVED signals the risk engine refused): BTC SHORT 4h donchian_breakout: 14.9 reward to TP1 below 2R, 14.10 opposing level between entry and TP1; BTC SHORT 4h donchian_breakout-VEXIT: 14.10 opposing level between entry and TP1; ETH SHORT 4h donchian_breakout: 14.9 reward to TP1 below 2R, 14.10 opposing level between entry and TP1; ETH SHORT 4h donchian_breakout-VEXIT: 14.10 opposing level between entry and TP1; ETH SHORT 4h donchian_breakout-VEXIT-FDISP: 14.10 opposing level between entry and TP1; XRP SHORT 4h donchian_breakout: 14.9 reward to TP1 below 2R, 14.10 opposing level between entry and TP1; XRP SHORT 4h donchian_breakout-VEXIT: 14.10 opposing level between entry and TP1

## 3. Strategy scoreboard (after fees)
**Status and long-history numbers** come from the daily research run (last run 2026-12-16 08:26 UTC); **Layer A** (the last 15 days) is recalculated every hour. Only trades inside each strategy's allowed regimes and with timeframe permission are counted.

- **VALIDATION** = long history (Layer B): ≥ 30 trades, ≥ +0.10R per trade (+0.02R per re-tuned version), profit factor ≥ 1.2, max drawdown ≤ 10R, profitable in both the develop and the validate part, and cost-viable (fees + slippage ≤ 0.25R, i.e. stop ≥ 4x the round-trip cost).
- **PAPER_TRADING** (automatic) = VALIDATION + walk-forward (≥ 3 of 5 windows profitable and together profitable) + edge on ≥ 3 coins + still profitable with costs +50% + every ±20% change still profitable + no overfitting flag + beats its control twin. Paper signals are logged and get PAPER emails (practice only, at most 3 an hour).
- **BACKTESTING** = not good enough (yet) · **FAILED** = enough trades and losing · **RETIRED** = paper results broke the limits; only a new version can be tested again.

| Strategy | Ver | TF | Status | Trades | Win % | Avg R | PF | Max DD | Develop / validate R | Long / short R | Walk-fwd | Costs +50% | Costs +100% (shown only) | ±20% worst | Coins + | Cost/trade | Layer A: trades, R (days 1-10 / 11-15) | Stood down (regime / permission) | Closed LIVE models (avg R) | Why not |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| donchian_breakout-VEXIT-FDISP | 1.0 | 4h | **APPROVED** | 643 | 42.3 | +0.272 | 1.51 | 22.8R | +0.29 / +0.23 | +0.29 / +0.25 | 4/5 | +0.24 | +0.21 | stable | 7 | 0.04R | 4, +0.76 (+0.76 / +0.00) | 99 / 89 of 309 | 1 (+2.48) |  |
| donchian_breakout-VEXIT | 1.0 | 4h | **APPROVED** | 840 | 41.5 | +0.266 | 1.51 | 19.8R | +0.28 / +0.24 | +0.28 / +0.25 | 5/5 | +0.23 | +0.21 | stable | 7 | 0.04R | 8, +0.56 (+0.56 / +0.00) | 138 / 112 of 437 | 1 (-0.53) |  |
| donchian_breakout | 1.0 | 4h | **APPROVED** | 866 | 56.0 | +0.165 | 1.38 | 16.3R | +0.17 / +0.15 | +0.17 / +0.16 | 4/5 | +0.13 | +0.11 | stable | 6 | 0.04R | 9, +0.39 (+0.39 / +0.00) | 138 / 112 of 437 | 0 |  |
| donchian_breakout-VEXIT-FDISP-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 574 | 42.7 | +0.366 | 1.74 | 17.3R | +0.40 / +0.30 | +0.43 / +0.29 | 5/5 | +0.35 | +0.33 | stable | 7 | 0.02R | 4, +0.83 (+0.83 / +0.00) | 99 / 89 of 309 | 0 |  |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 789 | 42.5 | +0.331 | 1.67 | 17.4R | +0.37 / +0.25 | +0.41 / +0.21 | 5/5 | +0.31 | +0.29 | stable | 6 | 0.02R | 4, +0.83 (+0.83 / +0.00) | 229 / 163 of 519 | 0 |  |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 433 | 40.9 | +0.327 | 1.65 | 14.0R | +0.33 / +0.33 | +0.42 / +0.23 | 5/5 | +0.31 | +0.30 | stable | 6 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 107 / 70 of 266 | 0 |  |
| donchian_breakout-VEXIT-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 754 | 39.5 | +0.275 | 1.54 | 24.3R | +0.30 / +0.22 | +0.31 / +0.23 | 5/5 | +0.26 | +0.24 | stable | 7 | 0.02R | 6, +0.35 (+0.35 / +0.00) | 138 / 112 of 437 | 0 |  |
| donchian_breakout-VEXIT-FDISP-S2 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 818 | 41.9 | +0.261 | 1.5 | 26.3R | +0.29 / +0.21 | +0.28 / +0.23 | 4/5 | +0.23 | +0.20 | stable | 6 | 0.04R | 5, +1.10 (+1.10 / +0.00) | 230 / 179 of 604 | 0 |  |
| donchian_breakout-VEXIT-S4-FRETEST-S4 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 857 | 38.6 | +0.254 | 1.49 | 29.1R | +0.29 / +0.18 | +0.28 / +0.22 | 4/5 | +0.24 | +0.22 | stable | 6 | 0.02R | 6, +0.35 (+0.35 / +0.00) | 230 / 141 of 572 | 0 |  |
| donchian_breakout-VEXIT-FDISP-S1 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 888 | 41.1 | +0.241 | 1.44 | 21.9R | +0.25 / +0.21 | +0.30 / +0.16 | 5/5 | +0.21 | +0.18 | stable | 6 | 0.04R | 4, +0.76 (+0.76 / +0.00) | 229 / 163 of 519 | 0 |  |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.1 | 4h | **PAPER_TRADING** | 646 | 40.9 | +0.239 | 1.45 | 16.0R | +0.24 / +0.24 | +0.24 / +0.24 | 4/5 | +0.21 | +0.19 | stable | 6 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 141 / 93 of 370 | 0 |  |
| donchian_breakout-VEXIT-S4-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 579 | 37.5 | +0.239 | 1.46 | 19.1R | +0.25 / +0.21 | +0.30 / +0.18 | 4/5 | +0.22 | +0.21 | stable | 5 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 141 / 93 of 370 | 0 |  |
| donchian_breakout-VEXIT-S4-FRETEST-S3 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 761 | 37.7 | +0.232 | 1.46 | 20.5R | +0.24 / +0.21 | +0.30 / +0.16 | 4/5 | +0.22 | +0.20 | stable | 5 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 215 / 121 of 515 | 0 |  |
| P01-BREAKOUT-V1-FRETEST 🧪 lab | 1.0 | 4h | **PAPER_TRADING** | 1052 | 39.2 | +0.232 | 1.46 | 26.4R | +0.27 / +0.15 | +0.29 / +0.15 | 5/5 | +0.21 | +0.20 | stable | 6 | 0.02R | 6, +0.35 (+0.35 / +0.00) | 337 / 330 of 746 | 0 |  |
| TRD-H4-BREAKOUT-S3 🧪 lab | 1.0 | 1h | **PAPER_TRADING** | 976 | 40.2 | +0.168 | 1.28 | 31.6R | +0.11 / +0.29 | +0.20 / +0.13 | 5/5 | +0.14 | +0.13 | stable | 6 | 0.04R | 9, +0.53 (+0.73 / -1.06) | 12 / 6 of 129 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.2R - limit 17R |
| P01-BREAKOUT-V2 🧪 lab | 1.0 | 30m | **PAPER_TRADING** | 1319 | 35.6 | +0.010 | 1.02 | 86.0R | -0.08 / +0.12 | +0.00 / +0.02 | 3/5 | -0.06 | -0.11 | ✗  stop atr 2.0→1.6: -0.03R | 4 | 0.11R | 14, +0.29 (+0.52 / -1.08) | 222 / 114 of 475 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.16 (net +13.6R / max drawdown 86.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.7R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test; LIVE results bad (-0.12R over 39 signals) |
| P03-FIB-PULLBACK-V5 🧪 lab | 1.0 | 1h | **PAPER_TRADING** | 5233 | 33.7 | -0.120 | 0.83 | 655.2R | -0.12 / -0.11 | -0.14 / -0.10 | 0/5 ✗ | -0.18 | -0.25 | ✗  stop buffer_atr 0.2→0.16: -0.12R | 2 | 0.12R | 28, +0.37 (+0.25 / +0.51) | 561 / 26 of 848 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.96 (net -626.9R / max drawdown 655.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.0R - limit 17R; longest drawdown 3123 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P13-TURTLE-V2 🧪 lab | 1.0 | 4h | **VALIDATION** | 124 | 46.0 | +1.999 | 5.17 | 14.9R | +2.00 / +2.00 | +2.00 / +0.00 | 5/5 | +1.93 | +1.87 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 72 | 0 | multiple-testing bar: t-statistic 3.12 of the average trade, needs 3.80 after 690 trials |
| P13-TURTLE-V3-S2 🧪 lab | 1.0 | 4h | **VALIDATION** | 129 | 41.9 | +1.961 | 4.88 | 14.0R | +2.05 / +1.75 | +1.96 / +0.00 | 5/5 | +1.90 | +1.84 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 77 | 0 | multiple-testing bar: t-statistic 3.16 of the average trade, needs 3.80 after 690 trials |
| P13-TURTLE-V3 🧪 lab | 1.0 | 4h | **VALIDATION** | 128 | 40.6 | +1.921 | 4.65 | 16.0R | +2.01 / +1.70 | +1.92 / +0.00 | 5/5 | +1.86 | +1.80 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 75 | 0 | multiple-testing bar: t-statistic 3.08 of the average trade, needs 3.80 after 690 trials |
| P13-TURTLE-V1 🧪 lab | 1.0 | 4h | **VALIDATION** | 157 | 40.8 | +1.834 | 4.42 | 20.5R | +2.01 / +1.40 | +1.83 / +0.00 | 5/5 | +1.77 | +1.71 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 105 | 0 | multiple-testing bar: t-statistic 3.44 of the average trade, needs 3.80 after 690 trials |
| donchian_breakout-VEXIT-FDISP-S1-FNOTEXT 🧪 lab | 1.0 | 4h | **VALIDATION** | 41 | 51.2 | +0.551 | 2.23 | 3.6R | +0.60 / +0.44 | +0.53 / +0.59 | 4/5 | +0.53 | +0.50 | ✗  f_ext 2.0→1.6: -0.02R | 4 | 0.05R | 0, +0.00 (+0.00 / +0.00) | 61 / 4 of 70 | 0 | multiple-testing bar: t-statistic 2.25 of the average trade, needs 3.80 after 690 trials; ±20% test: f_ext 2.0→1.6 gives -0.02R |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT 🧪 lab | 1.0 | 30m | **VALIDATION** | 85 | 48.2 | +0.390 | 1.7 | 6.6R | +0.20 / +0.51 | +0.35 / +0.42 | 4/5 | +0.35 | +0.27 | stable | 6 | 0.07R | 0, +0.00 (+0.00 / +0.00) | 0 / 4 of 11 | 0 | multiple-testing bar: t-statistic 2.24 of the average trade, needs 3.80 after 690 trials |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT 🧪 lab | 1.0 | 30m | **VALIDATION** | 97 | 49.5 | +0.390 | 1.71 | 6.6R | +0.16 / +0.56 | +0.36 / +0.42 | 4/5 | +0.35 | +0.26 | stable | 6 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 1 / 5 of 14 | 0 | multiple-testing bar: t-statistic 2.43 of the average trade, needs 3.80 after 690 trials |
| R4-HLHB 🧪 lab | 1.0 | 4h | **VALIDATION** | 47 | 51.1 | +0.317 | 1.69 | 4.8R | +0.41 / +0.09 | +0.60 / -0.14 | 4/5 | +0.29 | +0.27 | stable | 4 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 151 / 79 of 238 | 0 | multiple-testing bar: t-statistic 1.59 of the average trade, needs 3.80 after 690 trials; HIGH OVERFITTING RISK: 67% of the profit from window 2 |
| donchian_breakout-VEXIT-S4-FDISP 🧪 lab | 1.0 | 4h | **VALIDATION** | 482 | 41.9 | +0.249 | 1.46 | 20.2R | +0.20 / +0.34 | +0.23 / +0.27 | 4/5 | +0.22 | +0.20 | stable | 6 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 107 / 70 of 266 | 0 | multiple-testing bar: t-statistic 3.66 of the average trade, needs 3.80 after 690 trials; HIGH OVERFITTING RISK: 53% of the profit from window 5 |
| P01-BREAKOUT-V3 🧪 lab | 1.0 | 4h | **VALIDATION** | 370 | 41.1 | +0.231 | 1.43 | 15.6R | +0.22 / +0.26 | +0.33 / +0.10 | 5/5 | +0.20 | +0.18 | stable | 6 | 0.04R | 8, +0.56 (+0.56 / +0.00) | 60 / 120 of 230 | 0 | multiple-testing bar: t-statistic 3.01 of the average trade, needs 3.80 after 690 trials |
| P13-TURTLE-C 🧪 lab | 1.0 | 4h | **VALIDATION** | 467 | 51.2 | +0.214 | 1.75 | 8.1R | +0.23 / +0.17 | +0.21 / +0.00 | 5/5 | +0.20 | +0.19 | stable | 7 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 105 | 0 |  |
| P12-LEADER-V2 🧪 lab | 1.0 | 4h | **VALIDATION** | 502 | 46.8 | +0.181 | 1.4 | 13.4R | +0.16 / +0.30 | +0.18 / +0.00 | 4/5 | +0.16 | +0.13 | ✗  look 3→2: +0.00R | 6 | 0.04R | 3, -0.70 (-0.52 / -1.06) | 0 / 3 of 39 | 0 | multiple-testing bar: t-statistic 3.29 of the average trade, needs 3.80 after 690 trials; ±20% test: look 3→2 gives +0.00R; HIGH OVERFITTING RISK: 54% of the profit from window 2 |
| P10-CROWDING-FADE-V3 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1 | 100.0 | +1.970 | 99.0 | 0.0R | +0.00 / +1.97 | +1.97 / +0.00 | 0/5 ✗ | +1.96 | +1.94 | stable | 0 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 5 | 0 | only 1 trades; only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 4 | 100.0 | +0.960 | 99.0 | 0.0R | +0.00 / +0.96 | +0.96 / +0.00 | 0/5 ✗ | +0.93 | +0.91 | ✗  oi_n 6→7: -0.01R | 0 | 0.05R | 0, +0.00 (+0.00 / +0.00) | 1 / 1 of 6 | 0 | only 4 trades; only 4 unseen-test trades; not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 3 | 66.7 | +0.421 | 2.23 | 1.0R | +0.00 / +0.42 | +0.42 / +0.00 | 0/5 ✗ | +0.40 | +0.38 | stable | 0 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 1 / 0 of 8 | 0 | only 3 trades; only 3 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-BREAKOUT-W20 | 1.0 | 5m | **BACKTESTING** | 1 | 100.0 | +0.351 | 99.0 | 0.0R | +0.35 / +0.00 | +0.35 / +0.00 | 0/5 ✗ | +0.30 | +0.25 | stable | 0 | 0.85R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | not cost-viable: fees + slippage 0.85R per trade (stop must be ≥ 4x the round-trip cost); only 1 trades; Monte Carlo 95% worst drawdown per 100 trades - - limit 17R; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-FNOTEXT 🧪 lab | 1.0 | 30m | **BACKTESTING** | 134 | 42.5 | +0.278 | 1.51 | 13.3R | +0.10 / +0.47 | +0.08 / +0.47 | 3/5 | +0.21 | +0.16 | stable | 5 | 0.11R | 0, +0.00 (+0.00 / +0.00) | 27 / 13 of 46 | 0 | recovery factor 2.80 (net +37.3R / max drawdown 13.3R) - needs 3 |
| donchian_breakout-VEXIT-FDISP-S1-S1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1143 | 40.7 | +0.232 | 1.44 | 22.7R | +0.26 / +0.17 | +0.28 / +0.16 | 5/5 | +0.20 | +0.17 | stable | 6 | 0.04R | 5, +1.10 (+1.10 / +0.00) | 504 / 378 of 1085 | 0 | Monte Carlo 95% worst drawdown per 100 trades 17.8R - limit 17R |
| P01-BREAKOUT-V4-FRETEST 🧪 lab | 1.0 | 4h | **BACKTESTING** | 901 | 40.5 | +0.230 | 1.37 | 25.4R | +0.28 / +0.13 | +0.33 / +0.11 | 5/5 | +0.21 | +0.18 | stable | 6 | 0.02R | 3, +1.13 (+1.13 / +0.00) | 337 / 330 of 746 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.0R - limit 17R |
| P01-BREAKOUT-V4-S1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1378 | 40.3 | +0.223 | 1.36 | 38.6R | +0.27 / +0.12 | +0.26 / +0.18 | 5/5 | +0.19 | +0.15 | stable | 7 | 0.04R | 6, +0.86 (+0.86 / +0.00) | 1006 / 1051 of 2057 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.4R - limit 17R |
| TRD-H4-BREAKOUT-FDISP 🧪 lab | 1.0 | 30m | **BACKTESTING** | 420 | 42.4 | +0.221 | 1.36 | 30.0R | -0.05 / +0.49 | +0.27 / +0.17 | 4/5 | +0.22 | +0.18 | stable | 7 | 0.06R | 6, +0.59 (+0.59 / +0.00) | 1 / 9 of 87 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.0R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP 🧪 lab | 1.0 | 30m | **BACKTESTING** | 435 | 42.8 | +0.220 | 1.36 | 33.2R | -0.04 / +0.49 | +0.26 / +0.18 | 4/5 | +0.22 | +0.18 | stable | 6 | 0.06R | 6, +0.59 (+0.59 / +0.00) | 2 / 10 of 92 | 0 | recovery factor 2.89 (net +95.7R / max drawdown 33.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 18.8R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 804 | 41.4 | +0.201 | 1.34 | 31.6R | +0.18 / +0.24 | +0.19 / +0.21 | 5/5 | +0.18 | +0.16 | stable | 5 | 0.04R | 5, -0.88 (-0.88 / +0.00) | 1 / 8 of 114 | 0 | Monte Carlo 95% worst drawdown per 100 trades 18.7R - limit 17R |
| TRD-H4-BREAKOUT-FDISP-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 569 | 41.5 | +0.198 | 1.32 | 26.3R | +0.01 / +0.40 | +0.15 / +0.24 | 4/5 | +0.18 | +0.15 | stable | 6 | 0.06R | 6, +0.73 (+0.73 / +0.00) | 2 / 14 of 157 | 0 | Monte Carlo 95% worst drawdown per 100 trades 19.2R - limit 17R |
| P01-BREAKOUT-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 982 | 39.8 | +0.195 | 1.31 | 29.1R | +0.22 / +0.14 | +0.24 / +0.14 | 5/5 | +0.16 | +0.13 | stable | 6 | 0.04R | 4, +1.74 (+1.74 / +0.00) | 337 / 330 of 746 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.6R - limit 17R |
| P01-BREAKOUT-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1161 | 39.6 | +0.193 | 1.35 | 28.4R | +0.22 / +0.14 | +0.25 / +0.12 | 5/5 | +0.16 | +0.13 | stable | 6 | 0.04R | 8, +0.56 (+0.56 / +0.00) | 337 / 330 of 746 | 0 | Monte Carlo 95% worst drawdown per 100 trades 18.1R - limit 17R |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT 🧪 lab | 1.0 | 30m | **BACKTESTING** | 188 | 40.4 | +0.192 | 1.34 | 14.6R | +0.05 / +0.34 | +0.06 / +0.33 | 3/5 | +0.12 | +0.06 | stable | 5 | 0.11R | 3, +0.19 (+2.43 / -0.93) | 19 / 6 of 34 | 0 | recovery factor 2.47 (net +36.1R / max drawdown 14.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 18.4R - limit 17R |
| TRD-H4-BREAKOUT-S3-FDISP-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 922 | 41.2 | +0.181 | 1.31 | 26.8R | +0.19 / +0.16 | +0.18 / +0.18 | 5/5 | +0.16 | +0.14 | stable | 5 | 0.04R | 8, -0.50 (-0.92 / +2.45) | 1 / 11 of 174 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.9R - limit 17R |
| TRD-H4-PULLBACK-S4-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1663 | 42.0 | +0.170 | 1.3 | 29.3R | +0.15 / +0.22 | +0.15 / +0.20 | 4/5 | +0.15 | +0.14 | stable | 7 | 0.04R | 16, -0.10 (-0.10 / +0.00) | 58 / 128 of 1268 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.3R - limit 17R |
| TRD-H4-BREAKOUT-S3-FDISP-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 652 | 41.3 | +0.160 | 1.26 | 35.1R | +0.01 / +0.32 | +0.09 / +0.23 | 4/5 | +0.14 | +0.12 | stable | 7 | 0.06R | 7, +0.47 (+0.47 / +0.00) | 5 / 24 of 238 | 0 | recovery factor 2.98 (net +104.6R / max drawdown 35.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 21.3R - limit 17R |
| TRD-H4-PULLBACK-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1633 | 41.7 | +0.159 | 1.28 | 34.2R | +0.13 / +0.22 | +0.14 / +0.18 | 4/5 | +0.14 | +0.12 | stable | 7 | 0.04R | 15, -0.05 (-0.05 / +0.00) | 39 / 81 of 770 | 0 | Monte Carlo 95% worst drawdown per 100 trades 19.9R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-S6 🧪 lab | 1.0 | 4h | **BACKTESTING** | 409 | 36.2 | +0.152 | 1.23 | 21.1R | +0.18 / +0.10 | +0.20 / +0.10 | 4/5 | +0.12 | +0.06 | stable | 5 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 1417 / 511 of 1937 | 0 | recovery factor 2.95 (net +62.3R / max drawdown 21.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.1R - limit 17R |
| TRD-H4-BREAKOUT-FDISP 🧪 lab | 1.0 | 1h | **BACKTESTING** | 662 | 39.7 | +0.151 | 1.25 | 26.4R | +0.09 / +0.27 | +0.15 / +0.15 | 5/5 | +0.13 | +0.11 | stable | 5 | 0.04R | 4, -1.02 (-1.02 / +0.00) | 1 / 4 of 64 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.6R - limit 17R |
| P07-SQUEEZE-RETEST-V4-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1914 | 37.6 | +0.147 | 1.22 | 40.2R | +0.17 / +0.10 | +0.16 / +0.14 | 5/5 | +0.11 | +0.07 | stable | 7 | 0.06R | 12, +0.54 (+0.54 / +0.00) | 8412 / 4275 of 12905 | 0 | Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R |
| P03-FIB-PULLBACK-V4-S2-S1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1308 | 38.1 | +0.145 | 1.23 | 44.5R | +0.17 / +0.09 | +0.18 / +0.11 | 4/5 | +0.10 | +0.06 | stable | 7 | 0.05R | 4, +0.20 (+0.20 / +0.00) | 3460 / 2187 of 5909 | 0 | Monte Carlo 95% worst drawdown per 100 trades 25.2R - limit 17R |
| P01-BREAKOUT-V2-FDISP-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 874 | 38.4 | +0.143 | 1.26 | 27.7R | +0.04 / +0.29 | +0.12 / +0.16 | 3/5 | +0.11 | +0.08 | stable | 6 | 0.06R | 7, +0.62 (+0.62 / +0.00) | 133 / 61 of 283 | 0 | Monte Carlo 95% worst drawdown per 100 trades 19.4R - limit 17R |
| TRD-H4-BREAKOUT-S3-FDISP 🧪 lab | 1.0 | 1h | **BACKTESTING** | 702 | 39.2 | +0.139 | 1.22 | 29.6R | +0.07 / +0.29 | +0.15 / +0.13 | 4/5 | +0.12 | +0.10 | stable | 6 | 0.04R | 4, -1.02 (-1.02 / +0.00) | 1 / 4 of 66 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.7R - limit 17R |
| P02-EMA-PULLBACK-V4-S6 🧪 lab | 1.0 | 4h | **BACKTESTING** | 371 | 35.6 | +0.138 | 1.2 | 19.9R | +0.13 / +0.15 | +0.18 / +0.09 | 4/5 | +0.10 | +0.05 | stable | 4 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 1204 / 346 of 1559 | 0 | recovery factor 2.58 (net +51.3R / max drawdown 19.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.7R - limit 17R |
| TRD-H4-BREAKOUT-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1390 | 40.0 | +0.133 | 1.23 | 33.0R | +0.11 / +0.18 | +0.14 / +0.12 | 4/5 | +0.11 | +0.09 | stable | 7 | 0.04R | 14, +0.13 (+0.22 / -1.06) | 24 / 39 of 323 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.4R - limit 17R |
| S5-SWEEP-MSS-FVG-5M | 1.0 | 15m | **BACKTESTING** | 2 | 50.0 | +0.130 | 1.21 | 1.2R | +0.13 / +0.00 | -1.22 / +1.47 | 0/5 ✗ | +0.02 | +0.00 | stable | 0 | 0.27R | 0, +0.00 (+0.00 / +0.00) | 22 / 6 of 31 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); only 2 trades; longest drawdown 59 days = 100% of the tested period (limit 60%); only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1580 | 40.5 | +0.128 | 1.21 | 36.6R | +0.03 / +0.29 | +0.07 / +0.18 | 4/5 | +0.10 | +0.09 | stable | 6 | 0.06R | 22, +0.24 (+0.27 / -0.06) | 74 / 167 of 1321 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.1R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 🧪 lab | 1.0 | 4h | **BACKTESTING** | 461 | 35.6 | +0.128 | 1.19 | 25.1R | +0.12 / +0.15 | +0.21 / +0.02 | 3/5 | +0.09 | +0.04 | stable | 6 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 1486 / 445 of 1940 | 0 | profit factor 1.19; recovery factor 2.35 (net +59.0R / max drawdown 25.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.7R - limit 17R |
| TRD-H4-BREAKOUT | 1.0 | 1h | **BACKTESTING** | 856 | 38.7 | +0.126 | 1.2 | 46.2R | +0.05 / +0.28 | +0.17 / +0.08 | 4/5 | +0.10 | +0.09 | stable | 6 | 0.04R | 8, +0.29 (+0.48 / -1.06) | 7 / 5 of 101 | 0 | recovery factor 2.33 (net +107.8R / max drawdown 46.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.6R - limit 17R |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1681 | 37.7 | +0.126 | 1.23 | 25.5R | +0.14 / +0.10 | +0.20 / +0.04 | 5/5 | +0.10 | +0.08 | stable | 5 | 0.04R | 18, +0.27 (+0.31 / +0.14) | 121 / 61 of 303 | 0 | Monte Carlo 95% worst drawdown per 100 trades 20.7R - limit 17R |
| P03-FIB-PULLBACK-V4-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 597 | 36.7 | +0.123 | 1.19 | 34.4R | +0.15 / +0.07 | +0.10 / +0.14 | 3/5 | +0.09 | +0.05 | stable | 4 | 0.04R | 1, +0.09 (+0.09 / +0.00) | 1908 / 1343 of 3361 | 0 | profit factor 1.19; recovery factor 2.14 (net +73.6R / max drawdown 34.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.5R - limit 17R |
| donchian_breakout-VEXIT-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1569 | 37.5 | +0.123 | 1.22 | 28.8R | +0.14 / +0.09 | +0.19 / +0.04 | 5/5 | +0.10 | +0.07 | stable | 5 | 0.04R | 18, +0.27 (+0.31 / +0.14) | 36 / 44 of 199 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.3R - limit 17R |
| P01-BREAKOUT-V2-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1364 | 37.2 | +0.119 | 1.22 | 22.3R | +0.12 / +0.10 | +0.19 / +0.04 | 5/5 | +0.10 | +0.07 | stable | 6 | 0.04R | 4, +0.58 (+0.58 / +0.00) | 121 / 101 of 303 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.3R - limit 17R |
| TRD-H4-BREAKOUT-S3-S2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1853 | 39.7 | +0.115 | 1.2 | 41.6R | +0.09 / +0.17 | +0.12 / +0.12 | 4/5 | +0.09 | +0.07 | stable | 7 | 0.04R | 18, +0.00 (-0.14 / +2.45) | 155 / 305 of 1828 | 0 | Monte Carlo 95% worst drawdown per 100 trades 22.1R - limit 17R |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1250 | 36.9 | +0.114 | 1.21 | 24.5R | +0.13 / +0.08 | +0.18 / +0.03 | 4/5 | +0.09 | +0.07 | stable | 5 | 0.04R | 4, -0.02 (-0.85 / +2.45) | 57 / 43 of 163 | 0 | Monte Carlo 95% worst drawdown per 100 trades 21.4R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-FHTF-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1777 | 36.0 | +0.113 | 1.17 | 72.5R | +0.12 / +0.09 | +0.11 / +0.12 | 4/5 | +0.08 | +0.04 | stable | 7 | 0.05R | 13, +0.42 (+0.42 / +0.00) | 1974 / 1923 of 4138 | 0 | profit factor 1.17; recovery factor 2.77 (net +200.8R / max drawdown 72.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.6R - limit 17R |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 884 | 37.4 | +0.111 | 1.2 | 28.4R | +0.07 / +0.17 | +0.13 / +0.10 | 5/5 | +0.08 | +0.05 | stable | 5 | 0.06R | 7, -0.73 (-0.95 / -0.44) | 40 / 17 of 123 | 0 | profit factor 1.20; Monte Carlo 95% worst drawdown per 100 trades 22.1R - limit 17R |
| TRD-H4-PULLBACK-S4-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1632 | 39.9 | +0.107 | 1.18 | 46.4R | +0.02 / +0.27 | +0.07 / +0.14 | 4/5 | +0.09 | +0.07 | stable | 6 | 0.06R | 24, +0.14 (+0.16 / -0.06) | 115 / 260 of 2136 | 0 | profit factor 1.18; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R; longest drawdown 1204 days = 66% of the tested period (limit 55%) |
| TRD-H4-BREAKOUT | 1.0 | 30m | **BACKTESTING** | 605 | 39.5 | +0.102 | 1.16 | 28.0R | -0.08 / +0.28 | +0.18 / +0.04 | 3/5 | +0.10 | +0.05 | stable | 6 | 0.06R | 14, -0.04 (+0.04 / -1.09) | 7 / 15 of 150 | 0 | profit factor 1.16; recovery factor 2.20 (net +61.5R / max drawdown 28.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R; not profitable in BOTH train and unseen test |
| P12-LEADER-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 580 | 43.4 | +0.101 | 1.21 | 10.0R | +0.09 / +0.18 | +0.10 / +0.00 | 4/5 | +0.07 | +0.04 | ✗  look 6→5: +0.00R | 5 | 0.04R | 2, -0.49 (-0.49 / +0.00) | 0 / 4 of 59 | 0 | Monte Carlo 95% worst drawdown per 100 trades 18.6R - limit 17R |
| R4-HLHB 🧪 lab | 1.0 | 1h | **BACKTESTING** | 260 | 41.5 | +0.099 | 1.18 | 12.4R | +0.14 / +0.01 | -0.01 / +0.20 | 4/5 | +0.05 | +0.00 | ✗  rsi_n 10→8: -0.01R | 4 | 0.08R | 0, +0.00 (+0.00 / +0.00) | 120 / 63 of 190 | 0 | avg +0.10R/trade (needs +0.10R); profit factor 1.18; recovery factor 2.09 (net +25.8R / max drawdown 12.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.5R - limit 17R |
| P01-BREAKOUT-V5-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2773 | 36.2 | +0.099 | 1.18 | 61.0R | +0.11 / +0.08 | +0.16 / +0.03 | 4/5 | +0.07 | +0.05 | stable | 6 | 0.05R | 19, +0.20 (+0.23 / +0.14) | 121 / 19 of 303 | 0 | avg +0.10R/trade (needs +0.10R); profit factor 1.18; Monte Carlo 95% worst drawdown per 100 trades 22.5R - limit 17R |
| P02-EMA-PULLBACK-V4-S1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 355 | 35.5 | +0.098 | 1.14 | 21.1R | +0.13 / +0.02 | +0.04 / +0.15 | 2/5 ✗ | +0.06 | +0.01 | ✗  rsi_hi 65→52: -0.07R | 5 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 2481 / 836 of 3325 | 0 | avg +0.10R/trade (needs +0.10R); profit factor 1.14; recovery factor 1.64 (net +34.7R / max drawdown 21.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.1R - limit 17R |
| P05-RANGE-REVERSAL-V4-S1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 431 | 37.4 | +0.094 | 1.14 | 21.7R | +0.05 / +0.21 | +0.13 / +0.06 | 4/5 | +0.04 | +0.00 | ✗  bb_k 2.0→2.4: -0.02R | 5 | 0.06R | 2, -1.03 (-1.03 / +0.00) | 2563 / 0 of 2650 | 0 | avg +0.09R/trade (needs +0.10R); profit factor 1.14; max drawdown 21.7R |
| donchian_breakout-VEXIT-FDISP-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1072 | 36.3 | +0.089 | 1.16 | 22.4R | +0.04 / +0.16 | +0.07 / +0.11 | 4/5 | +0.06 | +0.02 | stable | 5 | 0.07R | 20, +0.29 (+0.27 / +0.34) | 48 / 14 of 188 | 0 | avg +0.09R/trade (needs +0.10R); profit factor 1.16; Monte Carlo 95% worst drawdown per 100 trades 22.3R - limit 17R |
| donchian_breakout-VEXIT-FDISP-S1-FNOTEXT 🧪 lab | 1.0 | 30m | **BACKTESTING** | 182 | 36.8 | +0.089 | 1.15 | 27.9R | -0.18 / +0.38 | -0.13 / +0.33 | 3/5 | +0.01 | -0.05 | ✗  f_ext 2.0→1.6: -0.11R | 4 | 0.12R | 4, -0.23 (+0.08 / -1.16) | 21 / 10 of 46 | 0 | avg +0.09R/trade (needs +0.10R); profit factor 1.15; recovery factor 0.58 (net +16.2R / max drawdown 27.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.5R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1142 | 36.6 | +0.088 | 1.15 | 23.3R | +0.03 / +0.17 | +0.06 / +0.12 | 3/5 | +0.05 | +0.02 | stable | 5 | 0.07R | 21, +0.39 (+0.41 / +0.34) | 124 / 30 of 283 | 0 | avg +0.09R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 23.5R - limit 17R |
| donchian_breakout-VEXIT-S4-FRETEST-S3 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2044 | 35.8 | +0.085 | 1.16 | 44.6R | +0.07 / +0.11 | +0.13 / +0.04 | 3/5 | +0.06 | +0.04 | stable | 6 | 0.04R | 10, +0.49 (+0.30 / +0.78) | 151 / 87 of 383 | 0 | avg +0.09R/trade (needs +0.10R); profit factor 1.16; Monte Carlo 95% worst drawdown per 100 trades 22.5R - limit 17R |
| P01-BREAKOUT-V2-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1841 | 35.5 | +0.083 | 1.15 | 41.7R | +0.08 / +0.08 | +0.17 / -0.01 | 3/5 | +0.06 | +0.04 | stable | 6 | 0.04R | 8, +0.73 (+0.98 / -1.06) | 198 / 157 of 478 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 24.1R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1991 | 35.1 | +0.083 | 1.12 | 94.6R | +0.09 / +0.07 | +0.10 / +0.06 | 3/5 | +0.05 | +0.01 | stable | 6 | 0.05R | 13, +0.44 (+0.44 / +0.00) | 3003 / 3054 of 6430 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.12; recovery factor 1.76 (net +166.0R / max drawdown 94.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.1R - limit 17R |
| donchian_breakout-VEXIT-S4-FRETEST-S4 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2417 | 35.5 | +0.082 | 1.15 | 65.7R | +0.09 / +0.06 | +0.15 / -0.01 | 3/5 | +0.06 | +0.03 | stable | 5 | 0.05R | 28, +0.44 (+0.58 / +0.01) | 147 / 83 of 436 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 22.9R - limit 17R |
| donchian_breakout-VEXIT-S4-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1677 | 35.2 | +0.081 | 1.15 | 43.7R | +0.09 / +0.06 | +0.17 / -0.01 | 3/5 | +0.06 | +0.04 | stable | 4 | 0.04R | 5, +0.57 (+0.10 / +2.45) | 95 / 67 of 264 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R |
| P01-BREAKOUT-V5-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 3772 | 35.3 | +0.081 | 1.15 | 75.4R | +0.08 / +0.08 | +0.13 / +0.03 | 4/5 | +0.05 | +0.03 | stable | 7 | 0.05R | 28, +0.19 (+0.14 / +0.32) | 198 / 23 of 478 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 23.1R - limit 17R |
| P07-SQUEEZE-RETEST-V1-S2 🧪 lab | 1.0 | 4h | **BACKTESTING** | 2475 | 34.3 | +0.080 | 1.15 | 48.5R | +0.10 / +0.04 | +0.08 / +0.08 | 5/5 | +0.04 | +0.01 | stable | 6 | 0.06R | 16, +0.35 (+0.35 / +0.00) | 8412 / 4275 of 12905 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 21.6R - limit 17R |
| P01-BREAKOUT-V2-FDISP-FRETEST 🧪 lab | 1.0 | 15m | **BACKTESTING** | 1319 | 37.1 | +0.079 | 1.14 | 49.6R | +0.03 / +0.15 | +0.05 / +0.10 | 4/5 | +0.04 | -0.01 | stable | 5 | 0.09R | 13, +0.58 (+0.72 / -1.05) | 133 / 65 of 224 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.14; recovery factor 2.11 (net +104.8R / max drawdown 49.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.0R - limit 17R |
| P02-EMA-PULLBACK-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 323 | 35.0 | +0.078 | 1.11 | 19.3R | +0.11 / +0.02 | +0.04 / +0.11 | 2/5 ✗ | +0.04 | -0.01 | stable | 3 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 1157 / 331 of 1496 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.11; recovery factor 1.30 (net +25.1R / max drawdown 19.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.8R - limit 17R |
| P07-SQUEEZE-RETEST-V3 🧪 lab | 1.0 | 4h | **BACKTESTING** | 257 | 36.6 | +0.077 | 1.13 | 19.4R | +0.08 / +0.06 | +0.07 / +0.08 | 3/5 | +0.05 | +0.02 | stable | 5 | 0.05R | 2, +0.10 (+1.24 / -1.05) | 51 / 63 of 130 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.13; recovery factor 1.02 (net +19.8R / max drawdown 19.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.0R - limit 17R |
| P01-BREAKOUT-V2-FRETEST 🧪 lab | 1.0 | 15m | **BACKTESTING** | 1887 | 36.6 | +0.075 | 1.13 | 62.8R | +0.03 / +0.14 | +0.05 / +0.10 | 4/5 | +0.03 | -0.02 | stable | 6 | 0.09R | 24, +0.18 (+0.63 / -0.94) | 221 / 115 of 401 | 0 | avg +0.08R/trade (needs +0.10R); profit factor 1.13; recovery factor 2.27 (net +142.4R / max drawdown 62.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.1R - limit 17R |
| P07-SQUEEZE-RETEST-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 736 | 34.9 | +0.075 | 1.11 | 37.6R | -0.03 / +0.31 | +0.10 / +0.05 | 3/5 | +0.04 | +0.00 | stable | 5 | 0.06R | 3, -0.26 (+0.13 / -1.05) | 313 / 172 of 510 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.11; recovery factor 1.46 (net +55.0R / max drawdown 37.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 1067 | 39.4 | +0.073 | 1.11 | 63.9R | -0.04 / +0.20 | +0.00 / +0.15 | 3/5 | +0.02 | -0.00 | stable | 6 | 0.09R | 21, -0.19 (-0.14 / -1.11) | 7 / 14 of 101 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.11; recovery factor 1.22 (net +78.2R / max drawdown 63.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.3R - limit 17R; longest drawdown 1275 days = 71% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FRETEST 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2122 | 35.0 | +0.069 | 1.12 | 57.1R | +0.08 / +0.05 | +0.15 / -0.02 | 3/5 | +0.04 | +0.02 | stable | 6 | 0.04R | 26, +0.15 (+0.20 / +0.01) | 75 / 72 of 332 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.12; recovery factor 2.55 (net +145.7R / max drawdown 57.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.6R - limit 17R |
| P01-BREAKOUT-V2-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1212 | 36.0 | +0.068 | 1.12 | 37.4R | -0.01 / +0.17 | +0.08 / +0.06 | 3/5 | +0.04 | +0.00 | stable | 6 | 0.06R | 13, +0.42 (+0.67 / -0.92) | 222 / 114 of 475 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.12; recovery factor 2.21 (net +82.6R / max drawdown 37.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.3R - limit 17R; not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 372 | 36.0 | +0.067 | 1.1 | 25.3R | +0.01 / +0.21 | +0.11 / +0.03 | 4/5 | +0.02 | -0.02 | ✗  bb_k 2.0→2.4: -0.01R | 5 | 0.07R | 2, -1.03 (-1.03 / +0.00) | 616 / 0 of 677 | 0 | avg +0.07R/trade (needs +0.10R); profit factor 1.10; max drawdown 25.3R |
| donchian_breakout-VEXIT-S4-FRETEST-S3 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1752 | 35.0 | +0.064 | 1.11 | 35.9R | +0.03 / +0.12 | +0.05 / +0.08 | 4/5 | +0.03 | -0.00 | stable | 5 | 0.06R | 20, -0.34 (-0.16 / -0.52) | 123 / 43 of 307 | 0 | avg +0.06R/trade (needs +0.10R); profit factor 1.11; Monte Carlo 95% worst drawdown per 100 trades 23.8R - limit 17R |
| TRD-H4-PULLBACK-S4-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2763 | 40.2 | +0.060 | 1.1 | 67.6R | -0.01 / +0.18 | +0.00 / +0.11 | 4/5 | +0.02 | -0.02 | stable | 6 | 0.08R | 55, -0.21 (-0.28 / +0.86) | 69 / 271 of 1196 | 0 | avg +0.06R/trade (needs +0.10R); profit factor 1.10; recovery factor 2.43 (net +164.6R / max drawdown 67.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.2R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2718 | 40.0 | +0.059 | 1.1 | 65.5R | -0.01 / +0.17 | +0.01 / +0.10 | 4/5 | +0.02 | -0.01 | stable | 7 | 0.08R | 54, -0.20 (-0.26 / +0.86) | 47 / 187 of 780 | 0 | avg +0.06R/trade (needs +0.10R); profit factor 1.10; recovery factor 2.44 (net +159.5R / max drawdown 65.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.0R - limit 17R; longest drawdown 1326 days = 73% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1217 | 38.6 | +0.059 | 1.1 | 49.4R | -0.05 / +0.18 | +0.04 / +0.08 | 2/5 ✗ | +0.03 | -0.02 | stable | 6 | 0.06R | 24, +0.26 (+0.38 / -1.08) | 57 / 92 of 604 | 0 | avg +0.06R/trade (needs +0.10R); profit factor 1.10; recovery factor 1.45 (net +71.6R / max drawdown 49.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.7R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4 🧪 lab | 1.0 | 1h | **BACKTESTING** | 958 | 40.0 | +0.053 | 1.1 | 29.4R | +0.05 / +0.05 | +0.01 / +0.10 | 3/5 | +0.03 | +0.00 | stable | 4 | 0.04R | 9, -0.25 (-0.25 / +0.00) | 20 / 63 of 270 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.10; recovery factor 1.72 (net +50.5R / max drawdown 29.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.2R - limit 17R |
| TRD-H4-BREAKOUT-FDISP-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 1002 | 38.4 | +0.052 | 1.08 | 54.0R | -0.05 / +0.16 | -0.03 / +0.13 | 3/5 | +0.00 | -0.04 | stable | 5 | 0.09R | 19, -0.13 (-0.08 / -1.11) | 3 / 6 of 54 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 0.97 (net +52.1R / max drawdown 54.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.2R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP-S1-S1 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2524 | 35.3 | +0.052 | 1.09 | 55.6R | +0.06 / +0.03 | +0.08 / +0.02 | 4/5 | +0.01 | -0.04 | stable | 6 | 0.07R | 25, +0.29 (+0.43 / -0.30) | 312 / 164 of 697 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.09; recovery factor 2.34 (net +130.4R / max drawdown 55.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.9R - limit 17R |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 373 | 33.0 | +0.051 | 1.07 | 27.0R | +0.04 / +0.08 | +0.08 / +0.02 | 2/5 ✗ | +0.02 | -0.04 | ✗  stop atr 1.5→1.2: -0.01R | 5 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 885 / 364 of 1256 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.07; recovery factor 0.71 (net +19.2R / max drawdown 27.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.3R - limit 17R |
| P01-BREAKOUT-V2-FDISP 🧪 lab | 1.0 | 30m | **BACKTESTING** | 947 | 36.6 | +0.050 | 1.08 | 62.0R | -0.05 / +0.19 | +0.02 / +0.08 | 3/5 | -0.01 | -0.07 | stable | 5 | 0.11R | 9, +0.60 (+0.60 / +0.00) | 133 / 61 of 283 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 0.77 (net +47.8R / max drawdown 62.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-S1 🧪 lab | 1.0 | 1h | **BACKTESTING** | 2004 | 34.5 | +0.046 | 1.08 | 52.9R | +0.04 / +0.07 | +0.05 / +0.04 | 4/5 | +0.00 | -0.04 | stable | 4 | 0.07R | 6, +0.07 (+0.07 / +0.00) | 312 / 247 of 697 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 1.74 (net +91.8R / max drawdown 52.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R |
| P01-BREAKOUT-V2-FDISP-S1 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1369 | 35.5 | +0.046 | 1.08 | 67.0R | -0.03 / +0.16 | +0.02 / +0.07 | 3/5 | -0.01 | -0.08 | stable | 5 | 0.11R | 9, +0.60 (+0.60 / +0.00) | 303 / 159 of 617 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 0.95 (net +63.4R / max drawdown 67.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.9R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FDISP 🧪 lab | 1.0 | 30m | **BACKTESTING** | 967 | 36.3 | +0.041 | 1.07 | 42.6R | -0.02 / +0.11 | +0.06 / +0.02 | 3/5 | -0.02 | -0.07 | stable | 5 | 0.10R | 10, -0.56 (-0.47 / -0.77) | 40 / 17 of 123 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 0.93 (net +39.6R / max drawdown 42.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.8R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-S2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 2030 | 38.8 | +0.041 | 1.07 | 70.7R | -0.03 / +0.16 | +0.00 / +0.08 | 3/5 | +0.01 | -0.02 | ✗  stop atr 2.0→1.6: -0.01R | 6 | 0.06R | 33, +0.10 (+0.00 / +1.70) | 300 / 608 of 3532 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 1.17 (net +83.0R / max drawdown 70.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.0R - limit 17R; longest drawdown 1448 days = 80% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 259 | 32.8 | +0.039 | 1.05 | 49.6R | +0.04 / +0.04 | +0.04 / +0.04 | 3/5 ✗ | +0.00 | -0.05 | stable | 3 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 736 / 407 of 1156 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.20 (net +10.1R / max drawdown 49.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.7R - limit 17R; longest drawdown 2057 days = 63% of the tested period (limit 55%) |
| donchian_breakout-VEXIT-S4-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1230 | 34.4 | +0.036 | 1.06 | 40.0R | -0.00 / +0.09 | +0.06 / +0.01 | 4/5 | +0.00 | -0.03 | stable | 4 | 0.06R | 14, -0.08 (+0.10 / -0.26) | 67 / 32 of 205 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.06; recovery factor 1.11 (net +44.3R / max drawdown 40.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.3R - limit 17R; not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 809 | 35.5 | +0.035 | 1.06 | 35.2R | -0.03 / +0.19 | +0.05 / +0.01 | 2/5 ✗ | +0.01 | -0.04 | ✗  stop atr 1.5→1.2: -0.01R | 5 | 0.06R | 3, -0.28 (+0.11 / -1.05) | 313 / 172 of 510 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.06; recovery factor 0.81 (net +28.4R / max drawdown 35.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.1R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP 🧪 lab | 1.0 | 15m | **BACKTESTING** | 764 | 37.7 | +0.034 | 1.05 | 37.1R | -0.07 / +0.13 | -0.02 / +0.09 | 3/5 | -0.01 | -0.03 | stable | 4 | 0.09R | 17, -0.23 (-0.18 / -1.09) | 0 / 4 of 25 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.71 (net +26.2R / max drawdown 37.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.2R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1475 | 34.5 | +0.034 | 1.06 | 38.9R | +0.00 / +0.08 | +0.03 / +0.03 | 3/5 | -0.00 | -0.04 | stable | 5 | 0.07R | 32, +0.49 (+0.63 / +0.09) | 92 / 27 of 324 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.06; recovery factor 1.28 (net +50.0R / max drawdown 38.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.3R - limit 17R; longest drawdown 1095 days = 61% of the tested period (limit 55%) |
| TRD-H4-BREAKOUT-noT4 | 1.0 | 1h | **BACKTESTING** | 2732 | 36.8 | +0.031 | 1.05 | 77.2R | +0.03 / +0.04 | +0.09 / -0.04 | 4/5 | +0.01 | -0.02 | ✗  stop atr 2.0→1.6: -0.01R | 5 | 0.05R | 29, +0.56 (+0.31 / +1.75) | 119 / 341 of 680 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 1.10 (net +84.7R / max drawdown 77.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.6R - limit 17R |
| donchian_breakout-VEXIT-FDISP-S1 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1866 | 34.3 | +0.031 | 1.05 | 51.0R | +0.03 / +0.04 | +0.06 / -0.01 | 4/5 | -0.01 | -0.06 | stable | 4 | 0.07R | 21, -0.20 (-0.17 / -0.30) | 121 / 61 of 303 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 1.13 (net +57.7R / max drawdown 51.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.0R - limit 17R |
| TRD-H4-BREAKOUT-S2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2170 | 39.6 | +0.028 | 1.05 | 113.0R | -0.06 / +0.13 | +0.01 / +0.04 | 3/5 | -0.00 | -0.04 | ✗  stop atr 2.0→1.6: -0.03R | 7 | 0.09R | 42, +0.08 (+0.10 / -0.11) | 51 / 92 of 370 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.55 (net +61.7R / max drawdown 113.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.5R - limit 17R; longest drawdown 1538 days = 85% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2081 | 39.5 | +0.026 | 1.04 | 95.1R | -0.03 / +0.12 | -0.02 / +0.07 | 3/5 | -0.02 | -0.05 | ✗  stop atr 2.0→1.6: -0.00R | 5 | 0.08R | 41, -0.19 (-0.23 / +0.54) | 22 / 121 of 366 | 0 | avg +0.03R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.58 (net +55.1R / max drawdown 95.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.8R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK | 1.0 | 1h | **BACKTESTING** | 828 | 37.6 | +0.024 | 1.04 | 44.3R | +0.02 / +0.02 | -0.04 / +0.10 | 3/5 | -0.00 | -0.03 | ✗  stop atr 2.0→1.6: -0.00R | 3 | 0.04R | 7, -0.54 (-0.54 / +0.00) | 14 / 44 of 179 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.45 (net +19.8R / max drawdown 44.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.5R - limit 17R; longest drawdown 2068 days = 62% of the tested period (limit 55%) |
| P01-BREAKOUT-V5-FDISP-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1918 | 34.5 | +0.024 | 1.04 | 62.0R | +0.01 / +0.04 | +0.02 / +0.03 | 2/5 ✗ | -0.01 | -0.05 | ✗  stop atr 2.0→1.6: -0.01R | 5 | 0.07R | 21, +0.34 (+0.19 / +0.83) | 133 / 15 of 283 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.73 (net +45.4R / max drawdown 62.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.0R - limit 17R; longest drawdown 1108 days = 61% of the tested period (limit 55%) |
| TRD-H4-BREAKOUT-FDISP 🧪 lab | 1.0 | 15m | **BACKTESTING** | 743 | 37.1 | +0.023 | 1.03 | 36.0R | -0.10 / +0.14 | -0.03 / +0.08 | 3/5 | -0.01 | -0.05 | stable | 4 | 0.09R | 14, -0.04 (-0.04 / +0.00) | 0 / 4 of 21 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.48 (net +17.2R / max drawdown 36.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.4R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FRETEST-S4 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1762 | 33.9 | +0.021 | 1.04 | 42.6R | -0.02 / +0.08 | +0.02 / +0.02 | 3/5 | -0.02 | -0.05 | stable | 4 | 0.07R | 45, +0.27 (+0.41 / -0.09) | 142 / 36 of 431 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.87 (net +37.0R / max drawdown 42.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.7R - limit 17R; longest drawdown 1367 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK | 1.0 | 15m | **BACKTESTING** | 1998 | 38.7 | +0.019 | 1.03 | 108.9R | -0.06 / +0.15 | -0.04 / +0.07 | 3/5 | -0.02 | -0.04 | stable | 4 | 0.09R | 38, -0.09 (-0.12 / +0.54) | 16 / 95 of 274 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.34 (net +37.3R / max drawdown 108.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.9R - limit 17R; longest drawdown 1706 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FRETEST 🧪 lab | 1.0 | 15m | **BACKTESTING** | 4107 | 34.7 | +0.019 | 1.03 | 123.4R | +0.02 / +0.02 | +0.01 / +0.03 | 3/5 | -0.03 | -0.09 | ✗  stop atr 2.0→1.6: -0.01R | 5 | 0.10R | 56, +0.22 (+0.34 / -0.07) | 221 / 40 of 401 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.64 (net +78.5R / max drawdown 123.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.2R - limit 17R |
| TRD-H4-PULLBACK-S4 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1162 | 37.3 | +0.017 | 1.03 | 69.8R | -0.07 / +0.18 | +0.00 / +0.03 | 3/5 | -0.01 | -0.03 | stable | 4 | 0.06R | 16, -0.07 (+0.08 / -1.07) | 34 / 106 of 539 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.29 (net +20.2R / max drawdown 69.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.6R - limit 17R; longest drawdown 1609 days = 89% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FDISP-FRETEST 🧪 lab | 1.0 | 15m | **BACKTESTING** | 2910 | 34.8 | +0.013 | 1.02 | 110.6R | -0.00 / +0.03 | +0.00 / +0.02 | 2/5 ✗ | -0.04 | -0.09 | ✗  stop atr 2.0→1.6: -0.02R | 4 | 0.10R | 35, +0.34 (+0.33 / +0.40) | 133 / 23 of 224 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.34 (net +37.8R / max drawdown 110.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.0R - limit 17R; longest drawdown 1035 days = 57% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP 🧪 lab | 1.0 | 1h | **BACKTESTING** | 1506 | 33.3 | +0.012 | 1.02 | 40.2R | -0.01 / +0.06 | +0.03 / -0.01 | 3/5 | -0.03 | -0.07 | ✗  vol_x 1.5→1.2: -0.00R | 4 | 0.07R | 5, -0.41 (-0.41 / +0.00) | 121 / 101 of 303 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.46 (net +18.4R / max drawdown 40.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.4R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3 🧪 lab | 1.0 | 30m | **BACKTESTING** | 868 | 36.3 | +0.011 | 1.02 | 76.3R | -0.13 / +0.23 | -0.01 / +0.03 | 3/5 | +0.00 | -0.02 | stable | 3 | 0.06R | 16, -0.17 (-0.10 / -1.09) | 15 / 19 of 200 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.13 (net +10.0R / max drawdown 76.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.2R - limit 17R; longest drawdown 1778 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP-S1 🧪 lab | 1.0 | 30m | **BACKTESTING** | 1236 | 35.3 | +0.005 | 1.01 | 81.1R | -0.09 / +0.13 | -0.02 / +0.04 | 2/5 ✗ | -0.06 | -0.13 | ✗  stop atr 2.0→1.6: -0.04R | 3 | 0.11R | 26, +0.27 (+0.32 / +0.08) | 124 / 30 of 283 | 0 | avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.07 (net +5.8R / max drawdown 81.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP | 1.0 | 30m | **BACKTESTING** | 1159 | 34.9 | +0.004 | 1.01 | 75.1R | -0.09 / +0.12 | -0.03 / +0.04 | 2/5 ✗ | -0.06 | -0.13 | ✗  stop atr 2.0→1.6: -0.04R | 3 | 0.11R | 24, +0.23 (+0.27 / +0.08) | 48 / 14 of 188 | 0 | avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.07 (net +5.0R / max drawdown 75.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.4R - limit 17R; longest drawdown 1621 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FRETEST 🧪 lab | 1.0 | 30m | **BACKTESTING** | 2639 | 34.0 | +0.004 | 1.01 | 75.6R | -0.01 / +0.02 | +0.02 / -0.01 | 3/5 | -0.04 | -0.07 | ✗  stop atr 2.0→1.6: -0.02R | 4 | 0.07R | 33, +0.52 (+0.56 / +0.39) | 222 / 29 of 475 | 0 | avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.14 (net +10.4R / max drawdown 75.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S6-OB-FVG | 1.0 | 15m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  ob_bars 20→16: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 2 / 0 of 2 | 0 | only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| S6-OB-FVG-5M | 1.0 | 15m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  ob_bars 20→16: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 2 / 0 of 2 | 0 | only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| S7-SILVER-BULLET-5M | 1.0 | 15m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  sweep_bars 8→6: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 10 / 5 of 16 | 0 | only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-BREAKOUT | 1.0 | 5m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  stop buffer_atr 0.0→0.0: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; recovery factor - (net +0.0R / max drawdown 0.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades - - limit 17R; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-BREAKOUT-noCVD | 1.0 | 5m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  stop buffer_atr 0.0→0.0: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; recovery factor - (net +0.0R / max drawdown 0.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades - - limit 17R; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-APLUS | 1.0 | 5m | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  stop buffer_atr 0.0→0.0: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 3 | 0 | only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; recovery factor - (net +0.0R / max drawdown 0.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades - - limit 17R; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V3 🧪 lab | 1.0 | 4h | **BACKTESTING** | 0 | 0.0 | +0.000 | 0.0 | 0.0R | +0.00 / +0.00 | +0.00 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  dev 2.0→1.6: +0.00R | 0 | - | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| S7-SILVER-BULLET | 1.0 | 15m | **BACKTESTING** | 7 | 28.6 | -0.001 | 1.0 | 3.6R | +0.89 / -1.19 | +1.65 / -1.24 | 0/5 ✗ | -0.14 | -0.27 | ✗  sweep_bars 8→6: -0.59R | 0 | 0.33R | 0, +0.00 (+0.00 / +0.00) | 10 / 5 of 16 | 0 | not cost-viable: fees + slippage 0.33R per trade (stop must be ≥ 4x the round-trip cost); only 7 trades; avg -0.00R/trade (needs +0.10R); profit factor 1.00; longest drawdown 626 days = 69% of the tested period (limit 60%); only 3 unseen-test trades; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 5 | 40.0 | -0.009 | 0.98 | 3.2R | -0.16 / +0.22 | -0.15 / +0.20 | 0/5 ✗ | -0.03 | -0.06 | ✗  stop max_width_atr 3.0→2.4: -1.04R | 0 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 73 / 29 of 103 | 0 | only 5 trades; avg -0.01R/trade (needs +0.10R); profit factor 0.98; longest drawdown 3186 days = 100% of the tested period (limit 60%); only 2 unseen-test trades; not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V2 🧪 lab | 1.0 | 30m | **BACKTESTING** | 13 | 38.5 | -0.011 | 0.98 | 3.8R | +0.00 / -0.01 | -0.14 / +0.67 | 0/5 ✗ | -0.04 | -0.07 | ✗  stop atr 2.0→1.6: -0.23R | 1 | 0.06R | 2, -1.02 (-1.02 / +0.00) | 0 / 2 of 6 | 0 | only 13 trades; avg -0.01R/trade (needs +0.10R); profit factor 0.98; longest drawdown 78 days = 93% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| macd_trend_cross | 1.0 | 4h | **BACKTESTING** | 29 | 51.7 | -0.018 | 0.97 | 4.5R | +0.13 / -0.42 | +0.31 / -0.37 | 2/5 ✗ | -0.04 | -0.07 | ✗  time_stop_bars 40→32: -0.04R | 2 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 209 / 9 of 223 | 0 | only 29 trades; avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.11 (net -0.5R / max drawdown 4.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R; only 8 unseen-test trades; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG-noSMC | 1.0 | 30m | **BACKTESTING** | 16 | 43.8 | -0.095 | 0.81 | 4.0R | +0.07 / -0.19 | -0.20 / -0.03 | 0/5 ✗ | -0.27 | -0.34 | ✗  stop buffer_atr 0.2→0.24: -0.19R | 1 | 0.12R | 0, +0.00 (+0.00 / +0.00) | 281 / 105 of 527 | 0 | only 16 trades; avg -0.09R/trade (needs +0.10R); profit factor 0.81; not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V2 🧪 lab | 1.0 | 15m | **BACKTESTING** | 13 | 38.5 | -0.144 | 0.74 | 3.5R | +0.00 / -0.14 | -0.06 / -1.17 | 0/5 ✗ | -0.18 | -0.22 | ✗  fund_lo 0.01→0.008: -0.32R | 0 | 0.08R | 1, +0.10 (+0.10 / +0.00) | 0 / 2 of 4 | 0 | only 13 trades; avg -0.14R/trade (needs +0.10R); profit factor 0.74; longest drawdown 83 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-B-SWEEP-noCVD | 1.0 | 5m | **BACKTESTING** | 46 | 47.8 | -0.160 | 0.68 | 11.6R | +0.00 / -0.16 | -0.12 / -0.19 | 0/5 ✗ | -0.17 | -0.30 | ✗  stop buffer_atr 0.0→0.0: -0.16R | 1 | 0.45R | 9, -0.20 (-0.16 / -0.51) | 0 / 0 of 32 | 0 | not cost-viable: fees + slippage 0.45R per trade (stop must be ≥ 4x the round-trip cost); only 46 trades; avg -0.16R/trade (needs +0.15R); profit factor 0.68; max drawdown 11.6R; longest drawdown 110 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P10-CROWDING-FADE-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 3 | 33.3 | -0.173 | 0.75 | 2.1R | +0.00 / -0.17 | -0.17 / +0.00 | 0/5 ✗ | -0.20 | -0.22 | ✗  stop atr 2.0→2.4: -0.20R | 0 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 1 / 0 of 8 | 0 | only 3 trades; avg -0.17R/trade (needs +0.10R); profit factor 0.75; longest drawdown 58 days = 100% of the tested period (limit 60%); only 3 unseen-test trades; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 5 | 40.0 | -0.176 | 0.72 | 3.2R | -0.47 / +0.27 | -0.46 / +0.25 | 0/5 ✗ | -0.20 | -0.23 | ✗  stop max_width_atr 3.0→2.4: -1.04R | 0 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 73 / 29 of 103 | 0 | only 5 trades; avg -0.18R/trade (needs +0.10R); profit factor 0.72; longest drawdown 3186 days = 100% of the tested period (limit 60%); only 2 unseen-test trades; not profitable in BOTH train and unseen test |
| S7-SILVER-BULLET-noSMC | 1.0 | 15m | **BACKTESTING** | 22 | 36.4 | -0.188 | 0.77 | 7.9R | -0.20 / -0.17 | +1.42 / -0.79 | 2/5 ✗ | -0.96 | -0.79 | ✗  stop buffer_atr 0.2→0.24: -0.57R | 0 | 0.28R | 1, -1.23 (+0.00 / -1.23) | 27 / 9 of 40 | 0 | not cost-viable: fees + slippage 0.28R per trade (stop must be ≥ 4x the round-trip cost); only 22 trades; avg -0.19R/trade (needs +0.10R); profit factor 0.77; longest drawdown 1652 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-B-APLUS | 1.0 | 15m | **BACKTESTING** | 79 | 39.2 | -0.247 | 0.58 | 19.5R | -0.43 / -0.16 | -0.23 / -0.27 | 0/5 ✗ | -0.48 | -0.30 | ✗  stop buffer_atr 0.0→0.0: -0.25R | 1 | 0.18R | 2, +0.07 (+0.07 / +0.00) | 0 / 0 of 14 | 0 | only 79 trades; avg -0.25R/trade (needs +0.15R); profit factor 0.58; max drawdown 19.5R; longest drawdown 688 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-A-GRADED | 1.0 | 5m | **BACKTESTING** | 72 | 41.7 | -0.260 | 0.58 | 21.0R | -0.22 / -0.36 | -0.27 / -0.25 | 1/5 ✗ | -0.37 | -0.33 | ✗  time_stop_bars 48→38: -0.28R | 1 | 0.18R | 7, -0.09 (-0.31 / +0.47) | 0 / 0 of 14 | 0 | only 72 trades; avg -0.26R/trade (needs +0.15R); profit factor 0.58; recovery factor -0.89 (net -18.7R / max drawdown 21.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.8R - limit 17R; longest drawdown 725 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V2 🧪 lab | 1.0 | 1h | **BACKTESTING** | 11 | 36.4 | -0.308 | 0.51 | 4.3R | -0.57 / +0.15 | -0.79 / +0.27 | 0/5 ✗ | -0.34 | -0.37 | ✗  stop max_width_atr 3.0→2.4: -0.47R | 0 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 59 / 28 of 88 | 0 | only 11 trades; avg -0.31R/trade (needs +0.10R); profit factor 0.51; longest drawdown 3139 days = 100% of the tested period (limit 60%); only 4 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-A-APLUS | 1.0 | 5m | **BACKTESTING** | 58 | 37.9 | -0.311 | 0.53 | 20.4R | -0.29 / -0.39 | -0.22 / -0.35 | 2/5 ✗ | -0.28 | -0.26 | ✗  time_stop_bars 48→38: -0.34R | 1 | 0.18R | 4, +0.30 (+0.24 / +0.47) | 0 / 0 of 9 | 0 | only 58 trades; avg -0.31R/trade (needs +0.15R); profit factor 0.53; recovery factor -0.89 (net -18.1R / max drawdown 20.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.6R - limit 17R; longest drawdown 725 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP-5M | 1.0 | 30m | **BACKTESTING** | 6 | 33.3 | -0.331 | 0.61 | 3.2R | +1.21 / -0.64 | -0.30 / -0.36 | 0/5 ✗ | -0.56 | -0.67 | ✗  stop buffer_atr 0.2→0.24: -0.53R | 0 | 0.27R | 0, +0.00 (+0.00 / +0.00) | 35 / 71 of 119 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); only 6 trades; avg -0.33R/trade (needs +0.10R); profit factor 0.61; longest drawdown 365 days = 100% of the tested period (limit 60%); only 5 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-A-PULLBACK | 1.0 | 5m | **BACKTESTING** | 13 | 38.5 | -0.558 | 0.24 | 7.2R | -0.50 / -1.29 | -0.62 / -0.54 | 0/5 ✗ | -0.69 | -0.44 | ✗  stop buffer_atr 0.0→0.0: -0.56R | 0 | 0.20R | 1, +0.86 (+0.86 / +0.00) | 0 / 0 of 3 | 0 | only 13 trades; avg -0.56R/trade (needs +0.15R); profit factor 0.24; recovery factor -1.00 (net -7.2R / max drawdown 7.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 68.8R - limit 17R; longest drawdown 680 days = 100% of the tested period (limit 55%); only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-A-PULLBACK-LDN | 1.0 | 5m | **BACKTESTING** | 22 | 36.4 | -0.576 | 0.27 | 12.7R | -0.57 / -0.60 | -0.66 / -0.55 | 0/5 ✗ | -0.57 | -0.67 | ✗  stop buffer_atr 0.0→0.0: -0.58R | 0 | 0.25R | 1, +0.86 (+0.86 / +0.00) | 0 / 0 of 3 | 0 | only 22 trades; avg -0.58R/trade (needs +0.15R); profit factor 0.27; recovery factor -1.00 (net -12.7R / max drawdown 12.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 72.7R - limit 17R; longest drawdown 709 days = 100% of the tested period (limit 55%); only 4 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-A-PULLBACK-CVD | 1.0 | 5m | **BACKTESTING** | 11 | 36.4 | -0.589 | 0.22 | 6.5R | -0.52 / -1.29 | -1.16 / -0.46 | 0/5 ✗ | -0.69 | -0.44 | ✗  stop buffer_atr 0.0→0.0: -0.59R | 0 | 0.18R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 11 trades; avg -0.59R/trade (needs +0.15R); profit factor 0.22; recovery factor -1.00 (net -6.5R / max drawdown 6.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 72.8R - limit 17R; longest drawdown 680 days = 100% of the tested period (limit 55%); only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| PB-C-GRADED | 1.0 | 5m | **BACKTESTING** | 6 | 33.3 | -0.623 | 0.2 | 3.7R | -0.52 / -1.15 | -1.17 / +0.47 | 0/5 ✗ | -0.35 | -1.23 | ✗  stop buffer_atr 0.0→0.0: -0.62R | 0 | 0.21R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 3 | 0 | only 6 trades; avg -0.62R/trade (needs +0.15R); profit factor 0.20; recovery factor -1.00 (net -3.7R / max drawdown 3.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 75.1R - limit 17R; longest drawdown 628 days = 100% of the tested period (limit 55%); only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG | 1.0 | 30m | **BACKTESTING** | 9 | 11.1 | -0.653 | 0.38 | 5.9R | -0.24 / -1.17 | -1.22 / -0.37 | 0/5 ✗ | -0.67 | -0.75 | ✗  sweep_bars 20→24: -0.73R | 0 | 0.24R | 0, +0.00 (+0.00 / +0.00) | 24 / 3 of 31 | 0 | only 9 trades; avg -0.65R/trade (needs +0.10R); profit factor 0.38; longest drawdown 916 days = 100% of the tested period (limit 60%); only 4 unseen-test trades; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG | 1.0 | 15m | **BACKTESTING** | 12 | 25.0 | -0.839 | 0.34 | 10.1R | -0.46 / -2.75 | -0.88 / -0.79 | 1/5 ✗ | -0.96 | -1.31 | ✗  stop buffer_atr 0.2→0.16: -3.30R | 0 | 0.34R | 0, +0.00 (+0.00 / +0.00) | 22 / 6 of 31 | 0 | not cost-viable: fees + slippage 0.34R per trade (stop must be ≥ 4x the round-trip cost); only 12 trades; avg -0.84R/trade (needs +0.10R); profit factor 0.34; max drawdown 10.1R; longest drawdown 1063 days = 100% of the tested period (limit 60%); only 2 unseen-test trades; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V3 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1 | 0.0 | -1.020 | 0.0 | 1.0R | -1.02 / +0.00 | -1.02 / +0.00 | 0/5 ✗ | -1.03 | -1.04 | ✗  n 20→16: -1.02R | 0 | 0.02R | 0, +0.00 (+0.00 / +0.00) | 11 / 0 of 11 | 0 | only 1 trades; avg -1.02R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V1 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1 | 0.0 | -1.089 | 0.0 | 1.1R | +0.00 / -1.09 | +0.00 / -1.09 | 0/5 ✗ | -1.13 | -1.18 | ✗  stop atr 1.5→1.2: -1.11R | 0 | 0.11R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 1 trades; avg -1.09R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V4 🧪 lab | 1.0 | 4h | **BACKTESTING** | 1 | 0.0 | -1.089 | 0.0 | 1.1R | +0.00 / -1.09 | +0.00 / -1.09 | 0/5 ✗ | -1.13 | -1.18 | ✗  stop atr 1.5→1.2: -1.11R | 0 | 0.11R | 0, +0.00 (+0.00 / +0.00) | 0 / 0 of 0 | 0 | only 1 trades; avg -1.09R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG-5M | 1.0 | 30m | **BACKTESTING** | 1 | 0.0 | -1.208 | 0.0 | 1.2R | -1.21 / +0.00 | -1.21 / +0.00 | 0/5 ✗ | +0.00 | +0.00 | ✗  stop buffer_atr 0.2→0.16: -1.21R | 0 | 0.27R | 0, +0.00 (+0.00 / +0.00) | 24 / 3 of 31 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); only 1 trades; avg -1.21R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V3 🧪 lab | 1.0 | 4h | **FAILED** | 156 | 39.7 | +0.228 | 1.39 | 10.7R | +0.38 / -0.07 | +0.29 / +0.15 | 5/5 | +0.21 | +0.18 | stable | 6 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 68 / 49 of 124 | 0 | Monte Carlo 95% worst drawdown per 100 trades 18.9R - limit 17R; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V4 🧪 lab | 1.0 | 4h | **FAILED** | 390 | 37.7 | +0.136 | 1.21 | 37.1R | +0.30 / -0.26 | +0.27 / -0.02 | 4/5 | +0.10 | +0.07 | stable | 6 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 289 / 114 of 417 | 0 | recovery factor 1.43 (net +52.9R / max drawdown 37.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.3R - limit 17R; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V1 🧪 lab | 1.0 | 4h | **FAILED** | 401 | 36.4 | +0.126 | 1.21 | 37.3R | +0.27 / -0.21 | +0.18 / +0.06 | 3/5 | +0.10 | +0.07 | stable | 5 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 289 / 114 of 417 | 0 | recovery factor 1.35 (net +50.3R / max drawdown 37.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.7R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT 🧪 lab | 1.0 | 4h | **FAILED** | 39 | 41.0 | +0.107 | 1.18 | 8.0R | +0.30 / -0.10 | +0.23 / -0.03 | 2/5 ✗ | +0.08 | +0.06 | ✗  f_ext 2.0→1.6: -0.99R | 3 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 32 / 6 of 48 | 0 | profit factor 1.18; recovery factor 0.52 (net +4.2R / max drawdown 8.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R; not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V4-S2 🧪 lab | 1.0 | 4h | **FAILED** | 1187 | 36.5 | +0.106 | 1.16 | 58.4R | +0.17 / -0.03 | +0.16 / +0.05 | 3/5 | +0.07 | +0.03 | stable | 6 | 0.06R | 5, +0.90 (+0.90 / +0.00) | 2769 / 1136 of 3993 | 0 | profit factor 1.16; recovery factor 2.15 (net +125.4R / max drawdown 58.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.4R - limit 17R; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V1-FRETEST 🧪 lab | 1.0 | 4h | **FAILED** | 292 | 36.3 | +0.087 | 1.14 | 25.0R | +0.20 / -0.18 | +0.20 / -0.03 | 3/5 | +0.07 | +0.05 | stable | 6 | 0.03R | 0, +0.00 (+0.00 / +0.00) | 289 / 114 of 417 | 0 | avg +0.09R/trade (needs +0.10R); profit factor 1.14; recovery factor 1.02 (net +25.4R / max drawdown 25.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.7R - limit 17R; not profitable in BOTH train and unseen test |
| S5-SWEEP-MSS-FVG-noSMC | 1.0 | 15m | **FAILED** | 30 | 46.7 | +0.049 | 1.09 | 7.9R | +0.61 / -0.59 | +0.72 / -0.47 | 1/5 ✗ | +0.00 | -0.06 | ✗  stop max_width_atr 3.0→2.4: -0.04R | 3 | 0.17R | 0, +0.00 (+0.00 / +0.00) | 295 / 98 of 497 | 0 | avg +0.05R/trade (needs +0.10R); profit factor 1.09; not profitable in BOTH train and unseen test |
| bb_squeeze_breakout | 1.0 | 4h | **FAILED** | 221 | 52.0 | +0.039 | 1.08 | 27.8R | +0.20 / -0.31 | +0.16 / -0.07 | 2/5 ✗ | -0.00 | -0.04 | ✗  stop atr 1.5→1.8: -0.00R | 5 | 0.07R | 1, +0.36 (+0.00 / +0.36) | 142 / 42 of 212 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.08; recovery factor 0.31 (net +8.6R / max drawdown 27.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.3R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP-S2 🧪 lab | 1.0 | 1h | **FAILED** | 2298 | 34.6 | +0.039 | 1.07 | 72.4R | +0.06 / -0.00 | +0.06 / +0.01 | 4/5 | -0.01 | -0.05 | stable | 5 | 0.07R | 26, +0.18 (+0.29 / -0.30) | 117 / 73 of 418 | 0 | avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 1.24 (net +89.6R / max drawdown 72.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.6R - limit 17R; not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V4-S6-FHTF 🧪 lab | 1.0 | 4h | **FAILED** | 296 | 31.8 | +0.018 | 1.02 | 23.4R | +0.04 / -0.03 | +0.01 / +0.03 | 3/5 ✗ | -0.01 | -0.08 | ✗  fast 20→24: -0.04R | 3 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 718 / 286 of 1011 | 0 | avg +0.02R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.23 (net +5.3R / max drawdown 23.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.4R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP | 1.0 | 1h | **FAILED** | 1734 | 33.6 | +0.010 | 1.02 | 66.6R | +0.02 / -0.00 | +0.04 / -0.02 | 3/5 | -0.03 | -0.07 | ✗  stop atr 2.0→1.6: -0.00R | 4 | 0.07R | 20, -0.34 (-0.35 / -0.30) | 36 / 44 of 199 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.26 (net +17.5R / max drawdown 66.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.6R - limit 17R; not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V2 🧪 lab | 1.0 | 1h | **FAILED** | 1067 | 34.5 | +0.010 | 1.02 | 62.6R | +0.02 / -0.01 | +0.07 / -0.08 | 2/5 ✗ | -0.04 | -0.09 | ✗  stop atr 1.5→1.2: -0.05R | 4 | 0.10R | 4, -0.20 (+0.69 / -1.09) | 207 / 64 of 304 | 0 | avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.17 (net +10.5R / max drawdown 62.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT | 1.0 | 15m | **FAILED** | 1064 | 36.1 | -0.004 | 0.99 | 64.8R | -0.10 / +0.10 | -0.05 / +0.04 | 2/5 ✗ | -0.04 | -0.08 | ✗  stop atr 2.0→1.6: -0.02R | 3 | 0.09R | 21, +0.22 (+0.27 / -0.21) | 4 / 10 of 66 | 0 | avg -0.00R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.06 (net -3.8R / max drawdown 64.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.9R - limit 17R; longest drawdown 1641 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| bb_squeeze_breakout | 1.0 | 1h | **FAILED** | 662 | 52.1 | -0.005 | 0.99 | 27.4R | +0.01 / -0.04 | -0.01 / +0.00 | 3/5 ✗ | -0.08 | -0.14 | ✗  bb_k 2→1: -0.06R | 2 | 0.12R | 8, -1.12 (-1.10 / -1.14) | 103 / 12 of 145 | 0 | avg -0.00R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.12 (net -3.2R / max drawdown 27.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.4R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FDISP 🧪 lab | 1.0 | 1h | **FAILED** | 1380 | 33.2 | -0.005 | 0.99 | 55.6R | -0.01 / -0.00 | +0.02 / -0.04 | 2/5 ✗ | -0.04 | -0.08 | ✗  stop atr 2.0→1.6: -0.01R | 3 | 0.07R | 4, -0.11 (-0.95 / +2.43) | 57 / 43 of 163 | 0 | avg -0.00R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.11 (net -6.3R / max drawdown 55.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.1R - limit 17R; not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V3-FDISP-FRETEST 🧪 lab | 1.0 | 1h | **FAILED** | 1200 | 35.1 | -0.005 | 0.99 | 66.1R | +0.00 / -0.02 | -0.15 / +0.08 | 3/5 ✗ | -0.05 | -0.09 | ✗  rsi_floor 30→36: -0.07R | 3 | 0.08R | 4, +0.71 (+0.71 / +0.00) | 0 / 4 of 49 | 0 | avg -0.00R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.09 (net -6.0R / max drawdown 66.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.5R - limit 17R; longest drawdown 1993 days = 61% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP-S1-S1 🧪 lab | 1.0 | 30m | **FAILED** | 1784 | 34.3 | -0.006 | 0.99 | 110.8R | -0.07 / +0.09 | -0.04 / +0.03 | 2/5 ✗ | -0.07 | -0.13 | ✗  stop atr 2.0→1.6: -0.05R | 3 | 0.11R | 33, +0.23 (+0.17 / +0.48) | 288 / 106 of 617 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.10 (net -10.9R / max drawdown 110.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.9R - limit 17R; longest drawdown 1789 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2 🧪 lab | 1.0 | 1h | **FAILED** | 2028 | 32.6 | -0.007 | 0.99 | 95.3R | -0.04 / +0.07 | +0.03 / -0.05 | 2/5 ✗ | -0.05 | -0.09 | ✗  stop atr 2.0→1.6: -0.03R | 3 | 0.07R | 10, +0.37 (+0.53 / -1.07) | 198 / 157 of 478 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.15 (net -14.6R / max drawdown 95.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R; longest drawdown 3235 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3 🧪 lab | 1.0 | 15m | **FAILED** | 1519 | 35.5 | -0.008 | 0.99 | 83.2R | -0.08 / +0.11 | -0.05 / +0.02 | 3/5 ✗ | -0.05 | -0.08 | ✗  stop atr 2.0→1.6: -0.04R | 4 | 0.09R | 26, +0.12 (+0.18 / -0.35) | 8 / 25 of 119 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.15 (net -12.7R / max drawdown 83.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.1R - limit 17R; longest drawdown 1786 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FDISP 🧪 lab | 1.0 | 1h | **FAILED** | 3050 | 33.4 | -0.009 | 0.99 | 123.9R | -0.00 / -0.02 | +0.01 / -0.03 | 2/5 ✗ | -0.06 | -0.10 | ✗  stop atr 2.0→1.6: -0.03R | 3 | 0.08R | 21, -0.37 (-0.39 / -0.30) | 121 / 19 of 303 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.21 (net -26.5R / max drawdown 123.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.5R - limit 17R; longest drawdown 2125 days = 63% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P12-LEADER-C 🧪 lab | 1.0 | 4h | **FAILED** | 2850 | 41.4 | -0.009 | 0.98 | 123.5R | +0.03 / -0.12 | -0.01 / +0.00 | 3/5 ✗ | -0.04 | -0.08 | ✗  jump 3→2: -0.04R | 3 | 0.05R | 12, -0.50 (-0.50 / +0.00) | 0 / 41 of 413 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.98; recovery factor -0.21 (net -25.7R / max drawdown 123.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R; longest drawdown 1863 days = 56% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.1 | 1h | **FAILED** | 1851 | 32.6 | -0.013 | 0.98 | 98.1R | -0.04 / +0.03 | +0.03 / -0.05 | 2/5 ✗ | -0.05 | -0.09 | ✗  stop atr 2.0→1.6: -0.03R | 1 | 0.07R | 7, +0.86 (+0.45 / +1.89) | 95 / 67 of 264 | 0 | avg -0.01R/trade (needs +0.12R); profit factor 0.98; recovery factor -0.25 (net -24.5R / max drawdown 98.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.4R - limit 17R; longest drawdown 2071 days = 63% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4-S2 🧪 lab | 1.0 | 5m | **FAILED** | 2927 | 38.3 | -0.014 | 0.98 | 140.9R | -0.04 / +0.03 | -0.04 / +0.00 | 3/5 | -0.05 | -0.07 | ✗  time_stop_bars 48→38: -0.02R | 3 | 0.14R | 138, -0.20 (-0.24 / +0.09) | 277 / 961 of 3644 | 0 | avg -0.01R/trade (needs +0.10R); profit factor 0.98; recovery factor -0.30 (net -42.3R / max drawdown 140.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.5R - limit 17R; longest drawdown 681 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP-S2 🧪 lab | 1.0 | 30m | **FAILED** | 1675 | 33.7 | -0.015 | 0.98 | 117.3R | -0.08 / +0.08 | -0.05 / +0.02 | 2/5 ✗ | -0.07 | -0.14 | ✗  stop atr 2.0→1.6: -0.05R | 3 | 0.11R | 32, +0.26 (+0.21 / +0.48) | 122 / 27 of 379 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.98; recovery factor -0.22 (net -25.6R / max drawdown 117.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.5R - limit 17R; longest drawdown 1789 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-noT4 | 1.0 | 1h | **FAILED** | 3810 | 37.5 | -0.017 | 0.97 | 187.9R | +0.01 / -0.07 | -0.03 / -0.00 | 1/5 ✗ | -0.05 | -0.08 | ✗  stop atr 2.0→1.6: -0.04R | 3 | 0.05R | 28, +0.15 (-0.20 / +0.88) | 462 / 1791 of 2670 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.35 (net -66.2R / max drawdown 187.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.7R - limit 17R; longest drawdown 1926 days = 57% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.0 | 1h | **FAILED** | 2652 | 32.6 | -0.017 | 0.97 | 141.1R | -0.03 / +0.01 | +0.02 / -0.06 | 2/5 ✗ | -0.06 | -0.11 | ✗  stop atr 2.0→1.6: -0.03R | 2 | 0.08R | 32, +0.37 (+0.30 / +0.62) | 147 / 83 of 436 | 0 | avg -0.02R/trade (needs +0.12R); profit factor 0.97; recovery factor -0.32 (net -45.7R / max drawdown 141.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.4R - limit 17R; longest drawdown 2072 days = 62% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-FDISP-S1-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 159 | 35.8 | -0.017 | 0.97 | 14.9R | -0.08 / +0.11 | -0.01 / -0.03 | 2/5 ✗ | -0.07 | -0.12 | ✗  stop atr 2.0→1.6: -0.09R | 3 | 0.09R | 2, +0.68 (-1.06 / +2.43) | 25 / 3 of 35 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.18 (net -2.7R / max drawdown 14.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.4R - limit 17R; longest drawdown 2665 days = 79% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S2 🧪 lab | 1.0 | 5m | **FAILED** | 2862 | 38.1 | -0.018 | 0.97 | 142.3R | -0.04 / +0.02 | -0.05 / +0.01 | 2/5 ✗ | -0.06 | -0.09 | ✗  stop atr 2.0→1.6: -0.03R | 2 | 0.14R | 137, -0.21 (-0.26 / +0.09) | 181 / 599 of 2290 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.36 (net -51.1R / max drawdown 142.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.4R - limit 17R; longest drawdown 681 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-S2 🧪 lab | 1.0 | 15m | **FAILED** | 3537 | 38.9 | -0.018 | 0.97 | 174.7R | -0.06 / +0.05 | -0.06 / +0.02 | 2/5 ✗ | -0.05 | -0.09 | ✗  time_stop_bars 48→38: -0.03R | 1 | 0.08R | 59, -0.05 (-0.16 / +0.88) | 256 / 660 of 2440 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.37 (net -64.0R / max drawdown 174.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.5R - limit 17R; longest drawdown 1787 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.1 | 30m | **FAILED** | 1354 | 34.5 | -0.019 | 0.97 | 73.8R | -0.07 / +0.04 | +0.03 / -0.07 | 2/5 ✗ | -0.08 | -0.14 | ✗  stop atr 2.0→1.6: -0.04R | 2 | 0.11R | 17, +0.04 (+0.09 / -0.04) | 67 / 32 of 205 | 0 | avg -0.02R/trade (needs +0.12R); profit factor 0.97; recovery factor -0.35 (net -26.1R / max drawdown 73.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.6R - limit 17R; longest drawdown 1786 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5 🧪 lab | 1.0 | 1h | **FAILED** | 4135 | 32.9 | -0.019 | 0.97 | 212.0R | -0.03 / +0.01 | -0.00 / -0.04 | 2/5 ✗ | -0.07 | -0.11 | ✗  stop atr 2.0→1.6: -0.05R | 3 | 0.08R | 31, +0.20 (+0.18 / +0.24) | 198 / 23 of 478 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.37 (net -78.3R / max drawdown 212.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.5R - limit 17R; longest drawdown 2421 days = 71% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT | 1.0 | 1h | **FAILED** | 2332 | 32.4 | -0.020 | 0.97 | 125.2R | -0.04 / +0.01 | +0.01 / -0.06 | 3/5 ✗ | -0.06 | -0.11 | ✗  stop atr 2.0→1.6: -0.04R | 3 | 0.07R | 29, +0.16 (+0.23 / -0.07) | 75 / 72 of 332 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.38 (net -47.2R / max drawdown 125.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.0R - limit 17R; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V2 🧪 lab | 1.0 | 1h | **FAILED** | 1243 | 33.9 | -0.020 | 0.97 | 97.0R | -0.05 / +0.05 | -0.09 / +0.06 | 3/5 ✗ | -0.07 | -0.11 | ✗  st_n 10→8: -0.03R | 4 | 0.08R | 7, +0.47 (+0.47 / +0.00) | 209 / 51 of 303 | 0 | avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.26 (net -25.3R / max drawdown 97.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.3R - limit 17R; longest drawdown 2065 days = 61% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT 🧪 lab | 1.0 | 15m | **FAILED** | 239 | 36.0 | -0.028 | 0.96 | 36.9R | -0.32 / +0.24 | -0.16 / +0.10 | 3/5 ✗ | -0.10 | -0.11 | ✗  f_ext 2.0→1.6: -0.14R | 3 | 0.10R | 4, -0.20 (-0.20 / +0.00) | 0 / 0 of 4 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.18 (net -6.8R / max drawdown 36.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.8R - limit 17R; longest drawdown 1676 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout | 1.0 | 1h | **FAILED** | 2395 | 48.5 | -0.030 | 0.94 | 110.5R | -0.04 / -0.01 | -0.02 / -0.04 | 1/5 ✗ | -0.07 | -0.11 | ✗  adx_min 20→24: -0.04R | 1 | 0.07R | 31, +0.26 (+0.29 / +0.16) | 75 / 72 of 332 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.65 (net -71.9R / max drawdown 110.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.6R - limit 17R; longest drawdown 3235 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V3 🧪 lab | 1.0 | 1h | **FAILED** | 437 | 35.7 | -0.030 | 0.95 | 25.8R | -0.08 / +0.06 | -0.03 / -0.03 | 2/5 ✗ | -0.07 | -0.13 | ✗  stop atr 1.5→1.2: -0.09R | 4 | 0.10R | 4, -1.04 (-1.04 / +0.00) | 54 / 30 of 103 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.50 (net -13.0R / max drawdown 25.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.7R - limit 17R; longest drawdown 2062 days = 65% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK | 1.0 | 30m | **FAILED** | 1071 | 36.2 | -0.031 | 0.95 | 100.6R | -0.13 / +0.15 | -0.08 / +0.01 | 2/5 ✗ | -0.05 | -0.07 | ✗  entry offset_atr 0.25→0.3: -0.05R | 1 | 0.06R | 14, -0.15 (+0.01 / -1.07) | 23 / 80 of 385 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.33 (net -33.0R / max drawdown 100.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.5R - limit 17R; longest drawdown 1800 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V1 🧪 lab | 1.0 | 4h | **FAILED** | 262 | 36.3 | -0.031 | 0.95 | 43.8R | -0.07 / +0.03 | -0.18 / +0.07 | 3/5 ✗ | -0.06 | -0.10 | ✗  stop max_width_atr 3.0→2.4: -0.07R | 3 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 736 / 407 of 1156 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.18 (net -8.0R / max drawdown 43.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.4R - limit 17R; not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V2 🧪 lab | 1.0 | 30m | **FAILED** | 1502 | 35.0 | -0.032 | 0.95 | 110.2R | -0.10 / +0.11 | -0.06 / -0.01 | 3/5 ✗ | -0.11 | -0.18 | ✗  stop atr 2.0→1.6: -0.06R | 3 | 0.12R | 15, -0.12 (+0.03 / -1.08) | 171 / 73 of 311 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.43 (net -47.5R / max drawdown 110.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.4R - limit 17R; longest drawdown 1796 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-noT4 | 1.0 | 30m | **FAILED** | 2068 | 35.7 | -0.033 | 0.95 | 143.0R | -0.10 / +0.06 | -0.04 / -0.02 | 2/5 ✗ | -0.06 | -0.10 | ✗  stop atr 2.0→1.6: -0.04R | 1 | 0.07R | 46, +0.19 (+0.27 / -0.04) | 84 / 280 of 647 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.48 (net -68.8R / max drawdown 143.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.1R - limit 17R; longest drawdown 1681 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-S4 🧪 lab | 1.0 | 5m | **FAILED** | 2315 | 37.7 | -0.033 | 0.95 | 167.7R | -0.07 / +0.05 | -0.08 / -0.00 | 2/5 ✗ | -0.04 | -0.11 | ✗  stop atr 2.0→1.6: -0.05R | 1 | 0.14R | 119, -0.19 (-0.22 / -0.06) | 95 / 318 of 1071 | 0 | avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.45 (net -76.3R / max drawdown 167.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.1R - limit 17R; longest drawdown 659 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP 🧪 lab | 1.0 | 15m | **FAILED** | 1429 | 34.7 | -0.036 | 0.94 | 103.7R | -0.10 / +0.05 | -0.04 / -0.04 | 1/5 ✗ | -0.12 | -0.20 | ✗  stop atr 2.0→1.6: -0.07R | 3 | 0.15R | 17, +0.19 (+0.27 / -1.06) | 133 / 65 of 224 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.50 (net -52.1R / max drawdown 103.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.3R - limit 17R; longest drawdown 1789 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P12-LEADER-V3 🧪 lab | 1.0 | 1h | **FAILED** | 846 | 34.9 | -0.036 | 0.95 | 51.3R | -0.03 / -0.07 | -0.04 / +0.00 | 1/5 ✗ | -0.08 | -0.12 | ✗  stop atr 1.5→1.2: -0.08R | 2 | 0.08R | 4, -0.01 (+0.34 / -1.07) | 0 / 4 of 20 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.60 (net -30.5R / max drawdown 51.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.1R - limit 17R; longest drawdown 2732 days = 87% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| macd_trend_cross | 1.0 | 1h | **FAILED** | 148 | 50.7 | -0.037 | 0.93 | 25.9R | -0.17 / +0.25 | +0.01 / -0.08 | 2/5 ✗ | -0.09 | -0.14 | ✗  stop atr 1.5→1.2: -0.11R | 3 | 0.11R | 2, -1.11 (-1.09 / -1.12) | 170 / 4 of 183 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.21 (net -5.4R / max drawdown 25.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.8R - limit 17R; longest drawdown 1947 days = 59% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT | 1.0 | 30m | **FAILED** | 1609 | 33.8 | -0.039 | 0.94 | 140.1R | -0.12 / +0.06 | -0.04 / -0.04 | 2/5 ✗ | -0.11 | -0.17 | ✗  stop atr 2.0→1.6: -0.07R | 3 | 0.12R | 37, +0.19 (+0.19 / +0.17) | 92 / 27 of 324 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.45 (net -62.6R / max drawdown 140.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.0R - limit 17R; longest drawdown 1789 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| R4-AOMACD 🧪 lab | 1.0 | 1h | **FAILED** | 559 | 37.0 | -0.039 | 0.94 | 59.8R | -0.03 / -0.06 | -0.10 / +0.02 | 2/5 ✗ | -0.11 | -0.18 | ✗  ao_fast 5→6: -0.11R | 2 | 0.12R | 2, -1.13 (+0.00 / -1.13) | 274 / 7 of 300 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.37 (net -22.0R / max drawdown 59.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.2R - limit 17R; longest drawdown 2708 days = 81% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V1 🧪 lab | 1.0 | 4h | **FAILED** | 325 | 31.1 | -0.039 | 0.94 | 29.7R | +0.01 / -0.15 | -0.07 / -0.01 | 1/5 ✗ | -0.07 | -0.10 | ✗  rsi_hi 65→52: -0.29R | 1 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 1157 / 331 of 1496 | 0 | avg -0.04R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.43 (net -12.7R / max drawdown 29.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.5R - limit 17R; not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.0 | 30m | **FAILED** | 1915 | 33.9 | -0.045 | 0.93 | 144.8R | -0.12 / +0.04 | -0.04 / -0.05 | 2/5 ✗ | -0.11 | -0.18 | ✗  stop atr 2.0→1.6: -0.08R | 1 | 0.12R | 51, +0.17 (+0.25 / -0.07) | 142 / 36 of 431 | 0 | avg -0.05R/trade (needs +0.12R); profit factor 0.93; recovery factor -0.60 (net -86.9R / max drawdown 144.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.1R - limit 17R; longest drawdown 1786 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK | 1.0 | 5m | **FAILED** | 2213 | 37.2 | -0.047 | 0.93 | 164.2R | -0.09 / +0.03 | -0.10 / -0.02 | 2/5 ✗ | -0.06 | -0.13 | ✗  stop atr 2.0→1.6: -0.05R | 1 | 0.14R | 115, -0.23 (-0.26 / -0.05) | 76 / 240 of 799 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.63 (net -103.3R / max drawdown 164.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.9R - limit 17R; longest drawdown 659 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-S2 🧪 lab | 1.0 | 5m | **FAILED** | 3773 | 38.0 | -0.048 | 0.93 | 252.1R | -0.08 / +0.01 | -0.05 / -0.05 | 2/5 ✗ | -0.07 | -0.10 | ✗  stop atr 2.0→1.6: -0.06R | 0 | 0.13R | 165, +0.07 (+0.00 / +0.61) | 768 / 1980 of 7312 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.72 (net -182.7R / max drawdown 252.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.7R - limit 17R; longest drawdown 681 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2 🧪 lab | 1.0 | 15m | **FAILED** | 2068 | 33.7 | -0.049 | 0.93 | 158.1R | -0.10 / +0.02 | -0.06 / -0.04 | 1/5 ✗ | -0.14 | -0.23 | ✗  stop atr 2.0→1.6: -0.08R | 1 | 0.16R | 29, -0.01 (+0.33 / -1.08) | 221 / 115 of 401 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.63 (net -100.4R / max drawdown 158.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.0R - limit 17R; longest drawdown 1789 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout | 1.0 | 30m | **FAILED** | 1670 | 49.0 | -0.050 | 0.9 | 132.7R | -0.11 / +0.02 | -0.06 / -0.04 | 1/5 ✗ | -0.12 | -0.19 | ✗  stop atr 2.0→1.6: -0.09R | 1 | 0.12R | 40, +0.14 (+0.15 / +0.09) | 92 / 27 of 324 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.63 (net -83.7R / max drawdown 132.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.2R - limit 17R; longest drawdown 1789 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V5 🧪 lab | 1.0 | 1h | **FAILED** | 2548 | 32.5 | -0.050 | 0.92 | 217.4R | -0.04 / -0.08 | -0.04 / -0.06 | 1/5 ✗ | -0.11 | -0.17 | ✗  stop atr 1.5→1.2: -0.10R | 1 | 0.11R | 19, +0.61 (+0.69 / +0.52) | 207 / 8 of 304 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.92; recovery factor -0.59 (net -127.7R / max drawdown 217.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.0R - limit 17R; longest drawdown 2113 days = 62% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3 🧪 lab | 1.0 | 5m | **FAILED** | 1643 | 36.9 | -0.054 | 0.92 | 106.5R | -0.05 / -0.05 | +0.02 / -0.10 | 2/5 ✗ | -0.13 | -0.18 | ✗  stop atr 2.0→1.6: -0.06R | 2 | 0.14R | 81, -0.15 (-0.23 / +0.39) | 25 / 84 of 387 | 0 | avg -0.05R/trade (needs +0.10R); profit factor 0.92; recovery factor -0.83 (net -88.2R / max drawdown 106.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.3R - limit 17R; longest drawdown 659 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FDISP 🧪 lab | 1.0 | 30m | **FAILED** | 2089 | 32.9 | -0.059 | 0.91 | 162.8R | -0.10 / -0.01 | -0.09 / -0.03 | 0/5 ✗ | -0.13 | -0.20 | ✗  stop atr 2.0→1.6: -0.10R | 1 | 0.12R | 25, +0.29 (+0.20 / +0.62) | 133 / 15 of 283 | 0 | avg -0.06R/trade (needs +0.10R); profit factor 0.91; recovery factor -0.76 (net -123.0R / max drawdown 162.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.9R - limit 17R; longest drawdown 1788 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-S2 🧪 lab | 1.0 | 5m | **FAILED** | 1444 | 36.2 | -0.061 | 0.91 | 128.4R | -0.11 / +0.02 | +0.08 / -0.14 | 3/5 ✗ | -0.13 | -0.21 | ✗  stop atr 2.0→1.6: -0.13R | 2 | 0.14R | 53, -0.10 (-0.06 / -0.37) | 34 / 117 of 383 | 0 | avg -0.06R/trade (needs +0.10R); profit factor 0.91; recovery factor -0.68 (net -87.8R / max drawdown 128.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.3R - limit 17R; longest drawdown 431 days = 59% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V2 🧪 lab | 1.0 | 15m | **FAILED** | 2382 | 34.9 | -0.063 | 0.91 | 217.4R | -0.12 / +0.05 | -0.14 / +0.01 | 1/5 ✗ | -0.17 | -0.27 | ✗  stop atr 2.0→1.6: -0.14R | 1 | 0.18R | 19, +1.10 (+0.87 / +1.60) | 191 / 97 of 321 | 0 | avg -0.06R/trade (needs +0.10R); profit factor 0.91; recovery factor -0.69 (net -149.3R / max drawdown 217.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.4R - limit 17R; longest drawdown 1623 days = 89% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V1 🧪 lab | 1.0 | 1h | **FAILED** | 1237 | 35.5 | -0.063 | 0.9 | 129.6R | -0.09 / -0.01 | -0.10 / -0.02 | 2/5 ✗ | -0.12 | -0.17 | ✗  stop atr 1.5→1.2: -0.10R | 3 | 0.10R | 6, -0.99 (-1.04 / -0.74) | 239 / 67 of 338 | 0 | avg -0.06R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.60 (net -77.5R / max drawdown 129.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.2R - limit 17R; longest drawdown 3196 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V3 🧪 lab | 1.0 | 4h | **FAILED** | 78 | 53.8 | -0.064 | 0.86 | 14.4R | -0.23 / +0.25 | -0.12 / -0.01 | 1/5 ✗ | -0.10 | -0.13 | ✗  rsi_lo 35→28: -0.31R | 2 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 57 / 0 of 77 | 0 | avg -0.06R/trade (needs +0.10R); profit factor 0.86; max drawdown 14.4R; longest drawdown 2634 days = 83% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| RANGE-CHANNEL-RECLAIM 🧪 lab | 1.0 | 4h | **FAILED** | 840 | 54.8 | -0.066 | 0.85 | 66.4R | -0.08 / -0.04 | -0.02 / -0.11 | 2/5 ✗ | -0.11 | -0.15 | ✗  n 20→16: -0.07R | 1 | 0.06R | 3, -0.14 (-0.14 / +0.00) | 543 / 0 of 669 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.85; max drawdown 66.4R; longest drawdown 3279 days = 98% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V2 🧪 lab | 1.0 | 30m | **FAILED** | 30 | 36.7 | -0.066 | 0.88 | 3.4R | -0.21 / +0.12 | +0.46 / -0.37 | 1/5 ✗ | -0.17 | -0.22 | ✗  k 5→6: -0.23R | 1 | 0.10R | 0, +0.00 (+0.00 / +0.00) | 21 / 20 of 47 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.88; not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5 🧪 lab | 1.0 | 30m | **FAILED** | 2902 | 33.1 | -0.066 | 0.9 | 244.3R | -0.10 / -0.03 | -0.08 / -0.06 | 1/5 ✗ | -0.14 | -0.21 | ✗  stop atr 2.0→1.6: -0.11R | 1 | 0.12R | 39, +0.24 (+0.15 / +0.50) | 222 / 29 of 475 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.79 (net -192.4R / max drawdown 244.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.0R - limit 17R; longest drawdown 1789 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-noT4 | 1.0 | 15m | **FAILED** | 7441 | 36.7 | -0.069 | 0.9 | 649.4R | -0.10 / -0.00 | -0.10 / -0.04 | 0/5 ✗ | -0.10 | -0.12 | ✗  time_stop_bars 48→38: -0.07R | 0 | 0.10R | 126, +0.16 (+0.14 / +0.21) | 403 / 1736 of 2712 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.79 (net -515.7R / max drawdown 649.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.6R - limit 17R; longest drawdown 1787 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V4 🧪 lab | 1.0 | 1h | **FAILED** | 1191 | 33.4 | -0.069 | 0.9 | 142.3R | -0.10 / +0.00 | -0.10 / -0.03 | 2/5 ✗ | -0.13 | -0.18 | ✗  stop atr 1.5→1.2: -0.09R | 3 | 0.10R | 5, -1.04 (-1.04 / +0.00) | 239 / 67 of 338 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.58 (net -82.0R / max drawdown 142.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.5R - limit 17R; longest drawdown 3226 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 175 | 32.0 | -0.072 | 0.88 | 24.5R | -0.17 / +0.13 | -0.12 / -0.02 | 2/5 ✗ | -0.12 | -0.15 | ✗  stop atr 2.0→1.6: -0.14R | 1 | 0.08R | 2, +0.68 (-1.06 / +2.43) | 24 / 0 of 30 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.51 (net -12.6R / max drawdown 24.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.4R - limit 17R; longest drawdown 3235 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT 🧪 lab | 1.0 | 15m | **FAILED** | 219 | 34.2 | -0.073 | 0.9 | 40.2R | -0.41 / +0.24 | -0.25 / +0.10 | 3/5 ✗ | -0.15 | -0.18 | ✗  f_ext 2.0→1.6: -0.20R | 1 | 0.10R | 3, +0.12 (+0.12 / +0.00) | 0 / 0 of 3 | 0 | avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.40 (net -15.9R / max drawdown 40.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.1R - limit 17R; longest drawdown 1673 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| trend_pullback | 1.0 | 4h | **FAILED** | 961 | 47.7 | -0.076 | 0.86 | 111.2R | -0.01 / -0.22 | -0.01 / -0.15 | 2/5 ✗ | -0.12 | -0.15 | ✗  long_rsi_hi 65→52: -0.16R | 2 | 0.05R | 6, +0.90 (+0.42 / +1.85) | 956 / 242 of 1475 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.66 (net -73.5R / max drawdown 111.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.5R - limit 17R; longest drawdown 2041 days = 61% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| supertrend_flip | 1.0 | 4h | **FAILED** | 70 | 45.7 | -0.076 | 0.86 | 10.9R | +0.09 / -0.34 | -0.13 / +0.00 | 4/5 ✗ | -0.12 | -0.14 | ✗  time_stop_bars 60→48: -0.07R | 1 | 0.04R | 0, +0.00 (+0.00 / +0.00) | 53 / 9 of 67 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.49 (net -5.3R / max drawdown 10.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.2R - limit 17R; not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-noT4 | 1.0 | 30m | **FAILED** | 4320 | 35.0 | -0.078 | 0.88 | 396.4R | -0.12 / +0.02 | -0.10 / -0.06 | 1/5 ✗ | -0.12 | -0.15 | ✗  stop atr 2.0→1.6: -0.11R | 1 | 0.07R | 59, +0.35 (+0.46 / +0.18) | 360 / 1640 of 2660 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.85 (net -338.7R / max drawdown 396.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.4R - limit 17R; longest drawdown 1641 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT | 1.0 | 5m | **FAILED** | 1403 | 36.6 | -0.078 | 0.89 | 115.4R | -0.08 / -0.07 | +0.02 / -0.13 | 1/5 ✗ | -0.16 | -0.17 | ✗  stop atr 2.0→1.6: -0.08R | 1 | 0.14R | 58, -0.08 (-0.03 / -0.26) | 15 / 43 of 196 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.95 (net -109.5R / max drawdown 115.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.8R - limit 17R; longest drawdown 659 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V3 🧪 lab | 1.0 | 4h | **FAILED** | 90 | 33.3 | -0.078 | 0.89 | 16.1R | -0.11 / -0.03 | -0.44 / +0.20 | 2/5 ✗ | -0.12 | -0.17 | ✗  stop max_width_atr 3.0→2.4: -0.16R | 2 | 0.05R | 0, +0.00 (+0.00 / +0.00) | 209 / 179 of 393 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.44 (net -7.0R / max drawdown 16.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.2R - limit 17R; longest drawdown 2163 days = 69% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S2 🧪 lab | 1.0 | 5m | **FAILED** | 2975 | 36.5 | -0.079 | 0.89 | 260.6R | -0.12 / -0.01 | -0.12 / -0.05 | 1/5 ✗ | -0.11 | -0.17 | ✗  stop atr 2.0→1.6: -0.10R | 0 | 0.14R | 131, -0.07 (-0.09 / +0.08) | 120 / 345 of 1144 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.90 (net -233.7R / max drawdown 260.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.8R - limit 17R; longest drawdown 681 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5-S2 🧪 lab | 1.0 | 1h | **FAILED** | 6682 | 35.6 | -0.079 | 0.88 | 600.9R | -0.09 / -0.06 | -0.08 / -0.08 | 0/5 ✗ | -0.13 | -0.20 | ✗  stop max_width_atr 3.0→2.4: -0.10R | 2 | 0.10R | 32, +0.57 (+0.31 / +1.06) | 1406 / 106 of 2518 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.88 (net -529.7R / max drawdown 600.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.1R - limit 17R; longest drawdown 3147 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-S1 🧪 lab | 1.0 | 15m | **FAILED** | 2101 | 33.3 | -0.082 | 0.87 | 205.0R | -0.13 / -0.02 | -0.09 / -0.07 | 1/5 ✗ | -0.17 | -0.26 | ✗  stop atr 2.0→1.6: -0.12R | 1 | 0.15R | 23, +0.35 (+0.47 / -0.86) | 262 / 172 of 486 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.84 (net -172.3R / max drawdown 205.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.3R - limit 17R; longest drawdown 1789 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| RANGE-BAND-REENTRY 🧪 lab | 1.0 | 4h | **FAILED** | 1071 | 53.1 | -0.082 | 0.82 | 102.8R | -0.09 / -0.06 | -0.08 / -0.09 | 0/5 ✗ | -0.12 | -0.16 | ✗  stop atr 1.5→1.2: -0.09R | 0 | 0.06R | 2, -0.41 (-0.41 / +0.00) | 786 / 0 of 967 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.82; max drawdown 102.8R; longest drawdown 3327 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-noT4 | 1.0 | 15m | **FAILED** | 3571 | 34.2 | -0.083 | 0.88 | 326.2R | -0.11 / -0.05 | -0.09 / -0.07 | 0/5 ✗ | -0.13 | -0.17 | ✗  stop atr 2.0→1.6: -0.10R | 1 | 0.10R | 88, -0.17 (-0.03 / -0.48) | 82 / 312 of 603 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.91 (net -298.1R / max drawdown 326.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.0R - limit 17R; longest drawdown 1630 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V2 🧪 lab | 1.0 | 1h | **FAILED** | 2453 | 34.8 | -0.083 | 0.88 | 222.9R | -0.08 / -0.10 | -0.10 / -0.06 | 1/5 ✗ | -0.14 | -0.21 | ✗  stop buffer_atr 0.2→0.16: -0.09R | 1 | 0.11R | 12, +0.30 (+0.38 / +0.07) | 561 / 152 of 848 | 0 | avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.92 (net -204.3R / max drawdown 222.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.4R - limit 17R; longest drawdown 3330 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V3-FDISP 🧪 lab | 1.0 | 1h | **FAILED** | 1564 | 34.1 | -0.087 | 0.87 | 158.0R | -0.05 / -0.16 | -0.18 / -0.03 | 0/5 ✗ | -0.15 | -0.23 | ✗  max_ext 2.5→2.0: -0.12R | 0 | 0.12R | 6, +0.69 (+0.69 / +0.00) | 0 / 4 of 49 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.86 (net -136.7R / max drawdown 158.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.1R - limit 17R; longest drawdown 3110 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP | 1.0 | 1h | **FAILED** | 239 | 34.3 | -0.088 | 0.88 | 37.5R | +0.05 / -0.40 | -0.23 / +0.08 | 1/5 ✗ | -0.17 | -0.27 | ✗  time_stop_bars 30→36: -0.11R | 2 | 0.16R | 0, +0.00 (+0.00 / +0.00) | 56 / 155 of 223 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.88; max drawdown 37.5R; longest drawdown 2559 days = 82% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V2 🧪 lab | 1.0 | 1h | **FAILED** | 2521 | 31.3 | -0.090 | 0.86 | 266.9R | -0.10 / -0.07 | -0.12 / -0.05 | 0/5 ✗ | -0.15 | -0.21 | ✗  stop atr 1.5→1.2: -0.12R | 0 | 0.11R | 9, -0.03 (-0.23 / +0.67) | 844 / 105 of 1034 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.85 (net -227.6R / max drawdown 266.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.7R - limit 17R; longest drawdown 2734 days = 81% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V3-FRETEST 🧪 lab | 1.0 | 1h | **FAILED** | 2004 | 32.7 | -0.091 | 0.86 | 218.2R | -0.09 / -0.10 | -0.20 / -0.02 | 0/5 ✗ | -0.14 | -0.18 | ✗  rsi_floor 30→36: -0.13R | 1 | 0.08R | 7, -0.08 (+0.71 / -1.13) | 0 / 5 of 92 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.84 (net -183.0R / max drawdown 218.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.7R - limit 17R; longest drawdown 3002 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V2 🧪 lab | 1.0 | 30m | **FAILED** | 729 | 36.5 | -0.092 | 0.87 | 106.9R | -0.18 / +0.02 | -0.14 / -0.05 | 2/5 ✗ | -0.19 | -0.27 | ✗  stop atr 1.5→1.2: -0.15R | 4 | 0.16R | 11, -0.42 (-0.17 / -1.09) | 148 / 43 of 226 | 0 | avg -0.09R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.63 (net -67.4R / max drawdown 106.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.1R - limit 17R; longest drawdown 1748 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V5 🧪 lab | 1.0 | 30m | **FAILED** | 3442 | 33.4 | -0.096 | 0.86 | 392.7R | -0.16 / +0.04 | -0.17 / -0.03 | 3/5 ✗ | -0.18 | -0.26 | ✗  stop atr 2.0→1.6: -0.13R | 2 | 0.13R | 36, +0.24 (+0.26 / +0.18) | 171 / 2 of 311 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.84 (net -330.5R / max drawdown 392.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.4R - limit 17R; longest drawdown 1823 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-PULLBACK-noT4 | 1.0 | 5m | **FAILED** | 6210 | 36.6 | -0.097 | 0.86 | 628.5R | -0.14 / -0.02 | -0.11 / -0.09 | 0/5 ✗ | -0.14 | -0.16 | ✗  stop atr 2.0→2.4: -0.11R | 0 | 0.15R | 265, +0.05 (+0.00 / +0.17) | 1300 / 4570 of 7377 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.96 (net -603.7R / max drawdown 628.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.5R - limit 17R; longest drawdown 729 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| rsi2_dip_buy | 1.0 | 4h | **FAILED** | 1449 | 57.1 | -0.098 | 0.66 | 149.9R | -0.10 / -0.10 | -0.12 / -0.08 | 0/5 ✗ | -0.12 | -0.15 | ✗  stop atr 2.0→1.6: -0.13R | 0 | 0.05R | 4, +0.09 (+0.19 / +0.06) | 1071 / 9 of 1442 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.66; max drawdown 149.9R; longest drawdown 3343 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-FNOTEXT 🧪 lab | 1.0 | 15m | **FAILED** | 228 | 32.5 | -0.098 | 0.85 | 45.1R | -0.30 / +0.18 | -0.12 / -0.08 | 2/5 ✗ | -0.18 | -0.25 | ✗  f_ext 2.0→1.6: -0.15R | 2 | 0.17R | 0, +0.00 (+0.00 / +0.00) | 11 / 10 of 21 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.85; recovery factor -0.50 (net -22.4R / max drawdown 45.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.3R - limit 17R; longest drawdown 1735 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V1-FRETEST-FDISP 🧪 lab | 1.0 | 30m | **FAILED** | 2011 | 34.1 | -0.098 | 0.85 | 202.5R | -0.05 / -0.16 | -0.12 / -0.08 | 1/5 ✗ | -0.16 | -0.22 | ✗  stop atr 1.5→1.2: -0.12R | 0 | 0.11R | 16, -0.70 (-0.60 / -1.14) | 0 / 10 of 58 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.85; recovery factor -0.97 (net -196.6R / max drawdown 202.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.7R - limit 17R; longest drawdown 1684 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-S2 🧪 lab | 1.0 | 5m | **FAILED** | 1346 | 35.5 | -0.099 | 0.86 | 142.6R | -0.12 / -0.06 | +0.03 / -0.18 | 2/5 ✗ | -0.14 | -0.22 | ✗  stop atr 2.0→1.6: -0.18R | 0 | 0.14R | 51, -0.35 (-0.35 / -0.37) | 17 / 47 of 202 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.94 (net -133.7R / max drawdown 142.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.8R - limit 17R; longest drawdown 431 days = 59% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V5 🧪 lab | 1.0 | 1h | **FAILED** | 2477 | 31.7 | -0.099 | 0.86 | 296.9R | -0.11 / -0.07 | -0.14 / -0.06 | 1/5 ✗ | -0.15 | -0.19 | ✗  stop atr 2.0→1.6: -0.12R | 0 | 0.08R | 14, +0.45 (+0.12 / +2.45) | 209 / 1 of 303 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.83 (net -246.3R / max drawdown 296.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.7R - limit 17R; longest drawdown 2197 days = 65% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP-noSMC | 1.0 | 1h | **FAILED** | 636 | 33.0 | -0.100 | 0.87 | 101.3R | -0.15 / -0.02 | -0.16 / -0.05 | 1/5 ✗ | -0.19 | -0.28 | ✗  stop buffer_atr 0.2→0.16: -0.16R | 2 | 0.19R | 11, -0.40 (-0.71 / +0.15) | 335 / 833 of 1245 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.87; max drawdown 101.3R; longest drawdown 2778 days = 87% of the tested period (limit 60%); loss clustering: 21 losses in a row as it happened, random orders stay at or below 20 in 95% of cases; not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V1-FRETEST 🧪 lab | 1.0 | 30m | **FAILED** | 3534 | 33.8 | -0.103 | 0.85 | 379.6R | -0.08 / -0.14 | -0.14 / -0.08 | 0/5 ✗ | -0.17 | -0.23 | ✗  stop atr 1.5→1.2: -0.12R | 0 | 0.12R | 29, -0.51 (-0.41 / -0.87) | 0 / 24 of 134 | 0 | avg -0.10R/trade (needs +0.10R); profit factor 0.85; recovery factor -0.96 (net -364.6R / max drawdown 379.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.3R - limit 17R; longest drawdown 1769 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V2-FDISP-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 114 | 31.6 | -0.106 | 0.83 | 16.8R | -0.19 / +0.10 | -0.03 / -0.18 | 2/5 ✗ | -0.14 | -0.19 | ✗  adx_min 20→16: -0.20R | 3 | 0.09R | 0, +0.00 (+0.00 / +0.00) | 25 / 8 of 35 | 0 | avg -0.11R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.72 (net -12.0R / max drawdown 16.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.7R - limit 17R; longest drawdown 3351 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S6-OB-FVG-noSMC | 1.0 | 15m | **FAILED** | 95 | 34.7 | -0.109 | 0.83 | 21.4R | -0.23 / +0.09 | -0.21 / +0.09 | 2/5 ✗ | -0.19 | -0.19 | ✗  time_stop_bars 30→24: -0.17R | 3 | 0.13R | 3, +1.00 (+1.14 / +0.70) | 65 / 25 of 101 | 0 | avg -0.11R/trade (needs +0.10R); profit factor 0.83; max drawdown 21.4R; longest drawdown 1698 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V5 🧪 lab | 1.0 | 1h | **FAILED** | 5286 | 30.3 | -0.109 | 0.83 | 621.9R | -0.11 / -0.10 | -0.13 / -0.09 | 0/5 ✗ | -0.17 | -0.24 | ✗  stop atr 1.5→1.2: -0.14R | 0 | 0.12R | 28, +0.33 (+0.18 / +0.47) | 844 / 10 of 1034 | 0 | avg -0.11R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.92 (net -573.8R / max drawdown 621.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.4R - limit 17R; longest drawdown 3043 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| rsi2_dip_buy | 1.0 | 1h | **FAILED** | 5383 | 55.3 | -0.114 | 0.58 | 625.1R | -0.09 / -0.17 | -0.10 / -0.13 | 0/5 ✗ | -0.17 | -0.23 | ✗  stop atr 2.0→1.6: -0.14R | 0 | 0.10R | 32, -0.07 (-0.09 / -0.01) | 816 / 11 of 1058 | 0 | avg -0.11R/trade (needs +0.10R); profit factor 0.58; max drawdown 625.1R; longest drawdown 3219 days = 95% of the tested period (limit 60%); loss clustering: 21 losses in a row as it happened, random orders stay at or below 13 in 95% of cases; not profitable in BOTH train and unseen test |
| trend_pullback | 1.0 | 1h | **FAILED** | 4929 | 46.9 | -0.116 | 0.8 | 594.9R | -0.12 / -0.10 | -0.11 / -0.12 | 0/5 ✗ | -0.17 | -0.23 | ✗  stop atr 1.5→1.2: -0.14R | 0 | 0.11R | 41, +0.09 (+0.34 / -0.25) | 894 / 143 of 1341 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.96 (net -572.8R / max drawdown 594.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.4R - limit 17R; longest drawdown 3158 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V2 🧪 lab | 1.0 | 30m | **FAILED** | 872 | 32.3 | -0.116 | 0.83 | 117.4R | -0.09 / -0.17 | -0.20 / -0.02 | 0/5 ✗ | -0.21 | -0.29 | ✗  stop atr 1.5→1.2: -0.15R | 2 | 0.16R | 4, -0.25 (-0.28 / -0.14) | 219 / 52 of 332 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.86 (net -100.9R / max drawdown 117.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.7R - limit 17R; longest drawdown 1779 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-noT4 | 1.0 | 5m | **FAILED** | 3817 | 35.3 | -0.119 | 0.84 | 484.8R | -0.13 / -0.10 | -0.09 / -0.14 | 0/5 ✗ | -0.17 | -0.20 | ✗  stop atr 2.0→1.6: -0.13R | 0 | 0.16R | 181, -0.01 (+0.07 / -0.16) | 274 / 981 of 1732 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.84; recovery factor -0.94 (net -454.7R / max drawdown 484.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.6R - limit 17R; longest drawdown 681 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5 🧪 lab | 1.0 | 15m | **FAILED** | 4499 | 31.9 | -0.119 | 0.83 | 583.3R | -0.12 / -0.11 | -0.14 / -0.10 | 0/5 ✗ | -0.22 | -0.32 | ✗  stop atr 2.0→1.6: -0.16R | 0 | 0.17R | 66, +0.12 (+0.19 / -0.07) | 221 / 40 of 401 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.92 (net -535.2R / max drawdown 583.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.1R - limit 17R; longest drawdown 1789 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V1 🧪 lab | 1.0 | 4h | **FAILED** | 395 | 49.1 | -0.121 | 0.77 | 57.6R | -0.15 / -0.05 | -0.07 / -0.17 | 1/5 ✗ | -0.16 | -0.21 | ✗  bb_k 2.0→2.4: -0.14R | 0 | 0.07R | 2, -0.41 (-0.41 / +0.00) | 616 / 0 of 677 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.77; max drawdown 57.6R; longest drawdown 3312 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| R4-CLUC 🧪 lab | 1.0 | 30m | **FAILED** | 249 | 39.0 | -0.124 | 0.81 | 54.6R | -0.09 / -0.17 | +0.09 / -0.33 | 1/5 ✗ | -0.17 | -0.24 | ✗  depth 0.985→1.182: -0.25R | 1 | 0.10R | 3, +0.36 (+0.36 / +0.00) | 80 / 0 of 86 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.81; max drawdown 54.6R; longest drawdown 1662 days = 92% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V2 🧪 lab | 1.0 | 30m | **FAILED** | 2833 | 35.1 | -0.124 | 0.83 | 371.7R | -0.16 / -0.05 | -0.17 / -0.08 | 0/5 ✗ | -0.23 | -0.31 | ✗  slow 50→40: -0.13R | 0 | 0.18R | 23, +0.38 (-0.12 / +1.16) | 574 / 166 of 903 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.95 (net -352.0R / max drawdown 371.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.1R - limit 17R; longest drawdown 1827 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P04-MACD-SUPERTREND-V5 🧪 lab | 1.0 | 15m | **FAILED** | 5192 | 33.4 | -0.125 | 0.83 | 730.9R | -0.17 / -0.01 | -0.20 / -0.06 | 0/5 ✗ | -0.24 | -0.35 | ✗  stop atr 2.0→1.6: -0.18R | 0 | 0.20R | 56, +0.53 (+0.29 / +0.98) | 191 / 21 of 321 | 0 | avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.89 (net -647.9R / max drawdown 730.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.5R - limit 17R; longest drawdown 1640 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P01-BREAKOUT-V5-FDISP 🧪 lab | 1.0 | 15m | **FAILED** | 3143 | 32.1 | -0.126 | 0.82 | 428.0R | -0.14 / -0.10 | -0.13 / -0.12 | 0/5 ✗ | -0.22 | -0.32 | ✗  stop atr 2.0→1.6: -0.18R | 0 | 0.17R | 41, +0.10 (+0.05 / +0.38) | 133 / 23 of 224 | 0 | avg -0.13R/trade (needs +0.10R); profit factor 0.82; recovery factor -0.93 (net -396.1R / max drawdown 428.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.9R - limit 17R; longest drawdown 1789 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5-S2 🧪 lab | 1.0 | 30m | **FAILED** | 7443 | 35.3 | -0.138 | 0.8 | 1073.5R | -0.16 / -0.09 | -0.18 / -0.10 | 0/5 ✗ | -0.24 | -0.33 | ✗  stop max_width_atr 3.0→2.4: -0.16R | 0 | 0.17R | 62, +0.42 (+0.26 / +0.75) | 1543 / 58 of 2461 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.96 (net -1029.3R / max drawdown 1073.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.0R - limit 17R; longest drawdown 1828 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| liquidity_sweep_reversal | 1.0 | 1h | **FAILED** | 249 | 48.2 | -0.139 | 0.76 | 40.8R | -0.14 / -0.14 | -0.14 / -0.14 | 0/5 ✗ | -0.20 | -0.26 | ✗  vol_x 1.2→1.44: -0.29R | 2 | 0.14R | 1, -1.16 (-1.16 / +0.00) | 70 / 143 of 220 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.76; max drawdown 40.8R; longest drawdown 3293 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V2 🧪 lab | 1.0 | 30m | **FAILED** | 2660 | 29.6 | -0.139 | 0.79 | 394.5R | -0.16 / -0.11 | -0.16 / -0.12 | 0/5 ✗ | -0.23 | -0.32 | ✗  rsi_hi 65→52: -0.24R | 0 | 0.16R | 29, +0.54 (+0.52 / +0.59) | 692 / 164 of 1037 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.79; recovery factor -0.93 (net -368.7R / max drawdown 394.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.0R - limit 17R; longest drawdown 1809 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V3 🧪 lab | 1.0 | 1h | **FAILED** | 2578 | 32.3 | -0.140 | 0.8 | 388.3R | -0.10 / -0.21 | -0.23 / -0.08 | 0/5 ✗ | -0.21 | -0.29 | ✗  rsi_floor 30→36: -0.18R | 0 | 0.13R | 9, +0.07 (+0.69 / -1.17) | 0 / 5 of 92 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.93 (net -360.3R / max drawdown 388.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.3R - limit 17R; longest drawdown 3002 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| ema_9_21_cross | 1.0 | 1h | **FAILED** | 281 | 43.1 | -0.141 | 0.75 | 47.7R | -0.14 / -0.15 | -0.18 / -0.10 | 0/5 ✗ | -0.20 | -0.26 | ✗  slow 21→17: -0.21R | 2 | 0.12R | 0, +0.00 (+0.00 / +0.00) | 93 / 5 of 111 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.75; recovery factor -0.83 (net -39.5R / max drawdown 47.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.6R - limit 17R; longest drawdown 2405 days = 73% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| R4-CLUC 🧪 lab | 1.0 | 15m | **FAILED** | 205 | 36.1 | -0.141 | 0.79 | 41.8R | -0.12 / -0.18 | -0.07 / -0.21 | 2/5 ✗ | -0.19 | -0.23 | ✗  depth 0.985→1.182: -0.36R | 1 | 0.11R | 1, +0.28 (+0.28 / +0.00) | 34 / 0 of 35 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.79; max drawdown 41.8R; not profitable in BOTH train and unseen test |
| bb_squeeze_breakout | 1.0 | 30m | **FAILED** | 717 | 48.7 | -0.142 | 0.76 | 107.3R | -0.21 / -0.06 | -0.18 / -0.10 | 0/5 ✗ | -0.25 | -0.37 | ✗  stop atr 1.5→1.2: -0.21R | 1 | 0.19R | 24, -0.71 (-0.64 / -1.19) | 79 / 15 of 168 | 0 | avg -0.14R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.95 (net -102.1R / max drawdown 107.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.1R - limit 17R; longest drawdown 1790 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-B-SWEEP-LIMIT | 1.0 | 5m | **FAILED** | 213 | 38.0 | -0.152 | 0.69 | 33.2R | -0.20 / -0.04 | -0.15 / -0.15 | 1/5 ✗ | -0.39 | -0.16 | ✗  stop max_width_atr 3.0→3.6: -0.15R | 2 | 0.19R | 7, -0.28 (-0.25 / -0.42) | 0 / 0 of 38 | 0 | avg -0.15R/trade (needs +0.15R); profit factor 0.69; max drawdown 33.2R; longest drawdown 727 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V5 🧪 lab | 1.0 | 30m | **FAILED** | 1965 | 31.0 | -0.163 | 0.76 | 341.4R | -0.16 / -0.16 | -0.19 / -0.13 | 0/5 ✗ | -0.26 | -0.35 | ✗  stop atr 1.5→1.2: -0.20R | 0 | 0.17R | 25, +0.30 (+0.20 / +0.75) | 219 / 11 of 332 | 0 | avg -0.16R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.94 (net -320.3R / max drawdown 341.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.4R - limit 17R; longest drawdown 1782 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V5 🧪 lab | 1.0 | 30m | **FAILED** | 5736 | 29.2 | -0.164 | 0.76 | 986.0R | -0.18 / -0.14 | -0.20 / -0.13 | 0/5 ✗ | -0.26 | -0.36 | ✗  rsi_hi 65→52: -0.23R | 0 | 0.18R | 71, +0.36 (+0.40 / +0.28) | 692 / 32 of 1037 | 0 | avg -0.16R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.95 (net -940.3R / max drawdown 986.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 42.4R - limit 17R; longest drawdown 1819 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| R4-AOMACD 🧪 lab | 1.0 | 30m | **FAILED** | 1063 | 33.9 | -0.165 | 0.77 | 184.4R | -0.22 / -0.05 | -0.13 / -0.19 | 1/5 ✗ | -0.25 | -0.35 | ✗  time_stop_bars 24→29: -0.17R | 0 | 0.17R | 23, -0.27 (-0.16 / -0.41) | 248 / 15 of 305 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.95 (net -175.8R / max drawdown 184.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 43.1R - limit 17R; longest drawdown 1804 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| trend_pullback | 1.0 | 30m | **FAILED** | 5745 | 46.6 | -0.169 | 0.72 | 990.8R | -0.19 / -0.12 | -0.20 / -0.14 | 0/5 ✗ | -0.27 | -0.36 | ✗  stop atr 1.5→1.2: -0.22R | 0 | 0.17R | 94, +0.12 (+0.26 / -0.13) | 633 / 53 of 1281 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.72; recovery factor -0.98 (net -970.4R / max drawdown 990.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.7R - limit 17R; longest drawdown 1760 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| rsi2_dip_buy | 1.0 | 30m | **FAILED** | 4673 | 48.1 | -0.170 | 0.44 | 799.2R | -0.16 / -0.20 | -0.17 / -0.17 | 0/5 ✗ | -0.26 | -0.35 | ✗  stop atr 2.0→1.6: -0.22R | 0 | 0.15R | 41, -0.08 (-0.11 / +0.06) | 894 / 19 of 1084 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.44; max drawdown 799.2R; longest drawdown 1825 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V5 🧪 lab | 1.0 | 30m | **FAILED** | 1682 | 34.4 | -0.170 | 0.76 | 317.2R | -0.20 / -0.14 | -0.21 / -0.13 | 0/5 ✗ | -0.27 | -0.36 | ✗  stop atr 1.5→1.2: -0.21R | 1 | 0.18R | 30, -0.22 (-0.13 / -0.84) | 148 / 10 of 226 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.90 (net -286.6R / max drawdown 317.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 42.6R - limit 17R; longest drawdown 1817 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP 🧪 lab | 1.0 | 5m | **FAILED** | 1009 | 33.6 | -0.173 | 0.77 | 178.7R | -0.19 / -0.14 | +0.01 / -0.27 | 0/5 ✗ | -0.23 | -0.29 | ✗  stop atr 2.0→1.6: -0.24R | 0 | 0.14R | 41, -0.47 (-0.37 / -1.18) | 9 / 32 of 117 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.98 (net -175.0R / max drawdown 178.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.0R - limit 17R; longest drawdown 681 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| macd_trend_cross | 1.0 | 30m | **FAILED** | 441 | 48.8 | -0.174 | 0.71 | 83.4R | -0.12 / -0.28 | -0.24 / -0.12 | 0/5 ✗ | -0.26 | -0.35 | ✗  stop atr 1.5→1.2: -0.19R | 0 | 0.18R | 3, -0.68 (-0.40 / -1.23) | 147 / 1 of 156 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.71; recovery factor -0.92 (net -76.6R / max drawdown 83.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.9R - limit 17R; longest drawdown 1783 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5 🧪 lab | 1.0 | 30m | **FAILED** | 6250 | 34.0 | -0.174 | 0.77 | 1125.0R | -0.21 / -0.10 | -0.23 / -0.13 | 0/5 ✗ | -0.28 | -0.38 | ✗  stop max_width_atr 3.0→2.4: -0.18R | 0 | 0.20R | 50, +0.52 (+0.32 / +0.97) | 574 / 27 of 903 | 0 | avg -0.17R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.97 (net -1086.9R / max drawdown 1125.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.4R - limit 17R; longest drawdown 1827 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-B-GRADED | 1.0 | 5m | **FAILED** | 874 | 36.2 | -0.177 | 0.62 | 155.5R | -0.19 / -0.14 | -0.21 / -0.14 | 1/5 ✗ | -0.22 | -0.19 | ✗  stop max_width_atr 3.0→2.4: -0.18R | 0 | 0.18R | 24, -0.42 (-0.57 / +0.34) | 0 / 0 of 280 | 0 | avg -0.18R/trade (needs +0.15R); profit factor 0.62; max drawdown 155.5R; longest drawdown 729 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP 🧪 lab | 1.0 | 5m | **FAILED** | 976 | 33.3 | -0.179 | 0.76 | 179.6R | -0.17 / -0.19 | -0.03 / -0.26 | 0/5 ✗ | -0.23 | -0.28 | ✗  stop atr 2.0→1.6: -0.24R | 0 | 0.14R | 39, -0.57 (-0.49 / -1.18) | 7 / 26 of 98 | 0 | avg -0.18R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.97 (net -174.9R / max drawdown 179.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.1R - limit 17R; longest drawdown 520 days = 72% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-B-GRADED | 1.0 | 15m | **FAILED** | 799 | 39.2 | -0.183 | 0.66 | 147.8R | -0.17 / -0.20 | -0.13 / -0.23 | 0/5 ✗ | -0.22 | -0.12 | ✗  stop max_width_atr 3.0→2.4: -0.18R | 0 | 0.17R | 7, -0.05 (-0.05 / +0.00) | 0 / 0 of 187 | 0 | avg -0.18R/trade (needs +0.15R); profit factor 0.66; max drawdown 147.8R; longest drawdown 1829 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| ema_9_21_cross | 1.0 | 30m | **FAILED** | 570 | 42.1 | -0.184 | 0.68 | 112.6R | -0.22 / -0.10 | -0.26 / -0.13 | 0/5 ✗ | -0.28 | -0.35 | ✗  slow 21→25: -0.28R | 0 | 0.16R | 7, -0.69 (-0.12 / -1.11) | 104 / 1 of 124 | 0 | avg -0.18R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.93 (net -105.1R / max drawdown 112.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.9R - limit 17R; longest drawdown 1790 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| PB-B-APLUS | 1.0 | 5m | **FAILED** | 176 | 34.7 | -0.188 | 0.62 | 33.2R | -0.20 / -0.15 | -0.20 / -0.17 | 0/5 ✗ | -0.37 | -0.15 | ✗  stop max_width_atr 3.0→3.6: -0.19R | 1 | 0.19R | 4, -0.10 (+0.01 / -0.42) | 0 / 0 of 24 | 0 | avg -0.19R/trade (needs +0.15R); profit factor 0.62; max drawdown 33.2R; longest drawdown 727 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-C 🧪 lab | 1.0 | 30m | **FAILED** | 12126 | 32.7 | -0.188 | 0.75 | 2287.5R | -0.19 / -0.19 | -0.18 / -0.19 | 0/5 ✗ | -0.30 | -0.41 | ✗  stop atr 1.5→1.2: -0.23R | 0 | 0.19R | 124, -0.22 (-0.14 / -0.41) | 0 / 70 of 647 | 0 | avg -0.19R/trade (needs +0.10R); profit factor 0.75; recovery factor -1.00 (net -2281.6R / max drawdown 2287.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.3R - limit 17R; longest drawdown 1787 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT 🧪 lab | 1.0 | 5m | **FAILED** | 295 | 33.6 | -0.189 | 0.75 | 71.0R | -0.32 / +0.05 | -0.16 / -0.20 | 2/5 ✗ | -0.24 | -0.36 | ✗  f_ext 2.0→1.6: -0.22R | 2 | 0.14R | 9, +0.36 (+0.36 / +0.00) | 1 / 12 of 24 | 0 | avg -0.19R/trade (needs +0.10R); profit factor 0.75; recovery factor -0.78 (net -55.7R / max drawdown 71.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 43.8R - limit 17R; longest drawdown 674 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| supertrend_flip | 1.0 | 30m | **FAILED** | 249 | 44.6 | -0.193 | 0.68 | 56.6R | -0.17 / -0.25 | -0.32 / -0.10 | 0/5 ✗ | -0.24 | -0.30 | ✗  adx_min 20→16: -0.24R | 1 | 0.12R | 1, -1.06 (-1.06 / +0.00) | 51 / 0 of 57 | 0 | avg -0.19R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.85 (net -48.1R / max drawdown 56.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.7R - limit 17R; longest drawdown 1762 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V2 🧪 lab | 1.0 | 15m | **FAILED** | 865 | 33.4 | -0.195 | 0.74 | 188.9R | -0.28 / -0.09 | -0.26 / -0.13 | 0/5 ✗ | -0.32 | -0.44 | ✗  stop atr 1.5→1.2: -0.21R | 1 | 0.22R | 17, +0.10 (-0.09 / +0.36) | 95 / 31 of 144 | 0 | avg -0.19R/trade (needs +0.10R); profit factor 0.74; recovery factor -0.89 (net -168.6R / max drawdown 188.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 47.2R - limit 17R; longest drawdown 1800 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT 🧪 lab | 1.0 | 5m | **FAILED** | 270 | 33.0 | -0.197 | 0.74 | 66.3R | -0.29 / -0.02 | -0.24 / -0.17 | 1/5 ✗ | -0.26 | -0.34 | ✗  f_ext 2.0→1.6: -0.26R | 2 | 0.15R | 6, +0.18 (+0.18 / +0.00) | 1 / 10 of 18 | 0 | avg -0.20R/trade (needs +0.10R); profit factor 0.74; recovery factor -0.80 (net -53.3R / max drawdown 66.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 46.0R - limit 17R; longest drawdown 575 days = 80% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 72 | 29.2 | -0.200 | 0.71 | 25.2R | -0.41 / +0.17 | -0.15 / -0.27 | 2/5 ✗ | -0.24 | -0.26 | ✗  f_ext 2.0→1.6: -0.24R | 1 | 0.05R | 0, +0.00 (+0.00 / +0.00) | 1 / 3 of 4 | 0 | avg -0.20R/trade (needs +0.10R); profit factor 0.71; recovery factor -0.57 (net -14.4R / max drawdown 25.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.6R - limit 17R; longest drawdown 2440 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V2 🧪 lab | 1.0 | 1h | **FAILED** | 84 | 42.9 | -0.204 | 0.54 | 19.4R | -0.22 / -0.14 | -0.21 / -0.20 | 1/5 ✗ | -0.27 | -0.33 | ✗  rsi_lo 35→28: -0.82R | 1 | 0.11R | 0, +0.00 (+0.00 / +0.00) | 137 / 0 of 138 | 0 | avg -0.20R/trade (needs +0.10R); profit factor 0.54; max drawdown 19.4R; longest drawdown 3305 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V2 🧪 lab | 1.0 | 15m | **FAILED** | 4978 | 27.9 | -0.205 | 0.71 | 1057.1R | -0.21 / -0.19 | -0.23 / -0.18 | 0/5 ✗ | -0.34 | -0.47 | ✗  stop atr 1.5→1.2: -0.26R | 0 | 0.23R | 56, +0.42 (+0.15 / +1.09) | 643 / 259 of 1033 | 0 | avg -0.21R/trade (needs +0.10R); profit factor 0.71; recovery factor -0.97 (net -1022.0R / max drawdown 1057.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.4R - limit 17R; longest drawdown 1808 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V2 🧪 lab | 1.0 | 15m | **FAILED** | 1741 | 29.8 | -0.210 | 0.72 | 413.2R | -0.20 / -0.23 | -0.24 / -0.18 | 0/5 ✗ | -0.35 | -0.50 | ✗  stop atr 1.5→1.2: -0.25R | 0 | 0.23R | 25, -0.13 (+0.01 / -1.16) | 198 / 81 of 332 | 0 | avg -0.21R/trade (needs +0.10R); profit factor 0.72; recovery factor -0.89 (net -365.9R / max drawdown 413.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.3R - limit 17R; longest drawdown 1753 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| ema_9_21_cross | 1.0 | 15m | **FAILED** | 1560 | 42.4 | -0.212 | 0.65 | 336.6R | -0.23 / -0.17 | -0.25 / -0.18 | 0/5 ✗ | -0.33 | -0.46 | ✗  stop atr 1.5→1.2: -0.30R | 0 | 0.23R | 27, +0.07 (+0.13 / -0.14) | 70 / 5 of 106 | 0 | avg -0.21R/trade (needs +0.10R); profit factor 0.65; recovery factor -0.98 (net -331.5R / max drawdown 336.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.2R - limit 17R; longest drawdown 1804 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V2 🧪 lab | 1.0 | 30m | **FAILED** | 962 | 41.0 | -0.217 | 0.65 | 234.2R | -0.20 / -0.24 | -0.26 / -0.17 | 1/5 ✗ | -0.33 | -0.43 | ✗  rsi_lo 35→28: -0.27R | 2 | 0.19R | 11, +0.07 (+0.25 / -0.25) | 330 / 1 of 353 | 0 | avg -0.22R/trade (needs +0.10R); profit factor 0.65; max drawdown 234.2R; longest drawdown 1731 days = 95% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V2 🧪 lab | 1.0 | 15m | **FAILED** | 4808 | 34.0 | -0.222 | 0.72 | 1126.4R | -0.26 / -0.15 | -0.25 / -0.19 | 0/5 ✗ | -0.35 | -0.48 | ✗  stop max_width_atr 3.0→2.4: -0.24R | 0 | 0.26R | 49, +0.46 (+0.33 / +0.89) | 553 / 180 of 855 | 0 | not cost-viable: fees + slippage 0.26R per trade (stop must be ≥ 4x the round-trip cost); avg -0.22R/trade (needs +0.10R); profit factor 0.72; recovery factor -0.95 (net -1068.1R / max drawdown 1126.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.6R - limit 17R; longest drawdown 1812 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V1 🧪 lab | 1.0 | 30m | **FAILED** | 4378 | 31.6 | -0.223 | 0.7 | 988.1R | -0.23 / -0.21 | -0.27 / -0.19 | 0/5 ✗ | -0.34 | -0.46 | ✗  stop atr 1.5→1.2: -0.28R | 0 | 0.20R | 36, -0.35 (-0.22 / -0.76) | 0 / 24 of 134 | 0 | avg -0.22R/trade (needs +0.10R); profit factor 0.70; recovery factor -0.99 (net -976.4R / max drawdown 988.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 47.4R - limit 17R; longest drawdown 1685 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| supertrend_flip | 1.0 | 1h | **FAILED** | 217 | 44.2 | -0.227 | 0.61 | 50.2R | -0.22 / -0.25 | -0.27 / -0.19 | 0/5 ✗ | -0.28 | -0.33 | ✗  stop atr 2.0→1.6: -0.26R | 1 | 0.08R | 0, +0.00 (+0.00 / +0.00) | 27 / 2 of 40 | 0 | avg -0.23R/trade (needs +0.10R); profit factor 0.61; recovery factor -0.98 (net -49.3R / max drawdown 50.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.9R - limit 17R; longest drawdown 3152 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V2 🧪 lab | 1.0 | 1h | **FAILED** | 1458 | 45.6 | -0.235 | 0.58 | 343.1R | -0.23 / -0.26 | -0.26 / -0.21 | 0/5 ✗ | -0.31 | -0.39 | ✗  rsi_lo 35→28: -0.45R | 0 | 0.13R | 5, -0.12 (-0.08 / -0.18) | 435 / 1 of 469 | 0 | avg -0.24R/trade (needs +0.10R); profit factor 0.58; max drawdown 343.1R; longest drawdown 3375 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5-S2 🧪 lab | 1.0 | 15m | **FAILED** | 12204 | 33.9 | -0.236 | 0.69 | 2942.6R | -0.26 / -0.19 | -0.27 / -0.21 | 0/5 ✗ | -0.36 | -0.49 | ✗  stop max_width_atr 3.0→2.4: -0.26R | 0 | 0.24R | 131, +0.40 (+0.29 / +0.68) | 1446 / 97 of 2359 | 0 | avg -0.24R/trade (needs +0.10R); profit factor 0.69; recovery factor -0.98 (net -2875.0R / max drawdown 2942.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.5R - limit 17R; longest drawdown 1789 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| trend_pullback | 1.0 | 15m | **FAILED** | 9795 | 45.3 | -0.237 | 0.64 | 2329.6R | -0.25 / -0.22 | -0.27 / -0.21 | 0/5 ✗ | -0.37 | -0.51 | ✗  stop atr 1.5→1.2: -0.31R | 0 | 0.25R | 146, +0.05 (+0.06 / +0.02) | 796 / 96 of 1427 | 0 | avg -0.24R/trade (needs +0.10R); profit factor 0.64; recovery factor -1.00 (net -2320.3R / max drawdown 2329.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 43.8R - limit 17R; longest drawdown 1830 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V1-FDISP 🧪 lab | 1.0 | 30m | **FAILED** | 2452 | 30.8 | -0.239 | 0.68 | 599.7R | -0.20 / -0.29 | -0.31 / -0.19 | 0/5 ✗ | -0.35 | -0.46 | ✗  stop atr 1.5→1.2: -0.29R | 0 | 0.19R | 17, -0.55 (-0.42 / -1.17) | 0 / 10 of 58 | 0 | avg -0.24R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.98 (net -586.4R / max drawdown 599.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.7R - limit 17R; longest drawdown 1684 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V5 🧪 lab | 1.0 | 15m | **FAILED** | 10754 | 27.4 | -0.244 | 0.66 | 2659.3R | -0.24 / -0.25 | -0.28 / -0.21 | 0/5 ✗ | -0.39 | -0.54 | ✗  stop atr 1.5→1.2: -0.31R | 0 | 0.26R | 127, +0.32 (+0.22 / +0.55) | 643 / 39 of 1033 | 0 | not cost-viable: fees + slippage 0.26R per trade (stop must be ≥ 4x the round-trip cost); avg -0.24R/trade (needs +0.10R); profit factor 0.66; recovery factor -0.99 (net -2625.8R / max drawdown 2659.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 48.9R - limit 17R; longest drawdown 1821 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P08-SESSION-BREAKOUT-V5 🧪 lab | 1.0 | 15m | **FAILED** | 1950 | 32.5 | -0.246 | 0.68 | 501.7R | -0.28 / -0.20 | -0.29 / -0.20 | 0/5 ✗ | -0.39 | -0.52 | ✗  stop atr 1.5→1.2: -0.28R | 0 | 0.25R | 36, -0.15 (-0.30 / +0.37) | 95 / 9 of 144 | 0 | not cost-viable: fees + slippage 0.25R per trade (stop must be ≥ 4x the round-trip cost); avg -0.25R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.96 (net -479.3R / max drawdown 501.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.5R - limit 17R; longest drawdown 1817 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V5 🧪 lab | 1.0 | 1h | **FAILED** | 39 | 35.9 | -0.247 | 0.57 | 11.8R | -0.10 / -0.44 | -0.67 / +0.04 | 1/5 ✗ | -0.23 | -0.34 | ✗  stop max_width_atr 3.0→2.4: -0.51R | 1 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 59 / 26 of 88 | 0 | avg -0.25R/trade (needs +0.10R); profit factor 0.57; max drawdown 11.8R; longest drawdown 3191 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| rsi2_dip_buy | 1.0 | 15m | **FAILED** | 7419 | 39.4 | -0.249 | 0.29 | 1847.7R | -0.22 / -0.31 | -0.26 / -0.23 | 0/5 ✗ | -0.39 | -0.53 | ✗  stop atr 2.0→1.6: -0.32R | 0 | 0.23R | 51, -0.18 (-0.17 / -0.24) | 875 / 38 of 1035 | 0 | avg -0.25R/trade (needs +0.10R); profit factor 0.29; max drawdown 1847.7R; longest drawdown 1829 days = 100% of the tested period (limit 60%); loss clustering: 24 losses in a row as it happened, random orders stay at or below 21 in 95% of cases; not profitable in BOTH train and unseen test |
| P07-SQUEEZE-RETEST-V5 🧪 lab | 1.0 | 15m | **FAILED** | 3800 | 28.8 | -0.252 | 0.67 | 988.2R | -0.26 / -0.24 | -0.27 / -0.23 | 0/5 ✗ | -0.40 | -0.55 | ✗  stop atr 1.5→1.2: -0.31R | 0 | 0.25R | 52, +0.08 (+0.01 / +0.30) | 198 / 35 of 332 | 0 | avg -0.25R/trade (needs +0.10R); profit factor 0.67; recovery factor -0.97 (net -955.8R / max drawdown 988.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.4R - limit 17R; longest drawdown 1755 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP | 1.0 | 30m | **FAILED** | 199 | 29.1 | -0.256 | 0.7 | 60.0R | -0.12 / -0.48 | -0.40 / -0.09 | 1/5 ✗ | -0.37 | -0.47 | ✗  time_stop_bars 30→24: -0.30R | 2 | 0.23R | 6, -0.83 (-1.17 / -0.17) | 35 / 71 of 119 | 0 | avg -0.26R/trade (needs +0.10R); profit factor 0.70; max drawdown 60.0R; longest drawdown 1606 days = 89% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V2 🧪 lab | 1.0 | 30m | **FAILED** | 1177 | 29.9 | -0.256 | 0.67 | 306.2R | -0.27 / -0.24 | -0.25 / -0.26 | 0/5 ✗ | -0.37 | -0.47 | ✗  stop atr 1.5→1.2: -0.32R | 0 | 0.19R | 16, -0.58 (-0.59 / -0.55) | 0 / 5 of 42 | 0 | avg -0.26R/trade (needs +0.10R); profit factor 0.67; recovery factor -0.98 (net -301.3R / max drawdown 306.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 50.9R - limit 17R; longest drawdown 1810 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P02-EMA-PULLBACK-V3 🧪 lab | 1.0 | 4h | **FAILED** | 127 | 22.8 | -0.257 | 0.62 | 33.0R | -0.22 / -0.31 | -0.28 / -0.22 | 1/5 ✗ | -0.29 | -0.32 | ✗  slow 50→60: -0.28R | 1 | 0.06R | 0, +0.00 (+0.00 / +0.00) | 402 / 165 of 572 | 0 | avg -0.26R/trade (needs +0.10R); profit factor 0.62; recovery factor -0.99 (net -32.6R / max drawdown 33.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 47.6R - limit 17R; longest drawdown 2915 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V2 🧪 lab | 1.0 | 15m | **FAILED** | 85 | 31.8 | -0.261 | 0.61 | 32.7R | -0.23 / -0.30 | -0.44 / -0.09 | 1/5 ✗ | -0.36 | -0.40 | ✗  stop buffer_atr 0.2→0.24: -0.31R | 1 | 0.15R | 1, +0.70 (+0.00 / +0.70) | 38 / 20 of 59 | 0 | avg -0.26R/trade (needs +0.10R); profit factor 0.61; max drawdown 32.7R; not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V2 🧪 lab | 1.0 | 30m | **FAILED** | 4298 | 45.7 | -0.266 | 0.56 | 1168.8R | -0.24 / -0.32 | -0.26 / -0.27 | 0/5 ✗ | -0.39 | -0.51 | ✗  stop atr 1.5→1.2: -0.32R | 0 | 0.21R | 42, -0.13 (+0.14 / -0.49) | 381 / 8 of 482 | 0 | avg -0.27R/trade (needs +0.10R); profit factor 0.56; max drawdown 1168.8R; longest drawdown 1723 days = 94% of the tested period (limit 60%); loss clustering: 18 losses in a row as it happened, random orders stay at or below 17 in 95% of cases; not profitable in BOTH train and unseen test |
| P03-FIB-PULLBACK-V5 🧪 lab | 1.0 | 15m | **FAILED** | 10547 | 32.9 | -0.270 | 0.67 | 2890.8R | -0.29 / -0.22 | -0.30 / -0.24 | 0/5 ✗ | -0.41 | -0.54 | ✗  stop buffer_atr 0.2→0.16: -0.28R | 0 | 0.29R | 109, +0.28 (+0.23 / +0.40) | 553 / 26 of 855 | 0 | not cost-viable: fees + slippage 0.29R per trade (stop must be ≥ 4x the round-trip cost); avg -0.27R/trade (needs +0.10R); profit factor 0.67; recovery factor -0.98 (net -2845.3R / max drawdown 2890.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 53.8R - limit 17R; longest drawdown 1822 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P11-MOMENTUM-V4 🧪 lab | 1.0 | 30m | **FAILED** | 4034 | 30.6 | -0.271 | 0.65 | 1098.0R | -0.29 / -0.23 | -0.29 / -0.25 | 0/5 ✗ | -0.38 | -0.48 | ✗  rt_bars 8→10: -0.30R | 0 | 0.22R | 40, -0.10 (-0.20 / +0.11) | 0 / 74 of 226 | 0 | avg -0.27R/trade (needs +0.10R); profit factor 0.65; recovery factor -1.00 (net -1094.5R / max drawdown 1098.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 51.9R - limit 17R; longest drawdown 1824 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V5 🧪 lab | 1.0 | 15m | **FAILED** | 205 | 30.7 | -0.274 | 0.6 | 64.8R | -0.14 / -0.43 | -0.41 / -0.17 | 1/5 ✗ | -0.34 | -0.38 | ✗  stop buffer_atr 0.2→0.24: -0.29R | 1 | 0.16R | 4, +0.09 (+0.39 / -0.21) | 38 / 17 of 59 | 0 | avg -0.27R/trade (needs +0.10R); profit factor 0.60; max drawdown 64.8R; not profitable in BOTH train and unseen test |
| P09-SWEEP-MSS-V5 🧪 lab | 1.0 | 30m | **FAILED** | 88 | 29.5 | -0.280 | 0.58 | 26.5R | -0.27 / -0.30 | -0.12 / -0.46 | 0/5 ✗ | -0.32 | -0.36 | ✗  k 5→6: -0.33R | 1 | 0.12R | 1, +0.16 (+0.00 / +0.16) | 21 / 16 of 47 | 0 | avg -0.28R/trade (needs +0.10R); profit factor 0.58; max drawdown 26.5R; longest drawdown 1740 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| R4-BBRSI 🧪 lab | 1.0 | 1h | **FAILED** | 1023 | 29.8 | -0.284 | 0.63 | 303.4R | -0.32 / -0.20 | -0.25 / -0.31 | 0/5 ✗ | -0.36 | -0.42 | ✗  rsi_n 14→17: -0.39R | 1 | 0.13R | 6, +0.90 (+0.87 / +1.07) | 564 / 5 of 613 | 0 | avg -0.28R/trade (needs +0.10R); profit factor 0.63; max drawdown 303.4R; longest drawdown 3379 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| bb_squeeze_breakout | 1.0 | 15m | **FAILED** | 1527 | 43.8 | -0.285 | 0.58 | 439.3R | -0.30 / -0.26 | -0.32 / -0.24 | 0/5 ✗ | -0.43 | -0.56 | ✗  stop atr 1.5→1.2: -0.36R | 0 | 0.27R | 39, -0.05 (-0.01 / -0.12) | 60 / 10 of 129 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); avg -0.28R/trade (needs +0.10R); profit factor 0.58; recovery factor -0.99 (net -434.9R / max drawdown 439.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 47.9R - limit 17R; longest drawdown 1806 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT 🧪 lab | 1.0 | 1h | **FAILED** | 59 | 25.4 | -0.290 | 0.59 | 23.4R | -0.60 / +0.13 | -0.35 / -0.21 | 2/5 ✗ | -0.34 | -0.35 | ✗  f_ext 2.0→1.6: -0.41R | 0 | 0.05R | 0, +0.00 (+0.00 / +0.00) | 1 / 3 of 4 | 0 | avg -0.29R/trade (needs +0.10R); profit factor 0.59; recovery factor -0.73 (net -17.1R / max drawdown 23.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 51.2R - limit 17R; longest drawdown 3219 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| R4-BBRSI 🧪 lab | 1.0 | 30m | **FAILED** | 2685 | 31.1 | -0.305 | 0.62 | 840.4R | -0.31 / -0.30 | -0.33 / -0.29 | 0/5 ✗ | -0.42 | -0.53 | ✗  bb_k 2→3: -0.35R | 0 | 0.20R | 21, +0.06 (-0.04 / +0.64) | 475 / 17 of 549 | 0 | avg -0.31R/trade (needs +0.10R); profit factor 0.62; max drawdown 840.4R; longest drawdown 1820 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P06-VWAP-REVERSION-V2 🧪 lab | 1.0 | 15m | **FAILED** | 4027 | 34.8 | -0.330 | 0.57 | 1344.1R | -0.30 / -0.37 | -0.34 / -0.32 | 0/5 ✗ | -0.50 | -0.67 | ✗  stop atr 1.5→1.2: -0.42R | 0 | 0.28R | 56, -0.10 (+0.09 / -0.38) | 380 / 1 of 482 | 0 | not cost-viable: fees + slippage 0.28R per trade (stop must be ≥ 4x the round-trip cost); avg -0.33R/trade (needs +0.10R); profit factor 0.57; max drawdown 1344.1R; longest drawdown 1725 days = 95% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| P05-RANGE-REVERSAL-V2 🧪 lab | 1.0 | 15m | **FAILED** | 10613 | 42.2 | -0.374 | 0.45 | 3976.1R | -0.36 / -0.41 | -0.37 / -0.38 | 0/5 ✗ | -0.56 | -0.74 | ✗  stop atr 1.5→1.2: -0.47R | 0 | 0.29R | 103, -0.03 (+0.03 / -0.15) | 325 / 2 of 463 | 0 | not cost-viable: fees + slippage 0.29R per trade (stop must be ≥ 4x the round-trip cost); avg -0.37R/trade (needs +0.10R); profit factor 0.45; max drawdown 3976.1R; longest drawdown 1815 days = 99% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| S8-PDH-PDL-SWEEP-noSMC | 1.0 | 30m | **FAILED** | 873 | 27.8 | -0.383 | 0.57 | 346.3R | -0.30 / -0.54 | -0.48 / -0.29 | 0/5 ✗ | -0.52 | -0.62 | ✗  stop buffer_atr 0.2→0.16: -0.41R | 0 | 0.27R | 16, -0.93 (-1.18 / -0.52) | 358 / 753 of 1292 | 0 | not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); avg -0.38R/trade (needs +0.10R); profit factor 0.57; max drawdown 346.3R; longest drawdown 1638 days = 90% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| liquidity_sweep_reversal | 1.0 | 30m | **FAILED** | 407 | 40.3 | -0.401 | 0.45 | 164.2R | -0.42 / -0.37 | -0.43 / -0.35 | 1/5 ✗ | -0.53 | -0.64 | ✗  stop atr 1.0→0.8: -0.45R | 0 | 0.25R | 8, -0.82 (-0.65 / -1.30) | 85 / 159 of 265 | 0 | not cost-viable: fees + slippage 0.25R per trade (stop must be ≥ 4x the round-trip cost); avg -0.40R/trade (needs +0.10R); profit factor 0.45; max drawdown 164.2R; longest drawdown 1802 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| ema_9_21_cross | 1.0 | 5m | **FAILED** | 1660 | 36.8 | -0.459 | 0.42 | 770.7R | -0.45 / -0.48 | -0.51 / -0.41 | 0/5 ✗ | -0.69 | -0.93 | ✗  stop atr 1.5→1.2: -0.57R | 0 | 0.41R | 72, +0.11 (+0.05 / +0.25) | 164 / 21 of 257 | 0 | not cost-viable: fees + slippage 0.41R per trade (stop must be ≥ 4x the round-trip cost); avg -0.46R/trade (needs +0.10R); profit factor 0.42; recovery factor -0.99 (net -762.6R / max drawdown 770.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 66.3R - limit 17R; longest drawdown 713 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test |
| liquidity_sweep_reversal | 1.0 | 15m | **FAILED** | 1491 | 38.9 | -0.467 | 0.41 | 702.7R | -0.41 / -0.55 | -0.44 / -0.50 | 0/5 ✗ | -0.68 | -0.88 | ✗  stop atr 1.0→0.8: -0.56R | 0 | 0.37R | 14, -0.58 (-0.70 / -0.28) | 68 / 168 of 256 | 0 | not cost-viable: fees + slippage 0.37R per trade (stop must be ≥ 4x the round-trip cost); avg -0.47R/trade (needs +0.10R); profit factor 0.41; max drawdown 702.7R; longest drawdown 1755 days = 98% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-B-SWEEP-15M | 1.0 | 15m | **FAILED** | 212 | 33.5 | -0.603 | 0.28 | 131.2R | -0.60 / -0.60 | -0.61 / -0.60 | 0/5 ✗ | -0.61 | -0.74 | ✗  time_stop_bars 16→13: -0.60R | 0 | 0.49R | 3, +0.17 (+0.17 / +0.00) | 0 / 0 of 22 | 0 | not cost-viable: fees + slippage 0.49R per trade (stop must be ≥ 4x the round-trip cost); avg -0.60R/trade (needs +0.15R); profit factor 0.28; max drawdown 131.2R; longest drawdown 703 days = 99% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| PB-B-SWEEP | 1.0 | 5m | **FAILED** | 906 | 34.8 | -0.630 | 0.26 | 572.0R | -0.68 / -0.52 | -0.61 / -0.65 | 0/5 ✗ | -0.71 | -0.82 | ✗  time_stop_bars 48→38: -0.63R | 0 | 0.62R | 11, -0.20 (-0.16 / -0.30) | 0 / 0 of 38 | 0 | not cost-viable: fees + slippage 0.62R per trade (stop must be ≥ 4x the round-trip cost); avg -0.63R/trade (needs +0.15R); profit factor 0.26; max drawdown 572.0R; longest drawdown 728 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| liquidity_sweep_reversal | 1.0 | 5m | **FAILED** | 3083 | 32.7 | -0.728 | 0.28 | 2248.8R | -0.72 / -0.74 | -0.80 / -0.66 | 0/5 ✗ | -1.14 | -1.55 | ✗  stop atr 1.0→0.8: -0.93R | 0 | 0.69R | 64, -0.16 (-0.27 / +0.08) | 169 / 371 of 611 | 0 | not cost-viable: fees + slippage 0.69R per trade (stop must be ≥ 4x the round-trip cost); avg -0.73R/trade (needs +0.10R); profit factor 0.28; max drawdown 2248.8R; longest drawdown 729 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test |
| donchian_breakout-VEXIT-S4 🧪 lab | 1.0 | 4h | **RETIRED** | 954 | 40.8 | +0.253 | 1.47 | 18.6R | +0.27 / +0.21 | +0.25 / +0.26 | 5/5 | +0.22 | +0.20 | stable | 7 | 0.04R | 8, +0.77 (+0.77 / +0.00) | 230 / 141 of 572 | 0 | Monte Carlo 95% worst drawdown per 100 trades 17.7R - limit 17R |

### 3b. Strategy lifecycle and control twins
IDEA → FORMALIZED → BACKTESTING → VALIDATION → PAPER_TRADING (automatic) → APPROVED (only with your yes). Strategy versions tested so far: **173** (`memory/experiments.md`); full record per version and timeframe in `memory/strategy_registry.csv`.

**Trials counter:** 690 strategy / version / timeframe tests so far (`memory/trials.csv`). The more ideas are tested, the more one looks good by luck, so PAPER_TRADING now also needs a t-statistic of the average trade ≥ **3.80** (Bonferroni: family-wise false-winner rate 0.05 over 690 trials; with 1 trial it would be 1.65).

**Research run duration:** 55.4 min (budget 90 min).

**Lookahead / recursive check** (on BTC): 136 cards checked - history cut after 6 signal candles, and started 500 candles later; 0 BIASED (332.6 s).

**Monte Carlo** (1000 shuffles of each cell's trades): PAPER_TRADING also needs the 95% worst drawdown ≤ 8R.

| Strategy | TF | Status | Trades | Drawdown as it happened | 95% worst drawdown | Expected worst losing streak |
|---|---|---|---|---|---|---|
| P01-BREAKOUT-V1-FRETEST v1.0 | 4h | PAPER_TRADING | 1052 | 34.6R | 25.6R ✗ | 18 |
| P01-BREAKOUT-V2 v1.0 | 30m | PAPER_TRADING | 1319 | 91.5R | 76.4R ✗ | 20 |
| P01-BREAKOUT-V3 v1.0 | 4h | VALIDATION | 370 | 15.0R | 21.4R ✗ | 14 |
| P03-FIB-PULLBACK-V5 v1.0 | 1h | PAPER_TRADING | 5233 | 664.2R | 662.7R ✗ | 25 |
| P12-LEADER-V2 v1.0 | 4h | VALIDATION | 502 | 9.0R | 20.6R ✗ | 13 |
| P13-TURTLE-C v1.0 | 4h | PAPER_TRADING | 467 | 8.2R | 11.6R ✗ | 11 |
| P13-TURTLE-V1 v1.0 | 4h | VALIDATION | 157 | 10.5R | 15.3R ✗ | 12 |
| P13-TURTLE-V2 v1.0 | 4h | VALIDATION | 124 | 8.9R | 12.5R ✗ | 10 |
| P13-TURTLE-V3-S2 v1.0 | 4h | VALIDATION | 129 | 8.8R | 13.5R ✗ | 12 |
| P13-TURTLE-V3 v1.0 | 4h | VALIDATION | 128 | 9.6R | 14.2R ✗ | 12 |
| R4-HLHB v1.0 | 4h | VALIDATION | 47 | 5.4R | 8.4R ✗ | 7 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 | 30m | VALIDATION | 85 | 5.1R | 12.1R ✗ | 9 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 | 30m | VALIDATION | 97 | 7.2R | 12.1R ✗ | 9 |
| TRD-H4-BREAKOUT-S3 v1.0 | 1h | PAPER_TRADING | 976 | 21.4R | 35.5R ✗ | 17 |
| donchian_breakout-VEXIT-FDISP-FRETEST v1.0 | 4h | PAPER_TRADING | 574 | 10.8R | 17.7R ✗ | 14 |
| donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 | 4h | VALIDATION | 41 | 9.1R | 7.5R | 7 |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 | 4h | PAPER_TRADING | 789 | 19.5R | 19.9R ✗ | 15 |
| donchian_breakout-VEXIT-FDISP-S1 v1.0 | 4h | PAPER_TRADING | 888 | 24.5R | 25.5R ✗ | 16 |
| donchian_breakout-VEXIT-FDISP-S2 v1.0 | 4h | PAPER_TRADING | 818 | 19.9R | 24.2R ✗ | 15 |
| donchian_breakout-VEXIT-FDISP v1.0 | 4h | APPROVED | 643 | 18.6R | 22.4R ✗ | 14 |
| donchian_breakout-VEXIT-FRETEST v1.0 | 4h | PAPER_TRADING | 754 | 20.3R | 22.1R ✗ | 16 |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 | 4h | PAPER_TRADING | 433 | 11.2R | 18.3R ✗ | 14 |
| donchian_breakout-VEXIT-S4-FDISP v1.0 | 4h | VALIDATION | 482 | 20.2R | 21.8R ✗ | 14 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 | 4h | PAPER_TRADING | 761 | 18.6R | 23.8R ✗ | 17 |
| donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 | 4h | PAPER_TRADING | 857 | 25.7R | 25.1R ✗ | 17 |
| donchian_breakout-VEXIT-S4-FRETEST v1.0 | 4h | PAPER_TRADING | 579 | 24.6R | 22.7R ✗ | 17 |
| donchian_breakout-VEXIT-S4 v1.1 | 4h | PAPER_TRADING | 646 | 25.9R | 23.1R ✗ | 15 |
| donchian_breakout-VEXIT v1.0 | 4h | APPROVED | 840 | 17.9R | 23.7R ✗ | 16 |
| donchian_breakout v1.0 | 4h | APPROVED | 866 | 10.7R | 20.4R ✗ | 11 |

**Rule significance:** in 175 strategy / timeframe cell(s) an entry rule adds nothing (the card does at least as well without it). Simpler cards queued in the lab: none.

**Family gates (Phase 19 A, rules v1) - active since your yes on 2026-10-10.** The single max-drawdown gate is being replaced by a family table (config.yaml → family_gates). Old and new verdicts side by side; until you say yes after the shadow period, only the OLD verdict moves anything.

23 of 333 strategy / timeframe tests would get a different verdict.

| Strategy | TF | Group | Old verdict | New verdict | Recovery | 95% DD per 100 trades | Longest DD | Why (new rule) |
|---|---|---|---|---|---|---|---|---|
| P01-BREAKOUT-V1-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 9.23 | 16.7R | 448 d (13%) | passes every gate |
| P01-BREAKOUT-V3 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 5.46 | 16.9R | 545 d (17%) | multiple-testing bar: t-statistic 3.01 of the average trade, needs 3.80 after 690 trials |
| P12-LEADER-V1 v1.0 | 4h | trend | VALIDATION | **BACKTESTING** | 5.87 | 18.6R | 492 d (16%) | Monte Carlo 95% worst drawdown per 100 trades 18.6R - limit 17R |
| P12-LEADER-V2 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 6.77 | 15.3R | 379 d (12%) | multiple-testing bar: t-statistic 3.29 of the average trade, needs 3.80 after 690 trials; ±20% test: look 3→2 gives +0.00R; HIGH OVERFITTING RISK: 54% of the profit from window 2 |
| P13-TURTLE-C v1.0 | 4h | trend | VALIDATION | **PAPER_TRADING** | 12.42 | 9.5R | 486 d (15%) | passes every gate |
| P13-TURTLE-V1 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 14.02 | 15.6R | 800 d (24%) | multiple-testing bar: t-statistic 3.44 of the average trade, needs 3.80 after 690 trials |
| P13-TURTLE-V2 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 16.65 | 13.0R | 800 d (29%) | multiple-testing bar: t-statistic 3.12 of the average trade, needs 3.80 after 690 trials |
| P13-TURTLE-V3-S2 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 18.08 | 14.4R | 800 d (26%) | multiple-testing bar: t-statistic 3.16 of the average trade, needs 3.80 after 690 trials |
| P13-TURTLE-V3 v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 15.41 | 14.7R | 800 d (26%) | multiple-testing bar: t-statistic 3.08 of the average trade, needs 3.80 after 690 trials |
| donchian_breakout-VEXIT-FDISP-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 12.17 | 13.7R | 313 d (9%) | passes every gate |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 15.0 | 13.7R | 258 d (8%) | passes every gate |
| donchian_breakout-VEXIT-FDISP-S1 v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 9.75 | 16.5R | 302 d (9%) | passes every gate |
| donchian_breakout-VEXIT-FDISP-S2 v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 8.09 | 16.5R | 616 d (18%) | passes every gate |
| donchian_breakout-VEXIT-FDISP v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 7.68 | 16.2R | 529 d (16%) | passes every gate |
| donchian_breakout-VEXIT-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 8.53 | 14.4R | 510 d (15%) | passes every gate |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 10.1 | 15.2R | 383 d (12%) | passes every gate |
| donchian_breakout-VEXIT-S4-FDISP v1.0 | 4h | trend | BACKTESTING | **VALIDATION** | 5.92 | 16.9R | 776 d (24%) | multiple-testing bar: t-statistic 3.66 of the average trade, needs 3.80 after 690 trials; HIGH OVERFITTING RISK: 53% of the profit from window 5 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 8.62 | 16.4R | 500 d (15%) | passes every gate |
| donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 7.49 | 16.2R | 612 d (18%) | passes every gate |
| donchian_breakout-VEXIT-S4-FRETEST v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 7.24 | 15.9R | 501 d (15%) | passes every gate |
| donchian_breakout-VEXIT-S4 v1.1 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 9.66 | 16.8R | 478 d (14%) | passes every gate |
| donchian_breakout-VEXIT v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 11.31 | 16.2R | 430 d (13%) | passes every gate |
| donchian_breakout v1.0 | 4h | trend | BACKTESTING | **PAPER_TRADING** | 8.77 | 14.1R | 584 d (18%) | passes every gate |

**Near-duplicates** (same timeframe, >= 70% of trades shared - counted as one idea, nothing else changes):

- P01-BREAKOUT-V1-FRETEST v1.0 4h = near-duplicate of P01-BREAKOUT-V4-FRETEST v1.0 4h (83% of 1,052 trades shared)

- P01-BREAKOUT-V2-FDISP v1.0 1h = near-duplicate of donchian_breakout-VEXIT-FDISP v1.0 1h (77% of 1,506 trades shared)

- P01-BREAKOUT-V2-FDISP v1.0 30m = near-duplicate of donchian_breakout-VEXIT-FDISP v1.0 30m (75% of 947 trades shared)

- P01-BREAKOUT-V2-FRETEST v1.0 1h = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 1h (77% of 1,841 trades shared)

- P01-BREAKOUT-V2-FRETEST v1.0 30m = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 30m (75% of 1,212 trades shared)

- P01-BREAKOUT-V2 v1.0 1h = near-duplicate of donchian_breakout v1.0 1h (75% of 2,028 trades shared)

- P01-BREAKOUT-V2 v1.0 30m = near-duplicate of donchian_breakout v1.0 30m (70% of 1,319 trades shared)

- P01-BREAKOUT-V4 v1.0 4h = near-duplicate of P01-BREAKOUT-V1 v1.0 4h (83% of 982 trades shared)

- P02-EMA-PULLBACK-V4-S1 v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (86% of 355 trades shared)

- P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (76% of 461 trades shared)

- P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (75% of 373 trades shared)

- P02-EMA-PULLBACK-V4-S6-FHTF v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (80% of 296 trades shared)

- P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h = near-duplicate of P02-EMA-PULLBACK-V4-S6 v1.0 4h (89% of 409 trades shared)

- P03-FIB-PULLBACK-V4 v1.0 4h = near-duplicate of P03-FIB-PULLBACK-V1 v1.0 4h (99% of 259 trades shared)

- P05-RANGE-REVERSAL-V4-S1 v1.0 4h = near-duplicate of P05-RANGE-REVERSAL-V1 v1.0 4h (85% of 431 trades shared)

- P05-RANGE-REVERSAL-V4 v1.0 4h = near-duplicate of P05-RANGE-REVERSAL-V1 v1.0 4h (94% of 372 trades shared)

- P07-SQUEEZE-RETEST-V1-S2 v1.0 4h = near-duplicate of P07-SQUEEZE-RETEST-V4-S2 v1.0 4h (75% of 2,475 trades shared)

- P13-TURTLE-V3-S2 v1.0 4h = near-duplicate of P13-TURTLE-V3 v1.0 4h (92% of 129 trades shared)

- PB-A-GRADED v1.0 5m = near-duplicate of PB-A-APLUS v1.0 5m (81% of 72 trades shared)

- PB-B-SWEEP-LIMIT v1.0 5m = near-duplicate of PB-B-APLUS v1.0 5m (76% of 213 trades shared)

- TRD-H4-BREAKOUT-FDISP v1.0 15m = near-duplicate of TRD-H4-BREAKOUT-S3-FDISP v1.0 15m (94% of 743 trades shared)

- TRD-H4-BREAKOUT-FDISP v1.0 1h = near-duplicate of TRD-H4-BREAKOUT-S3-FDISP v1.0 1h (89% of 662 trades shared)

- TRD-H4-BREAKOUT-FDISP v1.0 30m = near-duplicate of TRD-H4-BREAKOUT-S3-FDISP v1.0 30m (93% of 420 trades shared)

- TRD-H4-BREAKOUT-FDISP v1.0 5m = near-duplicate of TRD-H4-BREAKOUT-S3-FDISP v1.0 5m (94% of 976 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m = near-duplicate of TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m (90% of 239 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 1h = near-duplicate of TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 1h (78% of 72 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 30m = near-duplicate of TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 30m (86% of 97 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 5m = near-duplicate of TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 5m (89% of 295 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 15m = near-duplicate of TRD-H4-BREAKOUT-FDISP-S2 v1.0 15m (83% of 1,067 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 1h = near-duplicate of TRD-H4-BREAKOUT-FDISP-S2 v1.0 1h (75% of 922 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m = near-duplicate of TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m (76% of 652 trades shared)

- TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m = near-duplicate of TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m (83% of 1,444 trades shared)

- TRD-H4-PULLBACK-S4-S2 v1.0 15m = near-duplicate of TRD-H4-PULLBACK-S2 v1.0 15m (79% of 2,763 trades shared)

- TRD-H4-PULLBACK-S4-S2 v1.0 1h = near-duplicate of TRD-H4-PULLBACK-S2 v1.0 1h (73% of 1,663 trades shared)

- TRD-H4-PULLBACK-S4-S2 v1.0 30m = near-duplicate of TRD-H4-PULLBACK-S2 v1.0 30m (74% of 1,632 trades shared)

- TRD-H4-PULLBACK-S4-S2 v1.0 5m = near-duplicate of TRD-H4-PULLBACK-S2 v1.0 5m (83% of 2,927 trades shared)

- TRD-H4-PULLBACK-S4 v1.0 15m = near-duplicate of TRD-H4-PULLBACK v1.0 15m (76% of 2,081 trades shared)

- TRD-H4-PULLBACK-S4 v1.0 5m = near-duplicate of TRD-H4-PULLBACK v1.0 5m (81% of 2,315 trades shared)

- donchian_breakout-VEXIT-FDISP-FRETEST v1.0 1h = near-duplicate of P01-BREAKOUT-V2-FDISP-FRETEST v1.0 1h (78% of 1,569 trades shared)

- donchian_breakout-VEXIT-FDISP-FRETEST v1.0 30m = near-duplicate of P01-BREAKOUT-V2-FDISP-FRETEST v1.0 30m (76% of 1,072 trades shared)

- donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 4h (71% of 574 trades shared)

- donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 1h = near-duplicate of P01-BREAKOUT-V2-FDISP-FNOTEXT v1.0 1h (71% of 159 trades shared)

- donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 1h = near-duplicate of P01-BREAKOUT-V2-FDISP-FRETEST v1.0 1h (77% of 1,681 trades shared)

- donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 30m = near-duplicate of P01-BREAKOUT-V2-FDISP-FRETEST v1.0 30m (73% of 1,142 trades shared)

- donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 1h = near-duplicate of P01-BREAKOUT-V2-FDISP-S1 v1.0 1h (74% of 2,524 trades shared)

- donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 30m = near-duplicate of P01-BREAKOUT-V2-FDISP-S1 v1.0 30m (72% of 1,784 trades shared)

- donchian_breakout-VEXIT-FDISP-S1 v1.0 1h = near-duplicate of donchian_breakout-VEXIT-FDISP v1.0 1h (91% of 1,866 trades shared)

- donchian_breakout-VEXIT-FDISP-S1 v1.0 30m = near-duplicate of donchian_breakout-VEXIT-FDISP v1.0 30m (93% of 1,236 trades shared)

- donchian_breakout-VEXIT-FDISP-S1 v1.0 4h = near-duplicate of donchian_breakout-VEXIT-FDISP v1.0 4h (71% of 888 trades shared)

- donchian_breakout-VEXIT-FDISP-S2 v1.0 1h = near-duplicate of P01-BREAKOUT-V2-FDISP-S1 v1.0 1h (77% of 2,298 trades shared)

- donchian_breakout-VEXIT-FDISP-S2 v1.0 30m = near-duplicate of P01-BREAKOUT-V2-FDISP-S1 v1.0 30m (75% of 1,675 trades shared)

- donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 1h = near-duplicate of donchian_breakout-VEXIT-S4-FRETEST v1.0 1h (72% of 2,044 trades shared)

- donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 1h = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 1h (82% of 2,417 trades shared)

- donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 30m = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 30m (78% of 1,762 trades shared)

- donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 4h = near-duplicate of donchian_breakout-VEXIT-FRETEST v1.0 4h (85% of 857 trades shared)

- donchian_breakout-VEXIT-S4 v1.0 1h = near-duplicate of donchian_breakout v1.0 1h (80% of 2,652 trades shared)

- donchian_breakout-VEXIT-S4 v1.0 30m = near-duplicate of donchian_breakout v1.0 30m (74% of 1,915 trades shared)

- donchian_breakout-VEXIT-S4 v1.0 4h = near-duplicate of donchian_breakout v1.0 4h (80% of 954 trades shared)

- donchian_breakout-VEXIT v1.0 1h = near-duplicate of donchian_breakout v1.0 1h (96% of 2,332 trades shared)

- donchian_breakout-VEXIT v1.0 30m = near-duplicate of donchian_breakout v1.0 30m (94% of 1,609 trades shared)

- donchian_breakout-VEXIT v1.0 4h = near-duplicate of donchian_breakout v1.0 4h (95% of 840 trades shared)

🧪 **Strategy lab:** 127 card(s) from `strategies_lab.yaml` (written by Claude's reviews). They are tested exactly like the library and can reach PAPER_TRADING, but never send emails (not even PAPER ones) and are never APPROVED - to approve one, move the card into `strategies.yaml` by pull request.

**SMC vs control twin** (the same idea without the SMC part; SMC is only kept if it wins overall AND in the validate part, with enough trades on both sides):

| Strategy | TF | Trades | Avg R | Validate R | Twin avg R | Twin validate R | Beats twin? |
|---|---|---|---|---|---|---|---|
| P13-TURTLE-V1 | 4h | 157 | +1.834 | +1.403 | +0.214 | +0.170 | yes |
| S5-SWEEP-MSS-FVG-5M | 15m | 2 | +0.130 | +0.000 | -1.362 | -4.320 | too few trades to compare |
| TRD-H4-BREAKOUT | 1h | 856 | +0.126 | +0.276 | +0.031 | +0.036 | yes |
| TRD-H4-BREAKOUT | 30m | 605 | +0.102 | +0.280 | -0.033 | +0.057 | yes |
| P12-LEADER-V1 | 4h | 580 | +0.101 | +0.176 | -0.009 | -0.122 | yes |
| TRD-H4-PULLBACK | 1h | 828 | +0.024 | +0.024 | -0.017 | -0.073 | yes |
| TRD-H4-PULLBACK | 15m | 1998 | +0.019 | +0.154 | -0.069 | -0.003 | yes |
| S6-OB-FVG | 15m | 0 | +0.000 | +0.000 | -0.109 | +0.093 | too few trades to compare |
| S6-OB-FVG-5M | 15m | 0 | +0.000 | +0.000 | +0.000 | +0.000 | too few trades to compare |
| S7-SILVER-BULLET-5M | 15m | 0 | +0.000 | +0.000 | -0.218 | +0.000 | too few trades to compare |
| PB-C-BREAKOUT | 5m | 0 | +0.000 | +0.000 | +0.000 | +0.000 | too few trades to compare |
| S7-SILVER-BULLET | 15m | 7 | -0.001 | -1.190 | -0.188 | -0.171 | too few trades to compare |
| S8-PDH-PDL-SWEEP-5M | 30m | 6 | -0.331 | -0.639 | -0.456 | -0.472 | too few trades to compare |
| PB-A-PULLBACK-CVD | 5m | 11 | -0.589 | -1.286 | -0.558 | -1.286 | too few trades to compare |
| S5-SWEEP-MSS-FVG | 30m | 9 | -0.653 | -1.173 | -0.095 | -0.191 | too few trades to compare |
| S5-SWEEP-MSS-FVG | 15m | 12 | -0.839 | -2.748 | +0.049 | -0.589 | too few trades to compare |
| S5-SWEEP-MSS-FVG-5M | 30m | 1 | -1.208 | +0.000 | -0.487 | +0.000 | too few trades to compare |
| TRD-H4-BREAKOUT | 15m | 1064 | -0.004 | +0.099 | -0.083 | -0.047 | yes |
| TRD-H4-PULLBACK | 30m | 1071 | -0.031 | +0.146 | -0.078 | +0.016 | yes |
| TRD-H4-PULLBACK | 5m | 2213 | -0.047 | +0.032 | -0.097 | -0.017 | yes |
| TRD-H4-BREAKOUT | 5m | 1403 | -0.078 | -0.070 | -0.119 | -0.098 | yes |
| S8-PDH-PDL-SWEEP | 1h | 239 | -0.088 | -0.397 | -0.100 | -0.018 | no |
| P11-MOMENTUM-V1 | 30m | 4378 | -0.223 | -0.214 | -0.188 | -0.187 | no |
| S8-PDH-PDL-SWEEP | 30m | 199 | -0.256 | -0.477 | -0.383 | -0.535 | yes |
| PB-B-SWEEP | 5m | 906 | -0.630 | -0.519 | -0.160 | -0.160 | no |

- **TRD-H4-BREAKOUT-S3 v1.0 1h:** promoted to PAPER by the operator (weekly review): PAPER only on BTC, ETH, XRP
- **P01-BREAKOUT-V2 v1.0 30m:** failed the long-history test (1 of 2 runs)
- **P03-FIB-PULLBACK-V5 v1.0 1h:** failed the long-history test (1 of 2 runs)
- **donchian_breakout-VEXIT-S4 v1.0 4h:** retired - only a new version can be tested again
**Status changes in the last research run** (all of them in `memory/strategy_lifecycle.md`): P01-BREAKOUT-V5-FRETEST@1.0 30m FAILED → BACKTESTING; P04-MACD-SUPERTREND-V1-FRETEST@1.0 4h FORMALIZED → FAILED; donchian_breakout-VEXIT-FDISP@1.0 1h BACKTESTING → FAILED; donchian_breakout-VEXIT-FDISP@1.0 30m FAILED → BACKTESTING; donchian_breakout-VEXIT-FDISP-S1@1.0 30m FAILED → BACKTESTING; donchian_breakout-VEXIT-S4-FDISP@1.0 4h BACKTESTING → VALIDATION
- 📈 **TradingView script (donchian_breakout-VEXIT-FDISP@1.0|4h):** `reports/pine/donchian_breakout-VEXIT-FDISP_v1.0_4h.pine` (REPLAY mode) - paste it into TradingView's Pine Editor to check it with your own eyes
- 📈 **TradingView script (donchian_breakout-VEXIT@1.0|4h):** `reports/pine/donchian_breakout-VEXIT_v1.0_4h.pine` (RULES mode) - paste it into TradingView's Pine Editor to check it with your own eyes
- 📈 **TradingView script (donchian_breakout@1.0|4h):** `reports/pine/donchian_breakout_v1.0_4h.pine` (RULES mode) - paste it into TradingView's Pine Editor to check it with your own eyes
- **Not tested (IDEA / RETIRED):** donchian_breakout-VEXIT-VRVOL v1.0 (RETIRED); donchian_breakout-VEXIT-VRVOL-S4 v1.0 (RETIRED); donchian_breakout-VEXIT-VRVOL-S4-S4 v1.0 (RETIRED); donchian_breakout-VEXIT-VRVOL-S5 v1.0 (RETIRED)

### 3c. Research layers (daily run)
Last run: **2026-12-16 08:26 UTC**. History used per timeframe (all research coins pooled; develop = first 70% of each coin, validate = last 30%; walk-forward = the history cut into equal time windows, the first one only warms up):

| TF | Coins | From | To | Candles (largest coin) | Note |
|---|---|---|---|---|---|
| 4h | 7 | 2017-08-17 | 2026-12-16 | 20433 |  |
| 1h | 7 | 2017-08-17 | 2026-12-16 | 81668 |  |
| 30m | 7 | 2021-12-08 | 2026-12-16 | 87600 |  |
| 15m | 7 | 2021-12-08 | 2026-12-16 | 175200 |  |
| 5m | 7 | 2024-12-16 | 2026-12-16 | 210240 |  |

*Everything per strategy (walk-forward windows, every ±20% variant, results per coin): `reports/research.json`.*

### 3d. Why trades lose (failure attribution)
Every backtest trade gets reason tags by fixed rules (section 17; rules and numbers in `config.yaml` → `attribution`). A tag is **systematic** (✓) only if it is clearly more common among losing trades than among winning ones (more than 2 standard errors, at least 30 losses) - or, for tags that only exist for losers, if it is in at least 25% of them. **Best point of losers** (MFE) = how far the typical loser was in profit first; **worst point of winners** (MAE) = how much heat the typical winner took. Only strategy / timeframe tests with 30+ trades are shown.

| Strategy | TF | Status | Trades (losers) | Systematic causes ✓ | Common in losers (more than in winners) | Losers' best point | Winners' worst point | R before / after costs |
|---|---|---|---|---|---|---|---|---|
| donchian_breakout-VEXIT-FDISP | 4h | APPROVED | 643 (371) | false_breakout, trend_reversal | false_breakout 62% | +0.48R | -0.40R | +0.33 / +0.27 |
| donchian_breakout-VEXIT | 4h | APPROVED | 840 (491) | false_breakout, trend_reversal | false_breakout 64%, no_displacement 33% | +0.48R | -0.37R | +0.32 / +0.27 |
| donchian_breakout | 4h | APPROVED | 866 (381) | false_breakout, trend_reversal, regime_mismatch, stop_too_tight | false_breakout 66%, no_displacement 34%, stop_too_tight 34% | +0.33R | -0.37R | +0.22 / +0.17 |
| donchian_breakout-VEXIT-FDISP-FRETEST | 4h | PAPER_TRADING | 574 (329) | false_breakout, trend_reversal | false_breakout 56% | +0.65R | -0.28R | +0.41 / +0.37 |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST | 4h | PAPER_TRADING | 789 (454) | false_breakout, trend_reversal | false_breakout 56% | +0.69R | -0.31R | +0.37 / +0.33 |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST | 4h | PAPER_TRADING | 433 (256) | false_breakout | false_breakout 56% | +0.62R | -0.28R | +0.36 / +0.33 |
| donchian_breakout-VEXIT-FRETEST | 4h | PAPER_TRADING | 754 (456) | no_displacement, false_breakout, trend_reversal | false_breakout 58%, no_displacement 33% | +0.65R | -0.30R | +0.32 / +0.28 |
| donchian_breakout-VEXIT-FDISP-S2 | 4h | PAPER_TRADING | 818 (475) | false_breakout | false_breakout 50% | +0.51R | -0.38R | +0.32 / +0.26 |
| donchian_breakout-VEXIT-S4-FRETEST-S4 | 4h | PAPER_TRADING | 857 (526) | no_displacement, false_breakout, trend_reversal, regime_mismatch | false_breakout 56%, regime_mismatch 37%, no_displacement 32% | +0.65R | -0.29R | +0.30 / +0.25 |
| donchian_breakout-VEXIT-FDISP-S1 | 4h | PAPER_TRADING | 888 (523) | htf_conflict, false_breakout, trend_reversal | false_breakout 60% | +0.53R | -0.41R | +0.30 / +0.24 |
| donchian_breakout-VEXIT-S4 | 4h | PAPER_TRADING | 646 (382) | no_displacement, false_breakout | false_breakout 64%, no_displacement 36% | +0.46R | -0.36R | +0.29 / +0.24 |
| donchian_breakout-VEXIT-S4-FRETEST | 4h | PAPER_TRADING | 579 (362) | no_displacement, false_breakout, trend_reversal | false_breakout 56%, no_displacement 35%, regime_mismatch 32% | +0.61R | -0.30R | +0.28 / +0.24 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 | 4h | PAPER_TRADING | 761 (474) | no_displacement, false_breakout, trend_reversal, regime_mismatch | false_breakout 62%, no_displacement 46%, regime_mismatch 36% | +0.63R | -0.28R | +0.27 / +0.23 |
| P01-BREAKOUT-V1-FRETEST | 4h | PAPER_TRADING | 1052 (640) | no_displacement, false_breakout, trend_reversal | false_breakout 59%, no_displacement 32% | +0.68R | -0.33R | +0.27 / +0.23 |
| TRD-H4-BREAKOUT-S3 | 1h | PAPER_TRADING | 976 (584) | false_breakout | false_breakout 70% | +0.51R | -0.42R | +0.22 / +0.17 |
| P01-BREAKOUT-V2 | 30m | PAPER_TRADING | 1319 (849) | no_displacement, false_breakout | false_breakout 72%, no_displacement 39% | +0.48R | -0.42R | +0.14 / +0.01 |
| P03-FIB-PULLBACK-V5 | 1h | PAPER_TRADING | 5233 (3469) | regime_mismatch, indicator_lag | regime_mismatch 69%, indicator_lag 35% | +0.42R | -0.45R | +0.04 / -0.12 |
| P13-TURTLE-V2 | 4h | VALIDATION | 124 (67) | indicator_lag | indicator_lag 25% | +0.68R | -0.23R | +2.13 / +2.00 |
| P13-TURTLE-V3-S2 | 4h | VALIDATION | 129 (75) | indicator_lag | indicator_lag 27% | +0.67R | -0.28R | +2.09 / +1.96 |
| P13-TURTLE-V3 | 4h | VALIDATION | 128 (76) | indicator_lag | late_entry 72%, indicator_lag 26% | +0.64R | -0.26R | +2.04 / +1.92 |
| P13-TURTLE-V1 | 4h | VALIDATION | 157 (93) | indicator_lag | late_entry 70%, indicator_lag 26% | +0.67R | -0.31R | +1.96 / +1.83 |
| donchian_breakout-VEXIT-FDISP-S1-FNOTEXT | 4h | VALIDATION | 41 (20) | none | false_breakout 70%, regime_mismatch 70% | +0.46R | -0.29R | +0.62 / +0.55 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT | 30m | VALIDATION | 85 (44) | range_market, false_breakout | false_breakout 86%, range_market 55% | +0.37R | -0.39R | +0.48 / +0.39 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT | 30m | VALIDATION | 97 (49) | range_market, false_breakout | false_breakout 86%, range_market 53% | +0.33R | -0.39R | +0.47 / +0.39 |
| R4-HLHB | 4h | VALIDATION | 47 (23) | none | regime_mismatch 100%, low_relative_volume 30%, indicator_lag 26% | +0.40R | -0.45R | +0.37 / +0.32 |
| donchian_breakout-VEXIT-S4-FDISP | 4h | VALIDATION | 482 (280) | false_breakout | false_breakout 61% | +0.45R | -0.37R | +0.30 / +0.25 |
| P01-BREAKOUT-V3 | 4h | VALIDATION | 370 (218) | no_displacement, false_breakout | false_breakout 66%, no_displacement 35% | +0.44R | -0.37R | +0.28 / +0.23 |
| P13-TURTLE-C | 4h | VALIDATION | 467 (228) | indicator_lag | indicator_lag 51% | +0.24R | -0.23R | +0.24 / +0.21 |
| P12-LEADER-V2 | 4h | VALIDATION | 502 (267) | low_relative_volume, false_breakout, indicator_lag | indicator_lag 34%, false_breakout 32% | +0.45R | -0.37R | +0.23 / +0.18 |
| P01-BREAKOUT-V2-FDISP-FNOTEXT | 30m | BACKTESTING | 134 (77) | false_breakout, stop_too_tight | false_breakout 87%, stop_too_tight 26% | +0.56R | -0.33R | +0.43 / +0.28 |
| donchian_breakout-VEXIT-FDISP-S1-S1 | 4h | BACKTESTING | 1143 (678) | htf_conflict, false_breakout, trend_reversal | false_breakout 49% | +0.54R | -0.39R | +0.29 / +0.23 |
| P01-BREAKOUT-V4-FRETEST | 4h | BACKTESTING | 901 (536) | no_displacement, false_breakout, regime_mismatch, stop_too_tight | false_breakout 62%, regime_mismatch 45%, stop_too_tight 36%, no_displacement 32% | +0.68R | -0.38R | +0.28 / +0.23 |
| P01-BREAKOUT-V4-S1 | 4h | BACKTESTING | 1378 (822) | false_breakout, regime_mismatch, stop_too_tight | regime_mismatch 49%, false_breakout 42%, stop_too_tight 36% | +0.49R | -0.43R | +0.29 / +0.22 |
| TRD-H4-BREAKOUT-FDISP | 30m | BACKTESTING | 420 (242) | late_entry, false_breakout | overextended_entry 85%, false_breakout 72%, late_entry 58% | +0.52R | -0.42R | +0.30 / +0.22 |
| TRD-H4-BREAKOUT-S3-FDISP | 30m | BACKTESTING | 435 (249) | late_entry, false_breakout | overextended_entry 84%, false_breakout 72%, late_entry 56% | +0.49R | -0.42R | +0.30 / +0.22 |
| TRD-H4-BREAKOUT-FDISP-S2 | 1h | BACKTESTING | 804 (471) | false_breakout | false_breakout 52% | +0.51R | -0.46R | +0.26 / +0.20 |
| TRD-H4-BREAKOUT-FDISP-S2 | 30m | BACKTESTING | 569 (333) | false_breakout | false_breakout 48%, late_entry 43% | +0.45R | -0.43R | +0.28 / +0.20 |
| P01-BREAKOUT-V4 | 4h | BACKTESTING | 982 (591) | htf_conflict, false_breakout, regime_mismatch, stop_too_tight | false_breakout 64%, regime_mismatch 39%, stop_too_tight 38% | +0.52R | -0.42R | +0.26 / +0.20 |
| P01-BREAKOUT-V1 | 4h | BACKTESTING | 1161 (701) | htf_conflict, false_breakout, trend_reversal | false_breakout 62%, no_displacement 32% | +0.51R | -0.41R | +0.25 / +0.19 |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT | 30m | BACKTESTING | 188 (112) | false_breakout | false_breakout 87% | +0.55R | -0.34R | +0.33 / +0.19 |
| TRD-H4-BREAKOUT-S3-FDISP-S2 | 1h | BACKTESTING | 922 (542) | false_breakout | false_breakout 48% | +0.50R | -0.42R | +0.24 / +0.18 |
| TRD-H4-PULLBACK-S4-S2 | 1h | BACKTESTING | 1663 (965) | none | - | +0.54R | -0.40R | +0.23 / +0.17 |
| TRD-H4-BREAKOUT-S3-FDISP-S2 | 30m | BACKTESTING | 652 (383) | false_breakout | false_breakout 44%, late_entry 43% | +0.41R | -0.45R | +0.24 / +0.16 |
| TRD-H4-PULLBACK-S2 | 1h | BACKTESTING | 1633 (952) | none | - | +0.52R | -0.41R | +0.21 / +0.16 |
| P02-EMA-PULLBACK-V4-S6-S6 | 4h | BACKTESTING | 409 (261) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 78%, indicator_lag 33%, stop_too_tight 28% | +0.48R | -0.49R | +0.24 / +0.15 |
| TRD-H4-BREAKOUT-FDISP | 1h | BACKTESTING | 662 (399) | false_breakout | false_breakout 62% | +0.54R | -0.50R | +0.20 / +0.15 |
| P07-SQUEEZE-RETEST-V4-S2 | 4h | BACKTESTING | 1914 (1195) | regime_mismatch, stop_too_tight | regime_mismatch 54%, stop_too_tight 39% | +0.49R | -0.46R | +0.23 / +0.15 |
| P03-FIB-PULLBACK-V4-S2-S1 | 4h | BACKTESTING | 1308 (809) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 45%, indicator_lag 30%, stop_too_tight 28% | +0.46R | -0.42R | +0.23 / +0.14 |
| P01-BREAKOUT-V2-FDISP-FRETEST | 30m | BACKTESTING | 874 (538) | false_breakout, trend_reversal | false_breakout 64% | +0.61R | -0.29R | +0.22 / +0.14 |
| TRD-H4-BREAKOUT-S3-FDISP | 1h | BACKTESTING | 702 (427) | false_breakout | false_breakout 63% | +0.54R | -0.48R | +0.19 / +0.14 |
| P02-EMA-PULLBACK-V4-S6 | 4h | BACKTESTING | 371 (239) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 77%, indicator_lag 33%, stop_too_tight 28% | +0.45R | -0.50R | +0.23 / +0.14 |
| TRD-H4-BREAKOUT-S2 | 1h | BACKTESTING | 1390 (834) | false_breakout, trend_reversal | false_breakout 36% | +0.47R | -0.40R | +0.19 / +0.13 |
| TRD-H4-PULLBACK-S2 | 30m | BACKTESTING | 1580 (940) | none | - | +0.54R | -0.39R | +0.20 / +0.13 |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 | 4h | BACKTESTING | 461 (297) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 78%, indicator_lag 33%, stop_too_tight 28% | +0.45R | -0.50R | +0.21 / +0.13 |
| TRD-H4-BREAKOUT | 1h | BACKTESTING | 856 (525) | false_breakout | false_breakout 66% | +0.53R | -0.44R | +0.18 / +0.13 |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST | 1h | BACKTESTING | 1681 (1047) | false_breakout, regime_mismatch | false_breakout 55%, regime_mismatch 32% | +0.68R | -0.36R | +0.18 / +0.13 |
| P03-FIB-PULLBACK-V4-S2 | 4h | BACKTESTING | 597 (378) | regime_mismatch, indicator_lag | regime_mismatch 66%, indicator_lag 31% | +0.48R | -0.38R | +0.20 / +0.12 |
| donchian_breakout-VEXIT-FDISP-FRETEST | 1h | BACKTESTING | 1569 (980) | false_breakout, regime_mismatch | false_breakout 55% | +0.68R | -0.37R | +0.18 / +0.12 |
| P01-BREAKOUT-V2-FDISP-FRETEST | 1h | BACKTESTING | 1364 (856) | htf_conflict, false_breakout | false_breakout 56% | +0.68R | -0.36R | +0.17 / +0.12 |
| TRD-H4-BREAKOUT-S3-S2 | 1h | BACKTESTING | 1853 (1117) | no_displacement | - | +0.48R | -0.40R | +0.17 / +0.12 |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST | 1h | BACKTESTING | 1250 (789) | false_breakout, regime_mismatch | false_breakout 54%, regime_mismatch 33% | +0.66R | -0.38R | +0.17 / +0.11 |
| P02-EMA-PULLBACK-V4-S6-FHTF-S2 | 4h | BACKTESTING | 1777 (1137) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 52%, stop_too_tight 31%, indicator_lag 31% | +0.51R | -0.47R | +0.19 / +0.11 |
| donchian_breakout-VEXIT-S4-FDISP-FRETEST | 30m | BACKTESTING | 884 (553) | false_breakout, trend_reversal | false_breakout 63% | +0.63R | -0.34R | +0.18 / +0.11 |
| TRD-H4-PULLBACK-S4-S2 | 30m | BACKTESTING | 1632 (981) | none | - | +0.54R | -0.39R | +0.18 / +0.11 |
| TRD-H4-BREAKOUT | 30m | BACKTESTING | 605 (366) | no_displacement, false_breakout | false_breakout 76%, no_displacement 48% | +0.48R | -0.43R | +0.18 / +0.10 |
| P12-LEADER-V1 | 4h | BACKTESTING | 580 (328) | indicator_lag | indicator_lag 35% | +0.40R | -0.40R | +0.15 / +0.10 |
| R4-HLHB | 1h | BACKTESTING | 260 (152) | indicator_lag | low_relative_volume 36%, indicator_lag 36% | +0.38R | -0.40R | +0.21 / +0.10 |
| P01-BREAKOUT-V5-FDISP-FRETEST | 1h | BACKTESTING | 2773 (1769) | htf_conflict, false_breakout, regime_mismatch | false_breakout 54% | +0.66R | -0.36R | +0.16 / +0.10 |
| P02-EMA-PULLBACK-V4-S1 | 4h | BACKTESTING | 355 (229) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 82%, indicator_lag 37%, stop_too_tight 28% | +0.41R | -0.51R | +0.18 / +0.10 |
| P05-RANGE-REVERSAL-V4-S1 | 4h | BACKTESTING | 431 (270) | stop_too_tight | stop_too_tight 29% | +0.47R | -0.42R | +0.19 / +0.09 |
| donchian_breakout-VEXIT-FDISP-FRETEST | 30m | BACKTESTING | 1072 (683) | false_breakout, trend_reversal | false_breakout 62% | +0.63R | -0.33R | +0.17 / +0.09 |
| donchian_breakout-VEXIT-FDISP-S1-FNOTEXT | 30m | BACKTESTING | 182 (115) | false_breakout | false_breakout 85% | +0.53R | -0.33R | +0.24 / +0.09 |
| donchian_breakout-VEXIT-FDISP-S1-FRETEST | 30m | BACKTESTING | 1142 (724) | false_breakout, trend_reversal | false_breakout 62% | +0.63R | -0.32R | +0.17 / +0.09 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 | 1h | BACKTESTING | 2044 (1312) | no_displacement, false_breakout, regime_mismatch | false_breakout 64%, regime_mismatch 42% | +0.63R | -0.35R | +0.14 / +0.09 |
| P01-BREAKOUT-V2-FRETEST | 1h | BACKTESTING | 1841 (1188) | no_displacement, false_breakout | false_breakout 62%, no_displacement 34% | +0.67R | -0.35R | +0.14 / +0.08 |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 | 4h | BACKTESTING | 1991 (1292) | low_relative_volume, regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 56%, indicator_lag 31%, stop_too_tight 31% | +0.50R | -0.47R | +0.16 / +0.08 |
| donchian_breakout-VEXIT-S4-FRETEST-S4 | 1h | BACKTESTING | 2417 (1558) | no_displacement, false_breakout, regime_mismatch | false_breakout 61%, regime_mismatch 40%, no_displacement 34% | +0.65R | -0.36R | +0.14 / +0.08 |
| donchian_breakout-VEXIT-S4-FRETEST | 1h | BACKTESTING | 1677 (1087) | no_displacement, false_breakout, regime_mismatch | false_breakout 60%, regime_mismatch 38%, no_displacement 33% | +0.64R | -0.36R | +0.13 / +0.08 |
| P01-BREAKOUT-V5-FRETEST | 1h | BACKTESTING | 3772 (2441) | no_displacement, false_breakout, regime_mismatch | false_breakout 59%, regime_mismatch 38% | +0.66R | -0.34R | +0.14 / +0.08 |
| P07-SQUEEZE-RETEST-V1-S2 | 4h | BACKTESTING | 2475 (1627) | low_relative_volume, no_displacement, trend_reversal, regime_mismatch | no_displacement 64%, regime_mismatch 34%, low_relative_volume 28% | +0.44R | -0.37R | +0.16 / +0.08 |
| P01-BREAKOUT-V2-FDISP-FRETEST | 15m | BACKTESTING | 1319 (830) | false_breakout | false_breakout 65% | +0.63R | -0.33R | +0.19 / +0.08 |
| P02-EMA-PULLBACK-V4 | 4h | BACKTESTING | 323 (210) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 84%, indicator_lag 37%, stop_too_tight 28% | +0.42R | -0.50R | +0.16 / +0.08 |
| P07-SQUEEZE-RETEST-V3 | 4h | BACKTESTING | 257 (163) | false_breakout | no_displacement 61%, false_breakout 57% | +0.42R | -0.33R | +0.14 / +0.08 |
| P01-BREAKOUT-V2-FRETEST | 15m | BACKTESTING | 1887 (1197) | false_breakout | false_breakout 68% | +0.61R | -0.34R | +0.19 / +0.07 |
| P07-SQUEEZE-RETEST-V4 | 4h | BACKTESTING | 736 (479) | false_breakout, stop_too_tight | false_breakout 53%, stop_too_tight 41% | +0.49R | -0.46R | +0.15 / +0.07 |
| TRD-H4-BREAKOUT-S3-FDISP-S2 | 15m | BACKTESTING | 1067 (647) | false_breakout | false_breakout 44% | +0.42R | -0.44R | +0.18 / +0.07 |
| donchian_breakout-VEXIT-FRETEST | 1h | BACKTESTING | 2122 (1379) | no_displacement, false_breakout, regime_mismatch | false_breakout 61%, regime_mismatch 35%, no_displacement 34% | +0.66R | -0.36R | +0.13 / +0.07 |
| P01-BREAKOUT-V2-FRETEST | 30m | BACKTESTING | 1212 (776) | no_displacement, false_breakout, trend_reversal, regime_mismatch | false_breakout 68%, no_displacement 38% | +0.60R | -0.30R | +0.15 / +0.07 |
| P05-RANGE-REVERSAL-V4 | 4h | BACKTESTING | 372 (238) | stop_too_tight | stop_too_tight 29% | +0.50R | -0.43R | +0.16 / +0.07 |
| donchian_breakout-VEXIT-S4-FRETEST-S3 | 30m | BACKTESTING | 1752 (1138) | false_breakout, trend_reversal, regime_mismatch | false_breakout 67% | +0.61R | -0.35R | +0.14 / +0.06 |
| TRD-H4-PULLBACK-S4-S2 | 15m | BACKTESTING | 2763 (1653) | none | - | +0.54R | -0.41R | +0.16 / +0.06 |
| TRD-H4-PULLBACK-S2 | 15m | BACKTESTING | 2718 (1632) | none | - | +0.54R | -0.42R | +0.16 / +0.06 |
| TRD-H4-BREAKOUT-S2 | 30m | BACKTESTING | 1217 (747) | false_breakout | - | +0.41R | -0.39R | +0.14 / +0.06 |
| TRD-H4-PULLBACK-S4 | 1h | BACKTESTING | 958 (575) | none | low_relative_volume 44% | +0.45R | -0.40R | +0.11 / +0.05 |
| TRD-H4-BREAKOUT-FDISP-S2 | 15m | BACKTESTING | 1002 (617) | false_breakout | false_breakout 48% | +0.44R | -0.46R | +0.16 / +0.05 |
| donchian_breakout-VEXIT-FDISP-S1-S1 | 1h | BACKTESTING | 2524 (1632) | false_breakout | false_breakout 44% | +0.51R | -0.38R | +0.14 / +0.05 |
| P02-EMA-PULLBACK-V4-S6-FHTF-S4 | 4h | BACKTESTING | 373 (250) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 79%, indicator_lag 34%, stop_too_tight 28% | +0.43R | -0.50R | +0.13 / +0.05 |
| P01-BREAKOUT-V2-FDISP | 30m | BACKTESTING | 947 (600) | false_breakout | false_breakout 69% | +0.52R | -0.41R | +0.18 / +0.05 |
| P01-BREAKOUT-V2-FDISP-S1 | 1h | BACKTESTING | 2004 (1313) | false_breakout | false_breakout 46% | +0.52R | -0.37R | +0.13 / +0.05 |
| P01-BREAKOUT-V2-FDISP-S1 | 30m | BACKTESTING | 1369 (883) | false_breakout | false_breakout 48% | +0.52R | -0.41R | +0.17 / +0.05 |
| donchian_breakout-VEXIT-S4-FDISP | 30m | BACKTESTING | 967 (616) | false_breakout | false_breakout 66% | +0.50R | -0.41R | +0.16 / +0.04 |
| TRD-H4-BREAKOUT-S3-S2 | 30m | BACKTESTING | 2030 (1243) | range_market, false_breakout | - | +0.44R | -0.40R | +0.11 / +0.04 |
| P03-FIB-PULLBACK-V4 | 4h | BACKTESTING | 259 (174) | late_entry, stop_too_tight, indicator_lag | regime_mismatch 58%, stop_too_tight 33%, indicator_lag 28% | +0.48R | -0.44R | +0.13 / +0.04 |
| donchian_breakout-VEXIT-S4-FRETEST | 30m | BACKTESTING | 1230 (807) | no_displacement, false_breakout, trend_reversal | false_breakout 66%, no_displacement 36% | +0.63R | -0.34R | +0.11 / +0.04 |
| P07-SQUEEZE-RETEST-V1 | 4h | BACKTESTING | 809 (522) | false_breakout, trend_reversal | false_breakout 52% | +0.45R | -0.41R | +0.11 / +0.04 |
| TRD-H4-BREAKOUT-S3-FDISP | 15m | BACKTESTING | 764 (476) | false_breakout | false_breakout 72% | +0.43R | -0.48R | +0.14 / +0.03 |
| donchian_breakout-VEXIT-FRETEST | 30m | BACKTESTING | 1475 (966) | no_displacement, false_breakout, trend_reversal, regime_mismatch | false_breakout 66%, no_displacement 37% | +0.61R | -0.33R | +0.12 / +0.03 |
| TRD-H4-BREAKOUT-noT4 | 1h | BACKTESTING | 2732 (1727) | false_breakout | false_breakout 65% | +0.51R | -0.44R | +0.10 / +0.03 |
| donchian_breakout-VEXIT-FDISP-S1 | 1h | BACKTESTING | 1866 (1226) | false_breakout | false_breakout 57% | +0.53R | -0.38R | +0.12 / +0.03 |
| TRD-H4-BREAKOUT-S2 | 15m | BACKTESTING | 2170 (1310) | none | - | +0.45R | -0.43R | +0.13 / +0.03 |
| TRD-H4-PULLBACK-S4 | 15m | BACKTESTING | 2081 (1258) | none | - | +0.50R | -0.40R | +0.13 / +0.03 |
| TRD-H4-PULLBACK | 1h | BACKTESTING | 828 (517) | low_relative_volume, indicator_lag | low_relative_volume 56%, indicator_lag 26% | +0.45R | -0.41R | +0.08 / +0.02 |
| P01-BREAKOUT-V5-FDISP-FRETEST | 30m | BACKTESTING | 1918 (1257) | false_breakout | false_breakout 60% | +0.63R | -0.34R | +0.11 / +0.02 |
| TRD-H4-BREAKOUT-FDISP | 15m | BACKTESTING | 743 (467) | false_breakout | false_breakout 70% | +0.43R | -0.48R | +0.13 / +0.02 |
| donchian_breakout-VEXIT-S4-FRETEST-S4 | 30m | BACKTESTING | 1762 (1164) | no_displacement, false_breakout, trend_reversal | false_breakout 66%, no_displacement 37% | +0.62R | -0.33R | +0.11 / +0.02 |
| TRD-H4-PULLBACK | 15m | BACKTESTING | 1998 (1224) | none | - | +0.49R | -0.40R | +0.12 / +0.02 |
| P01-BREAKOUT-V5-FRETEST | 15m | BACKTESTING | 4107 (2683) | false_breakout | false_breakout 66% | +0.62R | -0.32R | +0.14 / +0.02 |
| TRD-H4-PULLBACK-S4 | 30m | BACKTESTING | 1162 (728) | none | - | +0.49R | -0.41R | +0.10 / +0.02 |
| P01-BREAKOUT-V5-FDISP-FRETEST | 15m | BACKTESTING | 2910 (1896) | false_breakout | false_breakout 62% | +0.64R | -0.33R | +0.13 / +0.01 |
| P01-BREAKOUT-V2-FDISP | 1h | BACKTESTING | 1506 (1004) | false_breakout | false_breakout 59% | +0.53R | -0.38R | +0.10 / +0.01 |
| TRD-H4-BREAKOUT-S3 | 30m | BACKTESTING | 868 (553) | no_displacement, false_breakout | false_breakout 78%, no_displacement 67% | +0.44R | -0.43R | +0.09 / +0.01 |
| donchian_breakout-VEXIT-FDISP-S1 | 30m | BACKTESTING | 1236 (800) | false_breakout | false_breakout 66% | +0.50R | -0.41R | +0.14 / +0.01 |
| donchian_breakout-VEXIT-FDISP | 30m | BACKTESTING | 1159 (755) | false_breakout | false_breakout 66% | +0.50R | -0.41R | +0.14 / +0.00 |
| P01-BREAKOUT-V5-FRETEST | 30m | BACKTESTING | 2639 (1743) | no_displacement, false_breakout, trend_reversal | false_breakout 64% | +0.61R | -0.32R | +0.10 / +0.00 |
| PB-B-SWEEP-noCVD | 5m | BACKTESTING | 46 (24) | none | wrong_session 62%, regime_mismatch 62%, low_relative_volume 38%, stop_too_tight 25% | +0.23R | -0.40R | +0.36 / -0.16 |
| PB-B-APLUS | 15m | BACKTESTING | 79 (48) | stop_too_tight | regime_mismatch 50%, stop_too_tight 38% | +0.32R | -0.34R | -0.08 / -0.25 |
| PB-A-GRADED | 5m | BACKTESTING | 72 (42) | stop_too_tight | stop_too_tight 40% | +0.45R | -0.23R | -0.09 / -0.26 |
| PB-A-APLUS | 5m | BACKTESTING | 58 (36) | stop_too_tight, indicator_lag | stop_too_tight 44%, indicator_lag 28% | +0.44R | -0.24R | -0.14 / -0.31 |
| P04-MACD-SUPERTREND-V3 | 4h | FAILED | 156 (94) | false_breakout, indicator_lag, structural_change | regime_mismatch 50%, false_breakout 48%, indicator_lag 30% | +0.37R | -0.33R | +0.29 / +0.23 |
| P04-MACD-SUPERTREND-V4 | 4h | FAILED | 390 (243) | false_breakout, regime_mismatch, stop_too_tight, indicator_lag, structural_change | regime_mismatch 50%, overextended_entry 47%, false_breakout 46%, stop_too_tight 38% | +0.42R | -0.39R | +0.20 / +0.14 |
| P04-MACD-SUPERTREND-V1 | 4h | FAILED | 401 (255) | overextended_entry, false_breakout, indicator_lag, structural_change | regime_mismatch 50%, overextended_entry 48%, false_breakout 47%, indicator_lag 31% | +0.43R | -0.37R | +0.19 / +0.13 |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT | 4h | FAILED | 39 (23) | structural_change | false_breakout 78% | +0.44R | -0.26R | +0.17 / +0.11 |
| P02-EMA-PULLBACK-V4-S2 | 4h | FAILED | 1187 (754) | regime_mismatch, stop_too_tight, indicator_lag, structural_change | regime_mismatch 73%, low_relative_volume 55%, indicator_lag 33%, stop_too_tight 29% | +0.45R | -0.45R | +0.19 / +0.11 |
| P04-MACD-SUPERTREND-V1-FRETEST | 4h | FAILED | 292 (186) | overextended_entry, false_breakout, structural_change | overextended_entry 50%, false_breakout 44% | +0.57R | -0.38R | +0.13 / +0.09 |
| S5-SWEEP-MSS-FVG-noSMC | 15m | FAILED | 30 (16) | structural_change | - | +0.43R | -0.46R | +0.25 / +0.05 |
| bb_squeeze_breakout | 4h | FAILED | 221 (106) | false_breakout, stop_too_tight, structural_change | false_breakout 59%, range_market 46%, stop_too_tight 43%, regime_mismatch 31% | +0.32R | -0.36R | +0.12 / +0.04 |
| donchian_breakout-VEXIT-FDISP-S2 | 1h | FAILED | 2298 (1502) | false_breakout, structural_change | false_breakout 45% | +0.51R | -0.39R | +0.13 / +0.04 |
| P02-EMA-PULLBACK-V4-S6-FHTF | 4h | FAILED | 296 (202) | regime_mismatch, stop_too_tight, indicator_lag, structural_change | regime_mismatch 80%, indicator_lag 33%, stop_too_tight 29% | +0.45R | -0.50R | +0.10 / +0.02 |
| donchian_breakout-VEXIT-FDISP | 1h | FAILED | 1734 (1151) | false_breakout, structural_change | false_breakout 58% | +0.53R | -0.40R | +0.10 / +0.01 |
| P07-SQUEEZE-RETEST-V2 | 1h | FAILED | 1067 (699) | false_breakout, regime_mismatch, structural_change | no_displacement 64%, false_breakout 53% | +0.47R | -0.47R | +0.13 / +0.01 |
| TRD-H4-BREAKOUT | 15m | FAILED | 1064 (680) | false_breakout | false_breakout 75% | +0.43R | -0.47R | +0.10 / -0.00 |
| bb_squeeze_breakout | 1h | FAILED | 662 (317) | false_breakout, regime_mismatch, stop_too_tight, structural_change | false_breakout 65%, no_displacement 49%, stop_too_tight 38%, regime_mismatch 34% | +0.35R | -0.47R | +0.15 / -0.01 |
| donchian_breakout-VEXIT-S4-FDISP | 1h | FAILED | 1380 (922) | false_breakout | false_breakout 57% | +0.54R | -0.40R | +0.08 / -0.01 |
| P11-MOMENTUM-V3-FDISP-FRETEST | 1h | FAILED | 1200 (779) | false_breakout, structural_change | wrong_session 63%, false_breakout 62% | +0.71R | -0.36R | +0.10 / -0.01 |
| donchian_breakout-VEXIT-FDISP-S1-S1 | 30m | FAILED | 1784 (1172) | false_breakout | false_breakout 46% | +0.49R | -0.41R | +0.13 / -0.01 |
| P01-BREAKOUT-V2 | 1h | FAILED | 2028 (1367) | false_breakout | false_breakout 64% | +0.53R | -0.38R | +0.08 / -0.01 |
| TRD-H4-BREAKOUT-S3 | 15m | FAILED | 1519 (980) | false_breakout | false_breakout 78% | +0.46R | -0.49R | +0.09 / -0.01 |
| P01-BREAKOUT-V5-FDISP | 1h | FAILED | 3050 (2031) | false_breakout | false_breakout 56% | +0.52R | -0.42R | +0.09 / -0.01 |
| P12-LEADER-C | 4h | FAILED | 2850 (1671) | trend_reversal, indicator_lag, structural_change | indicator_lag 38% | +0.36R | -0.37R | +0.06 / -0.01 |
| donchian_breakout-VEXIT-S4 | 1h | FAILED | 1851 (1248) | false_breakout, regime_mismatch | false_breakout 63%, regime_mismatch 31% | +0.51R | -0.39R | +0.07 / -0.01 |
| TRD-H4-PULLBACK-S4-S2 | 5m | FAILED | 2927 (1806) | none | - | +0.53R | -0.44R | +0.13 / -0.01 |
| donchian_breakout-VEXIT-FDISP-S2 | 30m | FAILED | 1675 (1110) | false_breakout | false_breakout 46% | +0.50R | -0.41R | +0.12 / -0.01 |
| TRD-H4-PULLBACK-noT4 | 1h | FAILED | 3810 (2382) | structural_change | - | +0.50R | -0.42R | +0.05 / -0.02 |
| donchian_breakout-VEXIT-S4 | 1h | FAILED | 2652 (1787) | false_breakout, regime_mismatch | false_breakout 64%, regime_mismatch 32% | +0.51R | -0.40R | +0.08 / -0.02 |
| donchian_breakout-VEXIT-FDISP-S1-FNOTEXT | 1h | FAILED | 159 (102) | false_breakout | false_breakout 76% | +0.65R | -0.28R | +0.09 / -0.02 |
| TRD-H4-PULLBACK-S2 | 5m | FAILED | 2862 (1772) | none | - | +0.54R | -0.43R | +0.13 / -0.02 |
| TRD-H4-BREAKOUT-S3-S2 | 15m | FAILED | 3537 (2160) | trend_reversal | - | +0.45R | -0.41R | +0.08 / -0.02 |
| donchian_breakout-VEXIT-S4 | 30m | FAILED | 1354 (887) | no_displacement, false_breakout | false_breakout 70%, no_displacement 39% | +0.47R | -0.39R | +0.11 / -0.02 |
| P01-BREAKOUT-V5 | 1h | FAILED | 4135 (2775) | false_breakout | false_breakout 61% | +0.51R | -0.40R | +0.08 / -0.02 |
| donchian_breakout-VEXIT | 1h | FAILED | 2332 (1576) | false_breakout | false_breakout 63% | +0.52R | -0.39R | +0.07 / -0.02 |
| P04-MACD-SUPERTREND-V2 | 1h | FAILED | 1243 (822) | false_breakout, regime_mismatch, indicator_lag | regime_mismatch 51%, false_breakout 42%, indicator_lag 34% | +0.46R | -0.39R | +0.08 / -0.02 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT | 15m | FAILED | 239 (153) | false_breakout | false_breakout 82%, range_market 61%, wrong_session 60% | +0.48R | -0.44R | +0.09 / -0.03 |
| donchian_breakout | 1h | FAILED | 2395 (1233) | no_displacement, false_breakout, regime_mismatch, stop_too_tight | false_breakout 66%, no_displacement 36%, stop_too_tight 32%, regime_mismatch 26% | +0.37R | -0.40R | +0.06 / -0.03 |
| P08-SESSION-BREAKOUT-V3 | 1h | FAILED | 437 (281) | overextended_entry, false_breakout | false_breakout 60%, overextended_entry 59% | +0.45R | -0.48R | +0.09 / -0.03 |
| TRD-H4-PULLBACK | 30m | FAILED | 1071 (683) | none | - | +0.48R | -0.42R | +0.05 / -0.03 |
| P03-FIB-PULLBACK-V1 | 4h | FAILED | 262 (167) | htf_conflict, indicator_lag | indicator_lag 30% | +0.43R | -0.45R | +0.06 / -0.03 |
| P04-MACD-SUPERTREND-V2 | 30m | FAILED | 1502 (977) | no_displacement, false_breakout, regime_mismatch, indicator_lag | no_displacement 74%, false_breakout 36%, indicator_lag 34%, regime_mismatch 30% | +0.48R | -0.44R | +0.12 / -0.03 |
| TRD-H4-BREAKOUT-noT4 | 30m | FAILED | 2068 (1330) | false_breakout | false_breakout 71% | +0.49R | -0.44R | +0.06 / -0.03 |
| TRD-H4-PULLBACK-S4 | 5m | FAILED | 2315 (1443) | none | - | +0.54R | -0.41R | +0.11 / -0.03 |
| P01-BREAKOUT-V2-FDISP | 15m | FAILED | 1429 (933) | false_breakout | false_breakout 67% | +0.49R | -0.43R | +0.14 / -0.04 |
| P12-LEADER-V3 | 1h | FAILED | 846 (551) | trend_reversal, indicator_lag | false_breakout 32%, indicator_lag 32% | +0.50R | -0.46R | +0.06 / -0.04 |
| macd_trend_cross | 1h | FAILED | 148 (73) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 90%, indicator_lag 45%, stop_too_tight 34% | +0.28R | -0.40R | +0.10 / -0.04 |
| donchian_breakout-VEXIT | 30m | FAILED | 1609 (1065) | false_breakout | false_breakout 70% | +0.48R | -0.41R | +0.10 / -0.04 |
| R4-AOMACD | 1h | FAILED | 559 (352) | regime_mismatch, indicator_lag | regime_mismatch 81%, indicator_lag 34% | +0.47R | -0.46R | +0.10 / -0.04 |
| P02-EMA-PULLBACK-V1 | 4h | FAILED | 325 (224) | regime_mismatch, indicator_lag, structural_change | regime_mismatch 85%, indicator_lag 39% | +0.41R | -0.41R | +0.04 / -0.04 |
| donchian_breakout-VEXIT-S4 | 30m | FAILED | 1915 (1266) | false_breakout | false_breakout 70% | +0.47R | -0.41R | +0.10 / -0.04 |
| TRD-H4-PULLBACK | 5m | FAILED | 2213 (1390) | none | - | +0.53R | -0.42R | +0.10 / -0.05 |
| TRD-H4-BREAKOUT-S3-S2 | 5m | FAILED | 3773 (2340) | overextended_entry, late_entry | - | +0.48R | -0.42R | +0.09 / -0.05 |
| P01-BREAKOUT-V2 | 15m | FAILED | 2068 (1371) | false_breakout | false_breakout 70% | +0.45R | -0.41R | +0.14 / -0.05 |
| donchian_breakout | 30m | FAILED | 1670 (852) | no_displacement, false_breakout, stop_too_tight | false_breakout 74%, no_displacement 40%, stop_too_tight 33% | +0.29R | -0.40R | +0.09 / -0.05 |
| P07-SQUEEZE-RETEST-V5 | 1h | FAILED | 2548 (1721) | low_relative_volume, no_displacement, false_breakout, regime_mismatch | no_displacement 66%, false_breakout 52% | +0.48R | -0.46R | +0.09 / -0.05 |
| TRD-H4-BREAKOUT-S3 | 5m | FAILED | 1643 (1037) | false_breakout | false_breakout 79% | +0.45R | -0.43R | +0.09 / -0.05 |
| P01-BREAKOUT-V5-FDISP | 30m | FAILED | 2089 (1402) | htf_conflict, false_breakout | false_breakout 65% | +0.49R | -0.40R | +0.09 / -0.06 |
| TRD-H4-BREAKOUT-S3-FDISP-S2 | 5m | FAILED | 1444 (921) | late_entry, false_breakout | overextended_entry 44%, false_breakout 44%, late_entry 33% | +0.48R | -0.46R | +0.09 / -0.06 |
| P04-MACD-SUPERTREND-V2 | 15m | FAILED | 2382 (1550) | low_relative_volume, indicator_lag | indicator_lag 35% | +0.45R | -0.44R | +0.16 / -0.06 |
| P08-SESSION-BREAKOUT-V1 | 1h | FAILED | 1237 (798) | overextended_entry, false_breakout | false_breakout 60%, overextended_entry 59% | +0.48R | -0.45R | +0.06 / -0.06 |
| P05-RANGE-REVERSAL-V3 | 4h | FAILED | 78 (36) | regime_mismatch | regime_mismatch 58%, htf_conflict 39% | +0.34R | -0.48R | +0.01 / -0.06 |
| RANGE-CHANNEL-RECLAIM | 4h | FAILED | 840 (380) | htf_conflict, regime_mismatch, volatility_spike | regime_mismatch 34% | +0.28R | -0.31R | +0.01 / -0.07 |
| P09-SWEEP-MSS-V2 | 30m | FAILED | 30 (19) | none | stop_too_wide 58%, range_market 37% | +0.56R | -0.32R | +0.06 / -0.07 |
| P01-BREAKOUT-V5 | 30m | FAILED | 2902 (1941) | false_breakout | false_breakout 68% | +0.47R | -0.40R | +0.08 / -0.07 |
| TRD-H4-PULLBACK-noT4 | 15m | FAILED | 7441 (4712) | none | - | +0.50R | -0.40R | +0.05 / -0.07 |
| P08-SESSION-BREAKOUT-V4 | 1h | FAILED | 1191 (793) | false_breakout | false_breakout 60% | +0.50R | -0.49R | +0.06 / -0.07 |
| donchian_breakout-VEXIT-S4-FDISP-FNOTEXT | 1h | FAILED | 175 (119) | regime_mismatch | false_breakout 72%, regime_mismatch 58%, range_market 45% | +0.61R | -0.37R | +0.03 / -0.07 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT | 15m | FAILED | 219 (144) | false_breakout | false_breakout 81%, range_market 62%, wrong_session 58% | +0.45R | -0.44R | +0.04 / -0.07 |
| trend_pullback | 4h | FAILED | 961 (503) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 81%, indicator_lag 39%, stop_too_tight 26% | +0.36R | -0.43R | -0.00 / -0.08 |
| supertrend_flip | 4h | FAILED | 70 (38) | indicator_lag, structural_change | regime_mismatch 63%, indicator_lag 40% | +0.39R | -0.43R | -0.01 / -0.08 |
| TRD-H4-PULLBACK-noT4 | 30m | FAILED | 4320 (2808) | none | - | +0.51R | -0.40R | +0.01 / -0.08 |
| TRD-H4-BREAKOUT | 5m | FAILED | 1403 (890) | false_breakout | false_breakout 74% | +0.44R | -0.43R | +0.07 / -0.08 |
| P03-FIB-PULLBACK-V3 | 4h | FAILED | 90 (60) | indicator_lag | indicator_lag 32% | +0.49R | -0.42R | -0.01 / -0.08 |
| TRD-H4-BREAKOUT-S2 | 5m | FAILED | 2975 (1888) | overextended_entry, false_breakout | - | +0.48R | -0.43R | +0.07 / -0.08 |
| P03-FIB-PULLBACK-V5-S2 | 1h | FAILED | 6682 (4303) | regime_mismatch, indicator_lag | regime_mismatch 74%, indicator_lag 35% | +0.43R | -0.43R | +0.06 / -0.08 |
| P01-BREAKOUT-V2-FDISP-S1 | 15m | FAILED | 2101 (1401) | false_breakout | false_breakout 44% | +0.45R | -0.42R | +0.10 / -0.08 |
| RANGE-BAND-REENTRY | 4h | FAILED | 1071 (502) | regime_mismatch, volatility_spike | regime_mismatch 34% | +0.24R | -0.36R | -0.00 / -0.08 |
| TRD-H4-BREAKOUT-noT4 | 15m | FAILED | 3571 (2350) | false_breakout | false_breakout 74% | +0.45R | -0.45R | +0.03 / -0.08 |
| P03-FIB-PULLBACK-V2 | 1h | FAILED | 2453 (1599) | regime_mismatch, indicator_lag | regime_mismatch 66%, indicator_lag 36% | +0.42R | -0.45R | +0.06 / -0.08 |
| P11-MOMENTUM-V3-FDISP | 1h | FAILED | 1564 (1030) | false_breakout, trend_reversal, indicator_lag | false_breakout 64%, indicator_lag 31% | +0.49R | -0.42R | +0.07 / -0.09 |
| S8-PDH-PDL-SWEEP | 1h | FAILED | 239 (157) | stop_too_tight, sweep_continued, structural_change | sweep_continued 96%, range_market 57%, stop_too_tight 32% | +0.54R | -0.41R | +0.12 / -0.09 |
| P02-EMA-PULLBACK-V2 | 1h | FAILED | 2521 (1733) | low_relative_volume, regime_mismatch, indicator_lag | regime_mismatch 82%, low_relative_volume 52%, indicator_lag 37% | +0.40R | -0.42R | +0.04 / -0.09 |
| P11-MOMENTUM-V3-FRETEST | 1h | FAILED | 2004 (1349) | no_displacement, wrong_session, false_breakout | false_breakout 69%, no_displacement 44% | +0.66R | -0.36R | +0.01 / -0.09 |
| P08-SESSION-BREAKOUT-V2 | 30m | FAILED | 729 (463) | false_breakout | false_breakout 61%, late_entry 29% | +0.44R | -0.45R | +0.10 / -0.09 |
| P04-MACD-SUPERTREND-V5 | 30m | FAILED | 3442 (2293) | false_breakout, regime_mismatch, indicator_lag | false_breakout 34%, regime_mismatch 33%, indicator_lag 33% | +0.48R | -0.42R | +0.07 / -0.10 |
| TRD-H4-PULLBACK-noT4 | 5m | FAILED | 6210 (3938) | overextended_entry | - | +0.51R | -0.42R | +0.06 / -0.10 |
| rsi2_dip_buy | 4h | FAILED | 1449 (621) | trend_reversal, regime_mismatch, volatility_spike | regime_mismatch 46% | +0.16R | -0.21R | -0.04 / -0.10 |
| P01-BREAKOUT-V2-FDISP-FNOTEXT | 15m | FAILED | 228 (154) | false_breakout | false_breakout 80% | +0.48R | -0.39R | +0.10 / -0.10 |
| P11-MOMENTUM-V1-FRETEST-FDISP | 30m | FAILED | 2011 (1326) | false_breakout, trend_reversal | false_breakout 74% | +0.68R | -0.40R | +0.04 / -0.10 |
| TRD-H4-BREAKOUT-FDISP-S2 | 5m | FAILED | 1346 (868) | late_entry, false_breakout | false_breakout 46%, late_entry 36% | +0.46R | -0.48R | +0.05 / -0.10 |
| P04-MACD-SUPERTREND-V5 | 1h | FAILED | 2477 (1692) | false_breakout, regime_mismatch, indicator_lag | regime_mismatch 57%, false_breakout 40%, indicator_lag 35% | +0.45R | -0.43R | +0.01 / -0.10 |
| S8-PDH-PDL-SWEEP-noSMC | 1h | FAILED | 636 (426) | range_market, stop_too_tight | range_market 47%, stop_too_tight 36% | +0.57R | -0.50R | +0.12 / -0.10 |
| P11-MOMENTUM-V1-FRETEST | 30m | FAILED | 3534 (2338) | false_breakout | false_breakout 74% | +0.67R | -0.39R | +0.04 / -0.10 |
| P01-BREAKOUT-V2-FDISP-FNOTEXT | 1h | FAILED | 114 (78) | false_breakout | false_breakout 74% | +0.72R | -0.23R | -0.00 / -0.11 |
| S6-OB-FVG-noSMC | 15m | FAILED | 95 (62) | none | stop_too_wide 89%, range_market 52% | +0.35R | -0.26R | +0.05 / -0.11 |
| P02-EMA-PULLBACK-V5 | 1h | FAILED | 5286 (3686) | low_relative_volume, regime_mismatch, indicator_lag | regime_mismatch 84%, indicator_lag 38% | +0.39R | -0.41R | +0.04 / -0.11 |
| rsi2_dip_buy | 1h | FAILED | 5383 (2405) | trend_reversal, regime_mismatch, volatility_spike | regime_mismatch 42% | +0.15R | -0.21R | -0.00 / -0.11 |
| trend_pullback | 1h | FAILED | 4929 (2615) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 76%, indicator_lag 44%, stop_too_tight 28% | +0.30R | -0.43R | +0.02 / -0.12 |
| P07-SQUEEZE-RETEST-V2 | 30m | FAILED | 872 (590) | htf_conflict, false_breakout | false_breakout 52% | +0.44R | -0.37R | +0.07 / -0.12 |
| TRD-H4-BREAKOUT-noT4 | 5m | FAILED | 3817 (2468) | false_breakout | false_breakout 72% | +0.48R | -0.44R | +0.04 / -0.12 |
| P01-BREAKOUT-V5 | 15m | FAILED | 4499 (3064) | false_breakout | false_breakout 69% | +0.44R | -0.42R | +0.09 / -0.12 |
| P05-RANGE-REVERSAL-V1 | 4h | FAILED | 395 (201) | regime_mismatch | regime_mismatch 43% | +0.32R | -0.40R | -0.04 / -0.12 |
| R4-CLUC | 30m | FAILED | 249 (152) | none | - | +0.32R | -0.43R | -0.02 / -0.12 |
| P03-FIB-PULLBACK-V2 | 30m | FAILED | 2833 (1838) | indicator_lag | indicator_lag 37% | +0.41R | -0.45R | +0.10 / -0.12 |
| P04-MACD-SUPERTREND-V5 | 15m | FAILED | 5192 (3458) | range_market, low_relative_volume, false_breakout, indicator_lag | indicator_lag 36% | +0.44R | -0.45R | +0.12 / -0.12 |
| P01-BREAKOUT-V5-FDISP | 15m | FAILED | 3143 (2134) | false_breakout | false_breakout 66% | +0.44R | -0.43R | +0.07 / -0.13 |
| P03-FIB-PULLBACK-V5-S2 | 30m | FAILED | 7443 (4815) | range_market, regime_mismatch, indicator_lag | regime_mismatch 38%, indicator_lag 38% | +0.40R | -0.44R | +0.08 / -0.14 |
| liquidity_sweep_reversal | 1h | FAILED | 249 (129) | stop_too_tight | stop_too_tight 50% | +0.27R | -0.49R | +0.02 / -0.14 |
| P02-EMA-PULLBACK-V2 | 30m | FAILED | 2660 (1873) | range_market, low_relative_volume, indicator_lag | low_relative_volume 58%, indicator_lag 39%, range_market 38% | +0.41R | -0.41R | +0.06 / -0.14 |
| P11-MOMENTUM-V3 | 1h | FAILED | 2578 (1745) | no_displacement, false_breakout, indicator_lag | false_breakout 70%, indicator_lag 33% | +0.45R | -0.42R | +0.02 / -0.14 |
| ema_9_21_cross | 1h | FAILED | 281 (160) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 81%, wrong_session 69%, indicator_lag 48%, stop_too_tight 27% | +0.26R | -0.36R | -0.01 / -0.14 |
| R4-CLUC | 15m | FAILED | 205 (131) | none | wrong_session 70% | +0.39R | -0.32R | -0.02 / -0.14 |
| bb_squeeze_breakout | 30m | FAILED | 717 (368) | false_breakout, stop_too_tight | false_breakout 62%, stop_too_tight 36% | +0.27R | -0.46R | +0.09 / -0.14 |
| PB-B-SWEEP-LIMIT | 5m | FAILED | 213 (132) | none | - | +0.24R | -0.21R | +0.03 / -0.15 |
| P07-SQUEEZE-RETEST-V5 | 30m | FAILED | 1965 (1356) | htf_conflict, false_breakout | false_breakout 51% | +0.43R | -0.39R | +0.04 / -0.16 |
| P02-EMA-PULLBACK-V5 | 30m | FAILED | 5736 (4061) | range_market, low_relative_volume, indicator_lag | indicator_lag 39%, range_market 35% | +0.39R | -0.42R | +0.05 / -0.16 |
| R4-AOMACD | 30m | FAILED | 1063 (703) | indicator_lag | indicator_lag 37% | +0.42R | -0.47R | +0.04 / -0.17 |
| trend_pullback | 30m | FAILED | 5745 (3066) | regime_mismatch, stop_too_tight, indicator_lag | indicator_lag 46%, stop_too_tight 30% | +0.28R | -0.43R | +0.04 / -0.17 |
| rsi2_dip_buy | 30m | FAILED | 4673 (2425) | trend_reversal, volatility_spike, fees_slippage | fees_slippage 33% | +0.16R | -0.20R | +0.01 / -0.17 |
| P08-SESSION-BREAKOUT-V5 | 30m | FAILED | 1682 (1103) | overextended_entry, late_entry, false_breakout | false_breakout 57%, overextended_entry 50%, late_entry 27% | +0.41R | -0.46R | +0.04 / -0.17 |
| TRD-H4-BREAKOUT-S3-FDISP | 5m | FAILED | 1009 (670) | false_breakout | false_breakout 70% | +0.49R | -0.51R | -0.03 / -0.17 |
| macd_trend_cross | 30m | FAILED | 441 (226) | stop_too_tight, indicator_lag | regime_mismatch 71%, indicator_lag 44%, low_relative_volume 38%, stop_too_tight 37% | +0.31R | -0.46R | +0.04 / -0.17 |
| P03-FIB-PULLBACK-V5 | 30m | FAILED | 6250 (4123) | range_market, regime_mismatch, indicator_lag | indicator_lag 38% | +0.40R | -0.47R | +0.08 / -0.17 |
| PB-B-GRADED | 5m | FAILED | 874 (558) | none | wrong_session 54% | +0.21R | -0.22R | -0.00 / -0.18 |
| TRD-H4-BREAKOUT-FDISP | 5m | FAILED | 976 (651) | false_breakout | false_breakout 69% | +0.48R | -0.51R | -0.03 / -0.18 |
| PB-B-GRADED | 15m | FAILED | 799 (486) | stop_too_tight | stop_too_tight 36% | +0.31R | -0.32R | -0.02 / -0.18 |
| ema_9_21_cross | 30m | FAILED | 570 (330) | indicator_lag | indicator_lag 47% | +0.27R | -0.38R | +0.01 / -0.18 |
| PB-B-APLUS | 5m | FAILED | 176 (115) | none | - | +0.23R | -0.22R | -0.01 / -0.19 |
| P11-MOMENTUM-C | 30m | FAILED | 12126 (8166) | false_breakout, trend_reversal, indicator_lag | false_breakout 72%, indicator_lag 36% | +0.43R | -0.46R | +0.05 / -0.19 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT | 5m | FAILED | 295 (196) | none | false_breakout 79%, range_market 63%, wrong_session 62% | +0.49R | -0.49R | -0.04 / -0.19 |
| supertrend_flip | 30m | FAILED | 249 (138) | regime_mismatch, stop_too_tight, indicator_lag | regime_mismatch 44%, stop_too_tight 39%, indicator_lag 35%, late_entry 31% | +0.42R | -0.41R | -0.04 / -0.19 |
| P08-SESSION-BREAKOUT-V2 | 15m | FAILED | 865 (576) | wrong_session, false_breakout | false_breakout 56%, wrong_session 38% | +0.41R | -0.47R | +0.07 / -0.20 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT | 5m | FAILED | 270 (181) | none | range_market 64%, wrong_session 61% | +0.48R | -0.50R | -0.04 / -0.20 |
| TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT | 1h | FAILED | 72 (51) | stop_too_tight | false_breakout 63%, regime_mismatch 51%, range_market 41%, stop_too_tight 26% | +0.75R | -0.39R | -0.14 / -0.20 |
| P06-VWAP-REVERSION-V2 | 1h | FAILED | 84 (48) | volatility_spike | trend_reversal 48%, regime_mismatch 46% | +0.22R | -0.21R | -0.06 / -0.20 |
| P02-EMA-PULLBACK-V2 | 15m | FAILED | 4978 (3590) | range_market, htf_conflict, indicator_lag | range_market 48%, indicator_lag 42% | +0.36R | -0.40R | +0.07 / -0.20 |
| P07-SQUEEZE-RETEST-V2 | 15m | FAILED | 1741 (1223) | false_breakout | false_breakout 56% | +0.44R | -0.42R | +0.07 / -0.21 |
| ema_9_21_cross | 15m | FAILED | 1560 (898) | stop_too_tight, indicator_lag | indicator_lag 50%, stop_too_tight 26% | +0.25R | -0.44R | +0.06 / -0.21 |
| P06-VWAP-REVERSION-V2 | 30m | FAILED | 962 (568) | regime_mismatch | regime_mismatch 37% | +0.30R | -0.35R | +0.01 / -0.22 |
| P03-FIB-PULLBACK-V2 | 15m | FAILED | 4808 (3171) | indicator_lag | indicator_lag 39% | +0.39R | -0.47R | +0.10 / -0.22 |
| P11-MOMENTUM-V1 | 30m | FAILED | 4378 (2996) | false_breakout, trend_reversal, indicator_lag | false_breakout 77%, indicator_lag 37% | +0.41R | -0.46R | +0.02 / -0.22 |
| supertrend_flip | 1h | FAILED | 217 (121) | regime_mismatch, stop_too_tight, indicator_lag | wrong_session 72%, regime_mismatch 71%, stop_too_tight 39%, indicator_lag 32% | +0.39R | -0.37R | -0.13 / -0.23 |
| P05-RANGE-REVERSAL-V2 | 1h | FAILED | 1458 (793) | regime_mismatch, volatility_spike | regime_mismatch 42% | +0.27R | -0.38R | -0.08 / -0.23 |
| P03-FIB-PULLBACK-V5-S2 | 15m | FAILED | 12204 (8072) | range_market, regime_mismatch, indicator_lag | indicator_lag 40% | +0.37R | -0.45R | +0.07 / -0.24 |
| trend_pullback | 15m | FAILED | 9795 (5360) | range_market, stop_too_tight, indicator_lag | indicator_lag 48%, stop_too_tight 30% | +0.27R | -0.43R | +0.06 / -0.24 |
| P11-MOMENTUM-V1-FDISP | 30m | FAILED | 2452 (1696) | false_breakout, trend_reversal, indicator_lag | false_breakout 76%, indicator_lag 36% | +0.43R | -0.46R | -0.01 / -0.24 |
| P02-EMA-PULLBACK-V5 | 15m | FAILED | 10754 (7812) | range_market, low_relative_volume, indicator_lag | range_market 48%, indicator_lag 43% | +0.34R | -0.41R | +0.07 / -0.24 |
| P08-SESSION-BREAKOUT-V5 | 15m | FAILED | 1950 (1317) | false_breakout | false_breakout 53% | +0.43R | -0.48R | +0.05 / -0.25 |
| P09-SWEEP-MSS-V5 | 1h | FAILED | 39 (25) | none | stop_too_wide 56%, range_market 40% | +0.20R | -0.39R | -0.17 / -0.25 |
| rsi2_dip_buy | 15m | FAILED | 7419 (4498) | wrong_session, trend_reversal, regime_mismatch, volatility_spike, fees_slippage | fees_slippage 42% | +0.16R | -0.20R | +0.03 / -0.25 |
| P07-SQUEEZE-RETEST-V5 | 15m | FAILED | 3800 (2706) | false_breakout | false_breakout 55% | +0.43R | -0.43R | +0.05 / -0.25 |
| S8-PDH-PDL-SWEEP | 30m | FAILED | 199 (141) | stop_too_tight, sweep_continued | sweep_continued 99%, stop_too_tight 26% | +0.45R | -0.49R | +0.03 / -0.26 |
| P11-MOMENTUM-V2 | 30m | FAILED | 1177 (825) | false_breakout, indicator_lag | false_breakout 77%, indicator_lag 38% | +0.40R | -0.44R | -0.02 / -0.26 |
| P02-EMA-PULLBACK-V3 | 4h | FAILED | 127 (98) | indicator_lag | indicator_lag 38% | +0.40R | -0.39R | -0.18 / -0.26 |
| P09-SWEEP-MSS-V2 | 15m | FAILED | 85 (58) | none | range_market 52%, regime_mismatch 31% | +0.36R | -0.48R | -0.08 / -0.26 |
| P05-RANGE-REVERSAL-V2 | 30m | FAILED | 4298 (2334) | regime_mismatch, volatility_spike | - | +0.27R | -0.41R | -0.01 / -0.27 |
| P03-FIB-PULLBACK-V5 | 15m | FAILED | 10547 (7074) | indicator_lag | indicator_lag 39% | +0.39R | -0.48R | +0.08 / -0.27 |
| P11-MOMENTUM-V4 | 30m | FAILED | 4034 (2799) | no_displacement, indicator_lag | indicator_lag 38% | +0.41R | -0.43R | +0.01 / -0.27 |
| P09-SWEEP-MSS-V5 | 15m | FAILED | 205 (142) | none | range_market 48% | +0.35R | -0.42R | -0.08 / -0.27 |
| P09-SWEEP-MSS-V5 | 30m | FAILED | 88 (62) | none | stop_too_wide 64% | +0.36R | -0.34R | -0.15 / -0.28 |
| R4-BBRSI | 1h | FAILED | 1023 (718) | none | - | +0.45R | -0.45R | -0.12 / -0.28 |
| bb_squeeze_breakout | 15m | FAILED | 1527 (858) | false_breakout, stop_too_tight | false_breakout 63%, stop_too_tight 38% | +0.31R | -0.46R | +0.04 / -0.28 |
| TRD-H4-BREAKOUT-FDISP-FNOTEXT | 1h | FAILED | 59 (44) | regime_mismatch, stop_too_tight | wrong_session 66%, false_breakout 61%, regime_mismatch 57%, range_market 41% | +0.71R | -0.58R | -0.22 / -0.29 |
| R4-BBRSI | 30m | FAILED | 2685 (1851) | none | - | +0.43R | -0.46R | -0.07 / -0.30 |
| P06-VWAP-REVERSION-V2 | 15m | FAILED | 4027 (2625) | none | - | +0.37R | -0.43R | +0.01 / -0.33 |
| P05-RANGE-REVERSAL-V2 | 15m | FAILED | 10613 (6135) | volatility_spike | - | +0.26R | -0.41R | -0.01 / -0.37 |
| S8-PDH-PDL-SWEEP-noSMC | 30m | FAILED | 873 (630) | stop_too_tight | stop_too_tight 34% | +0.55R | -0.48R | -0.04 / -0.38 |
| liquidity_sweep_reversal | 30m | FAILED | 407 (243) | stop_too_tight | stop_too_tight 42% | +0.31R | -0.52R | -0.12 / -0.40 |
| ema_9_21_cross | 5m | FAILED | 1660 (1049) | stop_too_tight, indicator_lag | indicator_lag 52%, stop_too_tight 32% | +0.23R | -0.45R | +0.05 / -0.46 |
| liquidity_sweep_reversal | 15m | FAILED | 1491 (911) | range_market, stop_too_tight | stop_too_tight 39%, range_market 34% | +0.29R | -0.48R | -0.02 / -0.47 |
| PB-B-SWEEP-15M | 15m | FAILED | 212 (141) | stop_too_tight | stop_too_tight 34% | +0.22R | -0.41R | -0.08 / -0.60 |
| PB-B-SWEEP | 5m | FAILED | 906 (591) | stop_too_tight | stop_too_tight 34%, range_market 27% | +0.14R | -0.37R | +0.09 / -0.63 |
| liquidity_sweep_reversal | 5m | FAILED | 3083 (2074) | stop_too_tight | stop_too_tight 39% | +0.24R | -0.53R | +0.10 / -0.73 |
| donchian_breakout-VEXIT-S4 | 4h | RETIRED | 954 (565) | false_breakout, trend_reversal | false_breakout 62% | +0.48R | -0.36R | +0.31 / +0.25 |

**Candidate lessons** (systematic in 2+ tests - NOT yet lessons: they need a review before anything changes, and any change is a new version): `false_breakout` (systematic in 139 strategy/timeframe tests); `regime_mismatch` (systematic in 60 strategy/timeframe tests); `indicator_lag` (systematic in 57 strategy/timeframe tests); `stop_too_tight` (systematic in 52 strategy/timeframe tests); `trend_reversal` (systematic in 38 strategy/timeframe tests); `no_displacement` (systematic in 30 strategy/timeframe tests); `volatility_spike` (systematic in 9 strategy/timeframe tests); `htf_conflict` (systematic in 9 strategy/timeframe tests); `range_market` (systematic in 9 strategy/timeframe tests); `late_entry` (systematic in 6 strategy/timeframe tests); `low_relative_volume` (systematic in 4 strategy/timeframe tests); `overextended_entry` (systematic in 4 strategy/timeframe tests); `sweep_continued` (systematic in 2 strategy/timeframe tests); `wrong_session` (systematic in 2 strategy/timeframe tests); `fees_slippage` (systematic in 2 strategy/timeframe tests)

**Missed moves:** no strong move in the last 24 hours at the last research run.

*The 8 questions of section 17.3 (wrong strategy? wrong regime? timing? stop / target? sample size? costs? other timeframe? systematic or random?) are answered per test in `reports/research.json` → `cells` → `attribution` → `diagnosis`. Losing paper / live signals: `memory/failure_journal.md`.*

### 3e. Memory (section 22)
| File | Size | Records | Newest record |
|---|---|---|---|
| `memory/README.md` | 4.6 KB | - | - |
| `memory/beginner_course.md` | 5.1 KB | - | - |
| `memory/changelog.md` | 192.7 KB | - | - |
| `memory/cleanup_log.md` | 9.1 KB | - | - |
| `memory/coin_notes.md` | 73.5 KB | 69 | 2026-12-13 00:12 UTC |
| `memory/curriculum.md` | 12.6 KB | - | - |
| `memory/execution_notes.md` | 35.4 KB | 86 | 2026-12-16 07:58 UTC |
| `memory/experiments.md` | 192.1 KB | 104 | 2026-11-18 15:45 UTC |
| `memory/failure_journal.md` | 202.5 KB | 320 | 2026-12-16 13:11 UTC |
| `memory/family_gates_calibration.md` | 14.4 KB | - | - |
| `memory/family_gates_shadow.csv` | 5185.3 KB | - | - |
| `memory/feature_notes.md` | 3.6 KB | - | - |
| `memory/lessons.md` | 3.7 KB | 2 | 2026-11-01 15:50 UTC |
| `memory/market_mechanics.md` | 20.7 KB | 20 | 2026-11-01 04:30 UTC |
| `memory/market_regime_log.md` | 82.1 KB | - | - |
| `memory/missed_trades.md` | 313.3 KB | 306 | 2026-12-15 01:20 UTC |
| `memory/playbook.md` | 13.8 KB | - | - |
| `memory/research_sources.md` | 310.5 KB | 231 | 2026-12-16 08:26 UTC |
| `memory/retired_cards.csv` | 8.8 KB | - | - |
| `memory/smc_events.csv` | 5642.8 KB | - | - |
| `memory/smc_research.md` | 14.2 KB | 5 | 2026-11-01 04:30 UTC |
| `memory/strategy_lifecycle.md` | 125.9 KB | - | - |
| `memory/strategy_registry.csv` | 258.0 KB | - | - |
| `memory/trials.csv` | 48.2 KB | - | - |
| `memory/universe_log.md` | 95.9 KB | - | - |

**Reviews due** (review date passed; for the reviews): `missed_trades.md` LTC up +14.2% (8.0x ATR), 2026-09-24 01:00 -> 2026-09-24 14:00 (2026-10-02); `missed_trades.md` SOL up +4.8% (5.5x ATR), 2026-09-25 07:00 -> 2026-09-25 19:00 (2026-10-03); `missed_trades.md` SUI up +13.4% (7.3x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00 (2026-10-03); `missed_trades.md` ENA up +18.4% (7.5x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00 (2026-10-03); `missed_trades.md` UNI up +8.2% (5.3x ATR), 2026-09-25 07:00 -> 2026-09-25 13:00 (2026-10-03); `missed_trades.md` SOL and ENA 2026-09-25 moves: "identifiable" only through failing cells (2026-10-03); `missed_trades.md` SOL up +4.8% (5.5x ATR), 2026-09-25 07:00 -> 2026-09-25 19:00 (2026-10-03); `missed_trades.md` SUI up +13.4% (7.3x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00 (2026-10-03); `missed_trades.md` ENA up +18.4% (7.5x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00 (2026-10-03); `missed_trades.md` UNI up +8.2% (5.3x ATR), 2026-09-25 07:00 -> 2026-09-25 13:00 (2026-10-03) … and 706 more
Append-only files may only grow: `memory_guard.py` stops the run before anything else is saved.

## 4. Signal performance by stage
**Scanner models · all history**. LIVE counts approved signals at entry. These results do not establish account profit. See the journal for Telegram records and /fills on your PC.

| Stage | Logged | Open | Pending | Blocked | Unfilled | Unresolved | Closed | Win % | Avg R | Net R | Max DD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LIVE | 34 | 0 | 0 | 32 | 0 | 0 | 2 | 50.0% | +0.97R | +1.95R | 0.53R |
| PAPER | 199 | 5 | 14 | 0 | 8 | 0 | 172 | 49.4% | +0.35R | +59.89R | 34.80R |
| VALIDATION | 33 | 3 | 0 | 0 | 0 | 0 | 30 | 46.7% | +0.20R | +6.05R | 6.43R |
| TEST | 377 | 11 | 6 | 0 | 24 | 0 | 336 | 36.6% | +0.11R | +36.87R | 47.91R |

643 raw rows · 540 closed across stages · 0 duplicate rows · 0 conflicting rows · 0 unknown stage rows. The last three groups are excluded.
Only closed results count. Net R includes modeled costs. Drawdown uses close order within each stage.

**Costs used in every backtest:** LONG and SHORT = OKX futures fees + funding (always charged, never received). Details in `config.yaml` → `costs`.

**Full data** (branch `live-reports`, newest copy only): [latest.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/latest.json) · [smc.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/smc.json) · [features.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/features.json) · [regime.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/regime.json) · [feature_evidence.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/feature_evidence.json) · [data_quality.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/data_quality.json) · [research.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/research.json) · [dashboard_data.json](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/dashboard_data.json) · [derivs_hourly.csv.gz](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/derivs_hourly.csv.gz) · [funding.csv.gz](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/funding.csv.gz) · [liquidations.csv.gz](https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/live-reports/reports/liquidations.csv.gz)

---
*R = your risk on the trade. +2R means you made twice what you risked. Full explanation in the beginner guide.*