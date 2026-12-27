# Coin notes

Append-only. How each signal coin tends to behave. The engine adds one block of measured FACTS per coin every week (first scan on Sunday, UTC): daily range, time spent in each regime, which coins it moves with, volume, which strategies were profitable on it. Interpretation is added by the reviews.

Every entry is a record: a `###` title, one line `- timestamp: … · source: … · evidence: … · confidence: … · strategy: … · asset: … · timeframe: … · regime: … · review: YYYY-MM-DD` (section 22), then its details. `-` = not applicable.

### BTC - weekly facts 2026-09-27
- timestamp: 2026-09-27 00:26 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-10-27
  - daily range (last 90 days): median 2.5%, 90th percentile 5.0%
  - 1D regime (last 90 days): UNCLEAR 26%, TRANSITION 21%, WEAK_BULL 19%, COMPRESSION 13%, WEAK_BEAR 11%, STRONG_BEAR 8%, RANGE 1%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 673M
  - strategies profitable on it in the research run (>= 5 trades): bb_squeeze_breakout@1.0 4h (42 trades, +0.34R); donchian_breakout@1.0 4h (149 trades, +0.26R); ema_9_21_cross@1.0 1h (50 trades, +0.05R); macd_trend_cross@1.0 1h (16 trades, +0.20R)
  - interpretation: (review)

### ETH - weekly facts 2026-09-27
- timestamp: 2026-09-27 00:26 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-10-27
  - daily range (last 90 days): median 3.3%, 90th percentile 6.0%
  - 1D regime (last 90 days): WEAK_BULL 30%, UNCLEAR 29%, COMPRESSION 14%, STRONG_BEAR 6%, WEAK_BEAR 6%, RANGE 4%, EXPANSION 4%, STRONG_BULL 3%, TRANSITION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 234M
  - strategies profitable on it in the research run (>= 5 trades): bb_squeeze_breakout@1.0 1h (120 trades, +0.04R); bb_squeeze_breakout@1.0 4h (40 trades, +0.03R); donchian_breakout@1.0 4h (155 trades, +0.18R)
  - interpretation: (review)

### ZEC - weekly facts 2026-09-27
- timestamp: 2026-09-27 00:26 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-10-27
  - daily range (last 90 days): median 7.3%, 90th percentile 14.1%
  - 1D regime (last 90 days): STRONG_BULL 36%, WEAK_BULL 27%, COMPRESSION 23%, RANGE 8%, UNCLEAR 3%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 247M
  - strategies profitable on it in the research run (>= 5 trades): bb_squeeze_breakout@1.0 1h (79 trades, +0.16R); donchian_breakout@1.0 4h (121 trades, +0.06R); macd_trend_cross@1.0 4h (6 trades, +0.01R); supertrend_flip@1.0 1h (23 trades, +0.28R)
  - interpretation: (review)

### SOL - weekly facts 2026-09-27
- timestamp: 2026-09-27 00:26 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-10-27
  - daily range (last 90 days): median 3.5%, 90th percentile 7.6%
  - 1D regime (last 90 days): RANGE 21%, WEAK_BULL 18%, TRANSITION 17%, COMPRESSION 16%, WEAK_BEAR 12%, UNCLEAR 12%, EXPANSION 4%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 221M
  - strategies profitable on it in the research run (>= 5 trades): S6-OB-FVG-noSMC@1.0 15m (5 trades, +0.37R); bb_squeeze_breakout@1.0 4h (26 trades, +0.02R); donchian_breakout@1.0 4h (99 trades, +0.21R); ema_9_21_cross@1.0 15m (46 trades, +0.08R); macd_trend_cross@1.0 1h (14 trades, +0.32R)
  - interpretation: (review)

### XRP - weekly facts 2026-09-27
- timestamp: 2026-09-27 00:26 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-10-27
  - daily range (last 90 days): median 3.7%, 90th percentile 9.9%
  - 1D regime (last 90 days): TRANSITION 33%, RANGE 27%, WEAK_BEAR 11%, COMPRESSION 8%, UNCLEAR 7%, WEAK_BULL 7%, STRONG_BEAR 4%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 181M
  - strategies profitable on it in the research run (>= 5 trades): S8-PDH-PDL-SWEEP-noSMC@1.0 1h (87 trades, +0.10R); S8-PDH-PDL-SWEEP-noSMC@1.0 30m (49 trades, +0.07R); donchian_breakout@1.0 4h (124 trades, +0.08R); macd_trend_cross@1.0 1h (23 trades, +0.25R)
  - interpretation: (review)

### SUI - weekly facts 2026-09-27
- timestamp: 2026-09-27 00:26 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SUI · timeframe: 1d, 1h · regime: - · review: 2026-10-27
  - daily range (last 90 days): median 5.0%, 90th percentile 10.3%
  - 1D regime (last 90 days): RANGE 27%, TRANSITION 22%, WEAK_BEAR 16%, UNCLEAR 16%, COMPRESSION 10%, EXPANSION 6%, STRONG_BEAR 4%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 85M
  - strategies profitable on it in the research run (>= 5 trades): S6-OB-FVG-noSMC@1.0 15m (6 trades, +0.31R); S8-PDH-PDL-SWEEP@1.0 1h (16 trades, +0.45R); donchian_breakout@1.0 1h (138 trades, +0.04R); donchian_breakout@1.0 30m (130 trades, +0.05R); trend_pullback@1.0 4h (57 trades, +0.02R)
  - interpretation: (review)

### ENA - weekly facts 2026-09-27
- timestamp: 2026-09-27 00:26 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ENA · timeframe: 1d, 1h · regime: - · review: 2026-10-27
  - daily range (last 90 days): median 7.6%, 90th percentile 17.8%
  - 1D regime (last 90 days): RANGE 27%, COMPRESSION 20%, TRANSITION 18%, WEAK_BULL 16%, UNCLEAR 11%, EXPANSION 8%, WEAK_BEAR 1%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 76M
  - strategies profitable on it in the research run (>= 5 trades): S6-OB-FVG-noSMC@1.0 15m (8 trades, +0.47R); bb_squeeze_breakout@1.0 1h (37 trades, +0.28R); bb_squeeze_breakout@1.0 30m (63 trades, +0.01R); bb_squeeze_breakout@1.0 4h (12 trades, +0.21R); donchian_breakout@1.0 30m (139 trades, +0.04R); donchian_breakout@1.0 4h (39 trades, +0.12R); ema_9_21_cross@1.0 1h (9 trades, +0.16R); trend_pullback@1.0 1h (225 trades, +0.10R)
  - interpretation: (review)

### BTC - weekly facts 2026-10-04
- timestamp: 2026-10-04 02:31 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-11-03
  - daily range (last 90 days): median 2.4%, 90th percentile 4.7%
  - 1D regime (last 90 days): UNCLEAR 26%, WEAK_BULL 23%, TRANSITION 21%, COMPRESSION 13%, WEAK_BEAR 11%, STRONG_BULL 3%, RANGE 1%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 591M
  - strategies profitable on it in the research run (>= 5 trades): bb_squeeze_breakout@1.0 4h (42 trades, +0.34R); donchian_breakout-VEXIT-S4@1.0 1h (439 trades, +0.01R); donchian_breakout-VEXIT-S4@1.0 4h (159 trades, +0.44R); donchian_breakout-VEXIT-VRVOL@1.0 4h (141 trades, +0.51R); donchian_breakout-VEXIT@1.0 4h (141 trades, +0.51R); donchian_breakout@1.0 4h (150 trades, +0.25R); ema_9_21_cross@1.0 1h (50 trades, +0.05R); macd_trend_cross@1.0 1h (16 trades, +0.20R)
  - interpretation: (review)

### ETH - weekly facts 2026-10-04
- timestamp: 2026-10-04 02:31 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-11-03
  - daily range (last 90 days): median 3.2%, 90th percentile 6.0%
  - 1D regime (last 90 days): WEAK_BULL 30%, UNCLEAR 29%, COMPRESSION 14%, STRONG_BULL 11%, RANGE 4%, EXPANSION 4%, WEAK_BEAR 3%, TRANSITION 3%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 199M
  - strategies profitable on it in the research run (>= 5 trades): bb_squeeze_breakout@1.0 1h (121 trades, +0.03R); bb_squeeze_breakout@1.0 4h (40 trades, +0.03R); donchian_breakout-VEXIT-S4@1.0 4h (164 trades, +0.38R); donchian_breakout-VEXIT-VRVOL@1.0 4h (153 trades, +0.32R); donchian_breakout-VEXIT@1.0 4h (153 trades, +0.32R); donchian_breakout@1.0 4h (155 trades, +0.18R)
  - interpretation: (review)

