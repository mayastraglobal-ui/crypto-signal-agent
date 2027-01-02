# Failure journal

Append-only (AGENT_PROMPT.md section 17), written by the engine. One entry per logged signal (validation / paper / live) that closed with a loss. Tags are measured by fixed rules (`engine/attribution.py`); root causes and fixes are added by the reviews - never by changing rules mid-trade. MAE / MFE = worst / best point of the trade, in R.

Every entry is a record: a `###` title, one line `- timestamp: … · source: … · evidence: … · confidence: … · strategy: … · asset: … · timeframe: … · regime: … · review: YYYY-MM-DD` (section 22), then its details. `-` = not applicable.

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.31R
- timestamp: 2026-10-11 15:18 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.31R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-18
  - signal 2026-10-11 10:29 UTC, closed 2026-10-11 14:59 UTC, stage TEST
  - MAE -1.52R / MFE +0.31R
  - at entry: session outside killzones, conditions: low_relative_volume, no_displacement, wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SOL SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.18R
- timestamp: 2026-10-11 16:19 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.18R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-18
  - signal 2026-10-11 07:59 UTC, closed 2026-10-11 15:59 UTC, stage TEST
  - MAE -2.77R / MFE +0.17R
  - at entry: session London, conditions: range_market, low_relative_volume
  - what happened: volatility_spike, regime_mismatch, indicator_lag
  - root cause / fix: (review)

### SOL SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.20R
- timestamp: 2026-10-11 16:19 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.20R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-18
  - signal 2026-10-11 09:59 UTC, closed 2026-10-11 15:59 UTC, stage TEST
  - MAE -2.96R / MFE +0.28R
  - at entry: session outside killzones, conditions: range_market, wrong_session
  - what happened: volatility_spike, regime_mismatch
  - root cause / fix: (review)

### Root cause: three TEST losses on 2026-10-11 came from cells that fail overall (selection by coin)
- timestamp: 2026-10-12 15:30 UTC · source: Claude daily review 2026-10-12 · evidence: MODEL_OUTPUT: reading of the three engine entries of 2026-10-11 (SOL SHORT 1h P03-FIB-PULLBACK-V5 -1.18R and -1.20R; XRP SHORT 30m P04-MACD-SUPERTREND-V5 -1.31R) with the backtest verdicts of 2026-10-11 and config.yaml -> signal_center · confidence: medium · strategy: P03-FIB-PULLBACK-V5 v1.0, P04-MACD-SUPERTREND-V5 v1.0 · asset: SOL, XRP · timeframe: 1h, 30m · regime: WEAK_BEAR · review: 2026-10-19
  The engine's tags are not changed. My reading of the root cause:
  - strategy: both strategies FAILED as a whole on 2026-10-11 (P03-FIB-PULLBACK-V5 1h -0.12R a trade, P04-MACD-SUPERTREND-V5 30m -0.11R a trade, BACKTEST). A TEST alert needs only that the cell was positive on that one coin (config.yaml -> signal_center: at least 20 backtest trades on the coin, average above 0R, unseen part not negative). Picking the coins where a losing strategy happened to do well is a selection effect (C04 and C05: the more cells are searched, the more look good by luck).
  - regime and timing: all three were shorts in a WEAK_BEAR hour while the engine's market weather said "Choppy - stay out"; the at-entry conditions were range_market, low_relative_volume and wrong_session, and the tags say regime_mismatch.
  - stop / target: the two SOL losses had MAE -2.77R and -2.96R, far beyond the 1R stop, and volatility_spike: one large 1h candle went through the stop (the loss after costs was -1.18R and -1.20R). The XRP loss had MAE -1.52R. MFE was small in all three (+0.17R to +0.31R): the trades never went their way.
  - sample size: three trades - an example, not a pattern. Systematic or random cannot be told from three trades; the selection effect is the systematic part to watch.

### BTC SHORT 1h P01-BREAKOUT-V5 v1.0 - SL -1.15R
- timestamp: 2026-10-13 03:20 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.15R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-10-20
  - signal 2026-10-12 23:59 UTC, closed 2026-10-13 02:59 UTC, stage TEST
  - MAE -1.47R / MFE +0.96R
  - at entry: session outside killzones, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h P01-BREAKOUT-V5 v1.0 - SL -1.10R
- timestamp: 2026-10-13 03:20 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-20
  - signal 2026-10-12 23:59 UTC, closed 2026-10-13 02:59 UTC, stage TEST
  - MAE -1.37R / MFE +1.02R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### Root cause: BTC and ETH TEST shorts of 2026-10-12 23:59 UTC - one breakout signal on two correlated coins
- timestamp: 2026-10-13 15:30 UTC · source: Claude daily review 2026-10-13 · evidence: MODEL_OUTPUT: reading of the two engine entries (BTC SHORT 1h P01-BREAKOUT-V5 -1.15R, MAE -1.47R / MFE +0.96R; ETH SHORT 1h P01-BREAKOUT-V5 -1.10R, MAE -1.37R / MFE +1.02R) with the backtest verdict of 2026-10-10 and config.yaml -> signal_center · confidence: medium · strategy: P01-BREAKOUT-V5 v1.0 · asset: BTC, ETH · timeframe: 1h · regime: TRANSITION · review: 2026-10-20
  The engine's tag (false_breakout) is not changed. My reading:
  - strategy: P01-BREAKOUT-V5 1h FAILED across all coins (-0.02R a trade, profit factor 0.96, on 2026-10-10, BACKTEST); the alerts came from the per-coin TEST selection, as with the three TEST losses of 2026-10-11 (see 'Root cause: three TEST losses on 2026-10-11 ...').
  - timing: both signals fired at the same candle (2026-10-12 23:59 UTC), outside the killzones, with overextended_entry and wrong_session at entry. BTC and ETH move together, so this was one bet taken twice, not two independent trades.
  - stop / target: both went about +1R in favour (MFE +0.96R and +1.02R) and then reversed to the stop. The first target of a lab card is at least 2R, so neither reached it. One trade's worth of evidence, but it fits the false_breakout tag that is systematic in many breakout backtests (32 tests in the fact sheet of 2026-10-11).
  - regime: the market weather said "Choppy - stay out" on both coins; breakouts fail most in such markets (C08).
  - sample size: two trades on one signal; not a pattern. Five TEST losses are now in the journal (2026-10-11 and 2026-10-13).

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.09R
- timestamp: 2026-10-15 03:30 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 02:29 UTC, closed 2026-10-15 02:59 UTC, stage TEST
  - MAE -1.09R / MFE +0.35R
  - at entry: session Asia, conditions: range_market, overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### SUI SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.07R
- timestamp: 2026-10-15 14:34 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: SUI · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 12:59 UTC, closed 2026-10-15 14:29 UTC, stage TEST
  - MAE -1.06R / MFE +0.47R
  - at entry: session NY AM, conditions: no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h P01-BREAKOUT-V5 v1.0 - exit-rule -0.39R
- timestamp: 2026-10-15 15:35 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.39R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-10-22
  - signal 2026-10-15 02:59 UTC, closed 2026-10-15 14:59 UTC, stage TEST
  - MAE -0.37R / MFE +1.11R
  - at entry: session Asia, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.09R
- timestamp: 2026-10-15 15:35 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 05:29 UTC, closed 2026-10-15 15:29 UTC, stage TEST
  - MAE -1.42R / MFE +0.89R
  - at entry: session outside killzones, conditions: wrong_session
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.06R
- timestamp: 2026-10-15 15:35 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 05:59 UTC, closed 2026-10-15 14:59 UTC, stage TEST
  - MAE -1.30R / MFE +0.20R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: indicator_lag
  - root cause / fix: (review)

### SOL SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.09R
- timestamp: 2026-10-15 15:35 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 10:59 UTC, closed 2026-10-15 14:59 UTC, stage TEST
  - MAE -1.46R / MFE +0.80R
  - at entry: session outside killzones, conditions: low_relative_volume, wrong_session
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 1h P04-MACD-SUPERTREND-V2 v1.0 - SL -1.07R
- timestamp: 2026-10-15 15:35 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 11:59 UTC, closed 2026-10-15 14:59 UTC, stage TEST
  - MAE -1.18R / MFE +0.52R
  - at entry: session NY AM, conditions: low_relative_volume, no_displacement
  - what happened: volatility_spike
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.10R
- timestamp: 2026-10-15 15:35 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BEAR · review: 2026-10-22
  - signal 2026-10-15 13:29 UTC, closed 2026-10-15 14:59 UTC, stage TEST
  - MAE -1.49R / MFE +0.56R
  - at entry: session NY AM, conditions: no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.05R
- timestamp: 2026-10-15 16:33 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 03:59 UTC, closed 2026-10-15 15:59 UTC, stage TEST
  - MAE -1.02R / MFE +0.41R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V4 v1.0 - SL -1.05R
- timestamp: 2026-10-15 16:33 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 03:59 UTC, closed 2026-10-15 15:59 UTC, stage TEST
  - MAE -1.02R / MFE +0.41R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.04R
- timestamp: 2026-10-15 16:33 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-22
  - signal 2026-10-15 05:59 UTC, closed 2026-10-15 15:59 UTC, stage TEST
  - MAE -1.37R / MFE +0.43R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V5 v1.0 - SL -1.09R
- timestamp: 2026-10-18 02:09 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-25
  - signal 2026-10-17 21:59 UTC, closed 2026-10-18 01:29 UTC, stage TEST
  - MAE -1.07R / MFE +0.00R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.09R
- timestamp: 2026-10-18 02:09 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: SUI · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-25
  - signal 2026-10-17 21:59 UTC, closed 2026-10-18 01:29 UTC, stage TEST
  - MAE -1.07R / MFE +0.00R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: false_breakout, indicator_lag
  - root cause / fix: (review)

### SUI SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.11R
- timestamp: 2026-10-18 10:25 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-25
  - signal 2026-10-18 05:59 UTC, closed 2026-10-18 09:59 UTC, stage TEST
  - MAE -1.26R / MFE +0.11R
  - at entry: session outside killzones, conditions: low_relative_volume, wrong_session
  - what happened: regime_mismatch, indicator_lag
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.14R
- timestamp: 2026-10-18 22:24 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.14R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-25
  - signal 2026-10-18 19:59 UTC, closed 2026-10-18 21:59 UTC, stage TEST
  - MAE -1.21R / MFE +0.31R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.19R
- timestamp: 2026-10-18 22:24 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.19R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: XRP · timeframe: 15m · regime: WEAK_BEAR · review: 2026-10-25
  - signal 2026-10-18 19:44 UTC, closed 2026-10-18 21:29 UTC, stage TEST
  - MAE -1.15R / MFE +0.33R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: -
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V5 v1.0 - SL -1.09R
- timestamp: 2026-10-18 22:24 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-25
  - signal 2026-10-18 19:59 UTC, closed 2026-10-18 21:59 UTC, stage TEST
  - MAE -1.16R / MFE +0.03R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.19R
- timestamp: 2026-10-20 14:33 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.19R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-27
  - signal 2026-10-20 07:29 UTC, closed 2026-10-20 13:59 UTC, stage TEST
  - MAE -1.05R / MFE +0.82R
  - at entry: session London, conditions: range_market, low_relative_volume, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BTC LONG 15m P01-BREAKOUT-V2 v1.0 - SL -1.36R
- timestamp: 2026-10-21 14:33 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.36R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: WEAK_BULL · review: 2026-10-28
  - signal 2026-10-21 13:14 UTC, closed 2026-10-21 13:44 UTC, stage TEST
  - MAE -1.60R / MFE +0.23R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC LONG 15m P01-BREAKOUT-V2 v1.0 - exit-rule -0.68R
- timestamp: 2026-10-21 19:33 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.68R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: WEAK_BULL · review: 2026-10-28
  - signal 2026-10-21 14:59 UTC, closed 2026-10-21 19:14 UTC, stage TEST
  - MAE -0.76R / MFE +0.61R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry
  - what happened: -
  - root cause / fix: (review)

### BTC LONG 30m P01-BREAKOUT-V2 v1.0 - exit-rule -0.91R
- timestamp: 2026-10-22 00:39 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.91R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 30m · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 14:59 UTC, closed 2026-10-21 23:59 UTC, stage TEST
  - MAE -0.76R / MFE +0.47R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry
  - what happened: -
  - root cause / fix: (review)

### BTC LONG 1h P01-BREAKOUT-V2 v1.0 - exit-rule -0.75R
- timestamp: 2026-10-22 02:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.75R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 13:59 UTC, closed 2026-10-22 01:59 UTC, stage TEST
  - MAE -0.57R / MFE +1.44R
  - at entry: session NY AM, conditions: overextended_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### BTC LONG 1h P01-BREAKOUT-V2 v1.0 - SL -1.16R
- timestamp: 2026-10-22 02:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.16R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 14:59 UTC, closed 2026-10-22 01:59 UTC, stage TEST
  - MAE -1.38R / MFE +0.38R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry
  - what happened: -
  - root cause / fix: (review)

### BTC LONG 4h donchian_breakout v1.0 - SL -1.08R
- timestamp: 2026-10-22 04:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout v1.0 · asset: BTC · timeframe: 4h · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 15:59 UTC, closed 2026-10-22 03:59 UTC, stage PAPER_TRADING
  - MAE -1.14R / MFE +0.22R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC LONG 4h donchian_breakout-VEXIT v1.0 - SL -1.08R
- timestamp: 2026-10-22 04:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: BTC · timeframe: 4h · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 15:59 UTC, closed 2026-10-22 03:59 UTC, stage PAPER_TRADING
  - MAE -1.14R / MFE +0.22R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC LONG 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.08R
- timestamp: 2026-10-22 04:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: BTC · timeframe: 4h · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 15:59 UTC, closed 2026-10-22 03:59 UTC, stage PAPER_TRADING
  - MAE -1.14R / MFE +0.22R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC LONG 4h P01-BREAKOUT-V1 v1.0 - SL -1.08R
- timestamp: 2026-10-22 04:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 4h · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 15:59 UTC, closed 2026-10-22 03:59 UTC, stage TEST
  - MAE -1.14R / MFE +0.22R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC LONG 4h P07-SQUEEZE-RETEST-V1 v1.0 - SL -1.11R
- timestamp: 2026-10-22 04:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V1 v1.0 · asset: BTC · timeframe: 4h · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 15:59 UTC, closed 2026-10-22 03:59 UTC, stage TEST
  - MAE -1.52R / MFE +0.29R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC LONG 4h P07-SQUEEZE-RETEST-V4 v1.0 - SL -1.11R
- timestamp: 2026-10-22 04:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V4 v1.0 · asset: BTC · timeframe: 4h · regime: WEAK_BULL · review: 2026-10-29
  - signal 2026-10-21 15:59 UTC, closed 2026-10-22 03:59 UTC, stage TEST
  - MAE -1.52R / MFE +0.29R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V5 v1.0 - SL -1.11R
- timestamp: 2026-10-23 03:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: WEAK_BEAR · review: 2026-10-30
  - signal 2026-10-22 15:29 UTC, closed 2026-10-23 02:59 UTC, stage TEST
  - MAE -1.25R / MFE +0.67R
  - at entry: session outside killzones, conditions: no_displacement, wrong_session
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### Root cause: SUI 30m P01-BREAKOUT-V5 SHORT TEST loss 2026-10-23
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: MODEL_OUTPUT: 1 trade, engine tags false_breakout and regime_mismatch · confidence: low · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: - · review: 2026-10-30
  - facts (engine): -1.11R stopped out; MAE -1.25R, MFE +0.674R; TEST record, not LIVE or PAPER.
  - my reading: the trade was +0.67R in profit first, then reversed, which fits the tag false_breakout. The weather that day was 'Choppy - stay out', which fits regime_mismatch.
  - one trade is a story, not a lesson. The engine's cell P01-BREAKOUT-V5 30m is already FAILED (2795 trades, -0.08R). No rule change.

### SOL SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.20R
- timestamp: 2026-10-27 13:25 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.20R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-03
  - signal 2026-10-27 11:59 UTC, closed 2026-10-27 12:59 UTC, stage TEST
  - MAE -1.48R / MFE +0.56R
  - at entry: session NY AM, conditions: low_relative_volume
  - what happened: -
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V1 v1.0 - exit-rule -0.84R
- timestamp: 2026-10-28 01:02 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.84R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-04
  - signal 2026-10-24 15:59 UTC, closed 2026-10-27 23:59 UTC, stage TEST
  - MAE -0.96R / MFE +0.28R
  - at entry: session -, conditions: htf_conflict, overextended_entry, no_displacement
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V5 v1.0 - exit-rule -0.77R
- timestamp: 2026-10-29 11:06 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.77R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: EXPANSION · review: 2026-11-05
  - signal 2026-10-29 01:59 UTC, closed 2026-10-29 10:59 UTC, stage TEST
  - MAE -0.84R / MFE +0.77R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 1h P01-BREAKOUT-V5 v1.0 - exit-rule -0.73R
- timestamp: 2026-10-29 14:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.73R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-05
  - signal 2026-10-29 01:59 UTC, closed 2026-10-29 13:59 UTC, stage TEST
  - MAE -0.81R / MFE +0.76R
  - at entry: session Asia, conditions: wrong_session
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 1h P01-BREAKOUT-V5 v1.0 - exit-rule -0.82R
- timestamp: 2026-10-29 14:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.82R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-05
  - signal 2026-10-29 02:59 UTC, closed 2026-10-29 13:59 UTC, stage TEST
  - MAE -0.90R / MFE +0.49R
  - at entry: session Asia, conditions: wrong_session
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SOL SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.08R
- timestamp: 2026-10-29 15:41 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-11-05
  - signal 2026-10-29 01:59 UTC, closed 2026-10-29 14:59 UTC, stage TEST
  - MAE -1.21R / MFE +0.47R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.13R
- timestamp: 2026-10-29 15:41 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.13R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: EXPANSION · review: 2026-11-05
  - signal 2026-10-29 01:59 UTC, closed 2026-10-29 14:59 UTC, stage TEST
  - MAE -1.78R / MFE +0.47R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ZEC LONG 4h P04-MACD-SUPERTREND-V1 v1.0 - SL -1.02R
- timestamp: 2026-10-30 00:36 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V1 v1.0 · asset: ZEC · timeframe: 4h · regime: WEAK_BULL · review: 2026-11-06
  - signal 2026-10-29 15:59 UTC, closed 2026-10-29 23:59 UTC, stage TEST
  - MAE -1.62R / MFE +0.58R
  - at entry: session -, conditions: range_market
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ZEC LONG 4h P04-MACD-SUPERTREND-V4 v1.0 - SL -1.02R
- timestamp: 2026-10-30 00:36 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V4 v1.0 · asset: ZEC · timeframe: 4h · regime: WEAK_BULL · review: 2026-11-06
  - signal 2026-10-29 15:59 UTC, closed 2026-10-29 23:59 UTC, stage TEST
  - MAE -1.62R / MFE +0.58R
  - at entry: session -, conditions: range_market
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V5 v1.0 - exit-rule -0.64R
- timestamp: 2026-10-30 04:46 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.64R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: EXPANSION · review: 2026-11-06
  - signal 2026-10-29 20:59 UTC, closed 2026-10-30 04:29 UTC, stage TEST
  - MAE -1.00R / MFE +1.79R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, regime_mismatch, bad_target
  - root cause / fix: (review)

### SUI SHORT 1h P01-BREAKOUT-V5 v1.0 - SL -1.03R
- timestamp: 2026-10-30 06:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-06
  - signal 2026-10-30 00:59 UTC, closed 2026-10-30 05:59 UTC, stage TEST
  - MAE -1.14R / MFE +0.36R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 15m P04-MACD-SUPERTREND-V2 v1.0 - exit-rule -0.96R
- timestamp: 2026-10-30 15:49 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.96R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: ETH · timeframe: 15m · regime: WEAK_BEAR · review: 2026-11-06
  - signal 2026-10-30 08:14 UTC, closed 2026-10-30 15:14 UTC, stage TEST
  - MAE -0.98R / MFE +1.03R
  - at entry: session London, conditions: -
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 1h P01-BREAKOUT-V5 v1.0 - SL -1.04R
- timestamp: 2026-10-31 07:19 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-07
  - signal 2026-10-29 20:59 UTC, closed 2026-10-31 00:59 UTC, stage TEST
  - MAE -1.07R / MFE +1.53R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SOL LONG 4h P05-RANGE-REVERSAL-V4 v1.0 - SL -1.06R
- timestamp: 2026-11-02 00:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P05-RANGE-REVERSAL-V4 v1.0 · asset: SOL · timeframe: 4h · regime: RANGE · review: 2026-11-09
  - signal 2026-10-30 03:59 UTC, closed 2026-11-01 23:59 UTC, stage TEST
  - MAE -1.06R / MFE +0.28R
  - at entry: session -, conditions: range_market
  - what happened: trend_reversal
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.20R
- timestamp: 2026-11-02 00:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.20R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-09
  - signal 2026-11-01 19:29 UTC, closed 2026-11-02 00:29 UTC, stage TEST
  - MAE -1.16R / MFE +1.16R
  - at entry: session outside killzones, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ZEC SHORT 1h P07-SQUEEZE-RETEST-V5 v1.0 - exit-rule -0.49R
- timestamp: 2026-11-03 11:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.49R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V5 v1.0 · asset: ZEC · timeframe: 1h · regime: EXPANSION · review: 2026-11-10
  - signal 2026-11-02 20:59 UTC, closed 2026-11-03 10:59 UTC, stage TEST
  - MAE -0.53R / MFE +0.73R
  - at entry: session outside killzones, conditions: htf_conflict, overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### SUI SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.09R
- timestamp: 2026-11-03 13:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-10
  - signal 2026-11-02 22:59 UTC, closed 2026-11-03 12:59 UTC, stage TEST
  - MAE -1.59R / MFE +1.22R
  - at entry: session outside killzones, conditions: low_relative_volume, wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.09R
- timestamp: 2026-11-04 05:21 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 30m · regime: EXPANSION · review: 2026-11-11
  - signal 2026-11-04 02:59 UTC, closed 2026-11-04 04:29 UTC, stage TEST
  - MAE -1.08R / MFE +0.68R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ZEC LONG 4h P12-LEADER-V1 v1.0 - SL -1.02R
- timestamp: 2026-11-05 16:18 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V1 v1.0 · asset: ZEC · timeframe: 4h · regime: RANGE · review: 2026-11-12
  - signal 2026-11-04 15:59 UTC, closed 2026-11-05 15:59 UTC, stage TEST
  - MAE -1.05R / MFE +0.55R
  - at entry: session -, conditions: range_market, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ZEC LONG 4h P12-LEADER-V2 v1.0 - SL -1.03R
- timestamp: 2026-11-05 16:18 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V2 v1.0 · asset: ZEC · timeframe: 4h · regime: RANGE · review: 2026-11-12
  - signal 2026-11-04 15:59 UTC, closed 2026-11-05 15:59 UTC, stage VALIDATION
  - MAE -1.22R / MFE +0.38R
  - at entry: session -, conditions: range_market, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 30m P01-BREAKOUT-V2 v1.0 - exit-rule -0.24R
- timestamp: 2026-11-06 10:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.24R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 30m · regime: EXPANSION · review: 2026-11-13
  - signal 2026-11-05 15:59 UTC, closed 2026-11-06 09:29 UTC, stage TEST
  - MAE -0.90R / MFE +0.76R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.10R
- timestamp: 2026-11-06 10:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-13
  - signal 2026-11-06 07:29 UTC, closed 2026-11-06 09:29 UTC, stage TEST
  - MAE -1.08R / MFE +0.22R
  - at entry: session London, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout, indicator_lag
  - root cause / fix: (review)

### SUI SHORT 1h P01-BREAKOUT-V5 v1.0 - exit-rule -0.40R
- timestamp: 2026-11-06 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.40R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-13
  - signal 2026-11-05 15:59 UTC, closed 2026-11-06 11:59 UTC, stage TEST
  - MAE -0.49R / MFE +0.92R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - exit-rule -0.39R
- timestamp: 2026-11-07 09:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.39R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BEAR · review: 2026-11-14
  - signal 2026-11-06 20:59 UTC, closed 2026-11-07 08:29 UTC, stage TEST
  - MAE -0.67R / MFE +1.21R
  - at entry: session outside killzones, conditions: no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - exit-rule -0.83R
- timestamp: 2026-11-07 09:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.83R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BEAR · review: 2026-11-14
  - signal 2026-11-07 02:59 UTC, closed 2026-11-07 08:29 UTC, stage TEST
  - MAE -0.96R / MFE +1.16R
  - at entry: session Asia, conditions: no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.25R
- timestamp: 2026-11-08 00:00 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.25R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-15
  - signal 2026-11-07 20:59 UTC, closed 2026-11-07 23:59 UTC, stage TEST
  - MAE -1.42R / MFE +0.59R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.17R