### SOL - weekly facts 2026-10-04
- timestamp: 2026-10-04 02:31 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-11-03
  - daily range (last 90 days): median 3.6%, 90th percentile 7.4%
  - 1D regime (last 90 days): WEAK_BULL 23%, RANGE 21%, TRANSITION 17%, COMPRESSION 16%, WEAK_BEAR 10%, UNCLEAR 7%, EXPANSION 4%, STRONG_BULL 2%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 104M
  - strategies profitable on it in the research run (>= 5 trades): R4-BBRSI@1.0 1h (99 trades, +0.07R); S6-OB-FVG-noSMC@1.0 15m (6 trades, +0.09R); bb_squeeze_breakout@1.0 4h (26 trades, +0.02R); donchian_breakout-VEXIT-S4@1.0 4h (112 trades, +0.20R); donchian_breakout-VEXIT-VRVOL@1.0 4h (95 trades, +0.19R); donchian_breakout-VEXIT@1.0 4h (95 trades, +0.19R); donchian_breakout@1.0 4h (99 trades, +0.21R); ema_9_21_cross@1.0 15m (46 trades, +0.08R)
  - interpretation: (review)

### ZEC - weekly facts 2026-10-04
- timestamp: 2026-10-04 02:31 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-11-03
  - daily range (last 90 days): median 7.3%, 90th percentile 14.1%
  - 1D regime (last 90 days): STRONG_BULL 43%, WEAK_BULL 23%, COMPRESSION 23%, RANGE 7%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 96M
  - strategies profitable on it in the research run (>= 5 trades): bb_squeeze_breakout@1.0 1h (80 trades, +0.18R); donchian_breakout-VEXIT-S4@1.0 4h (131 trades, +0.07R); donchian_breakout-VEXIT-VRVOL@1.0 4h (119 trades, +0.08R); donchian_breakout-VEXIT@1.0 4h (119 trades, +0.08R); donchian_breakout@1.0 4h (122 trades, +0.06R); macd_trend_cross@1.0 4h (6 trades, +0.01R); supertrend_flip@1.0 1h (23 trades, +0.28R)
  - interpretation: (review)

### BNB - weekly facts 2026-10-04
- timestamp: 2026-10-04 02:31 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BNB · timeframe: 1d, 1h · regime: - · review: 2026-11-03
  - daily range (last 90 days): median 2.5%, 90th percentile 5.0%
  - 1D regime (last 90 days): RANGE 29%, STRONG_BULL 26%, WEAK_BEAR 11%, TRANSITION 11%, WEAK_BULL 11%, UNCLEAR 9%, COMPRESSION 2%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 78M
  - strategies profitable on it in the research run (>= 5 trades): S8-PDH-PDL-SWEEP@1.0 30m (5 trades, +0.55R); bb_squeeze_breakout@1.0 4h (28 trades, +0.09R); donchian_breakout-VEXIT-S4@1.0 4h (163 trades, +0.20R); donchian_breakout-VEXIT-VRVOL@1.0 4h (135 trades, +0.24R); donchian_breakout-VEXIT@1.0 4h (135 trades, +0.24R); donchian_breakout@1.0 4h (137 trades, +0.17R); liquidity_sweep_reversal@1.0 1h (32 trades, +0.00R); supertrend_flip@1.0 4h (19 trades, +0.25R)
  - interpretation: (review)

### XRP - weekly facts 2026-10-04
- timestamp: 2026-10-04 02:31 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-11-03
  - daily range (last 90 days): median 3.5%, 90th percentile 9.9%
  - 1D regime (last 90 days): TRANSITION 41%, RANGE 27%, WEAK_BEAR 9%, COMPRESSION 8%, WEAK_BULL 7%, UNCLEAR 6%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 67M
  - strategies profitable on it in the research run (>= 5 trades): S8-PDH-PDL-SWEEP-noSMC@1.0 1h (87 trades, +0.10R); S8-PDH-PDL-SWEEP-noSMC@1.0 30m (49 trades, +0.07R); bb_squeeze_breakout@1.0 30m (52 trades, +0.02R); donchian_breakout-VEXIT-S4@1.0 1h (391 trades, +0.03R); donchian_breakout-VEXIT-S4@1.0 30m (142 trades, +0.05R); donchian_breakout-VEXIT-S4@1.0 4h (142 trades, +0.09R); donchian_breakout-VEXIT-VRVOL@1.0 1h (348 trades, +0.00R); donchian_breakout-VEXIT-VRVOL@1.0 30m (127 trades, +0.01R)
  - interpretation: (review)

### SUI - weekly facts 2026-10-04
- timestamp: 2026-10-04 02:31 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SUI · timeframe: 1d, 1h · regime: - · review: 2026-11-03
  - daily range (last 90 days): median 5.2%, 90th percentile 10.9%
  - 1D regime (last 90 days): RANGE 27%, TRANSITION 23%, UNCLEAR 16%, WEAK_BEAR 12%, COMPRESSION 10%, EXPANSION 10%, WEAK_BULL 2%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 54M
  - strategies profitable on it in the research run (>= 5 trades): R4-CLUC@1.0 30m (30 trades, +0.20R); S6-OB-FVG-noSMC@1.0 15m (6 trades, +0.31R); S8-PDH-PDL-SWEEP@1.0 1h (16 trades, +0.45R); donchian_breakout-VEXIT-S4@1.0 4h (55 trades, +0.18R); donchian_breakout-VEXIT-VRVOL@1.0 1h (134 trades, +0.07R); donchian_breakout-VEXIT-VRVOL@1.0 30m (124 trades, +0.02R); donchian_breakout-VEXIT-VRVOL@1.0 4h (49 trades, +0.13R); donchian_breakout-VEXIT@1.0 1h (134 trades, +0.07R)
  - interpretation: (review)

### BTC - weekly facts 2026-10-11
- timestamp: 2026-10-11 00:29 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-11-10
  - daily range (last 90 days): median 2.4%, 90th percentile 4.5%
  - 1D regime (last 90 days): WEAK_BULL 28%, UNCLEAR 26%, TRANSITION 23%, COMPRESSION 13%, STRONG_BULL 4%, WEAK_BEAR 3%, RANGE 1%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 584M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (197 trades, +0.38R); P01-BREAKOUT-V2@1.0 15m (245 trades, +0.07R); P01-BREAKOUT-V2@1.0 1h (353 trades, +0.12R); P01-BREAKOUT-V2@1.0 30m (164 trades, +0.06R); P01-BREAKOUT-V3@1.0 4h (60 trades, +0.57R); P01-BREAKOUT-V4@1.0 4h (167 trades, +0.40R); P01-BREAKOUT-V5@1.0 1h (689 trades, +0.02R); P02-EMA-PULLBACK-V4@1.0 4h (57 trades, +0.15R)
  - interpretation: (review)

### ETH - weekly facts 2026-10-11
- timestamp: 2026-10-11 00:29 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-11-10
  - daily range (last 90 days): median 3.1%, 90th percentile 6.1%
  - 1D regime (last 90 days): WEAK_BULL 33%, UNCLEAR 24%, COMPRESSION 14%, STRONG_BULL 12%, TRANSITION 7%, RANGE 4%, EXPANSION 4%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 316M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (202 trades, +0.25R); P01-BREAKOUT-V2@1.0 30m (171 trades, +0.12R); P01-BREAKOUT-V3@1.0 4h (68 trades, +0.22R); P01-BREAKOUT-V4@1.0 4h (168 trades, +0.23R); P01-BREAKOUT-V5@1.0 1h (717 trades, +0.01R); P02-EMA-PULLBACK-V4@1.0 4h (46 trades, +0.24R); PB-B-APLUS@1.0 5m (13 trades, +0.10R); PB-B-SWEEP-LIMIT@1.0 5m (15 trades, +0.04R)
  - interpretation: (review)

### SOL - weekly facts 2026-10-11
- timestamp: 2026-10-11 00:29 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-11-10
  - daily range (last 90 days): median 3.6%, 90th percentile 7.4%
  - 1D regime (last 90 days): WEAK_BULL 28%, RANGE 19%, TRANSITION 19%, COMPRESSION 16%, WEAK_BEAR 10%, EXPANSION 4%, STRONG_BULL 3%, UNCLEAR 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 98M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (127 trades, +0.30R); P01-BREAKOUT-V2@1.0 1h (243 trades, +0.04R); P01-BREAKOUT-V2@1.0 30m (170 trades, +0.07R); P01-BREAKOUT-V3@1.0 4h (38 trades, +0.07R); P01-BREAKOUT-V4@1.0 4h (108 trades, +0.30R); P02-EMA-PULLBACK-V4@1.0 4h (31 trades, +0.01R); PB-A-PULLBACK-LDN@1.0 5m (6 trades, +0.07R); R4-BBRSI@1.0 1h (99 trades, +0.09R)
  - interpretation: (review)

### ZEC - weekly facts 2026-10-11
- timestamp: 2026-10-11 00:29 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-11-10
  - daily range (last 90 days): median 7.0%, 90th percentile 14.4%
  - 1D regime (last 90 days): STRONG_BULL 44%, COMPRESSION 23%, WEAK_BULL 21%, RANGE 6%, EXPANSION 3%, TRANSITION 2%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 64M
  - strategies profitable on it in the research run (>= 5 trades): P02-EMA-PULLBACK-V1@1.0 4h (47 trades, +0.09R); TRD-H4-PULLBACK-noT4@1.0 1h (494 trades, +0.04R); bb_squeeze_breakout@1.0 1h (80 trades, +0.20R); donchian_breakout-VEXIT-S4@1.0 4h (131 trades, +0.07R); donchian_breakout-VEXIT-S4@1.1 1h (296 trades, +0.00R); donchian_breakout-VEXIT-S4@1.1 4h (121 trades, +0.05R); donchian_breakout-VEXIT@1.0 1h (278 trades, +0.01R); donchian_breakout-VEXIT@1.0 4h (119 trades, +0.08R)
  - interpretation: (review)