- timestamp: 2026-11-08 19:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.17R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-15
  - signal 2026-11-08 01:59 UTC, closed 2026-11-08 18:59 UTC, stage TEST
  - MAE -1.09R / MFE +0.43R
  - at entry: session Asia, conditions: wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-11-09 18:41 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-16
  - signal 2026-11-09 07:59 UTC, closed 2026-11-09 12:59 UTC, stage TEST
  - MAE -1.00R / MFE +0.29R
  - at entry: session London, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-11-09 18:41 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-16
  - signal 2026-11-09 11:59 UTC, closed 2026-11-09 12:59 UTC, stage TEST
  - MAE -1.12R / MFE +0.05R
  - at entry: session outside killzones, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 1h P08-SESSION-BREAKOUT-V4 v1.0 - SL -1.07R
- timestamp: 2026-11-09 18:41 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V4 v1.0 · asset: XRP · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-16
  - signal 2026-11-09 11:59 UTC, closed 2026-11-09 12:59 UTC, stage TEST
  - MAE -1.33R / MFE +0.23R
  - at entry: session outside killzones, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-10 19:58 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: TRANSITION · review: 2026-11-17
  - signal 2026-11-10 15:59 UTC, closed 2026-11-10 18:59 UTC, stage TEST
  - MAE -1.02R / MFE +0.10R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P08-SESSION-BREAKOUT-V1 v1.0 - exit-rule -0.90R
- timestamp: 2026-11-11 08:19 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.90R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 07:59 UTC, stage TEST
  - MAE -0.81R / MFE +0.70R
  - at entry: session Silver Bullet, conditions: overextended_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SOL SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.06R
- timestamp: 2026-11-11 14:02 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 13:59 UTC, stage TEST
  - MAE -1.10R / MFE +0.35R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.09R
- timestamp: 2026-11-11 16:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 15:59 UTC, stage TEST
  - MAE -1.03R / MFE +0.40R
  - at entry: session Silver Bullet, conditions: overextended_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BTC SHORT 1h P08-SESSION-BREAKOUT-V4 v1.0 - SL -1.12R
- timestamp: 2026-11-11 16:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.12R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V4 v1.0 · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 15:59 UTC, stage TEST
  - MAE -1.20R / MFE +0.70R
  - at entry: session Silver Bullet, conditions: overextended_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.06R
- timestamp: 2026-11-11 16:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 15:59 UTC, stage TEST
  - MAE -1.25R / MFE +0.28R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h P07-SQUEEZE-RETEST-V1 v1.0 - SL -1.05R
- timestamp: 2026-11-11 16:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V1 v1.0 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 15:59 UTC, stage TEST
  - MAE -1.01R / MFE +0.46R
  - at entry: session -, conditions: overextended_entry
  - what happened: -
  - root cause / fix: (review)

### SUI SHORT 1h P03-FIB-PULLBACK-V5 v1.0 - SL -1.08R
- timestamp: 2026-11-11 16:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-18
  - signal 2026-11-10 22:59 UTC, closed 2026-11-11 15:59 UTC, stage TEST
  - MAE -1.66R / MFE +0.44R
  - at entry: session outside killzones, conditions: low_relative_volume, wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout v1.0 - SL -1.05R
- timestamp: 2026-11-11 21:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 19:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.19R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.05R
- timestamp: 2026-11-11 21:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 19:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.19R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-S4 v1.1 - SL -1.05R
- timestamp: 2026-11-11 21:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.1 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 19:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.19R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.05R
- timestamp: 2026-11-11 21:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 19:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.19R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout v1.0 - SL -1.04R
- timestamp: 2026-11-11 21:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout v1.0 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 19:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.22R
  - at entry: session -, conditions: overextended_entry
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.04R
- timestamp: 2026-11-11 21:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 19:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.22R
  - at entry: session -, conditions: overextended_entry
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT-S4 v1.1 - SL -1.04R
- timestamp: 2026-11-11 21:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.1 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 19:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.22R
  - at entry: session -, conditions: overextended_entry
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.04R
- timestamp: 2026-11-11 21:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-18
  - signal 2026-11-10 15:59 UTC, closed 2026-11-11 19:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.22R
  - at entry: session -, conditions: overextended_entry
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-11-13 08:13 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 07:59 UTC, stage TEST
  - MAE -1.22R / MFE +0.24R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.09R
- timestamp: 2026-11-13 08:13 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 06:59 UTC, stage TEST
  - MAE -1.29R / MFE +0.31R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-11-13 08:13 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 07:59 UTC, stage TEST
  - MAE -1.14R / MFE +0.21R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 1h P04-MACD-SUPERTREND-V2 v1.0 - SL -1.05R
- timestamp: 2026-11-13 08:13 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 07:59 UTC, stage TEST
  - MAE -1.02R / MFE +0.34R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.10R
- timestamp: 2026-11-13 08:13 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 30m · regime: EXPANSION · review: 2026-11-20
  - signal 2026-11-13 05:59 UTC, closed 2026-11-13 07:29 UTC, stage TEST
  - MAE -1.13R / MFE +0.22R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m P01-BREAKOUT-V2 v1.0 - exit-rule -0.56R
- timestamp: 2026-11-13 11:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.56R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: ETH · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 10:29 UTC, stage TEST
  - MAE -0.67R / MFE +1.10R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m P07-SQUEEZE-RETEST-V2 v1.0 - SL -1.12R
- timestamp: 2026-11-13 11:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.12R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: ETH · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-20
  - signal 2026-11-13 04:29 UTC, closed 2026-11-13 10:29 UTC, stage TEST
  - MAE -1.04R / MFE +1.33R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.07R
- timestamp: 2026-11-13 11:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-20
  - signal 2026-11-13 05:59 UTC, closed 2026-11-13 10:59 UTC, stage TEST
  - MAE -1.04R / MFE +0.18R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-11-13 11:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-20
  - signal 2026-11-13 05:59 UTC, closed 2026-11-13 10:59 UTC, stage TEST
  - MAE -1.01R / MFE +0.18R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 1h P04-MACD-SUPERTREND-V2 v1.0 - SL -1.07R
- timestamp: 2026-11-13 14:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-20
  - signal 2026-11-13 02:59 UTC, closed 2026-11-13 13:59 UTC, stage TEST
  - MAE -1.23R / MFE +1.56R
  - at entry: session Asia, conditions: wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.08R
- timestamp: 2026-11-13 14:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 13:59 UTC, stage TEST
  - MAE -1.04R / MFE +1.16R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.06R
- timestamp: 2026-11-13 14:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 13:59 UTC, stage TEST
  - MAE -1.25R / MFE +0.88R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.07R
- timestamp: 2026-11-13 14:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-20
  - signal 2026-11-13 05:59 UTC, closed 2026-11-13 13:59 UTC, stage TEST
  - MAE -1.47R / MFE +0.31R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout v1.0 - SL -1.04R
- timestamp: 2026-11-13 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout v1.0 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 15:59 UTC, stage PAPER_TRADING
  - MAE -1.14R / MFE +0.13R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.04R
- timestamp: 2026-11-13 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 15:59 UTC, stage PAPER_TRADING
  - MAE -1.14R / MFE +0.13R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT-S4 v1.1 - SL -1.04R
- timestamp: 2026-11-13 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.1 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 15:59 UTC, stage PAPER_TRADING
  - MAE -1.14R / MFE +0.13R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.04R
- timestamp: 2026-11-13 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-20
  - signal 2026-11-13 03:59 UTC, closed 2026-11-13 15:59 UTC, stage PAPER_TRADING
  - MAE -1.14R / MFE +0.13R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.03R
- timestamp: 2026-11-15 01:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 22:59 UTC, closed 2026-11-15 00:59 UTC, stage TEST
  - MAE -1.15R / MFE +0.17R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m P01-BREAKOUT-V2 v1.0 - exit-rule -0.55R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.55R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: ETH · timeframe: 30m · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 20:59 UTC, closed 2026-11-15 02:29 UTC, stage TEST
  - MAE -0.58R / MFE +1.71R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: volatility_spike, bad_target
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - exit-rule -0.50R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.50R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 20:59 UTC, closed 2026-11-15 02:59 UTC, stage TEST
  - MAE -0.56R / MFE +1.69R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, bad_target
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 21:59 UTC, closed 2026-11-15 02:59 UTC, stage TEST
  - MAE -1.43R / MFE +0.54R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-22
  - signal 2026-11-14 22:59 UTC, closed 2026-11-15 02:59 UTC, stage TEST
  - MAE -1.06R / MFE +1.04R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 22:59 UTC, closed 2026-11-15 02:59 UTC, stage TEST
  - MAE -1.33R / MFE +0.59R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-15 01:59 UTC, closed 2026-11-15 02:59 UTC, stage TEST
  - MAE -1.51R / MFE +0.09R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.05R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-15 01:59 UTC, closed 2026-11-15 02:59 UTC, stage TEST
  - MAE -1.38R / MFE +0.21R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.07R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 30m · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-15 01:29 UTC, closed 2026-11-15 02:29 UTC, stage TEST
  - MAE -1.56R / MFE +0.41R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.05R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: ETH · timeframe: 30m · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-15 01:29 UTC, closed 2026-11-15 02:29 UTC, stage TEST
  - MAE -1.63R / MFE +0.30R
  - at entry: session Asia, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 15m P04-MACD-SUPERTREND-V2 v1.0 - SL -1.06R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: ETH · timeframe: 15m · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-15 01:29 UTC, closed 2026-11-15 02:14 UTC, stage TEST
  - MAE -1.35R / MFE +0.37R
  - at entry: session Asia, conditions: no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.03R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-15 01:59 UTC, closed 2026-11-15 02:59 UTC, stage TEST
  - MAE -1.41R / MFE +0.12R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SOL SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.03R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-15 01:59 UTC, closed 2026-11-15 02:59 UTC, stage TEST
  - MAE -1.28R / MFE +0.25R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.05R
- timestamp: 2026-11-15 03:01 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-15 01:59 UTC, closed 2026-11-15 02:29 UTC, stage TEST
  - MAE -1.50R / MFE +0.15R
  - at entry: session Asia, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-15 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 20:59 UTC, closed 2026-11-15 03:59 UTC, stage TEST
  - MAE -1.33R / MFE +1.11R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.03R
- timestamp: 2026-11-15 08:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: XRP · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-22
  - signal 2026-11-14 23:59 UTC, closed 2026-11-15 07:59 UTC, stage PAPER_TRADING
  - MAE -1.19R / MFE +0.28R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.03R
- timestamp: 2026-11-15 08:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: XRP · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-22
  - signal 2026-11-14 23:59 UTC, closed 2026-11-15 07:59 UTC, stage PAPER_TRADING
  - MAE -1.19R / MFE +0.28R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT-S4-FDISP v1.0 - SL -1.03R
- timestamp: 2026-11-15 08:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4-FDISP v1.0 · asset: XRP · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-22
  - signal 2026-11-14 23:59 UTC, closed 2026-11-15 07:59 UTC, stage VALIDATION
  - MAE -1.19R / MFE +0.28R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.02R
- timestamp: 2026-11-15 08:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: XRP · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-22
  - signal 2026-11-14 23:59 UTC, closed 2026-11-15 07:59 UTC, stage TEST
  - MAE -1.07R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-11-15 10:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 20:59 UTC, closed 2026-11-15 09:59 UTC, stage TEST
  - MAE -1.16R / MFE +1.37R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.06R
- timestamp: 2026-11-15 10:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-22
  - signal 2026-11-14 21:59 UTC, closed 2026-11-15 09:59 UTC, stage TEST
  - MAE -1.19R / MFE +1.74R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout, bad_target
  - root cause / fix: (review)

### SOL SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-15 10:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 21:59 UTC, closed 2026-11-15 09:59 UTC, stage TEST
  - MAE -1.06R / MFE +1.03R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SOL SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.04R
- timestamp: 2026-11-15 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 21:59 UTC, closed 2026-11-15 11:59 UTC, stage TEST
  - MAE -1.05R / MFE +1.16R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SOL SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-15 13:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-11-22
  - signal 2026-11-14 20:59 UTC, closed 2026-11-15 12:59 UTC, stage TEST
  - MAE -1.07R / MFE +1.36R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 30m TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 - SL -1.11R
- timestamp: 2026-11-16 15:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 · asset: BTC · timeframe: 30m · regime: RANGE · review: 2026-11-23
  - signal 2026-11-16 12:29 UTC, closed 2026-11-16 14:59 UTC, stage VALIDATION
  - MAE -2.48R / MFE +0.01R
  - at entry: session NY AM, conditions: range_market
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 - SL -1.09R
- timestamp: 2026-11-16 15:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 · asset: ETH · timeframe: 30m · regime: RANGE · review: 2026-11-23
  - signal 2026-11-16 12:29 UTC, closed 2026-11-16 14:29 UTC, stage VALIDATION
  - MAE -1.68R / MFE +0.02R
  - at entry: session NY AM, conditions: range_market
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 - SL -1.09R
- timestamp: 2026-11-16 15:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 · asset: ETH · timeframe: 30m · regime: RANGE · review: 2026-11-23
  - signal 2026-11-16 12:29 UTC, closed 2026-11-16 14:29 UTC, stage VALIDATION
  - MAE -1.68R / MFE +0.02R
  - at entry: session NY AM, conditions: range_market
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 30m TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 - SL -1.06R
- timestamp: 2026-11-16 18:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 · asset: SOL · timeframe: 30m · regime: RANGE · review: 2026-11-23
  - signal 2026-11-16 15:29 UTC, closed 2026-11-16 17:29 UTC, stage VALIDATION
  - MAE -1.03R / MFE +0.17R
  - at entry: session Silver Bullet, conditions: range_market
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 30m TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 - SL -1.06R
- timestamp: 2026-11-16 18:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 · asset: SOL · timeframe: 30m · regime: RANGE · review: 2026-11-23
  - signal 2026-11-16 15:29 UTC, closed 2026-11-16 17:29 UTC, stage VALIDATION
  - MAE -1.03R / MFE +0.17R
  - at entry: session Silver Bullet, conditions: range_market
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT v1.0 - exit-rule -0.35R
- timestamp: 2026-11-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.35R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: SOL · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-24
  - signal 2026-11-14 19:59 UTC, closed 2026-11-17 11:59 UTC, stage PAPER_TRADING
  - MAE -0.32R / MFE +1.19R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout v1.0 - exit-rule -0.78R
- timestamp: 2026-11-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.78R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout v1.0 · asset: SOL · timeframe: 4h · regime: EXPANSION · review: 2026-11-24
  - signal 2026-11-14 23:59 UTC, closed 2026-11-17 11:59 UTC, stage PAPER_TRADING
  - MAE -0.75R / MFE +0.66R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT v1.0 - exit-rule -0.78R
- timestamp: 2026-11-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.78R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: SOL · timeframe: 4h · regime: EXPANSION · review: 2026-11-24
  - signal 2026-11-14 23:59 UTC, closed 2026-11-17 11:59 UTC, stage PAPER_TRADING
  - MAE -0.75R / MFE +0.66R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.78R
- timestamp: 2026-11-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.78R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: SOL · timeframe: 4h · regime: EXPANSION · review: 2026-11-24
  - signal 2026-11-14 23:59 UTC, closed 2026-11-17 11:59 UTC, stage PAPER_TRADING
  - MAE -0.75R / MFE +0.66R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h P01-BREAKOUT-V1 v1.0 - exit-rule -0.65R
- timestamp: 2026-11-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.65R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: SOL · timeframe: 4h · regime: EXPANSION · review: 2026-11-24
  - signal 2026-11-14 23:59 UTC, closed 2026-11-17 11:59 UTC, stage TEST
  - MAE -0.63R / MFE +0.79R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT v1.0 - exit-rule -0.29R
- timestamp: 2026-11-18 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.29R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: XRP · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-25
  - signal 2026-11-14 15:59 UTC, closed 2026-11-17 23:59 UTC, stage PAPER_TRADING
  - MAE -0.41R / MFE +1.64R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout, bad_target
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.16R
- timestamp: 2026-11-18 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.16R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: XRP · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-25
  - signal 2026-11-14 15:59 UTC, closed 2026-11-17 23:59 UTC, stage TEST
  - MAE -0.29R / MFE +0.74R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT v1.0 - exit-rule -0.67R
- timestamp: 2026-11-18 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.67R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: XRP · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-25
  - signal 2026-11-14 19:59 UTC, closed 2026-11-17 23:59 UTC, stage PAPER_TRADING
  - MAE -0.79R / MFE +1.24R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.54R
- timestamp: 2026-11-18 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.54R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: XRP · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-25
  - signal 2026-11-14 19:59 UTC, closed 2026-11-17 23:59 UTC, stage TEST
  - MAE -0.66R / MFE +1.24R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 4h P01-BREAKOUT-V4 v1.0 - SL -1.03R
- timestamp: 2026-11-18 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: SOL · timeframe: 4h · regime: EXPANSION · review: 2026-11-25
  - signal 2026-11-14 23:59 UTC, closed 2026-11-17 23:59 UTC, stage TEST
  - MAE -1.15R / MFE +0.79R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### ZEC SHORT 4h P04-MACD-SUPERTREND-V1 v1.0 - SL -1.02R
- timestamp: 2026-11-18 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V1 v1.0 · asset: ZEC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-25
  - signal 2026-11-14 23:59 UTC, closed 2026-11-17 23:59 UTC, stage TEST
  - MAE -1.09R / MFE +0.39R
  - at entry: session -, conditions: htf_conflict, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BTC SHORT 1h P08-SESSION-BREAKOUT-V1 v1.0 - SL -1.10R
- timestamp: 2026-11-18 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-25
  - signal 2026-11-17 15:59 UTC, closed 2026-11-17 23:59 UTC, stage TEST
  - MAE -1.16R / MFE +0.93R
  - at entry: session Silver Bullet, conditions: range_market, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BTC SHORT 1h P08-SESSION-BREAKOUT-V4 v1.0 - SL -1.10R
- timestamp: 2026-11-18 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V4 v1.0 · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-25
  - signal 2026-11-17 15:59 UTC, closed 2026-11-17 23:59 UTC, stage TEST
  - MAE -1.16R / MFE +0.93R
  - at entry: session Silver Bullet, conditions: range_market, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 15m P04-MACD-SUPERTREND-V2 v1.0 - SL -1.14R
- timestamp: 2026-11-18 23:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.14R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: ETH · timeframe: 15m · regime: WEAK_BEAR · review: 2026-11-25
  - signal 2026-11-18 20:29 UTC, closed 2026-11-18 23:14 UTC, stage TEST
  - MAE -1.10R / MFE +0.09R
  - at entry: session outside killzones, conditions: low_relative_volume, no_displacement, wrong_session
  - what happened: indicator_lag
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.07R
- timestamp: 2026-11-19 00:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-26
  - signal 2026-11-18 22:59 UTC, closed 2026-11-18 23:59 UTC, stage TEST
  - MAE -1.01R / MFE +0.01R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.07R
- timestamp: 2026-11-19 08:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: RANGE · review: 2026-11-26
  - signal 2026-11-18 14:59 UTC, closed 2026-11-19 07:59 UTC, stage TEST
  - MAE -1.01R / MFE +1.24R
  - at entry: session NY AM, conditions: range_market, no_displacement
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.08R
- timestamp: 2026-11-19 08:32 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-11-26
  - signal 2026-11-18 16:59 UTC, closed 2026-11-19 07:59 UTC, stage TEST
  - MAE -1.05R / MFE +0.66R
  - at entry: session outside killzones, conditions: range_market, overextended_entry, late_entry, wrong_session
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 30m P07-SQUEEZE-RETEST-V2 v1.0 - SL -1.12R
- timestamp: 2026-11-19 23:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.12R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: ETH · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-26
  - signal 2026-11-19 21:59 UTC, closed 2026-11-19 22:59 UTC, stage TEST
  - MAE -1.09R / MFE +0.12R
  - at entry: session outside killzones, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m P07-SQUEEZE-RETEST-V2 v1.0 - SL -1.11R
- timestamp: 2026-11-20 04:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: ETH · timeframe: 30m · regime: EXPANSION · review: 2026-11-27
  - signal 2026-11-20 02:29 UTC, closed 2026-11-20 03:29 UTC, stage TEST
  - MAE -1.08R / MFE +0.15R
  - at entry: session Asia, conditions: no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 15m P04-MACD-SUPERTREND-V2 v1.0 - SL -1.12R
- timestamp: 2026-11-20 08:22 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.12R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: ETH · timeframe: 15m · regime: EXPANSION · review: 2026-11-27
  - signal 2026-11-20 01:59 UTC, closed 2026-11-20 08:14 UTC, stage TEST
  - MAE -1.02R / MFE +0.76R
  - at entry: session Asia, conditions: range_market, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 15m P04-MACD-SUPERTREND-V2 v1.0 - SL -1.11R
- timestamp: 2026-11-20 08:22 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: ETH · timeframe: 15m · regime: EXPANSION · review: 2026-11-27
  - signal 2026-11-20 04:29 UTC, closed 2026-11-20 08:14 UTC, stage TEST
  - MAE -1.18R / MFE +0.51R
  - at entry: session Asia, conditions: low_relative_volume, no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### ETH SHORT 30m P01-BREAKOUT-V2 v1.0 - exit-rule -0.72R
- timestamp: 2026-11-20 09:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.72R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: ETH · timeframe: 30m · regime: EXPANSION · review: 2026-11-27
  - signal 2026-11-20 01:59 UTC, closed 2026-11-20 08:29 UTC, stage TEST
  - MAE -0.76R / MFE +0.56R
  - at entry: session Asia, conditions: no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.10R
- timestamp: 2026-11-20 22:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: EXPANSION · review: 2026-11-27
  - signal 2026-11-20 18:59 UTC, closed 2026-11-20 21:44 UTC, stage TEST
  - MAE -1.07R / MFE +0.69R
  - at entry: session outside killzones, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.03R
- timestamp: 2026-11-21 00:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: SUI · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-28
  - signal 2026-11-20 20:59 UTC, closed 2026-11-20 23:59 UTC, stage TEST
  - MAE -1.02R / MFE +0.16R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.08R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 30m · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 06:59 UTC, stage TEST
  - MAE -1.29R / MFE +1.51R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.10R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 04:14 UTC, closed 2026-11-21 06:44 UTC, stage TEST
  - MAE -1.52R / MFE +0.89R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: -
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 06:59 UTC, stage TEST
  - MAE -1.59R / MFE +0.64R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h P01-BREAKOUT-V5 v1.0 - SL -1.04R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 06:59 UTC, stage TEST
  - MAE -1.47R / MFE +0.64R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.07R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: ETH · timeframe: 30m · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 06:59 UTC, stage TEST
  - MAE -2.40R / MFE +0.97R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P04-MACD-SUPERTREND-V2 v1.0 - exit-rule -0.90R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.90R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: SUI · timeframe: 30m · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 06:59 UTC, stage TEST
  - MAE -0.93R / MFE +1.26R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 04:59 UTC, closed 2026-11-21 06:59 UTC, stage PAPER_TRADING
  - MAE -1.07R / MFE +0.69R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.05R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 30m · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 04:29 UTC, closed 2026-11-21 06:59 UTC, stage TEST
  - MAE -1.41R / MFE +0.64R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V5 v1.0 - SL -1.05R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 04:29 UTC, closed 2026-11-21 06:59 UTC, stage TEST
  - MAE -1.41R / MFE +0.64R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P07-SQUEEZE-RETEST-V2 v1.0 - SL -1.05R
- timestamp: 2026-11-21 07:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 05:59 UTC, closed 2026-11-21 06:59 UTC, stage TEST
  - MAE -1.67R / MFE +0.69R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-21 08:46 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 07:59 UTC, stage PAPER_TRADING
  - MAE -1.19R / MFE +0.99R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.04R
- timestamp: 2026-11-21 08:46 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 07:59 UTC, stage TEST
  - MAE -1.06R / MFE +1.11R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.04R