### XRP - weekly facts 2026-10-11
- timestamp: 2026-10-11 00:29 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-11-10
  - daily range (last 90 days): median 3.5%, 90th percentile 9.9%
  - 1D regime (last 90 days): TRANSITION 44%, RANGE 21%, WEAK_BULL 11%, WEAK_BEAR 9%, COMPRESSION 8%, UNCLEAR 3%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 53M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (194 trades, +0.07R); P01-BREAKOUT-V2@1.0 15m (234 trades, +0.00R); P01-BREAKOUT-V3@1.0 4h (64 trades, +0.23R); P01-BREAKOUT-V4@1.0 4h (168 trades, +0.04R); P02-EMA-PULLBACK-V1@1.0 4h (63 trades, +0.01R); P02-EMA-PULLBACK-V4@1.0 4h (62 trades, +0.18R); PB-B-APLUS@1.0 5m (23 trades, +0.06R); PB-B-SWEEP-LIMIT@1.0 5m (29 trades, +0.12R)
  - interpretation: (review)

### SUI - weekly facts 2026-10-11
- timestamp: 2026-10-11 00:29 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SUI · timeframe: 1d, 1h · regime: - · review: 2026-11-10
  - daily range (last 90 days): median 5.7%, 90th percentile 11.0%
  - 1D regime (last 90 days): TRANSITION 28%, RANGE 20%, UNCLEAR 16%, WEAK_BEAR 11%, COMPRESSION 10%, EXPANSION 10%, WEAK_BULL 6%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 51M
  - strategies profitable on it in the research run (>= 5 trades): none
  - interpretation: (review)