- timestamp: 2026-11-21 08:46 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 04:59 UTC, closed 2026-11-21 07:59 UTC, stage TEST
  - MAE -1.27R / MFE +0.82R
  - at entry: session Asia, conditions: overextended_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - exit-rule -0.17R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.17R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-20 16:59 UTC, closed 2026-11-21 11:59 UTC, stage TEST
  - MAE -0.48R / MFE +1.96R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout, bad_target
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - exit-rule -0.69R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.69R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-28
  - signal 2026-11-20 18:59 UTC, closed 2026-11-21 11:59 UTC, stage TEST
  - MAE -0.99R / MFE +1.41R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.04R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: ETH · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-28
  - signal 2026-11-20 19:59 UTC, closed 2026-11-21 11:59 UTC, stage TEST
  - MAE -1.12R / MFE +1.22R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout v1.0 - SL -1.03R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 11:59 UTC, stage PAPER_TRADING
  - MAE -1.04R / MFE +0.36R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.03R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 11:59 UTC, stage PAPER_TRADING
  - MAE -1.04R / MFE +0.36R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - SL -1.03R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 11:59 UTC, stage PAPER_TRADING
  - MAE -1.04R / MFE +0.36R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.03R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 11:59 UTC, stage PAPER_TRADING
  - MAE -1.04R / MFE +0.36R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.03R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 11:59 UTC, stage PAPER_TRADING
  - MAE -1.04R / MFE +0.36R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ZEC SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.01R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.01R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: ZEC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 11:59 UTC, stage PAPER_TRADING
  - MAE -1.05R / MFE +0.05R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.06R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 30m · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 11:59 UTC, stage TEST
  - MAE -1.43R / MFE +1.26R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V5 v1.0 - SL -1.06R
- timestamp: 2026-11-21 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 11:59 UTC, stage TEST
  - MAE -1.43R / MFE +1.26R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### SUI SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.03R
- timestamp: 2026-11-21 13:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 12:59 UTC, stage TEST
  - MAE -1.15R / MFE +0.87R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike
  - root cause / fix: (review)

### SUI SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.03R
- timestamp: 2026-11-21 13:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 12:59 UTC, stage TEST
  - MAE -1.02R / MFE +1.00R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: -
  - root cause / fix: (review)

### SUI SHORT 1h P01-BREAKOUT-V5 v1.0 - SL -1.03R
- timestamp: 2026-11-21 13:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 12:59 UTC, stage TEST
  - MAE -1.02R / MFE +1.00R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: -
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-28
  - signal 2026-11-20 19:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.19R / MFE +0.77R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-28
  - signal 2026-11-20 19:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.19R / MFE +0.77R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-28
  - signal 2026-11-20 19:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.19R / MFE +0.77R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-28
  - signal 2026-11-20 19:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.19R / MFE +0.77R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-28
  - signal 2026-11-20 19:59 UTC, closed 2026-11-21 15:59 UTC, stage TEST
  - MAE -1.06R / MFE +0.89R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-28
  - signal 2026-11-20 19:59 UTC, closed 2026-11-21 15:59 UTC, stage TEST
  - MAE -1.06R / MFE +0.89R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.54R / MFE +0.58R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.54R / MFE +0.58R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.54R / MFE +0.58R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.54R / MFE +0.58R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.54R / MFE +0.58R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.29R / MFE +0.83R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage TEST
  - MAE -1.42R / MFE +0.71R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.03R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage TEST
  - MAE -1.42R / MFE +0.71R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - SL -1.02R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage PAPER_TRADING
  - MAE -1.26R / MFE +0.61R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.02R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage TEST
  - MAE -1.39R / MFE +0.48R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.02R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage TEST
  - MAE -1.39R / MFE +0.48R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V4 v1.0 - SL -1.02R
- timestamp: 2026-11-21 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-28
  - signal 2026-11-21 03:59 UTC, closed 2026-11-21 15:59 UTC, stage TEST
  - MAE -1.39R / MFE +0.48R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.19R
- timestamp: 2026-11-22 08:15 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.19R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 15m · regime: WEAK_BEAR · review: 2026-11-29
  - signal 2026-11-22 03:14 UTC, closed 2026-11-22 08:14 UTC, stage TEST
  - MAE -1.91R / MFE +0.54R
  - at entry: session Asia, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.14R
- timestamp: 2026-11-22 10:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.14R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: ETH · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-29
  - signal 2026-11-22 03:29 UTC, closed 2026-11-22 08:29 UTC, stage TEST
  - MAE -1.62R / MFE +0.78R
  - at entry: session Asia, conditions: wrong_session
  - what happened: -
  - root cause / fix: (review)

### ETH SHORT 30m P07-SQUEEZE-RETEST-V2 v1.0 - SL -1.18R
- timestamp: 2026-11-22 10:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.18R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: ETH · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-29
  - signal 2026-11-22 03:29 UTC, closed 2026-11-22 08:29 UTC, stage TEST
  - MAE -2.16R / MFE +1.03R
  - at entry: session Asia, conditions: wrong_session
  - what happened: -
  - root cause / fix: (review)

### BTC SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.14R
- timestamp: 2026-11-22 10:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.14R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 30m · regime: WEAK_BEAR · review: 2026-11-29
  - signal 2026-11-22 05:29 UTC, closed 2026-11-22 08:29 UTC, stage TEST
  - MAE -1.38R / MFE +0.36R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT v1.0 - exit-rule -0.71R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.71R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 15:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -0.79R / MFE +1.81R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout, bad_target
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.71R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.71R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 15:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -0.79R / MFE +1.81R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout, bad_target
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - exit-rule -0.71R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.71R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 15:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -0.79R / MFE +1.81R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout, bad_target
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V1 v1.0 - exit-rule -0.58R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.58R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 15:59 UTC, closed 2026-11-22 11:59 UTC, stage TEST
  - MAE -0.66R / MFE +1.94R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout, bad_target
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.58R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.58R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 15:59 UTC, closed 2026-11-22 11:59 UTC, stage TEST
  - MAE -0.66R / MFE +1.94R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout, bad_target
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.05R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 19:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.10R / MFE +1.35R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - SL -1.05R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 19:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.10R / MFE +1.35R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.05R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 19:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.10R / MFE +1.35R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - exit-rule -0.77R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.77R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 19:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -0.85R / MFE +1.60R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V1 v1.0 - exit-rule -0.90R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.90R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 19:59 UTC, closed 2026-11-22 11:59 UTC, stage TEST
  - MAE -0.98R / MFE +1.47R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.90R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.90R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 19:59 UTC, closed 2026-11-22 11:59 UTC, stage TEST
  - MAE -0.98R / MFE +1.47R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-29
  - signal 2026-11-20 19:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.02R / MFE +1.02R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.03R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 03:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.18R / MFE +0.49R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - SL -1.03R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 03:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.18R / MFE +0.49R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.03R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 03:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.18R / MFE +0.49R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.03R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 03:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.18R / MFE +0.49R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.02R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 03:59 UTC, closed 2026-11-22 11:59 UTC, stage TEST
  - MAE -1.05R / MFE +0.62R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.02R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 03:59 UTC, closed 2026-11-22 11:59 UTC, stage TEST
  - MAE -1.05R / MFE +0.62R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V4 v1.0 - SL -1.02R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 03:59 UTC, closed 2026-11-22 11:59 UTC, stage TEST
  - MAE -1.05R / MFE +0.62R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.04R
- timestamp: 2026-11-22 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 07:59 UTC, closed 2026-11-22 11:59 UTC, stage PAPER_TRADING
  - MAE -1.10R / MFE +0.20R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: -
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - SL -1.02R
- timestamp: 2026-11-22 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 03:59 UTC, closed 2026-11-22 15:59 UTC, stage PAPER_TRADING
  - MAE -1.03R / MFE +0.74R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.02R
- timestamp: 2026-11-22 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: SUI · timeframe: 4h · regime: EXPANSION · review: 2026-11-29
  - signal 2026-11-21 07:59 UTC, closed 2026-11-22 15:59 UTC, stage PAPER_TRADING
  - MAE -1.09R / MFE +0.16R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT v1.0 - SL -1.04R
- timestamp: 2026-11-23 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 03:59 UTC, stage PAPER_TRADING
  - MAE -1.12R / MFE +1.37R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - SL -1.04R
- timestamp: 2026-11-23 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 03:59 UTC, stage PAPER_TRADING
  - MAE -1.12R / MFE +1.37R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - SL -1.04R
- timestamp: 2026-11-23 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 03:59 UTC, stage PAPER_TRADING
  - MAE -1.12R / MFE +1.37R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.03R
- timestamp: 2026-11-23 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 03:59 UTC, stage TEST
  - MAE -1.00R / MFE +0.56R
  - at entry: session -, conditions: overextended_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.03R
- timestamp: 2026-11-23 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 03:59 UTC, stage TEST
  - MAE -1.00R / MFE +0.56R
  - at entry: session -, conditions: overextended_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 4h P04-MACD-SUPERTREND-V1 v1.0 - SL -1.03R
- timestamp: 2026-11-23 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V1 v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 03:59 UTC, stage TEST
  - MAE -1.00R / MFE +0.56R
  - at entry: session -, conditions: overextended_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 4h P04-MACD-SUPERTREND-V3 v1.0 - SL -1.03R
- timestamp: 2026-11-23 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V3 v1.0 · asset: ETH · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 03:59 UTC, stage TEST
  - MAE -1.00R / MFE +0.56R
  - at entry: session -, conditions: overextended_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.03R
- timestamp: 2026-11-23 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-11-30
  - signal 2026-11-21 07:59 UTC, closed 2026-11-23 03:59 UTC, stage PAPER_TRADING
  - MAE -1.15R / MFE +0.12R
  - at entry: session -, conditions: -
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT v1.0 - exit-rule -0.54R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.54R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 11:59 UTC, stage PAPER_TRADING
  - MAE -0.56R / MFE +1.63R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch, bad_target
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.54R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.54R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 11:59 UTC, stage PAPER_TRADING
  - MAE -0.56R / MFE +1.63R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch, bad_target
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - exit-rule -0.54R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.54R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 11:59 UTC, stage PAPER_TRADING
  - MAE -0.56R / MFE +1.63R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch, bad_target
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - exit-rule -0.54R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.54R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 11:59 UTC, stage PAPER_TRADING
  - MAE -0.56R / MFE +1.63R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch, bad_target
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V1 v1.0 - exit-rule -0.41R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.41R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 11:59 UTC, stage TEST
  - MAE -0.43R / MFE +1.76R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch, bad_target
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.41R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.41R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 11:59 UTC, stage TEST
  - MAE -0.43R / MFE +1.76R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch, bad_target
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V4 v1.0 - SL -1.04R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-11-30
  - signal 2026-11-20 15:59 UTC, closed 2026-11-23 15:59 UTC, stage TEST
  - MAE -1.92R / MFE +1.76R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: volatility_spike, false_breakout, regime_mismatch, bad_target
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT v1.0 - exit-rule -0.81R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.81R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: SUI · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 19:59 UTC, closed 2026-11-23 11:59 UTC, stage PAPER_TRADING
  - MAE -0.83R / MFE +1.32R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.81R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.81R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: SUI · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 19:59 UTC, closed 2026-11-23 11:59 UTC, stage PAPER_TRADING
  - MAE -0.83R / MFE +1.32R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FDISP v1.0 - exit-rule -0.81R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.81R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: SUI · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 19:59 UTC, closed 2026-11-23 11:59 UTC, stage PAPER_TRADING
  - MAE -0.83R / MFE +1.32R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - exit-rule -0.56R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.56R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: SUI · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 19:59 UTC, closed 2026-11-23 11:59 UTC, stage PAPER_TRADING
  - MAE -0.58R / MFE +1.57R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V1 v1.0 - exit-rule -0.68R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.68R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: SUI · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 19:59 UTC, closed 2026-11-23 11:59 UTC, stage TEST
  - MAE -0.71R / MFE +1.44R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.68R
- timestamp: 2026-11-23 16:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.68R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: SUI · timeframe: 4h · regime: STRONG_BEAR · review: 2026-11-30
  - signal 2026-11-20 19:59 UTC, closed 2026-11-23 11:59 UTC, stage TEST
  - MAE -0.71R / MFE +1.44R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### SUI LONG 4h P12-LEADER-V1 v1.0 - SL -1.03R
- timestamp: 2026-11-23 20:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V1 v1.0 · asset: SUI · timeframe: 4h · regime: TRANSITION · review: 2026-11-30
  - signal 2026-11-23 15:59 UTC, closed 2026-11-23 19:59 UTC, stage TEST
  - MAE -1.13R / MFE +0.24R
  - at entry: session -, conditions: htf_conflict, overextended_entry, late_entry
  - what happened: false_breakout, indicator_lag
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V5 v1.0 - SL -1.07R
- timestamp: 2026-11-24 19:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: SUI · timeframe: 30m · regime: WEAK_BEAR · review: 2026-12-01
  - signal 2026-11-24 15:29 UTC, closed 2026-11-24 18:29 UTC, stage TEST
  - MAE -1.01R / MFE +0.15R
  - at entry: session Silver Bullet, conditions: overextended_entry
  - what happened: -
  - root cause / fix: (review)

### ZEC LONG 4h P12-LEADER-V2 v1.0 - SL -1.02R
- timestamp: 2026-11-26 16:59 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V2 v1.0 · asset: ZEC · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-03
  - signal 2026-11-25 23:59 UTC, closed 2026-11-26 15:59 UTC, stage VALIDATION
  - MAE -1.96R / MFE +0.32R
  - at entry: session -, conditions: range_market
  - what happened: -
  - root cause / fix: (review)

### ZEC SHORT 4h P02-EMA-PULLBACK-V1 v1.0 - exit-rule -0.46R
- timestamp: 2026-11-30 04:33 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.46R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P02-EMA-PULLBACK-V1 v1.0 · asset: ZEC · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-07
  - signal 2026-11-27 23:59 UTC, closed 2026-11-30 03:59 UTC, stage TEST
  - MAE -0.74R / MFE +0.97R
  - at entry: session -, conditions: low_relative_volume
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - SL -1.05R
- timestamp: 2026-12-01 04:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: BTC · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-08
  - signal 2026-11-30 19:59 UTC, closed 2026-12-01 03:59 UTC, stage PAPER_TRADING
  - MAE -1.21R / MFE +0.11R
  - at entry: session -, conditions: range_market, no_displacement
  - what happened: false_breakout, regime_mismatch
  - root cause / fix: (review)

### ZEC LONG 1h P12-LEADER-V3 v1.0 - SL -1.04R
- timestamp: 2026-12-02 01:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V3 v1.0 · asset: ZEC · timeframe: 1h · regime: STRONG_BULL · review: 2026-12-09
  - signal 2026-12-01 11:59 UTC, closed 2026-12-02 00:59 UTC, stage TEST
  - MAE -1.03R / MFE +1.68R
  - at entry: session outside killzones, conditions: low_relative_volume, no_displacement, wrong_session
  - what happened: bad_target
  - root cause / fix: (review)

### ZEC LONG 1h P12-LEADER-V3 v1.0 - SL -1.04R
- timestamp: 2026-12-02 01:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V3 v1.0 · asset: ZEC · timeframe: 1h · regime: STRONG_BULL · review: 2026-12-09
  - signal 2026-12-01 14:59 UTC, closed 2026-12-02 00:59 UTC, stage TEST
  - MAE -1.29R / MFE +1.28R
  - at entry: session NY AM, conditions: no_displacement
  - what happened: -
  - root cause / fix: (review)

### ZEC LONG 4h P12-LEADER-V2 v1.0 - SL -1.03R
- timestamp: 2026-12-02 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V2 v1.0 · asset: ZEC · timeframe: 4h · regime: RANGE · review: 2026-12-09
  - signal 2026-12-01 07:59 UTC, closed 2026-12-02 03:59 UTC, stage VALIDATION
  - MAE -1.11R / MFE +0.71R
  - at entry: session -, conditions: range_market, overextended_entry, late_entry
  - what happened: -
  - root cause / fix: (review)

### ZEC LONG 4h P12-LEADER-V1 v1.0 - SL -1.02R
- timestamp: 2026-12-02 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V1 v1.0 · asset: ZEC · timeframe: 4h · regime: RANGE · review: 2026-12-09
  - signal 2026-12-01 11:59 UTC, closed 2026-12-02 15:59 UTC, stage TEST
  - MAE -1.06R / MFE +0.99R
  - at entry: session -, conditions: range_market, no_displacement
  - what happened: -
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.12R
- timestamp: 2026-12-03 07:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.12R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: WEAK_BEAR · review: 2026-12-10
  - signal 2026-12-03 06:14 UTC, closed 2026-12-03 06:29 UTC, stage TEST
  - MAE -1.47R / MFE +0.56R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.06R
- timestamp: 2026-12-03 14:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: EXPANSION · review: 2026-12-10
  - signal 2026-12-03 12:14 UTC, closed 2026-12-03 13:59 UTC, stage TEST
  - MAE -1.09R / MFE +0.35R
  - at entry: session NY AM, conditions: overextended_entry, late_entry
  - what happened: -
  - root cause / fix: (review)

### ETH SHORT 1h P01-BREAKOUT-V5 v1.0 - SL -1.04R
- timestamp: 2026-12-03 15:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-12-10
  - signal 2026-12-03 09:59 UTC, closed 2026-12-03 14:59 UTC, stage TEST
  - MAE -1.08R / MFE +1.20R
  - at entry: session London, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.03R
- timestamp: 2026-12-03 15:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-12-10
  - signal 2026-12-03 12:59 UTC, closed 2026-12-03 14:59 UTC, stage PAPER_TRADING
  - MAE -1.23R / MFE +0.03R
  - at entry: session NY AM, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.03R
- timestamp: 2026-12-03 15:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-12-10
  - signal 2026-12-03 12:59 UTC, closed 2026-12-03 14:59 UTC, stage TEST
  - MAE -1.11R / MFE +0.15R
  - at entry: session NY AM, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P08-SESSION-BREAKOUT-V1 v1.0 - SL -1.05R
- timestamp: 2026-12-03 16:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-12-10
  - signal 2026-12-03 09:59 UTC, closed 2026-12-03 15:59 UTC, stage TEST
  - MAE -1.15R / MFE +1.81R
  - at entry: session London, conditions: overextended_entry, late_entry
  - what happened: false_breakout, bad_target
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.06R
- timestamp: 2026-12-03 16:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: EXPANSION · review: 2026-12-10
  - signal 2026-12-03 09:59 UTC, closed 2026-12-03 15:44 UTC, stage TEST
  - MAE -1.10R / MFE +1.66R
  - at entry: session London, conditions: overextended_entry, late_entry
  - what happened: bad_target
  - root cause / fix: (review)

### BTC SHORT 1h P01-BREAKOUT-V2 v1.0 - SL -1.04R
- timestamp: 2026-12-03 17:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-12-10
  - signal 2026-12-03 09:59 UTC, closed 2026-12-03 16:59 UTC, stage TEST
  - MAE -1.01R / MFE +1.36R
  - at entry: session London, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.05R
- timestamp: 2026-12-03 21:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-10
  - signal 2026-12-03 18:29 UTC, closed 2026-12-03 20:29 UTC, stage TEST
  - MAE -1.10R / MFE +0.14R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: indicator_lag
  - root cause / fix: (review)

### XRP SHORT 1h P07-SQUEEZE-RETEST-V2 v1.0 - SL -1.05R
- timestamp: 2026-12-03 22:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: XRP · timeframe: 1h · regime: EXPANSION · review: 2026-12-10
  - signal 2026-12-03 19:59 UTC, closed 2026-12-03 21:59 UTC, stage TEST
  - MAE -1.47R / MFE +0.35R
  - at entry: session outside killzones, conditions: overextended_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.07R
- timestamp: 2026-12-04 11:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: WEAK_BEAR · review: 2026-12-11
  - signal 2026-12-04 07:59 UTC, closed 2026-12-04 10:29 UTC, stage TEST
  - MAE -1.10R / MFE +0.45R
  - at entry: session London, conditions: no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 15m P04-MACD-SUPERTREND-V2 v1.0 - SL -1.08R
- timestamp: 2026-12-05 11:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.08R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: ETH · timeframe: 15m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 09:59 UTC, closed 2026-12-05 10:29 UTC, stage TEST
  - MAE -1.07R / MFE +0.05R
  - at entry: session London, conditions: no_displacement
  - what happened: false_breakout, indicator_lag
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.04R
- timestamp: 2026-12-05 14:17 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 14:14 UTC, stage TEST
  - MAE -1.18R / MFE +0.29R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.04R
- timestamp: 2026-12-05 14:17 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 15m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 14:14 UTC, stage TEST
  - MAE -1.19R / MFE +0.53R
  - at entry: session NY AM, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 15m P08-SESSION-BREAKOUT-V2 v1.0 - SL -1.06R
- timestamp: 2026-12-05 14:17 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 15m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 13:59 UTC, stage TEST
  - MAE -1.26R / MFE +0.71R
  - at entry: session NY AM, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.03R
- timestamp: 2026-12-05 15:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 14:29 UTC, stage PAPER_TRADING
  - MAE -1.16R / MFE +0.22R
  - at entry: session NY AM, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.03R
- timestamp: 2026-12-05 15:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 14:29 UTC, stage TEST
  - MAE -1.10R / MFE +0.35R
  - at entry: session NY AM, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 30m P08-SESSION-BREAKOUT-V2 v1.0 - SL -1.04R
- timestamp: 2026-12-05 15:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 14:29 UTC, stage TEST
  - MAE -1.47R / MFE +0.47R
  - at entry: session NY AM, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.03R
- timestamp: 2026-12-05 15:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 14:29 UTC, stage TEST
  - MAE -1.18R / MFE +0.37R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 30m P08-SESSION-BREAKOUT-V2 v1.0 - SL -1.04R
- timestamp: 2026-12-05 15:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V2 v1.0 · asset: SUI · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 14:29 UTC, stage TEST
  - MAE -1.57R / MFE +0.49R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 30m P01-BREAKOUT-V2 v1.0 - exit-rule -0.13R
- timestamp: 2026-12-05 18:55 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.13R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 30m · regime: EXPANSION · review: 2026-12-12
  - signal 2026-12-04 22:59 UTC, closed 2026-12-05 17:29 UTC, stage TEST
  - MAE -0.55R / MFE +1.43R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.02R
- timestamp: 2026-12-05 18:55 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 17:59 UTC, stage PAPER_TRADING
  - MAE -1.22R / MFE +0.17R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P08-SESSION-BREAKOUT-V1 v1.0 - SL -1.02R
- timestamp: 2026-12-05 18:55 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 17:59 UTC, stage TEST
  - MAE -1.46R / MFE +0.39R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 1h P08-SESSION-BREAKOUT-V4 v1.0 - SL -1.02R
- timestamp: 2026-12-05 18:55 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P08-SESSION-BREAKOUT-V4 v1.0 · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 17:59 UTC, stage TEST
  - MAE -1.46R / MFE +0.39R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 30m P01-BREAKOUT-V2 v1.0 - SL -1.03R
- timestamp: 2026-12-05 18:55 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: ETH · timeframe: 30m · regime: EXPANSION · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 17:29 UTC, stage TEST
  - MAE -1.25R / MFE +0.59R
  - at entry: session NY AM, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V2 v1.0 - SL -1.04R
- timestamp: 2026-12-05 18:55 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 17:29 UTC, stage TEST
  - MAE -1.20R / MFE +0.39R
  - at entry: session NY AM, conditions: no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.04R
- timestamp: 2026-12-05 18:55 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 12:59 UTC, closed 2026-12-05 17:29 UTC, stage TEST
  - MAE -1.20R / MFE +0.39R
  - at entry: session NY AM, conditions: no_displacement
  - what happened: -
  - root cause / fix: (review)

### ETH SHORT 30m P07-SQUEEZE-RETEST-V2 v1.0 - exit-rule -0.90R
- timestamp: 2026-12-05 18:55 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.90R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: ETH · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-12
  - signal 2026-12-05 14:59 UTC, closed 2026-12-05 17:29 UTC, stage TEST
  - MAE -0.98R / MFE +0.71R
  - at entry: session NY AM, conditions: no_displacement
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 1h P01-BREAKOUT-V2 v1.0 - exit-rule -0.53R
- timestamp: 2026-12-06 02:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.53R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-04 22:59 UTC, closed 2026-12-06 01:59 UTC, stage TEST
  - MAE -0.51R / MFE +1.34R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, regime_mismatch
  - root cause / fix: (review)

### ETH SHORT 1h P01-BREAKOUT-V5 v1.0 - SL -1.02R
- timestamp: 2026-12-06 04:05 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V5 v1.0 · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-05 12:59 UTC, closed 2026-12-06 03:59 UTC, stage TEST
  - MAE -1.30R / MFE +0.56R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### SOL SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.03R
- timestamp: 2026-12-06 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-04 22:59 UTC, closed 2026-12-06 11:59 UTC, stage TEST
  - MAE -1.02R / MFE +1.22R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, regime_mismatch
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.03R
- timestamp: 2026-12-06 13:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-04 22:59 UTC, closed 2026-12-06 12:59 UTC, stage TEST
  - MAE -1.34R / MFE +1.96R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: volatility_spike, regime_mismatch, bad_target
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - SL -1.02R
- timestamp: 2026-12-06 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-05 15:59 UTC, closed 2026-12-06 15:59 UTC, stage PAPER_TRADING
  - MAE -1.22R / MFE +0.11R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.02R