### BTC - weekly facts 2026-10-18
- timestamp: 2026-10-18 00:38 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-11-17
  - daily range (last 90 days): median 2.4%, 90th percentile 4.5%
  - 1D regime (last 90 days): TRANSITION 30%, WEAK_BULL 28%, UNCLEAR 22%, COMPRESSION 13%, STRONG_BULL 4%, RANGE 1%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 568M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (197 trades, +0.38R); P01-BREAKOUT-V2@1.0 15m (245 trades, +0.07R); P01-BREAKOUT-V2@1.0 1h (353 trades, +0.12R); P01-BREAKOUT-V2@1.0 30m (164 trades, +0.06R); P01-BREAKOUT-V3@1.0 4h (60 trades, +0.57R); P01-BREAKOUT-V4@1.0 4h (167 trades, +0.40R); P01-BREAKOUT-V5@1.0 1h (690 trades, +0.02R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (75 trades, +0.28R)
  - interpretation: (review)

### ETH - weekly facts 2026-10-18
- timestamp: 2026-10-18 00:38 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-11-17
  - daily range (last 90 days): median 3.2%, 90th percentile 6.1%
  - 1D regime (last 90 days): WEAK_BULL 33%, UNCLEAR 17%, COMPRESSION 14%, TRANSITION 14%, STRONG_BULL 12%, RANGE 4%, EXPANSION 4%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 314M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (203 trades, +0.25R); P01-BREAKOUT-V2@1.0 30m (173 trades, +0.13R); P01-BREAKOUT-V3@1.0 4h (68 trades, +0.22R); P01-BREAKOUT-V4@1.0 4h (169 trades, +0.22R); P01-BREAKOUT-V5@1.0 1h (719 trades, +0.01R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (61 trades, +0.14R); P02-EMA-PULLBACK-V4-S6@1.0 4h (57 trades, +0.15R); P02-EMA-PULLBACK-V4@1.0 4h (46 trades, +0.24R)
  - interpretation: (review)

### SOL - weekly facts 2026-10-18
- timestamp: 2026-10-18 00:38 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-11-17
  - daily range (last 90 days): median 3.7%, 90th percentile 7.6%
  - 1D regime (last 90 days): WEAK_BULL 28%, TRANSITION 27%, COMPRESSION 16%, RANGE 13%, WEAK_BEAR 8%, EXPANSION 4%, STRONG_BULL 3%, UNCLEAR 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 106M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (127 trades, +0.30R); P01-BREAKOUT-V2@1.0 1h (243 trades, +0.04R); P01-BREAKOUT-V2@1.0 30m (170 trades, +0.07R); P01-BREAKOUT-V3@1.0 4h (38 trades, +0.07R); P01-BREAKOUT-V4@1.0 4h (108 trades, +0.30R); P02-EMA-PULLBACK-V4@1.0 4h (31 trades, +0.01R); P03-FIB-PULLBACK-V2@1.0 1h (265 trades, +0.00R); P03-FIB-PULLBACK-V5@1.0 1h (638 trades, +0.04R)
  - interpretation: (review)

### XRP - weekly facts 2026-10-18
- timestamp: 2026-10-18 00:38 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-11-17
  - daily range (last 90 days): median 3.7%, 90th percentile 9.9%
  - 1D regime (last 90 days): TRANSITION 52%, RANGE 16%, WEAK_BULL 11%, COMPRESSION 8%, WEAK_BEAR 7%, UNCLEAR 3%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 54M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (194 trades, +0.07R); P01-BREAKOUT-V2@1.0 15m (234 trades, +0.00R); P01-BREAKOUT-V3@1.0 4h (64 trades, +0.23R); P01-BREAKOUT-V4@1.0 4h (168 trades, +0.04R); P02-EMA-PULLBACK-V1@1.0 4h (63 trades, +0.01R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (50 trades, +0.07R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (76 trades, +0.38R); P02-EMA-PULLBACK-V4-S6@1.0 4h (69 trades, +0.29R)
  - interpretation: (review)

### ZEC - weekly facts 2026-10-18
- timestamp: 2026-10-18 00:38 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-11-17
  - daily range (last 90 days): median 7.2%, 90th percentile 15.1%
  - 1D regime (last 90 days): STRONG_BULL 44%, COMPRESSION 23%, WEAK_BULL 13%, TRANSITION 10%, RANGE 6%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 144M
  - strategies profitable on it in the research run (>= 5 trades): P02-EMA-PULLBACK-V1@1.0 4h (47 trades, +0.09R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (47 trades, +0.17R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (58 trades, +0.17R); P02-EMA-PULLBACK-V4-S6@1.0 4h (57 trades, +0.15R); P03-FIB-PULLBACK-V1@1.0 4h (47 trades, +0.15R); P03-FIB-PULLBACK-V3@1.0 4h (15 trades, +0.00R); P03-FIB-PULLBACK-V4@1.0 4h (46 trades, +0.15R); P04-MACD-SUPERTREND-V1@1.0 4h (47 trades, +0.17R)
  - interpretation: (review)

### SUI - weekly facts 2026-10-18
- timestamp: 2026-10-18 00:38 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SUI · timeframe: 1d, 1h · regime: - · review: 2026-11-17
  - daily range (last 90 days): median 6.3%, 90th percentile 11.1%
  - 1D regime (last 90 days): TRANSITION 36%, UNCLEAR 16%, RANGE 12%, WEAK_BEAR 11%, COMPRESSION 10%, EXPANSION 10%, WEAK_BULL 6%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP
  - 24h volume now: 32M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (71 trades, +0.17R); P01-BREAKOUT-V2@1.0 1h (121 trades, +0.13R); P01-BREAKOUT-V2@1.0 30m (146 trades, +0.09R); P01-BREAKOUT-V3@1.0 4h (20 trades, +0.29R); P01-BREAKOUT-V4@1.0 4h (58 trades, +0.20R); P01-BREAKOUT-V5@1.0 1h (257 trades, +0.10R); P01-BREAKOUT-V5@1.0 30m (338 trades, +0.02R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (20 trades, +0.01R)
  - interpretation: (review)

### BTC - weekly facts 2026-10-25
- timestamp: 2026-10-25 01:02 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-11-24
  - daily range (last 90 days): median 2.4%, 90th percentile 4.5%
  - 1D regime (last 90 days): TRANSITION 30%, WEAK_BULL 28%, UNCLEAR 18%, COMPRESSION 13%, RANGE 6%, STRONG_BULL 4%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 921M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (197 trades, +0.38R); P01-BREAKOUT-V2@1.0 15m (245 trades, +0.07R); P01-BREAKOUT-V2@1.0 1h (353 trades, +0.12R); P01-BREAKOUT-V2@1.0 30m (164 trades, +0.06R); P01-BREAKOUT-V3@1.0 4h (60 trades, +0.57R); P01-BREAKOUT-V4@1.0 4h (167 trades, +0.40R); P01-BREAKOUT-V5@1.0 1h (691 trades, +0.02R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (291 trades, +0.28R)
  - interpretation: (review)

### ETH - weekly facts 2026-10-25
- timestamp: 2026-10-25 01:02 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-11-24
  - daily range (last 90 days): median 3.2%, 90th percentile 6.1%
  - 1D regime (last 90 days): WEAK_BULL 33%, TRANSITION 22%, COMPRESSION 14%, STRONG_BULL 12%, UNCLEAR 9%, RANGE 4%, EXPANSION 4%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 461M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (203 trades, +0.25R); P01-BREAKOUT-V2@1.0 30m (173 trades, +0.13R); P01-BREAKOUT-V3@1.0 4h (68 trades, +0.22R); P01-BREAKOUT-V4@1.0 4h (169 trades, +0.22R); P01-BREAKOUT-V5@1.0 1h (719 trades, +0.01R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (295 trades, +0.17R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (61 trades, +0.14R); P02-EMA-PULLBACK-V4-S6@1.0 4h (57 trades, +0.15R)
  - interpretation: (review)

### SOL - weekly facts 2026-10-25
- timestamp: 2026-10-25 01:02 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-11-24
  - daily range (last 90 days): median 3.8%, 90th percentile 7.6%
  - 1D regime (last 90 days): TRANSITION 34%, WEAK_BULL 28%, COMPRESSION 14%, RANGE 10%, WEAK_BEAR 4%, EXPANSION 4%, STRONG_BULL 3%, UNCLEAR 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 173M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (127 trades, +0.30R); P01-BREAKOUT-V2@1.0 1h (244 trades, +0.03R); P01-BREAKOUT-V2@1.0 30m (171 trades, +0.06R); P01-BREAKOUT-V3@1.0 4h (38 trades, +0.07R); P01-BREAKOUT-V4@1.0 4h (108 trades, +0.30R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (198 trades, +0.08R); P02-EMA-PULLBACK-V4@1.0 4h (31 trades, +0.01R); P03-FIB-PULLBACK-V2@1.0 1h (265 trades, +0.00R)
  - interpretation: (review)

### XRP - weekly facts 2026-10-25
- timestamp: 2026-10-25 01:02 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-11-24
  - daily range (last 90 days): median 4.0%, 90th percentile 9.9%
  - 1D regime (last 90 days): TRANSITION 53%, RANGE 16%, WEAK_BULL 11%, UNCLEAR 7%, WEAK_BEAR 6%, COMPRESSION 4%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 96M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (194 trades, +0.07R); P01-BREAKOUT-V3@1.0 4h (64 trades, +0.23R); P01-BREAKOUT-V4@1.0 4h (168 trades, +0.04R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (51 trades, +0.05R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (77 trades, +0.36R); P02-EMA-PULLBACK-V4-S6@1.0 4h (70 trades, +0.27R); P02-EMA-PULLBACK-V4@1.0 4h (63 trades, +0.17R); P03-FIB-PULLBACK-V1@1.0 4h (41 trades, +0.59R)
  - interpretation: (review)

### ZEC - weekly facts 2026-10-25
- timestamp: 2026-10-25 01:02 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-11-24
  - daily range (last 90 days): median 7.6%, 90th percentile 15.1%
  - 1D regime (last 90 days): STRONG_BULL 44%, COMPRESSION 22%, TRANSITION 13%, WEAK_BULL 9%, UNCLEAR 4%, RANGE 3%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 144M
  - strategies profitable on it in the research run (>= 5 trades): P02-EMA-PULLBACK-V1@1.0 4h (47 trades, +0.09R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (251 trades, +0.07R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (47 trades, +0.17R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (58 trades, +0.17R); P02-EMA-PULLBACK-V4-S6@1.0 4h (57 trades, +0.15R); P03-FIB-PULLBACK-V1@1.0 4h (47 trades, +0.15R); P03-FIB-PULLBACK-V3@1.0 4h (15 trades, +0.00R); P03-FIB-PULLBACK-V4@1.0 4h (46 trades, +0.15R)
  - interpretation: (review)

### BTC - weekly facts 2026-11-01
- timestamp: 2026-11-01 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-12-01
  - daily range (last 90 days): median 2.4%, 90th percentile 4.5%
  - 1D regime (last 90 days): TRANSITION 30%, WEAK_BULL 28%, COMPRESSION 13%, RANGE 12%, UNCLEAR 11%, STRONG_BULL 4%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 481M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (198 trades, +0.37R); P01-BREAKOUT-V2-FDISP@1.0 15m (177 trades, +0.07R); P01-BREAKOUT-V2-FDISP@1.0 1h (256 trades, +0.25R); P01-BREAKOUT-V2-FDISP@1.0 30m (121 trades, +0.19R); P01-BREAKOUT-V2@1.0 15m (248 trades, +0.07R); P01-BREAKOUT-V2@1.0 1h (355 trades, +0.11R); P01-BREAKOUT-V2@1.0 30m (165 trades, +0.07R); P01-BREAKOUT-V3@1.0 4h (60 trades, +0.57R)
  - interpretation: (review)

### ETH - weekly facts 2026-11-01
- timestamp: 2026-11-01 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-12-01
  - daily range (last 90 days): median 3.1%, 90th percentile 6.1%
  - 1D regime (last 90 days): WEAK_BULL 33%, TRANSITION 30%, COMPRESSION 14%, STRONG_BULL 12%, RANGE 4%, EXPANSION 4%, UNCLEAR 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 133M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (203 trades, +0.25R); P01-BREAKOUT-V2-FDISP@1.0 30m (127 trades, +0.10R); P01-BREAKOUT-V2@1.0 30m (174 trades, +0.12R); P01-BREAKOUT-V3@1.0 4h (68 trades, +0.22R); P01-BREAKOUT-V4@1.0 4h (169 trades, +0.22R); P01-BREAKOUT-V5@1.0 1h (720 trades, +0.01R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (295 trades, +0.17R); P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 4h (53 trades, +0.27R)
  - interpretation: (review)

### SOL - weekly facts 2026-11-01
- timestamp: 2026-11-01 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-12-01
  - daily range (last 90 days): median 3.9%, 90th percentile 7.6%
  - 1D regime (last 90 days): TRANSITION 42%, WEAK_BULL 28%, COMPRESSION 10%, RANGE 7%, WEAK_BEAR 4%, EXPANSION 4%, STRONG_BULL 3%, UNCLEAR 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 70M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (127 trades, +0.30R); P01-BREAKOUT-V2-FDISP@1.0 15m (178 trades, +0.04R); P01-BREAKOUT-V2-FDISP@1.0 1h (176 trades, +0.09R); P01-BREAKOUT-V2-FDISP@1.0 30m (135 trades, +0.06R); P01-BREAKOUT-V2@1.0 1h (245 trades, +0.03R); P01-BREAKOUT-V2@1.0 30m (174 trades, +0.06R); P01-BREAKOUT-V3@1.0 4h (38 trades, +0.07R); P01-BREAKOUT-V4@1.0 4h (108 trades, +0.30R)
  - interpretation: (review)

### XRP - weekly facts 2026-11-01
- timestamp: 2026-11-01 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-12-01
  - daily range (last 90 days): median 4.1%, 90th percentile 9.9%
  - 1D regime (last 90 days): TRANSITION 53%, WEAK_BEAR 13%, RANGE 12%, WEAK_BULL 11%, UNCLEAR 7%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 28M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (194 trades, +0.07R); P01-BREAKOUT-V2-FDISP@1.0 15m (168 trades, +0.05R); P01-BREAKOUT-V2-FDISP@1.0 1h (248 trades, +0.05R); P01-BREAKOUT-V2-FDISP@1.0 30m (119 trades, +0.02R); P01-BREAKOUT-V3@1.0 4h (64 trades, +0.23R); P01-BREAKOUT-V4@1.0 4h (168 trades, +0.04R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (51 trades, +0.05R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (77 trades, +0.36R)
  - interpretation: (review)

### ZEC - weekly facts 2026-11-01
- timestamp: 2026-11-01 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-12-01
  - daily range (last 90 days): median 7.8%, 90th percentile 15.6%
  - 1D regime (last 90 days): STRONG_BULL 44%, COMPRESSION 18%, WEAK_BULL 13%, TRANSITION 13%, UNCLEAR 4%, EXPANSION 3%, HIGH_VOL_RANGE 2%, RANGE 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 80M
  - strategies profitable on it in the research run (>= 5 trades): P02-EMA-PULLBACK-V1@1.0 4h (47 trades, +0.09R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (252 trades, +0.07R); P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 4h (60 trades, +0.14R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (48 trades, +0.14R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (59 trades, +0.15R); P02-EMA-PULLBACK-V4-S6@1.0 4h (58 trades, +0.13R); P03-FIB-PULLBACK-V1@1.0 4h (47 trades, +0.15R); P03-FIB-PULLBACK-V3@1.0 4h (15 trades, +0.00R)
  - interpretation: (review)

### BTC - weekly facts 2026-11-08
- timestamp: 2026-11-08 00:00 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-12-08
  - daily range (last 90 days): median 2.4%, 90th percentile 5.3%
  - 1D regime (last 90 days): TRANSITION 30%, WEAK_BULL 28%, RANGE 13%, UNCLEAR 13%, COMPRESSION 10%, STRONG_BULL 4%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 396M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (199 trades, +0.36R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (22 trades, +0.03R); P01-BREAKOUT-V2-FDISP@1.0 15m (177 trades, +0.07R); P01-BREAKOUT-V2-FDISP@1.0 1h (256 trades, +0.25R); P01-BREAKOUT-V2-FDISP@1.0 30m (122 trades, +0.19R); P01-BREAKOUT-V2@1.0 15m (251 trades, +0.06R); P01-BREAKOUT-V2@1.0 1h (355 trades, +0.11R); P01-BREAKOUT-V2@1.0 30m (165 trades, +0.07R)
  - interpretation: (review)

### ETH - weekly facts 2026-11-08
- timestamp: 2026-11-08 00:00 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-12-08
  - daily range (last 90 days): median 3.2%, 90th percentile 6.4%
  - 1D regime (last 90 days): TRANSITION 36%, WEAK_BULL 33%, STRONG_BULL 12%, COMPRESSION 10%, EXPANSION 4%, UNCLEAR 3%, RANGE 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 147M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (203 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (21 trades, +0.28R); P01-BREAKOUT-V2-FDISP@1.0 30m (127 trades, +0.10R); P01-BREAKOUT-V2@1.0 30m (174 trades, +0.12R); P01-BREAKOUT-V3@1.0 4h (68 trades, +0.22R); P01-BREAKOUT-V4-S1@1.0 4h (226 trades, +0.22R); P01-BREAKOUT-V4@1.0 4h (169 trades, +0.22R); P01-BREAKOUT-V5-FDISP@1.0 1h (542 trades, +0.01R)
  - interpretation: (review)

### SOL - weekly facts 2026-11-08
- timestamp: 2026-11-08 00:00 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-12-08
  - daily range (last 90 days): median 4.0%, 90th percentile 7.9%
  - 1D regime (last 90 days): TRANSITION 50%, WEAK_BULL 28%, COMPRESSION 10%, EXPANSION 4%, RANGE 3%, STRONG_BULL 3%, UNCLEAR 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 53M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (127 trades, +0.30R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (39 trades, +0.17R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (19 trades, +0.68R); P01-BREAKOUT-V2-FDISP@1.0 15m (181 trades, +0.02R); P01-BREAKOUT-V2-FDISP@1.0 1h (176 trades, +0.09R); P01-BREAKOUT-V2-FDISP@1.0 30m (136 trades, +0.05R); P01-BREAKOUT-V2@1.0 1h (247 trades, +0.02R); P01-BREAKOUT-V2@1.0 30m (176 trades, +0.05R)
  - interpretation: (review)

### XRP - weekly facts 2026-11-08
- timestamp: 2026-11-08 00:00 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-12-08
  - daily range (last 90 days): median 4.3%, 90th percentile 10.2%
  - 1D regime (last 90 days): TRANSITION 53%, WEAK_BEAR 21%, WEAK_BULL 11%, UNCLEAR 7%, RANGE 4%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 75M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (194 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (21 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (19 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (16 trades, +0.59R); P01-BREAKOUT-V2-FDISP@1.0 15m (169 trades, +0.04R); P01-BREAKOUT-V2-FDISP@1.0 1h (248 trades, +0.05R); P01-BREAKOUT-V2-FDISP@1.0 30m (119 trades, +0.02R); P01-BREAKOUT-V3@1.0 4h (64 trades, +0.23R)
  - interpretation: (review)

### ZEC - weekly facts 2026-11-08
- timestamp: 2026-11-08 00:00 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-12-08
  - daily range (last 90 days): median 8.7%, 90th percentile 15.6%
  - 1D regime (last 90 days): STRONG_BULL 44%, WEAK_BULL 20%, TRANSITION 13%, COMPRESSION 11%, UNCLEAR 4%, EXPANSION 3%, HIGH_VOL_RANGE 2%, RANGE 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 133M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V4-S1@1.0 4h (217 trades, +0.04R); P02-EMA-PULLBACK-V1@1.0 4h (49 trades, +0.06R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (254 trades, +0.06R); P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6@1.0 4h (74 trades, +0.13R); P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 4h (61 trades, +0.12R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (49 trades, +0.12R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (60 trades, +0.13R); P02-EMA-PULLBACK-V4-S6@1.0 4h (59 trades, +0.11R)
  - interpretation: (review)

### BTC - weekly facts 2026-11-15
- timestamp: 2026-11-15 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-12-15
  - daily range (last 90 days): median 2.5%, 90th percentile 5.9%
  - 1D regime (last 90 days): TRANSITION 32%, WEAK_BULL 28%, UNCLEAR 18%, RANGE 14%, STRONG_BULL 4%, COMPRESSION 2%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 2,171M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (199 trades, +0.36R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (22 trades, +0.03R); P01-BREAKOUT-V2-FDISP@1.0 15m (179 trades, +0.07R); P01-BREAKOUT-V2-FDISP@1.0 1h (259 trades, +0.26R); P01-BREAKOUT-V2-FDISP@1.0 30m (125 trades, +0.22R); P01-BREAKOUT-V2@1.0 15m (253 trades, +0.05R); P01-BREAKOUT-V2@1.0 1h (356 trades, +0.11R); P01-BREAKOUT-V2@1.0 30m (168 trades, +0.05R)
  - interpretation: (review)

### ETH - weekly facts 2026-11-15
- timestamp: 2026-11-15 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-12-15
  - daily range (last 90 days): median 3.6%, 90th percentile 6.8%
  - 1D regime (last 90 days): TRANSITION 40%, WEAK_BULL 33%, STRONG_BULL 12%, UNCLEAR 7%, EXPANSION 4%, COMPRESSION 2%, RANGE 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 881M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (203 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (21 trades, +0.28R); P01-BREAKOUT-V2-FDISP@1.0 30m (127 trades, +0.10R); P01-BREAKOUT-V2@1.0 30m (174 trades, +0.12R); P01-BREAKOUT-V3@1.0 4h (68 trades, +0.22R); P01-BREAKOUT-V4-S1@1.0 4h (227 trades, +0.22R); P01-BREAKOUT-V4@1.0 4h (169 trades, +0.22R); P01-BREAKOUT-V5-FDISP@1.0 1h (545 trades, +0.01R)
  - interpretation: (review)

### SOL - weekly facts 2026-11-15
- timestamp: 2026-11-15 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-12-15
  - daily range (last 90 days): median 4.3%, 90th percentile 8.1%
  - 1D regime (last 90 days): TRANSITION 51%, WEAK_BULL 28%, WEAK_BEAR 6%, EXPANSION 4%, RANGE 3%, STRONG_BULL 3%, COMPRESSION 2%, UNCLEAR 1%, STRONG_BEAR 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 344M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (127 trades, +0.30R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (40 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (19 trades, +0.68R); P01-BREAKOUT-V2-FDISP@1.0 15m (186 trades, +0.03R); P01-BREAKOUT-V2-FDISP@1.0 1h (177 trades, +0.09R); P01-BREAKOUT-V2-FDISP@1.0 30m (137 trades, +0.04R); P01-BREAKOUT-V2@1.0 1h (247 trades, +0.02R); P01-BREAKOUT-V2@1.0 30m (177 trades, +0.04R)
  - interpretation: (review)

### XRP - weekly facts 2026-11-15
- timestamp: 2026-11-15 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-12-15
  - daily range (last 90 days): median 4.7%, 90th percentile 10.6%
  - 1D regime (last 90 days): TRANSITION 53%, WEAK_BEAR 26%, WEAK_BULL 11%, EXPANSION 3%, UNCLEAR 3%, STRONG_BEAR 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 225M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (194 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (23 trades, +0.06R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (19 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (16 trades, +0.59R); P01-BREAKOUT-V2-FDISP@1.0 15m (174 trades, +0.02R); P01-BREAKOUT-V2-FDISP@1.0 1h (250 trades, +0.04R); P01-BREAKOUT-V2-FDISP@1.0 30m (120 trades, +0.01R); P01-BREAKOUT-V3@1.0 4h (64 trades, +0.23R)
  - interpretation: (review)

### ZEC - weekly facts 2026-11-15
- timestamp: 2026-11-15 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-12-15
  - daily range (last 90 days): median 9.0%, 90th percentile 16.1%
  - 1D regime (last 90 days): STRONG_BULL 44%, WEAK_BULL 20%, TRANSITION 13%, RANGE 9%, UNCLEAR 4%, COMPRESSION 3%, EXPANSION 3%, HIGH_VOL_RANGE 2%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 192M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V4-S1@1.0 4h (217 trades, +0.04R); P02-EMA-PULLBACK-V1@1.0 4h (49 trades, +0.06R); P02-EMA-PULLBACK-V4-S2@1.0 4h (170 trades, +0.12R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (255 trades, +0.06R); P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6@1.0 4h (74 trades, +0.13R); P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 4h (61 trades, +0.12R); P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h (49 trades, +0.12R); P02-EMA-PULLBACK-V4-S6-S6@1.0 4h (60 trades, +0.13R)
  - interpretation: (review)

### BTC - weekly facts 2026-11-22
- timestamp: 2026-11-22 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-12-22
  - daily range (last 90 days): median 2.6%, 90th percentile 5.9%
  - 1D regime (last 90 days): TRANSITION 30%, WEAK_BULL 28%, UNCLEAR 17%, RANGE 13%, STRONG_BULL 4%, WEAK_BEAR 3%, STRONG_BEAR 2%, EXPANSION 2%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 2,814M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (201 trades, +0.39R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (22 trades, +0.03R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (171 trades, +0.31R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (236 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (120 trades, +0.28R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (353 trades, +0.17R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (185 trades, +0.14R); P01-BREAKOUT-V2-FDISP@1.0 15m (184 trades, +0.10R)
  - interpretation: (review)

### ETH - weekly facts 2026-11-22
- timestamp: 2026-11-22 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-12-22
  - daily range (last 90 days): median 3.6%, 90th percentile 7.3%
  - 1D regime (last 90 days): TRANSITION 40%, WEAK_BULL 34%, STRONG_BULL 11%, UNCLEAR 6%, WEAK_BEAR 6%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 1,007M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (205 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (21 trades, +0.28R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (257 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (118 trades, +0.22R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (190 trades, +0.05R); P01-BREAKOUT-V2-FDISP@1.0 30m (131 trades, +0.12R); P01-BREAKOUT-V2-FRETEST@1.0 15m (266 trades, +0.01R); P01-BREAKOUT-V2-FRETEST@1.0 1h (323 trades, +0.04R)
  - interpretation: (review)

### SOL - weekly facts 2026-11-22
- timestamp: 2026-11-22 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-12-22
  - daily range (last 90 days): median 4.4%, 90th percentile 8.1%
  - 1D regime (last 90 days): TRANSITION 50%, WEAK_BULL 28%, STRONG_BEAR 9%, WEAK_BEAR 6%, EXPANSION 4%, STRONG_BULL 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 272M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (129 trades, +0.31R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (40 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (19 trades, +0.68R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (173 trades, +0.10R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (161 trades, +0.19R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (121 trades, +0.22R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (227 trades, +0.12R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (189 trades, +0.13R)
  - interpretation: (review)

### XRP - weekly facts 2026-11-22
- timestamp: 2026-11-22 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-12-22
  - daily range (last 90 days): median 4.7%, 90th percentile 8.9%
  - 1D regime (last 90 days): TRANSITION 51%, WEAK_BEAR 23%, WEAK_BULL 11%, STRONG_BEAR 11%, UNCLEAR 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 136M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (196 trades, +0.08R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (24 trades, +0.16R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (19 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (17 trades, +0.70R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (165 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (226 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (119 trades, +0.15R); P01-BREAKOUT-V2-FDISP-S1@1.0 15m (246 trades, +0.03R)
  - interpretation: (review)

### ZEC - weekly facts 2026-11-22
- timestamp: 2026-11-22 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-12-22
  - daily range (last 90 days): median 9.0%, 90th percentile 16.1%
  - 1D regime (last 90 days): STRONG_BULL 44%, WEAK_BULL 17%, TRANSITION 16%, UNCLEAR 10%, RANGE 9%, EXPANSION 2%, HIGH_VOL_RANGE 2%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 231M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (212 trades, +0.03R); P01-BREAKOUT-V2-FRETEST@1.0 15m (342 trades, +0.04R); P01-BREAKOUT-V2-FRETEST@1.0 30m (215 trades, +0.04R); P01-BREAKOUT-V4-S1@1.0 4h (218 trades, +0.05R); P02-EMA-PULLBACK-V1@1.0 4h (49 trades, +0.06R); P02-EMA-PULLBACK-V4-S2@1.0 4h (171 trades, +0.12R); P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h (256 trades, +0.06R); P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6@1.0 4h (74 trades, +0.13R)
  - interpretation: (review)

### SUI - weekly facts 2026-11-22
- timestamp: 2026-11-22 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SUI · timeframe: 1d, 1h · regime: - · review: 2026-12-22
  - daily range (last 90 days): median 6.6%, 90th percentile 11.9%
  - 1D regime (last 90 days): WEAK_BEAR 34%, TRANSITION 33%, UNCLEAR 12%, EXPANSION 10%, WEAK_BULL 6%, STRONG_BEAR 3%, RANGE 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 34M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (72 trades, +0.17R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (7 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (20 trades, +0.41R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (170 trades, +0.10R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (65 trades, +0.09R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (102 trades, +0.20R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (107 trades, +0.32R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (155 trades, +0.24R)
  - interpretation: (review)

### BTC - weekly facts 2026-11-29
- timestamp: 2026-11-29 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2026-12-29
  - daily range (last 90 days): median 2.7%, 90th percentile 6.3%
  - 1D regime (last 90 days): TRANSITION 30%, WEAK_BULL 20%, UNCLEAR 17%, RANGE 13%, STRONG_BEAR 8%, STRONG_BULL 4%, WEAK_BEAR 4%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 563M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (202 trades, +0.38R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (22 trades, +0.03R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (172 trades, +0.30R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (236 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (120 trades, +0.28R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (354 trades, +0.18R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (185 trades, +0.14R); P01-BREAKOUT-V2-FDISP@1.0 15m (185 trades, +0.09R)
  - interpretation: (review)

### ETH - weekly facts 2026-11-29
- timestamp: 2026-11-29 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2026-12-29
  - daily range (last 90 days): median 3.6%, 90th percentile 7.4%
  - 1D regime (last 90 days): TRANSITION 40%, WEAK_BULL 28%, STRONG_BULL 11%, WEAK_BEAR 10%, UNCLEAR 6%, EXPANSION 3%, STRONG_BEAR 2%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 304M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (206 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (22 trades, +0.22R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (257 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (119 trades, +0.21R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (191 trades, +0.04R); P01-BREAKOUT-V2-FDISP@1.0 30m (132 trades, +0.11R); P01-BREAKOUT-V2-FRETEST@1.0 15m (267 trades, +0.00R); P01-BREAKOUT-V2-FRETEST@1.0 1h (323 trades, +0.04R)
  - interpretation: (review)

### SOL - weekly facts 2026-11-29
- timestamp: 2026-11-29 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2026-12-29
  - daily range (last 90 days): median 4.3%, 90th percentile 8.1%
  - 1D regime (last 90 days): TRANSITION 48%, WEAK_BULL 27%, STRONG_BEAR 16%, WEAK_BEAR 7%, STRONG_BULL 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 87M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (129 trades, +0.31R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (40 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (19 trades, +0.68R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (173 trades, +0.10R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (161 trades, +0.19R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (121 trades, +0.22R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (227 trades, +0.12R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (189 trades, +0.13R)
  - interpretation: (review)

### XRP - weekly facts 2026-11-29
- timestamp: 2026-11-29 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2026-12-29
  - daily range (last 90 days): median 4.6%, 90th percentile 8.9%
  - 1D regime (last 90 days): TRANSITION 47%, WEAK_BEAR 26%, STRONG_BEAR 16%, WEAK_BULL 9%, UNCLEAR 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 43M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (196 trades, +0.08R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (24 trades, +0.16R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (19 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (17 trades, +0.70R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (165 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (226 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (119 trades, +0.15R); P01-BREAKOUT-V2-FDISP-S1@1.0 15m (246 trades, +0.03R)
  - interpretation: (review)

### ZEC - weekly facts 2026-11-29
- timestamp: 2026-11-29 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2026-12-29
  - daily range (last 90 days): median 9.3%, 90th percentile 16.6%
  - 1D regime (last 90 days): STRONG_BULL 38%, TRANSITION 18%, WEAK_BULL 17%, UNCLEAR 10%, RANGE 9%, WEAK_BEAR 6%, HIGH_VOL_RANGE 2%, EXPANSION 1%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 71M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (212 trades, +0.02R); P01-BREAKOUT-V2-FRETEST@1.0 15m (342 trades, +0.04R); P01-BREAKOUT-V2-FRETEST@1.0 30m (217 trades, +0.03R); P01-BREAKOUT-V4-S1@1.0 4h (220 trades, +0.04R); P01-BREAKOUT-V5-FRETEST@1.0 15m (696 trades, +0.07R); P01-BREAKOUT-V5-FRETEST@1.0 1h (503 trades, +0.06R); P01-BREAKOUT-V5-FRETEST@1.0 30m (438 trades, +0.06R); P02-EMA-PULLBACK-V1@1.0 4h (49 trades, +0.06R)
  - interpretation: (review)

### BTC - weekly facts 2026-12-06
- timestamp: 2026-12-06 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2027-01-05
  - daily range (last 90 days): median 2.8%, 90th percentile 6.8%
  - 1D regime (last 90 days): TRANSITION 28%, UNCLEAR 17%, WEAK_BULL 14%, RANGE 13%, WEAK_BEAR 11%, STRONG_BEAR 8%, STRONG_BULL 4%, EXPANSION 4%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 5,587M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (203 trades, +0.39R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (22 trades, +0.03R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (175 trades, +0.33R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (237 trades, +0.26R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (122 trades, +0.29R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (356 trades, +0.18R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (187 trades, +0.15R); P01-BREAKOUT-V2-FDISP@1.0 15m (190 trades, +0.13R)
  - interpretation: (review)

### ETH - weekly facts 2026-12-06
- timestamp: 2026-12-06 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2027-01-05
  - daily range (last 90 days): median 3.8%, 90th percentile 8.8%
  - 1D regime (last 90 days): TRANSITION 40%, WEAK_BULL 20%, WEAK_BEAR 13%, STRONG_BULL 11%, STRONG_BEAR 7%, UNCLEAR 6%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 2,537M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (206 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (22 trades, +0.22R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (257 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (119 trades, +0.21R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (192 trades, +0.05R); P01-BREAKOUT-V2-FDISP@1.0 30m (132 trades, +0.11R); P01-BREAKOUT-V2-FRETEST@1.0 15m (268 trades, +0.01R); P01-BREAKOUT-V2-FRETEST@1.0 1h (323 trades, +0.04R)
  - interpretation: (review)

### SOL - weekly facts 2026-12-06
- timestamp: 2026-12-06 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2027-01-05
  - daily range (last 90 days): median 4.4%, 90th percentile 8.9%
  - 1D regime (last 90 days): TRANSITION 50%, WEAK_BULL 19%, STRONG_BEAR 16%, WEAK_BEAR 12%, STRONG_BULL 3%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 568M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (129 trades, +0.31R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (40 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (19 trades, +0.68R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (174 trades, +0.09R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (161 trades, +0.19R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (122 trades, +0.24R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (227 trades, +0.12R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (190 trades, +0.14R)
  - interpretation: (review)

### BNB - weekly facts 2026-12-06
- timestamp: 2026-12-06 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BNB · timeframe: 1d, 1h · regime: - · review: 2027-01-05
  - daily range (last 90 days): median 3.1%, 90th percentile 6.0%
  - 1D regime (last 90 days): STRONG_BULL 29%, UNCLEAR 20%, TRANSITION 20%, WEAK_BEAR 10%, WEAK_BULL 9%, EXPANSION 7%, STRONG_BEAR 6%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 227M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (176 trades, +0.16R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (15 trades, +0.15R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (238 trades, +0.02R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (147 trades, +0.01R); P01-BREAKOUT-V2-FRETEST@1.0 1h (313 trades, +0.07R); P01-BREAKOUT-V3@1.0 4h (57 trades, +0.18R); P01-BREAKOUT-V4-S1@1.0 4h (226 trades, +0.19R); P01-BREAKOUT-V4@1.0 4h (147 trades, +0.18R)
  - interpretation: (review)

### XRP - weekly facts 2026-12-06
- timestamp: 2026-12-06 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2027-01-05
  - daily range (last 90 days): median 4.6%, 90th percentile 9.8%
  - 1D regime (last 90 days): TRANSITION 44%, WEAK_BEAR 32%, STRONG_BEAR 16%, WEAK_BULL 4%, UNCLEAR 3%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 293M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (197 trades, +0.09R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (24 trades, +0.16R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (19 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (17 trades, +0.70R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (165 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (226 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (119 trades, +0.15R); P01-BREAKOUT-V2-FDISP-S1@1.0 15m (247 trades, +0.02R)
  - interpretation: (review)

### ZEC - weekly facts 2026-12-06
- timestamp: 2026-12-06 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2027-01-05
  - daily range (last 90 days): median 9.5%, 90th percentile 16.6%
  - 1D regime (last 90 days): STRONG_BULL 31%, TRANSITION 20%, WEAK_BULL 17%, UNCLEAR 11%, WEAK_BEAR 10%, RANGE 9%, HIGH_VOL_RANGE 2%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 326M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (212 trades, +0.02R); P01-BREAKOUT-V2-FRETEST@1.0 15m (342 trades, +0.04R); P01-BREAKOUT-V2-FRETEST@1.0 30m (217 trades, +0.03R); P01-BREAKOUT-V4-S1@1.0 4h (220 trades, +0.04R); P01-BREAKOUT-V5-FDISP-FRETEST@1.0 15m (449 trades, +0.05R); P01-BREAKOUT-V5-FDISP-FRETEST@1.0 30m (293 trades, +0.02R); P01-BREAKOUT-V5-FRETEST@1.0 15m (694 trades, +0.06R); P01-BREAKOUT-V5-FRETEST@1.0 1h (504 trades, +0.06R)
  - interpretation: (review)

### SUI - weekly facts 2026-12-06
- timestamp: 2026-12-06 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SUI · timeframe: 1d, 1h · regime: - · review: 2027-01-05
  - daily range (last 90 days): median 6.6%, 90th percentile 12.5%
  - 1D regime (last 90 days): WEAK_BEAR 43%, TRANSITION 18%, UNCLEAR 12%, EXPANSION 10%, STRONG_BEAR 10%, WEAK_BULL 6%, RANGE 1%
  - moves with (1h correlation >= 0.7): BNB+BTC+ETH+SOL+SUI+XRP+ZEC
  - 24h volume now: 54M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (73 trades, +0.20R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (7 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (20 trades, +0.41R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (171 trades, +0.10R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (65 trades, +0.09R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (103 trades, +0.20R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (108 trades, +0.32R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (156 trades, +0.24R)
  - interpretation: (review)

### BTC - weekly facts 2026-12-13
- timestamp: 2026-12-13 00:12 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2027-01-12
  - daily range (last 90 days): median 3.2%, 90th percentile 7.6%
  - 1D regime (last 90 days): TRANSITION 22%, UNCLEAR 17%, RANGE 13%, STRONG_BEAR 13%, WEAK_BULL 12%, WEAK_BEAR 12%, EXPANSION 6%, STRONG_BULL 4%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 749M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (204 trades, +0.38R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (22 trades, +0.03R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (176 trades, +0.33R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (238 trades, +0.26R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (122 trades, +0.29R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (357 trades, +0.18R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (187 trades, +0.15R); P01-BREAKOUT-V2-FDISP@1.0 15m (191 trades, +0.12R)
  - interpretation: (review)

### ETH - weekly facts 2026-12-13
- timestamp: 2026-12-13 00:12 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2027-01-12
  - daily range (last 90 days): median 4.2%, 90th percentile 9.2%
  - 1D regime (last 90 days): TRANSITION 40%, STRONG_BEAR 14%, WEAK_BEAR 13%, WEAK_BULL 12%, STRONG_BULL 11%, UNCLEAR 6%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 197M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (207 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (22 trades, +0.22R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (258 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (120 trades, +0.20R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (193 trades, +0.05R); P01-BREAKOUT-V2-FDISP@1.0 30m (133 trades, +0.10R); P01-BREAKOUT-V2-FRETEST@1.0 15m (269 trades, +0.02R); P01-BREAKOUT-V2-FRETEST@1.0 1h (324 trades, +0.04R)
  - interpretation: (review)

### SOL - weekly facts 2026-12-13
- timestamp: 2026-12-13 00:12 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2027-01-12
  - daily range (last 90 days): median 4.6%, 90th percentile 9.1%
  - 1D regime (last 90 days): TRANSITION 48%, WEAK_BEAR 18%, STRONG_BEAR 17%, WEAK_BULL 14%, STRONG_BULL 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 133M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (130 trades, +0.32R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (40 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (19 trades, +0.68R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (175 trades, +0.08R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (161 trades, +0.19R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (122 trades, +0.24R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (227 trades, +0.12R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (190 trades, +0.14R)
  - interpretation: (review)

### XRP - weekly facts 2026-12-13
- timestamp: 2026-12-13 00:12 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2027-01-12
  - daily range (last 90 days): median 4.6%, 90th percentile 9.8%
  - 1D regime (last 90 days): TRANSITION 37%, WEAK_BEAR 33%, STRONG_BEAR 22%, WEAK_BULL 4%, UNCLEAR 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 56M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1@1.0 4h (198 trades, +0.09R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (24 trades, +0.16R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (19 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (17 trades, +0.70R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (165 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (226 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (119 trades, +0.15R); P01-BREAKOUT-V2-FDISP-S1@1.0 15m (247 trades, +0.02R)
  - interpretation: (review)

### ZEC - weekly facts 2026-12-13
- timestamp: 2026-12-13 00:12 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2027-01-12
  - daily range (last 90 days): median 9.5%, 90th percentile 16.4%
  - 1D regime (last 90 days): STRONG_BULL 23%, TRANSITION 20%, UNCLEAR 19%, WEAK_BULL 17%, WEAK_BEAR 10%, RANGE 9%, HIGH_VOL_RANGE 2%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP+ZEC
  - 24h volume now: 72M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (213 trades, +0.02R); P01-BREAKOUT-V2-FRETEST@1.0 15m (343 trades, +0.04R); P01-BREAKOUT-V2-FRETEST@1.0 30m (217 trades, +0.03R); P01-BREAKOUT-V4-S1@1.0 4h (220 trades, +0.04R); P01-BREAKOUT-V5-FDISP-FRETEST@1.0 15m (450 trades, +0.04R); P01-BREAKOUT-V5-FDISP-FRETEST@1.0 30m (294 trades, +0.02R); P01-BREAKOUT-V5-FRETEST@1.0 15m (693 trades, +0.06R); P01-BREAKOUT-V5-FRETEST@1.0 1h (505 trades, +0.05R)
  - interpretation: (review)

### BTC - weekly facts 2026-12-20
- timestamp: 2026-12-20 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2027-01-19
  - daily range (last 90 days): median 3.3%, 90th percentile 7.6%
  - 1D regime (last 90 days): STRONG_BEAR 20%, UNCLEAR 17%, TRANSITION 14%, RANGE 13%, WEAK_BEAR 13%, WEAK_BULL 12%, EXPANSION 6%, STRONG_BULL 4%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 790M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1-FRETEST@1.0 4h (184 trades, +0.46R); P01-BREAKOUT-V1@1.0 4h (205 trades, +0.38R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (22 trades, +0.03R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (176 trades, +0.33R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (238 trades, +0.26R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (122 trades, +0.29R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (357 trades, +0.18R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (187 trades, +0.15R)
  - interpretation: (review)

### ETH - weekly facts 2026-12-20
- timestamp: 2026-12-20 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2027-01-19
  - daily range (last 90 days): median 4.3%, 90th percentile 9.3%
  - 1D regime (last 90 days): TRANSITION 37%, STRONG_BEAR 21%, WEAK_BEAR 14%, WEAK_BULL 10%, STRONG_BULL 9%, UNCLEAR 6%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 461M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1-FRETEST@1.0 4h (186 trades, +0.26R); P01-BREAKOUT-V1@1.0 4h (208 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (22 trades, +0.22R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (259 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (121 trades, +0.20R); P01-BREAKOUT-V2-FDISP-S1@1.0 30m (194 trades, +0.05R); P01-BREAKOUT-V2-FDISP@1.0 30m (134 trades, +0.10R); P01-BREAKOUT-V2-FRETEST@1.0 15m (270 trades, +0.03R)
  - interpretation: (review)

### SOL - weekly facts 2026-12-20
- timestamp: 2026-12-20 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2027-01-19
  - daily range (last 90 days): median 4.7%, 90th percentile 8.9%
  - 1D regime (last 90 days): TRANSITION 41%, STRONG_BEAR 23%, WEAK_BEAR 19%, WEAK_BULL 13%, STRONG_BULL 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 170M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1-FRETEST@1.0 4h (122 trades, +0.33R); P01-BREAKOUT-V1@1.0 4h (130 trades, +0.32R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (40 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (19 trades, +0.68R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (176 trades, +0.08R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (162 trades, +0.18R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (123 trades, +0.23R); P01-BREAKOUT-V2-FDISP-S1@1.0 1h (228 trades, +0.12R)
  - interpretation: (review)

### XRP - weekly facts 2026-12-20
- timestamp: 2026-12-20 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2027-01-19
  - daily range (last 90 days): median 4.6%, 90th percentile 8.5%
  - 1D regime (last 90 days): WEAK_BEAR 34%, TRANSITION 29%, STRONG_BEAR 29%, WEAK_BULL 4%, UNCLEAR 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 65M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1-FRETEST@1.0 4h (172 trades, +0.13R); P01-BREAKOUT-V1@1.0 4h (199 trades, +0.08R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (24 trades, +0.16R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (19 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (18 trades, +0.60R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (165 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (226 trades, +0.25R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (120 trades, +0.14R)
  - interpretation: (review)

### ZEC - weekly facts 2026-12-20
- timestamp: 2026-12-20 00:11 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2027-01-19
  - daily range (last 90 days): median 9.1%, 90th percentile 16.4%
  - 1D regime (last 90 days): UNCLEAR 27%, TRANSITION 20%, WEAK_BULL 17%, STRONG_BULL 16%, WEAK_BEAR 10%, RANGE 9%, HIGH_VOL_RANGE 2%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 50M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (214 trades, +0.01R); P01-BREAKOUT-V2-FRETEST@1.0 15m (346 trades, +0.03R); P01-BREAKOUT-V2-FRETEST@1.0 30m (218 trades, +0.02R); P01-BREAKOUT-V4-S1@1.0 4h (221 trades, +0.04R); P01-BREAKOUT-V5-FDISP-FRETEST@1.0 15m (453 trades, +0.04R); P01-BREAKOUT-V5-FDISP-FRETEST@1.0 30m (294 trades, +0.03R); P01-BREAKOUT-V5-FRETEST@1.0 15m (698 trades, +0.06R); P01-BREAKOUT-V5-FRETEST@1.0 1h (507 trades, +0.06R)
  - interpretation: (review)

### BTC - weekly facts 2026-12-27
- timestamp: 2026-12-27 00:09 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: BTC · timeframe: 1d, 1h · regime: - · review: 2027-01-26
  - daily range (last 90 days): median 3.5%, 90th percentile 8.0%
  - 1D regime (last 90 days): WEAK_BEAR 21%, STRONG_BEAR 20%, UNCLEAR 17%, RANGE 13%, TRANSITION 11%, WEAK_BULL 8%, EXPANSION 6%, STRONG_BULL 4%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 736M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1-FRETEST@1.0 4h (184 trades, +0.46R); P01-BREAKOUT-V1@1.0 4h (205 trades, +0.38R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (22 trades, +0.03R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 15m (244 trades, +0.17R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 1h (326 trades, +0.21R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 30m (167 trades, +0.22R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (176 trades, +0.33R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (238 trades, +0.26R)
  - interpretation: (review)

### ETH - weekly facts 2026-12-27
- timestamp: 2026-12-27 00:09 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ETH · timeframe: 1d, 1h · regime: - · review: 2027-01-26
  - daily range (last 90 days): median 4.5%, 90th percentile 9.3%
  - 1D regime (last 90 days): TRANSITION 42%, STRONG_BEAR 21%, WEAK_BEAR 17%, STRONG_BULL 8%, UNCLEAR 6%, WEAK_BULL 3%, EXPANSION 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 318M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1-FRETEST@1.0 4h (186 trades, +0.26R); P01-BREAKOUT-V1@1.0 4h (208 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (22 trades, +0.22R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 15m (278 trades, +0.08R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 1h (329 trades, +0.12R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 30m (170 trades, +0.14R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h (259 trades, +0.07R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m (121 trades, +0.20R)
  - interpretation: (review)

### SOL - weekly facts 2026-12-27
- timestamp: 2026-12-27 00:09 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: SOL · timeframe: 1d, 1h · regime: - · review: 2027-01-26
  - daily range (last 90 days): median 4.8%, 90th percentile 9.1%
  - 1D regime (last 90 days): TRANSITION 38%, WEAK_BEAR 27%, STRONG_BEAR 23%, WEAK_BULL 9%, STRONG_BULL 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 97M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1-FRETEST@1.0 4h (122 trades, +0.33R); P01-BREAKOUT-V1@1.0 4h (130 trades, +0.32R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (40 trades, +0.23R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (19 trades, +0.68R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 15m (240 trades, +0.02R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 1h (203 trades, +0.15R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 30m (167 trades, +0.32R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (176 trades, +0.08R)
  - interpretation: (review)

### XRP - weekly facts 2026-12-27
- timestamp: 2026-12-27 00:09 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: XRP · timeframe: 1d, 1h · regime: - · review: 2027-01-26
  - daily range (last 90 days): median 4.4%, 90th percentile 8.4%
  - 1D regime (last 90 days): WEAK_BEAR 42%, STRONG_BEAR 29%, TRANSITION 21%, WEAK_BULL 4%, UNCLEAR 3%
  - moves with (1h correlation >= 0.7): BTC+ETH+SOL+XRP
  - 24h volume now: 44M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V1-FRETEST@1.0 4h (172 trades, +0.13R); P01-BREAKOUT-V1@1.0 4h (199 trades, +0.08R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m (24 trades, +0.16R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h (19 trades, +0.24R); P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m (18 trades, +0.60R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 15m (225 trades, +0.22R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 1h (300 trades, +0.28R); P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 30m (172 trades, +0.20R)
  - interpretation: (review)

### ZEC - weekly facts 2026-12-27
- timestamp: 2026-12-27 00:09 UTC · source: engine: hourly scan + daily research run · evidence: FACT: measured on closed candles / BACKTEST_EVIDENCE for the strategy lines · confidence: measured · strategy: - · asset: ZEC · timeframe: 1d, 1h · regime: - · review: 2027-01-26
  - daily range (last 90 days): median 9.3%, 90th percentile 16.6%
  - 1D regime (last 90 days): UNCLEAR 31%, TRANSITION 20%, WEAK_BULL 17%, WEAK_BEAR 13%, RANGE 9%, STRONG_BULL 8%, HIGH_VOL_RANGE 2%
  - moves with (1h correlation >= 0.7): no other signal coin
  - 24h volume now: 51M
  - strategies profitable on it in the research run (>= 5 trades): P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 30m (210 trades, +0.00R); P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m (214 trades, +0.01R); P01-BREAKOUT-V2-FRETEST@1.0 15m (346 trades, +0.03R); P01-BREAKOUT-V2-FRETEST@1.0 30m (218 trades, +0.02R); P01-BREAKOUT-V3-FDISP@1.0 4h (33 trades, +0.05R); P01-BREAKOUT-V4-S1@1.0 4h (221 trades, +0.04R); P01-BREAKOUT-V5-FDISP-FRETEST@1.0 15m (454 trades, +0.05R); P01-BREAKOUT-V5-FDISP-FRETEST@1.0 30m (295 trades, +0.02R)
  - interpretation: (review)