- timestamp: 2026-12-06 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-05 15:59 UTC, closed 2026-12-06 15:59 UTC, stage PAPER_TRADING
  - MAE -1.22R / MFE +0.11R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.01R
- timestamp: 2026-12-06 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.01R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-05 15:59 UTC, closed 2026-12-06 15:59 UTC, stage TEST
  - MAE -1.10R / MFE +0.23R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.02R
- timestamp: 2026-12-06 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-05 15:59 UTC, closed 2026-12-06 15:59 UTC, stage VALIDATION
  - MAE -1.22R / MFE +0.11R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - SL -1.02R
- timestamp: 2026-12-06 20:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-05 15:59 UTC, closed 2026-12-06 19:59 UTC, stage PAPER_TRADING
  - MAE -1.05R / MFE +0.36R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP-FRETEST v1.0 - SL -1.02R
- timestamp: 2026-12-06 20:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-FRETEST v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-12-13
  - signal 2026-12-05 15:59 UTC, closed 2026-12-06 19:59 UTC, stage PAPER_TRADING
  - MAE -1.05R / MFE +0.36R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.44R
- timestamp: 2026-12-07 04:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -0.44R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 03:59 UTC, stage VALIDATION
  - MAE -0.50R / MFE +1.33R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.44R
- timestamp: 2026-12-07 04:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.44R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: ETH · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 03:59 UTC, stage PAPER_TRADING
  - MAE -0.50R / MFE +1.33R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT v1.0 - exit-rule -0.53R
- timestamp: 2026-12-07 08:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: APPROVED result -0.53R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 07:59 UTC, stage APPROVED
  - MAE -0.64R / MFE +1.00R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.53R
- timestamp: 2026-12-07 08:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -0.53R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 07:59 UTC, stage VALIDATION
  - MAE -0.64R / MFE +1.00R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - exit-rule -0.56R
- timestamp: 2026-12-07 08:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.56R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: XRP · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 07:59 UTC, stage PAPER_TRADING
  - MAE -0.69R / MFE +0.78R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V1 v1.0 - exit-rule -0.69R
- timestamp: 2026-12-07 08:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.69R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: XRP · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 07:59 UTC, stage TEST
  - MAE -0.81R / MFE +0.65R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.81R
- timestamp: 2026-12-07 08:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -0.81R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: XRP · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 07:59 UTC, stage VALIDATION
  - MAE -0.94R / MFE +0.53R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.53R
- timestamp: 2026-12-07 08:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.53R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: BTC · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 07:59 UTC, stage PAPER_TRADING
  - MAE -0.64R / MFE +1.00R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.81R
- timestamp: 2026-12-07 08:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.81R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: XRP · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 07:59 UTC, stage PAPER_TRADING
  - MAE -0.94R / MFE +0.53R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V4 v1.0 - SL -1.02R
- timestamp: 2026-12-07 12:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: XRP · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-04 23:59 UTC, closed 2026-12-07 11:59 UTC, stage TEST
  - MAE -1.06R / MFE +0.65R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BNB SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.02R
- timestamp: 2026-12-07 12:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.02R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: BNB · timeframe: 4h · regime: EXPANSION · review: 2026-12-14
  - signal 2026-12-05 03:59 UTC, closed 2026-12-07 11:59 UTC, stage PAPER_TRADING
  - MAE -1.01R / MFE +0.66R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SOL SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.91R
- timestamp: 2026-12-09 16:17 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.91R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: SOL · timeframe: 4h · regime: EXPANSION · review: 2026-12-16
  - signal 2026-12-04 23:59 UTC, closed 2026-12-09 15:59 UTC, stage PAPER_TRADING
  - MAE -0.96R / MFE +0.78R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ZEC LONG 1h P12-LEADER-V3 v1.0 - SL -1.04R
- timestamp: 2026-12-09 18:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V3 v1.0 · asset: ZEC · timeframe: 1h · regime: COMPRESSION · review: 2026-12-16
  - signal 2026-12-09 12:59 UTC, closed 2026-12-09 17:59 UTC, stage TEST
  - MAE -1.14R / MFE +0.79R
  - at entry: session NY AM, conditions: range_market
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - exit-rule -0.64R
- timestamp: 2026-12-10 06:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.64R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-17
  - signal 2026-12-04 23:59 UTC, closed 2026-12-09 15:59 UTC, stage PAPER_TRADING
  - MAE -0.71R / MFE +0.93R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V1 v1.0 - exit-rule -0.76R
- timestamp: 2026-12-10 06:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.76R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-17
  - signal 2026-12-04 23:59 UTC, closed 2026-12-09 15:59 UTC, stage TEST
  - MAE -0.84R / MFE +0.81R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V3 v1.0 - exit-rule -0.89R
- timestamp: 2026-12-10 06:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -0.89R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-17
  - signal 2026-12-04 23:59 UTC, closed 2026-12-09 15:59 UTC, stage VALIDATION
  - MAE -0.96R / MFE +0.68R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SUI SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - exit-rule -0.89R
- timestamp: 2026-12-10 06:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.89R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-17
  - signal 2026-12-04 23:59 UTC, closed 2026-12-09 15:59 UTC, stage PAPER_TRADING
  - MAE -0.96R / MFE +0.69R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ETH LONG 4h P12-LEADER-V2 v1.0 - SL -1.04R
- timestamp: 2026-12-10 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V2 v1.0 · asset: ETH · timeframe: 4h · regime: TRANSITION · review: 2026-12-17
  - signal 2026-12-09 15:59 UTC, closed 2026-12-10 11:59 UTC, stage VALIDATION
  - MAE -1.09R / MFE +0.01R
  - at entry: session -, conditions: htf_conflict
  - what happened: false_breakout, indicator_lag
  - root cause / fix: (review)

### ZEC LONG 1h P12-LEADER-V3 v1.0 - SL -1.04R
- timestamp: 2026-12-10 16:18 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V3 v1.0 · asset: ZEC · timeframe: 1h · regime: RANGE · review: 2026-12-17
  - signal 2026-12-10 02:59 UTC, closed 2026-12-10 15:59 UTC, stage TEST
  - MAE -1.03R / MFE +0.70R
  - at entry: session Asia, conditions: range_market, low_relative_volume, no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.13R
- timestamp: 2026-12-12 01:17 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.13R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: WEAK_BEAR · review: 2026-12-19
  - signal 2026-12-11 13:59 UTC, closed 2026-12-12 00:29 UTC, stage TEST
  - MAE -1.09R / MFE +0.88R
  - at entry: session NY AM, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### ZEC LONG 1h P12-LEADER-V3 v1.0 - SL -1.06R
- timestamp: 2026-12-13 00:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V3 v1.0 · asset: ZEC · timeframe: 1h · regime: UNCLEAR · review: 2026-12-20
  - signal 2026-12-12 14:59 UTC, closed 2026-12-12 23:59 UTC, stage TEST
  - MAE -1.23R / MFE +0.34R
  - at entry: session NY AM, conditions: low_relative_volume, no_displacement
  - what happened: -
  - root cause / fix: (review)

### BNB SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - time -0.17R
- timestamp: 2026-12-15 00:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.17R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: BNB · timeframe: 4h · regime: EXPANSION · review: 2026-12-22
  - signal 2026-12-04 23:59 UTC, closed 2026-12-14 23:59 UTC, stage PAPER_TRADING
  - MAE -0.97R / MFE +0.67R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BNB SHORT 4h P01-BREAKOUT-V3 v1.0 - time -0.17R
- timestamp: 2026-12-15 00:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -0.17R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: BNB · timeframe: 4h · regime: EXPANSION · review: 2026-12-22
  - signal 2026-12-04 23:59 UTC, closed 2026-12-14 23:59 UTC, stage VALIDATION
  - MAE -0.97R / MFE +0.67R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BNB SHORT 4h donchian_breakout-VEXIT-S4 v1.0 - time -0.17R
- timestamp: 2026-12-15 00:16 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.17R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: BNB · timeframe: 4h · regime: EXPANSION · review: 2026-12-22
  - signal 2026-12-04 23:59 UTC, closed 2026-12-14 23:59 UTC, stage PAPER_TRADING
  - MAE -0.97R / MFE +0.67R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### BNB SHORT 4h P01-BREAKOUT-V1 v1.0 - time -0.00R
- timestamp: 2026-12-15 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.00R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: BNB · timeframe: 4h · regime: EXPANSION · review: 2026-12-22
  - signal 2026-12-04 23:59 UTC, closed 2026-12-15 03:59 UTC, stage TEST
  - MAE -0.85R / MFE +0.80R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: regime_mismatch, fees_slippage, funding
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - exit-rule -0.97R
- timestamp: 2026-12-15 16:39 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.97R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BEAR · review: 2026-12-22
  - signal 2026-12-15 03:59 UTC, closed 2026-12-15 11:29 UTC, stage TEST
  - MAE -0.98R / MFE +1.16R
  - at entry: session Asia, conditions: overextended_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - exit-rule -0.89R
- timestamp: 2026-12-16 13:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.89R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: WEAK_BEAR · review: 2026-12-23
  - signal 2026-12-16 09:29 UTC, closed 2026-12-16 12:29 UTC, stage TEST
  - MAE -0.96R / MFE +0.30R
  - at entry: session London, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 15m P01-BREAKOUT-V2 v1.0 - SL -1.11R
- timestamp: 2026-12-16 19:13 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V2 v1.0 · asset: BTC · timeframe: 15m · regime: STRONG_BEAR · review: 2026-12-23
  - signal 2026-12-16 15:44 UTC, closed 2026-12-16 18:59 UTC, stage TEST
  - MAE -1.22R / MFE +0.59R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### ETH SHORT 30m P07-SQUEEZE-RETEST-V2 v1.0 - SL -1.10R
- timestamp: 2026-12-16 19:13 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: ETH · timeframe: 30m · regime: WEAK_BEAR · review: 2026-12-23
  - signal 2026-12-16 16:29 UTC, closed 2026-12-16 18:59 UTC, stage TEST
  - MAE -1.93R / MFE +0.23R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 30m P04-MACD-SUPERTREND-V2 v1.0 - exit-rule -0.09R
- timestamp: 2026-12-16 21:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.09R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: BTC · timeframe: 30m · regime: WEAK_BEAR · review: 2026-12-23
  - signal 2026-12-16 13:59 UTC, closed 2026-12-16 19:59 UTC, stage TEST
  - MAE -0.12R / MFE +1.85R
  - at entry: session NY AM, conditions: no_displacement
  - what happened: fees_slippage, bad_target
  - root cause / fix: (review)

### ETH SHORT 30m P07-SQUEEZE-RETEST-V2 v1.0 - exit-rule -0.83R
- timestamp: 2026-12-16 21:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.83R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: ETH · timeframe: 30m · regime: WEAK_BEAR · review: 2026-12-23
  - signal 2026-12-16 14:59 UTC, closed 2026-12-16 19:59 UTC, stage TEST
  - MAE -0.83R / MFE +1.78R
  - at entry: session NY AM, conditions: overextended_entry
  - what happened: false_breakout, bad_target
  - root cause / fix: (review)

### BTC SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.05R
- timestamp: 2026-12-16 21:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-23
  - signal 2026-12-16 15:59 UTC, closed 2026-12-16 20:59 UTC, stage PAPER_TRADING
  - MAE -1.10R / MFE +0.31R
  - at entry: session Silver Bullet, conditions: overextended_entry, late_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.06R
- timestamp: 2026-12-16 21:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-23
  - signal 2026-12-16 17:59 UTC, closed 2026-12-16 19:59 UTC, stage PAPER_TRADING
  - MAE -1.11R / MFE +0.05R
  - at entry: session outside killzones, conditions: overextended_entry, late_entry, no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 1h TRD-H4-BREAKOUT-S3 v1.0 - SL -1.06R
- timestamp: 2026-12-16 23:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-23
  - signal 2026-12-16 15:59 UTC, closed 2026-12-16 22:59 UTC, stage PAPER_TRADING
  - MAE -1.12R / MFE +0.39R
  - at entry: session Silver Bullet, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FDISP-S1 v1.0 - SL -1.03R
- timestamp: 2026-12-17 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S1 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 03:59 UTC, stage PAPER_TRADING
  - MAE -1.11R / MFE +0.15R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.03R
- timestamp: 2026-12-17 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 03:59 UTC, stage VALIDATION
  - MAE -1.11R / MFE +0.15R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP-S2 v1.0 - SL -1.03R
- timestamp: 2026-12-17 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 03:59 UTC, stage PAPER_TRADING
  - MAE -1.20R / MFE +0.15R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP-S1 v1.0 - SL -1.03R
- timestamp: 2026-12-17 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S1 v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 03:59 UTC, stage PAPER_TRADING
  - MAE -1.20R / MFE +0.15R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.03R
- timestamp: 2026-12-17 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 03:59 UTC, stage TEST
  - MAE -1.07R / MFE +0.27R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.03R
- timestamp: 2026-12-17 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 03:59 UTC, stage VALIDATION
  - MAE -1.20R / MFE +0.15R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-12-17 08:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 07:59 UTC, stage PAPER_TRADING
  - MAE -1.07R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-12-17 08:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-FRETEST v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 07:59 UTC, stage PAPER_TRADING
  - MAE -1.07R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 - SL -1.03R
- timestamp: 2026-12-17 08:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 07:59 UTC, stage PAPER_TRADING
  - MAE -1.07R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-12-17 08:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 07:59 UTC, stage PAPER_TRADING
  - MAE -1.07R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### ETH SHORT 4h P01-BREAKOUT-V1-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-12-17 08:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1-FRETEST v1.0 · asset: ETH · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 07:59 UTC, stage PAPER_TRADING
  - MAE -1.07R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.03R
- timestamp: 2026-12-17 08:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 07:59 UTC, stage TEST
  - MAE -1.10R / MFE +0.31R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V3 v1.0 - SL -1.04R
- timestamp: 2026-12-17 08:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V3 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 07:59 UTC, stage VALIDATION
  - MAE -1.23R / MFE +0.18R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V4 v1.0 - SL -1.03R
- timestamp: 2026-12-17 08:12 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 07:59 UTC, stage TEST
  - MAE -1.10R / MFE +0.31R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage PAPER_TRADING
  - MAE -1.08R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FDISP-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-FRETEST v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage PAPER_TRADING
  - MAE -1.08R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 - SL -1.03R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage PAPER_TRADING
  - MAE -1.08R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage PAPER_TRADING
  - MAE -1.08R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V1-FRETEST v1.0 - SL -1.03R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1-FRETEST v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage PAPER_TRADING
  - MAE -1.08R / MFE +0.40R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BTC SHORT 4h P01-BREAKOUT-V1 v1.0 - SL -1.03R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.03R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1 v1.0 · asset: BTC · timeframe: 4h · regime: STRONG_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage TEST
  - MAE -1.21R / MFE +0.28R
  - at entry: session -, conditions: overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT-FRETEST v1.0 - SL -1.04R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage PAPER_TRADING
  - MAE -1.33R / MFE +0.43R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 - SL -1.04R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage PAPER_TRADING
  - MAE -1.33R / MFE +0.43R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 4h P01-BREAKOUT-V1-FRETEST v1.0 - SL -1.04R
- timestamp: 2026-12-17 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V1-FRETEST v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-24
  - signal 2026-12-16 15:59 UTC, closed 2026-12-17 11:59 UTC, stage PAPER_TRADING
  - MAE -1.33R / MFE +0.43R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: false_breakout
  - root cause / fix: (review)

### SUI SHORT 4h P01-BREAKOUT-V4 v1.0 - SL -1.05R
- timestamp: 2026-12-19 12:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.05R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: SUI · timeframe: 4h · regime: WEAK_BEAR · review: 2026-12-26
  - signal 2026-12-04 23:59 UTC, closed 2026-12-19 11:59 UTC, stage TEST
  - MAE -1.01R / MFE +0.82R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: regime_mismatch
  - root cause / fix: (review)

### SOL LONG 4h P12-LEADER-V2 v1.0 - time -0.45R
- timestamp: 2026-12-21 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -0.45R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V2 v1.0 · asset: SOL · timeframe: 4h · regime: UNCLEAR · review: 2026-12-28
  - signal 2026-12-19 03:59 UTC, closed 2026-12-21 03:59 UTC, stage VALIDATION
  - MAE -0.93R / MFE +0.78R
  - at entry: session -, conditions: htf_conflict, overextended_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.13R
- timestamp: 2026-12-22 21:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.13R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: WEAK_BEAR · review: 2026-12-29
  - signal 2026-12-22 16:59 UTC, closed 2026-12-22 20:29 UTC, stage TEST
  - MAE -2.74R / MFE +0.45R
  - at entry: session outside killzones, conditions: range_market, no_displacement, wrong_session
  - what happened: volatility_spike, false_breakout
  - root cause / fix: (review)

### XRP LONG 30m P04-MACD-SUPERTREND-V5 v1.0 - SL -1.11R
- timestamp: 2026-12-24 19:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.11R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BULL · review: 2026-12-31
  - signal 2026-12-24 14:59 UTC, closed 2026-12-24 18:59 UTC, stage TEST
  - MAE -1.15R / MFE +1.19R
  - at entry: session NY AM, conditions: overextended_entry, late_entry
  - what happened: false_breakout
  - root cause / fix: (review)

### BNB SHORT 4h P01-BREAKOUT-V4 v1.0 - time -0.85R
- timestamp: 2026-12-25 04:17 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.85R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P01-BREAKOUT-V4 v1.0 · asset: BNB · timeframe: 4h · regime: EXPANSION · review: 2027-01-01
  - signal 2026-12-04 23:59 UTC, closed 2026-12-25 03:59 UTC, stage TEST
  - MAE -0.94R / MFE +0.80R
  - at entry: session -, conditions: overextended_entry, late_entry
  - what happened: regime_mismatch
  - root cause / fix: (review)

### XRP LONG 30m P04-MACD-SUPERTREND-V2 v1.0 - exit-rule -0.62R
- timestamp: 2026-12-25 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.62R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BULL · review: 2027-01-01
  - signal 2026-12-25 01:59 UTC, closed 2026-12-25 15:29 UTC, stage TEST
  - MAE -0.63R / MFE +1.24R
  - at entry: session Asia, conditions: low_relative_volume, no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### XRP LONG 30m P04-MACD-SUPERTREND-V5 v1.0 - exit-rule -0.62R
- timestamp: 2026-12-25 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.62R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BULL · review: 2027-01-01
  - signal 2026-12-25 01:59 UTC, closed 2026-12-25 15:29 UTC, stage TEST
  - MAE -0.63R / MFE +1.24R
  - at entry: session Asia, conditions: low_relative_volume, no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### XRP LONG 30m P04-MACD-SUPERTREND-V5 v1.0 - exit-rule -0.93R
- timestamp: 2026-12-25 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.93R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BULL · review: 2027-01-01
  - signal 2026-12-25 06:29 UTC, closed 2026-12-25 15:29 UTC, stage TEST
  - MAE -0.94R / MFE +1.34R
  - at entry: session outside killzones, conditions: no_displacement, wrong_session
  - what happened: -
  - root cause / fix: (review)

### XRP LONG 30m P04-MACD-SUPERTREND-V5 v1.0 - exit-rule -0.94R
- timestamp: 2026-12-25 16:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.94R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: XRP · timeframe: 30m · regime: STRONG_BULL · review: 2027-01-01
  - signal 2026-12-25 07:59 UTC, closed 2026-12-25 15:29 UTC, stage TEST
  - MAE -0.95R / MFE +1.26R
  - at entry: session London, conditions: no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP LONG 1h P04-MACD-SUPERTREND-V2 v1.0 - exit-rule -0.68R
- timestamp: 2026-12-26 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.68R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: XRP · timeframe: 1h · regime: STRONG_BULL · review: 2027-01-02
  - signal 2026-12-25 01:59 UTC, closed 2026-12-26 03:59 UTC, stage TEST
  - MAE -0.71R / MFE +1.07R
  - at entry: session Asia, conditions: low_relative_volume, no_displacement, wrong_session
  - what happened: regime_mismatch
  - root cause / fix: (review)

### ZEC LONG 4h P12-LEADER-V2 v1.0 - time -0.10R
- timestamp: 2026-12-27 08:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -0.10R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V2 v1.0 · asset: ZEC · timeframe: 4h · regime: TRANSITION · review: 2027-01-03
  - signal 2026-12-25 07:59 UTC, closed 2026-12-27 07:59 UTC, stage VALIDATION
  - MAE -0.52R / MFE +0.38R
  - at entry: session -, conditions: low_relative_volume, overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 15m P04-MACD-SUPERTREND-V2 v1.0 - SL -1.18R
- timestamp: 2026-12-29 23:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.18R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: XRP · timeframe: 15m · regime: WEAK_BEAR · review: 2027-01-05
  - signal 2026-12-29 18:14 UTC, closed 2026-12-29 22:29 UTC, stage TEST
  - MAE -1.17R / MFE +0.31R
  - at entry: session outside killzones, conditions: no_displacement, wrong_session
  - what happened: false_breakout
  - root cause / fix: (review)

### XRP SHORT 15m P04-MACD-SUPERTREND-V2 v1.0 - exit-rule -0.97R
- timestamp: 2026-12-30 06:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -0.97R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: XRP · timeframe: 15m · regime: WEAK_BEAR · review: 2027-01-06
  - signal 2026-12-29 15:44 UTC, closed 2026-12-30 05:14 UTC, stage TEST
  - MAE -0.90R / MFE +0.76R
  - at entry: session Silver Bullet, conditions: -
  - what happened: -
  - root cause / fix: (review)

### SOL SHORT 30m P04-MACD-SUPERTREND-V2 v1.0 - SL -1.13R
- timestamp: 2026-12-30 06:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.13R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: SOL · timeframe: 30m · regime: WEAK_BEAR · review: 2027-01-06
  - signal 2026-12-30 04:29 UTC, closed 2026-12-30 05:29 UTC, stage TEST
  - MAE -1.75R / MFE +0.13R
  - at entry: session Asia, conditions: range_market, no_displacement, wrong_session
  - what happened: volatility_spike, indicator_lag
  - root cause / fix: (review)

### XRP SHORT 4h donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 - exit-rule -0.59R
- timestamp: 2026-12-31 04:25 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: PAPER_TRADING result -0.59R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2027-01-07
  - signal 2026-12-29 15:59 UTC, closed 2026-12-31 03:59 UTC, stage PAPER_TRADING
  - MAE -0.84R / MFE +0.65R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 4h P07-SQUEEZE-RETEST-V1 v1.0 - SL -1.06R
- timestamp: 2026-12-31 04:25 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V1 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2027-01-07
  - signal 2026-12-29 15:59 UTC, closed 2026-12-31 03:59 UTC, stage TEST
  - MAE -1.29R / MFE +0.70R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 4h P07-SQUEEZE-RETEST-V4 v1.0 - SL -1.06R
- timestamp: 2026-12-31 04:25 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.06R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V4 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2027-01-07
  - signal 2026-12-29 15:59 UTC, closed 2026-12-31 03:59 UTC, stage TEST
  - MAE -1.29R / MFE +0.70R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 4h P07-SQUEEZE-RETEST-V1 v1.0 - SL -1.07R
- timestamp: 2026-12-31 04:25 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V1 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2027-01-07
  - signal 2026-12-29 19:59 UTC, closed 2026-12-31 03:59 UTC, stage TEST
  - MAE -1.44R / MFE +0.60R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### XRP SHORT 4h P07-SQUEEZE-RETEST-V4 v1.0 - SL -1.07R
- timestamp: 2026-12-31 04:25 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: TEST result -1.07R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P07-SQUEEZE-RETEST-V4 v1.0 · asset: XRP · timeframe: 4h · regime: WEAK_BEAR · review: 2027-01-07
  - signal 2026-12-29 19:59 UTC, closed 2026-12-31 03:59 UTC, stage TEST
  - MAE -1.44R / MFE +0.60R
  - at entry: session -, conditions: overextended_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)

### ZEC LONG 4h P12-LEADER-V2 v1.0 - SL -1.04R
- timestamp: 2027-01-02 04:11 UTC · source: engine: hourly scan (reports/signals_log.csv) · evidence: FACT: VALIDATION result -1.04R after costs; tags by fixed rules · confidence: one trade - an example, not a pattern · strategy: P12-LEADER-V2 v1.0 · asset: ZEC · timeframe: 4h · regime: EXPANSION · review: 2027-01-09
  - signal 2026-12-31 03:59 UTC, closed 2027-01-02 03:59 UTC, stage VALIDATION
  - MAE -1.03R / MFE +1.43R
  - at entry: session -, conditions: overextended_entry, late_entry, no_displacement
  - what happened: -
  - root cause / fix: (review)
