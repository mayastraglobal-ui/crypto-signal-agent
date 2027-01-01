# Strategy lifecycle log

Append-only (AGENT_PROMPT.md section 12). Written by the engine when a strategy version changes status on a timeframe.
BACKTESTING = tested, not good enough yet · VALIDATION = passed the backtest gate (signals logged, not emailed) · FAILED = enough trades and losing · PAPER_TRADING needs the Phase 8 tests · APPROVED needs the operator's yes.

## 2026-09-24 20:19 UTC
- **S5-SWEEP-MSS-FVG@1.0 15m**: FORMALIZED → **BACKTESTING** (only 1 trades; avg -1.32R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **S5-SWEEP-MSS-FVG@1.0 30m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S5-SWEEP-MSS-FVG-noSMC@1.0 15m**: FORMALIZED → **BACKTESTING** (only 2 trades; avg +0.05R/trade (needs +0.10R); profit factor 1.09; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S5-SWEEP-MSS-FVG-noSMC@1.0 30m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S6-OB-FVG@1.0 15m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S6-OB-FVG-noSMC@1.0 15m**: FORMALIZED → **BACKTESTING** (only 6 trades; avg -0.27R/trade (needs +0.10R); profit factor 0.59; only 4 unseen-test trades; not profitable in BOTH train and unseen test)
- **S7-SILVER-BULLET@1.0 15m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S7-SILVER-BULLET-noSMC@1.0 15m**: FORMALIZED → **BACKTESTING** (only 2 trades; only 2 unseen-test trades; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP@1.0 1h**: FORMALIZED → **BACKTESTING** (only 5 trades; avg -1.41R/trade (needs +0.10R); profit factor 0.00; only 3 unseen-test trades; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP@1.0 30m**: FORMALIZED → **BACKTESTING** (only 7 trades; avg -1.20R/trade (needs +0.10R); profit factor 0.03; only 2 unseen-test trades; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP-noSMC@1.0 1h**: FORMALIZED → **BACKTESTING** (only 24 trades; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP-noSMC@1.0 30m**: FORMALIZED → **BACKTESTING** (only 28 trades; avg -0.27R/trade (needs +0.10R); profit factor 0.71; max drawdown 11.5R; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 15m**: FORMALIZED → **FAILED** (avg -0.64R/trade (needs +0.10R); profit factor 0.30; max drawdown 27.8R; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 1h**: FORMALIZED → **BACKTESTING** (only 21 trades)
- **bb_squeeze_breakout@1.0 30m**: FORMALIZED → **FAILED** (avg -0.25R/trade (needs +0.10R); profit factor 0.59; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 4h**: FORMALIZED → **BACKTESTING** (only 7 trades; avg -0.13R/trade (needs +0.10R); profit factor 0.79; only 4 unseen-test trades; not profitable in BOTH train and unseen test)
- **donchian_breakout@1.0 1h**: FORMALIZED → **VALIDATION**
- **donchian_breakout@1.0 30m**: FORMALIZED → **FAILED** (not profitable in BOTH train and unseen test)
- **donchian_breakout@1.0 4h**: FORMALIZED → **VALIDATION**
- **ema_9_21_cross@1.0 15m**: FORMALIZED → **BACKTESTING** (only 24 trades; avg -0.01R/trade (needs +0.10R); profit factor 0.97; not profitable in BOTH train and unseen test)
- **ema_9_21_cross@1.0 1h**: FORMALIZED → **BACKTESTING** (only 7 trades; avg -0.83R/trade (needs +0.10R); profit factor 0.05; only 5 unseen-test trades; not profitable in BOTH train and unseen test)
- **ema_9_21_cross@1.0 30m**: FORMALIZED → **BACKTESTING** (only 11 trades; avg -0.25R/trade (needs +0.10R); profit factor 0.60; only 7 unseen-test trades; not profitable in BOTH train and unseen test)
- **ema_9_21_cross@1.0 5m**: FORMALIZED → **FAILED** (avg -0.93R/trade (needs +0.10R); profit factor 0.18; max drawdown 27.9R; only 6 unseen-test trades; not profitable in BOTH train and unseen test)
- **liquidity_sweep_reversal@1.0 15m**: FORMALIZED → **FAILED** (avg -0.55R/trade (needs +0.10R); profit factor 0.37; max drawdown 18.3R; not profitable in BOTH train and unseen test)
- **liquidity_sweep_reversal@1.0 1h**: FORMALIZED → **BACKTESTING** (only 7 trades; avg -0.64R/trade (needs +0.10R); profit factor 0.28; only 6 unseen-test trades; not profitable in BOTH train and unseen test)
- **liquidity_sweep_reversal@1.0 30m**: FORMALIZED → **BACKTESTING** (only 20 trades; avg -0.62R/trade (needs +0.10R); profit factor 0.16; max drawdown 13.0R; only 8 unseen-test trades; not profitable in BOTH train and unseen test)
- **liquidity_sweep_reversal@1.0 5m**: FORMALIZED → **FAILED** (avg -1.34R/trade (needs +0.10R); profit factor 0.10; max drawdown 107.1R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 1h**: FORMALIZED → **BACKTESTING** (only 2 trades; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 30m**: FORMALIZED → **BACKTESTING** (only 15 trades; avg -0.41R/trade (needs +0.10R); profit factor 0.38; only 3 unseen-test trades; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: FORMALIZED → **BACKTESTING** (only 2 trades; avg -1.04R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **rsi2_dip_buy@1.0 15m**: FORMALIZED → **FAILED** (avg -0.22R/trade (needs +0.10R); profit factor 0.31; max drawdown 15.9R; only 6 unseen-test trades; not profitable in BOTH train and unseen test)
- **rsi2_dip_buy@1.0 1h**: FORMALIZED → **FAILED** (avg -0.33R/trade (needs +0.10R); profit factor 0.20; max drawdown 56.3R; not profitable in BOTH train and unseen test)
- **rsi2_dip_buy@1.0 30m**: FORMALIZED → **FAILED** (avg -0.20R/trade (needs +0.10R); profit factor 0.42; max drawdown 19.2R; not profitable in BOTH train and unseen test)
- **rsi2_dip_buy@1.0 4h**: FORMALIZED → **FAILED** (avg -0.11R/trade (needs +0.10R); profit factor 0.60; max drawdown 15.9R; not profitable in BOTH train and unseen test)
- **supertrend_flip@1.0 1h**: FORMALIZED → **BACKTESTING** (only 7 trades; only 6 unseen-test trades; not profitable in BOTH train and unseen test)
- **supertrend_flip@1.0 30m**: FORMALIZED → **BACKTESTING** (only 9 trades; avg -0.28R/trade (needs +0.10R); profit factor 0.55; only 6 unseen-test trades; not profitable in BOTH train and unseen test)
- **supertrend_flip@1.0 4h**: FORMALIZED → **BACKTESTING** (only 2 trades; only 2 unseen-test trades; not profitable in BOTH train and unseen test)
- **trend_pullback@1.0 15m**: FORMALIZED → **FAILED** (avg -0.12R/trade (needs +0.10R); profit factor 0.81; max drawdown 21.6R; not profitable in BOTH train and unseen test)
- **trend_pullback@1.0 1h**: FORMALIZED → **FAILED** (avg -0.28R/trade (needs +0.10R); profit factor 0.59; max drawdown 41.8R; not profitable in BOTH train and unseen test)
- **trend_pullback@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; max drawdown 13.4R; not profitable in BOTH train and unseen test)
- **trend_pullback@1.0 4h**: FORMALIZED → **FAILED** (avg -0.37R/trade (needs +0.10R); profit factor 0.43; max drawdown 24.5R; not profitable in BOTH train and unseen test)

## 2026-09-25 00:49 UTC
- **S5-SWEEP-MSS-FVG-5M@1.0 15m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S5-SWEEP-MSS-FVG-5M@1.0 30m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S6-OB-FVG-5M@1.0 15m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S6-OB-FVG-noSMC@1.0 15m**: BACKTESTING → **FAILED** (avg -0.21R/trade (needs +0.10R); profit factor 0.69; max drawdown 11.1R; not profitable in BOTH train and unseen test)
- **S7-SILVER-BULLET-5M@1.0 15m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP@1.0 1h**: BACKTESTING → **FAILED** (avg -0.12R/trade (needs +0.10R); profit factor 0.85; max drawdown 55.7R; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP@1.0 30m**: BACKTESTING → **FAILED** (not cost-viable: fees + slippage 0.26R per trade (stop must be ≥ 4x the round-trip cost); avg -0.53R/trade (needs +0.10R); profit factor 0.46; max drawdown 64.7R; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP-5M@1.0 30m**: FORMALIZED → **BACKTESTING** (not cost-viable: fees + slippage 0.86R per trade (stop must be ≥ 4x the round-trip cost); only 1 trades; avg -1.71R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP-noSMC@1.0 1h**: BACKTESTING → **FAILED** (avg -0.18R/trade (needs +0.10R); profit factor 0.78; max drawdown 182.4R; not profitable in BOTH train and unseen test)
- **S8-PDH-PDL-SWEEP-noSMC@1.0 30m**: BACKTESTING → **FAILED** (not cost-viable: fees + slippage 0.35R per trade (stop must be ≥ 4x the round-trip cost); avg -0.44R/trade (needs +0.10R); profit factor 0.55; max drawdown 280.8R; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 1h**: BACKTESTING → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.91; max drawdown 65.5R; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 4h**: BACKTESTING → **FAILED** (avg +0.04R/trade (needs +0.10R); profit factor 1.09; max drawdown 26.9R; not profitable in BOTH train and unseen test)
- **donchian_breakout@1.0 1h**: VALIDATION → **FAILED** (avg -0.06R/trade (needs +0.10R); profit factor 0.88; max drawdown 225.5R; not profitable in BOTH train and unseen test)
- **donchian_breakout@1.0 4h**: VALIDATION → **BACKTESTING** (avg +0.09R/trade (needs +0.10R); profit factor 1.20; max drawdown 25.3R)
- **ema_9_21_cross@1.0 15m**: BACKTESTING → **FAILED** (not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); avg -0.19R/trade (needs +0.10R); profit factor 0.68; max drawdown 94.2R; not profitable in BOTH train and unseen test)
- **ema_9_21_cross@1.0 1h**: BACKTESTING → **FAILED** (avg -0.13R/trade (needs +0.10R); profit factor 0.77; max drawdown 54.0R; not profitable in BOTH train and unseen test)
- **ema_9_21_cross@1.0 30m**: BACKTESTING → **FAILED** (avg -0.26R/trade (needs +0.10R); profit factor 0.58; max drawdown 91.2R; not profitable in BOTH train and unseen test)
- **liquidity_sweep_reversal@1.0 1h**: BACKTESTING → **FAILED** (avg -0.22R/trade (needs +0.10R); profit factor 0.64; max drawdown 73.6R; not profitable in BOTH train and unseen test)
- **liquidity_sweep_reversal@1.0 30m**: BACKTESTING → **FAILED** (not cost-viable: fees + slippage 0.29R per trade (stop must be ≥ 4x the round-trip cost); avg -0.44R/trade (needs +0.10R); profit factor 0.40; max drawdown 146.5R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 1h**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.98; max drawdown 33.9R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 30m**: BACKTESTING → **FAILED** (avg -0.19R/trade (needs +0.10R); profit factor 0.70; max drawdown 66.8R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: BACKTESTING → **FAILED** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; not profitable in BOTH train and unseen test)
- **supertrend_flip@1.0 1h**: BACKTESTING → **FAILED** (avg -0.14R/trade (needs +0.10R); profit factor 0.75; max drawdown 46.6R; not profitable in BOTH train and unseen test)
- **supertrend_flip@1.0 30m**: BACKTESTING → **FAILED** (avg -0.14R/trade (needs +0.10R); profit factor 0.75; max drawdown 24.9R; not profitable in BOTH train and unseen test)
- **supertrend_flip@1.0 4h**: BACKTESTING → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.95; max drawdown 18.2R; not profitable in BOTH train and unseen test)
- **trend_pullback@1.0 30m**: BACKTESTING → **FAILED** (avg -0.20R/trade (needs +0.10R); profit factor 0.68; max drawdown 711.9R; not profitable in BOTH train and unseen test)

## 2026-09-26 00:50 UTC
- **donchian_breakout@1.0 4h**: BACKTESTING → **FAILED** (BIASED - recursive on 1h: long: htf_up (489 of 78216 candles differ, first 2017-10-18 22:00); recursive on 1h: short: htf_down (108 of 78216 candles differ, first 2017-10-25 15:00))

## 2026-09-26 06:28 UTC
- **donchian_breakout@1.0 4h**: FAILED → **BACKTESTING** (max drawdown 22.5R)

## 2026-09-27 00:50 UTC
- **R4-BBRSI@1.0 1h**: FORMALIZED → **FAILED** (avg -0.29R/trade (needs +0.10R); profit factor 0.63; max drawdown 273.5R; not profitable in BOTH train and unseen test)
- **R4-BBRSI@1.0 30m**: FORMALIZED → **FAILED** (avg -0.32R/trade (needs +0.10R); profit factor 0.60; max drawdown 390.4R; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 1h**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; max drawdown 37.4R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT@1.0 1h**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.94; max drawdown 151.2R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT@1.0 30m**: FORMALIZED → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; max drawdown 69.3R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 23.7R)
- **macd_trend_cross@1.0 4h**: FAILED → **BACKTESTING** (only 26 trades; avg +0.04R/trade (needs +0.10R); profit factor 1.09; only 9 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-09-28 00:52 UTC
- **R4-CLUC@1.0 15m**: FORMALIZED → **FAILED** (avg -0.15R/trade (needs +0.10R); profit factor 0.79; max drawdown 22.0R; not profitable in BOTH train and unseen test)
- **R4-CLUC@1.0 30m**: FORMALIZED → **FAILED** (avg -0.17R/trade (needs +0.10R); profit factor 0.75; max drawdown 59.0R; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 1h**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.98; max drawdown 43.2R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.0 1h**: FORMALIZED → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.92; max drawdown 232.5R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.0 30m**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.94; max drawdown 101.7R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 23.7R)
- **donchian_breakout-VEXIT-VRVOL@1.0 1h**: FORMALIZED → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.92; max drawdown 215.6R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-VRVOL@1.0 30m**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.97; max drawdown 82.5R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-VRVOL@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 24.2R)
- **macd_trend_cross@1.0 4h**: BACKTESTING → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.91; only 9 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-09-29 00:53 UTC
- **macd_trend_cross@1.0 1h**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; max drawdown 24.1R; not profitable in BOTH train and unseen test)

## 2026-09-30 00:55 UTC
- **macd_trend_cross@1.0 1h**: BACKTESTING → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.96; max drawdown 31.6R; not profitable in BOTH train and unseen test)

## 2026-10-03 00:53 UTC
- **macd_trend_cross@1.0 1h**: FAILED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.08; max drawdown 25.0R; not profitable in BOTH train and unseen test)

## 2026-10-04 03:56 UTC
- **donchian_breakout-VEXIT-VRVOL-S4@1.0 1h**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.93; max drawdown 175.6R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-VRVOL-S4@1.0 30m**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.87; max drawdown 116.2R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-VRVOL-S4@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 19.0R)
- **macd_trend_cross@1.0 1h**: BACKTESTING → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.93; max drawdown 27.7R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: FAILED → **BACKTESTING** (only 29 trades; avg -0.03R/trade (needs +0.10R); profit factor 0.94; only 8 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-10-05 00:57 UTC
- **donchian_breakout-VEXIT-VRVOL-S4-S4@1.0 1h**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.93; max drawdown 175.6R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-VRVOL-S4-S4@1.0 30m**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.87; max drawdown 116.2R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-VRVOL-S4-S4@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 19.0R)
- **donchian_breakout-VEXIT-VRVOL-S5@1.0 1h**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.93; max drawdown 152.0R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-VRVOL-S5@1.0 30m**: FORMALIZED → **FAILED** (avg -0.06R/trade (needs +0.10R); profit factor 0.91; max drawdown 83.7R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-VRVOL-S5@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 20.0R)

## 2026-10-06 00:56 UTC
- **bb_squeeze_breakout@1.0 1h**: FAILED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.05; max drawdown 28.5R)

## 2026-10-07 00:58 UTC
- **PB-A-APLUS@1.0 5m**: FORMALIZED → **BACKTESTING** (only 63 trades; avg -0.24R/trade (needs +0.15R); profit factor 0.63; max drawdown 18.9R; not profitable in BOTH train and unseen test)
- **PB-A-GRADED@1.0 5m**: FORMALIZED → **BACKTESTING** (only 77 trades; avg -0.22R/trade (needs +0.15R); profit factor 0.64; max drawdown 21.4R; not profitable in BOTH train and unseen test)
- **PB-A-PULLBACK@1.0 5m**: FORMALIZED → **BACKTESTING** (only 15 trades; avg -0.14R/trade (needs +0.15R); profit factor 0.78; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-A-PULLBACK-CVD@1.0 5m**: FORMALIZED → **BACKTESTING** (only 12 trades; avg -0.01R/trade (needs +0.15R); profit factor 0.98; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-A-PULLBACK-LDN@1.0 5m**: FORMALIZED → **BACKTESTING** (only 26 trades; avg -0.34R/trade (needs +0.15R); profit factor 0.53; max drawdown 14.6R; only 6 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 15m**: FORMALIZED → **BACKTESTING** (only 96 trades; avg -0.21R/trade (needs +0.15R); profit factor 0.64; max drawdown 22.0R; not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 5m**: FORMALIZED → **FAILED** (avg -0.18R/trade (needs +0.15R); profit factor 0.63; max drawdown 49.2R; not profitable in BOTH train and unseen test)
- **PB-B-GRADED@1.0 15m**: FORMALIZED → **FAILED** (avg -0.22R/trade (needs +0.15R); profit factor 0.62; max drawdown 101.0R; not profitable in BOTH train and unseen test)
- **PB-B-GRADED@1.0 5m**: FORMALIZED → **FAILED** (avg -0.16R/trade (needs +0.15R); profit factor 0.65; max drawdown 182.9R; not profitable in BOTH train and unseen test)
- **PB-B-SWEEP@1.0 5m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.59R per trade (stop must be ≥ 4x the round-trip cost); avg -0.62R/trade (needs +0.15R); profit factor 0.25; max drawdown 651.0R; not profitable in BOTH train and unseen test)
- **PB-B-SWEEP-15M@1.0 15m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.44R per trade (stop must be ≥ 4x the round-trip cost); avg -0.48R/trade (needs +0.15R); profit factor 0.37; max drawdown 120.7R; not profitable in BOTH train and unseen test)
- **PB-B-SWEEP-LIMIT@1.0 5m**: FORMALIZED → **FAILED** (avg -0.17R/trade (needs +0.15R); profit factor 0.64; max drawdown 53.8R; not profitable in BOTH train and unseen test)
- **PB-B-SWEEP-noCVD@1.0 5m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-C-APLUS@1.0 5m**: FORMALIZED → **BACKTESTING** (only 1 trades; avg -0.64R/trade (needs +0.15R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-C-BREAKOUT@1.0 5m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-C-BREAKOUT-W20@1.0 5m**: FORMALIZED → **BACKTESTING** (not cost-viable: fees + slippage 0.85R per trade (stop must be ≥ 4x the round-trip cost); only 1 trades; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-C-BREAKOUT-noCVD@1.0 5m**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.15R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-C-GRADED@1.0 5m**: FORMALIZED → **BACKTESTING** (only 10 trades; avg -0.50R/trade (needs +0.15R); profit factor 0.34; only 2 unseen-test trades; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT@1.0 15m**: FORMALIZED → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.92; max drawdown 59.5R; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.09R/trade (needs +0.10R); profit factor 1.15; max drawdown 50.8R)
- **TRD-H4-BREAKOUT@1.0 30m**: FORMALIZED → **BACKTESTING** (max drawdown 17.6R)
- **TRD-H4-BREAKOUT@1.0 5m**: FORMALIZED → **FAILED** (avg -0.10R/trade (needs +0.10R); profit factor 0.86; max drawdown 185.3R; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-noT4@1.0 15m**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.87; max drawdown 246.7R; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-noT4@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; max drawdown 93.8R)
- **TRD-H4-BREAKOUT-noT4@1.0 30m**: FORMALIZED → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; max drawdown 74.7R; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-noT4@1.0 5m**: FORMALIZED → **FAILED** (avg -0.13R/trade (needs +0.10R); profit factor 0.83; max drawdown 602.0R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.06R/trade (needs +0.10R); profit factor 1.10; max drawdown 56.0R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK@1.0 1h**: FORMALIZED → **FAILED** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; max drawdown 34.6R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; max drawdown 58.0R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK@1.0 5m**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.93; max drawdown 221.8R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-noT4@1.0 15m**: FORMALIZED → **FAILED** (avg -0.06R/trade (needs +0.10R); profit factor 0.92; max drawdown 286.8R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-noT4@1.0 1h**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.97; max drawdown 189.3R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-noT4@1.0 30m**: FORMALIZED → **FAILED** (avg -0.07R/trade (needs +0.10R); profit factor 0.90; max drawdown 180.3R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-noT4@1.0 5m**: FORMALIZED → **FAILED** (avg -0.11R/trade (needs +0.10R); profit factor 0.84; max drawdown 872.7R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.1 1h**: FORMALIZED → **FAILED** (avg -0.03R/trade (needs +0.12R); profit factor 0.96; max drawdown 141.0R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.1 30m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.12R); profit factor 1.02; max drawdown 55.2R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.1 4h**: FORMALIZED → **BACKTESTING** (max drawdown 17.3R)
- **macd_trend_cross@1.0 4h**: BACKTESTING → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.95; only 9 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-10-08 00:58 UTC
- **PB-B-APLUS@1.0 15m**: BACKTESTING → **FAILED** (avg -0.18R/trade (needs +0.15R); profit factor 0.68; max drawdown 20.3R; not profitable in BOTH train and unseen test)
- **S5-SWEEP-MSS-FVG-noSMC@1.0 15m**: BACKTESTING → **FAILED** (not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK@1.0 1h**: FAILED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.07; max drawdown 40.4R)
- **TRD-H4-PULLBACK@1.0 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; max drawdown 72.4R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.1 30m**: BACKTESTING → **FAILED** (avg -0.02R/trade (needs +0.12R); profit factor 0.98; max drawdown 71.7R; not profitable in BOTH train and unseen test)

## 2026-10-09 01:00 UTC
- **TRD-H4-PULLBACK@1.0 1h**: BACKTESTING → **FAILED** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; max drawdown 51.1R; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 1h**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; max drawdown 44.3R; not profitable in BOTH train and unseen test)

## 2026-10-10 00:59 UTC
- **P01-BREAKOUT-V1@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 24.3R)
- **P01-BREAKOUT-V2@1.0 15m**: FORMALIZED → **FAILED** (avg -0.06R/trade (needs +0.10R); profit factor 0.91; max drawdown 116.0R; not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2@1.0 1h**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.96; max drawdown 100.0R; not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; max drawdown 56.0R; not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V3@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 12.9R)
- **P01-BREAKOUT-V4@1.0 4h**: FORMALIZED → **BACKTESTING** (max drawdown 24.7R)
- **P01-BREAKOUT-V5@1.0 15m**: FORMALIZED → **FAILED** (avg -0.15R/trade (needs +0.10R); profit factor 0.79; max drawdown 461.9R; not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V5@1.0 1h**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.96; max drawdown 226.0R; not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V5@1.0 30m**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.86; max drawdown 207.3R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V1@1.0 4h**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.96; max drawdown 23.4R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V2@1.0 15m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.28R per trade (stop must be ≥ 4x the round-trip cost); avg -0.21R/trade (needs +0.10R); profit factor 0.70; max drawdown 693.9R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V2@1.0 1h**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.86; max drawdown 236.6R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.14R/trade (needs +0.10R); profit factor 0.80; max drawdown 236.7R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V3@1.0 4h**: FORMALIZED → **FAILED** (avg -0.26R/trade (needs +0.10R); profit factor 0.62; max drawdown 30.9R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V4@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.10R/trade (needs +0.10R); profit factor 1.14; max drawdown 19.3R)
- **P02-EMA-PULLBACK-V5@1.0 15m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.31R per trade (stop must be ≥ 4x the round-trip cost); avg -0.26R/trade (needs +0.10R); profit factor 0.65; max drawdown 1817.7R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V5@1.0 1h**: FORMALIZED → **FAILED** (avg -0.11R/trade (needs +0.10R); profit factor 0.83; max drawdown 569.3R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V5@1.0 30m**: FORMALIZED → **FAILED** (avg -0.16R/trade (needs +0.10R); profit factor 0.77; max drawdown 602.5R; not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 15m**: FAILED → **BACKTESTING** (only 34 trades; avg -0.49R/trade (needs +0.15R); profit factor 0.28; max drawdown 18.5R; not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 5m**: FAILED → **BACKTESTING** (only 67 trades; avg -0.12R/trade (needs +0.15R); profit factor 0.73; not profitable in BOTH train and unseen test)
- **PB-B-SWEEP-LIMIT@1.0 5m**: FAILED → **BACKTESTING** (only 90 trades; avg -0.10R/trade (needs +0.15R); profit factor 0.77; max drawdown 10.6R; not profitable in BOTH train and unseen test)
- **S5-SWEEP-MSS-FVG-noSMC@1.0 15m**: FAILED → **BACKTESTING** (only 22 trades; avg -0.04R/trade (needs +0.10R); profit factor 0.92; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT@1.0 15m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; max drawdown 34.3R; not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 1h**: FAILED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.04; max drawdown 22.7R)
- **donchian_breakout-VEXIT-S4@1.1 30m**: FAILED → **BACKTESTING** (avg +0.03R/trade (needs +0.12R); profit factor 1.05; max drawdown 33.6R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 1h**: FAILED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.06; max drawdown 24.0R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: FAILED → **BACKTESTING** (only 27 trades; avg -0.10R/trade (needs +0.10R); profit factor 0.81; only 8 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-10-11 00:58 UTC
- **P02-EMA-PULLBACK-V4-S6@1.0 4h**: FORMALIZED → **BACKTESTING** (recovery factor 2.66 (net +52.9R / max drawdown 19.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.1R - limit 17R)
- **P03-FIB-PULLBACK-V1@1.0 4h**: FORMALIZED → **FAILED** (avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.50 (net -20.9R / max drawdown 41.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.6R - limit 17R; not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V2@1.0 15m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.25R per trade (stop must be ≥ 4x the round-trip cost); avg -0.23R/trade (needs +0.10R); profit factor 0.70; recovery factor -0.96 (net -1112.5R / max drawdown 1161.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.9R - limit 17R; longest drawdown 1830 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V2@1.0 1h**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.99 (net -212.0R / max drawdown 215.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 37.4R - limit 17R; longest drawdown 3264 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.14R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.97 (net -403.5R / max drawdown 414.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.4R - limit 17R; longest drawdown 1825 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V3@1.0 4h**: FORMALIZED → **FAILED** (avg -0.14R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.78 (net -12.6R / max drawdown 16.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.8R - limit 17R; longest drawdown 2120 days = 69% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V4@1.0 4h**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.13 (net -6.2R / max drawdown 47.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.3R - limit 17R; longest drawdown 2013 days = 62% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V5@1.0 15m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.28R per trade (stop must be ≥ 4x the round-trip cost); avg -0.28R/trade (needs +0.10R); profit factor 0.66; recovery factor -1.00 (net -2901.2R / max drawdown 2912.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 52.7R - limit 17R; longest drawdown 1830 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V5@1.0 1h**: FORMALIZED → **FAILED** (avg -0.12R/trade (needs +0.10R); profit factor 0.83; recovery factor -0.98 (net -623.5R / max drawdown 638.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.4R - limit 17R; longest drawdown 3056 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V5@1.0 30m**: FORMALIZED → **FAILED** (avg -0.19R/trade (needs +0.10R); profit factor 0.75; recovery factor -1.00 (net -1169.7R / max drawdown 1175.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 46.0R - limit 17R; longest drawdown 1826 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V1@1.0 4h**: FORMALIZED → **FAILED** (profit factor 1.18; recovery factor 1.28 (net +43.3R / max drawdown 33.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.3R - limit 17R; not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V2@1.0 15m**: FORMALIZED → **FAILED** (avg -0.08R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.83 (net -180.9R / max drawdown 216.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.4R - limit 17R; longest drawdown 1829 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V2@1.0 1h**: FORMALIZED → **FAILED** (avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.42 (net -39.2R / max drawdown 92.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.4R - limit 17R; longest drawdown 2003 days = 61% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.45 (net -52.1R / max drawdown 115.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.9R - limit 17R; longest drawdown 1797 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V3@1.0 4h**: FORMALIZED → **BACKTESTING** (recovery factor 2.73 (net +29.2R / max drawdown 10.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 19.5R - limit 17R)
- **P04-MACD-SUPERTREND-V4@1.0 4h**: FORMALIZED → **FAILED** (recovery factor 1.52 (net +50.0R / max drawdown 32.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.8R - limit 17R; not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V5@1.0 15m**: FORMALIZED → **FAILED** (avg -0.13R/trade (needs +0.10R); profit factor 0.82; recovery factor -0.95 (net -676.7R / max drawdown 715.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 42.0R - limit 17R; longest drawdown 1829 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V5@1.0 1h**: FORMALIZED → **FAILED** (avg -0.10R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.87 (net -238.2R / max drawdown 273.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.2R - limit 17R; longest drawdown 2130 days = 64% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V5@1.0 30m**: FORMALIZED → **FAILED** (avg -0.11R/trade (needs +0.10R); profit factor 0.85; recovery factor -0.85 (net -356.4R / max drawdown 417.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.2R - limit 17R; longest drawdown 1794 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 5m**: BACKTESTING → **FAILED** (avg -0.14R/trade (needs +0.15R); profit factor 0.72; max drawdown 29.9R; longest drawdown 684 days = 96% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **PB-B-SWEEP-LIMIT@1.0 5m**: BACKTESTING → **FAILED** (avg -0.13R/trade (needs +0.15R); profit factor 0.73; max drawdown 33.8R; longest drawdown 684 days = 96% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT@1.0 15m**: BACKTESTING → **FAILED** (avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.49 (net -31.9R / max drawdown 64.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.6R - limit 17R; longest drawdown 1562 days = 87% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK@1.0 15m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.10 (net -12.6R / max drawdown 121.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.3R - limit 17R; longest drawdown 1818 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4@1.1 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.12R); profit factor 0.99; recovery factor -0.10 (net -7.3R / max drawdown 73.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.2R - limit 17R; longest drawdown 1719 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.1 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **macd_trend_cross@1.0 1h**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.03 (net -0.8R / max drawdown 25.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.2R - limit 17R; longest drawdown 1862 days = 58% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-10-12 01:01 UTC
- **P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.45 (net +10.5R / max drawdown 23.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.7R - limit 17R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V4-S6-S6@1.0 4h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 26.6R - limit 17R)
- **P05-RANGE-REVERSAL-V1@1.0 4h**: FORMALIZED → **FAILED** (avg -0.14R/trade (needs +0.10R); profit factor 0.74; max drawdown 57.6R; longest drawdown 3249 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P05-RANGE-REVERSAL-V2@1.0 15m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.29R per trade (stop must be ≥ 4x the round-trip cost); avg -0.38R/trade (needs +0.10R); profit factor 0.45; max drawdown 3960.2R; longest drawdown 1829 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P05-RANGE-REVERSAL-V2@1.0 1h**: FORMALIZED → **FAILED** (avg -0.23R/trade (needs +0.10R); profit factor 0.59; max drawdown 335.0R; longest drawdown 3306 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P05-RANGE-REVERSAL-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.26R/trade (needs +0.10R); profit factor 0.57; max drawdown 1109.4R; longest drawdown 1659 days = 91% of the tested period (limit 60%); loss clustering: 18 losses in a row as it happened, random orders stay at or below 16 in 95% of cases; not profitable in BOTH train and unseen test)
- **P05-RANGE-REVERSAL-V3@1.0 4h**: FORMALIZED → **FAILED** (avg -0.13R/trade (needs +0.10R); profit factor 0.74; max drawdown 14.4R; longest drawdown 2574 days = 83% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P05-RANGE-REVERSAL-V4@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.05R/trade (needs +0.10R); profit factor 1.07; max drawdown 25.3R)
- **P06-VWAP-REVERSION-V1@1.0 4h**: FORMALIZED → **BACKTESTING** (only 1 trades; avg -1.09R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **P06-VWAP-REVERSION-V2@1.0 15m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.27R per trade (stop must be ≥ 4x the round-trip cost); avg -0.34R/trade (needs +0.10R); profit factor 0.56; max drawdown 1312.2R; longest drawdown 1822 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P06-VWAP-REVERSION-V2@1.0 1h**: FORMALIZED → **FAILED** (avg -0.20R/trade (needs +0.10R); profit factor 0.55; max drawdown 19.4R; longest drawdown 3296 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P06-VWAP-REVERSION-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.23R/trade (needs +0.10R); profit factor 0.64; max drawdown 232.5R; longest drawdown 1671 days = 92% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P06-VWAP-REVERSION-V3@1.0 4h**: FORMALIZED → **BACKTESTING** (only 0 trades; avg +0.00R/trade (needs +0.10R); profit factor 0.00; only 0 unseen-test trades; not profitable in BOTH train and unseen test)
- **P06-VWAP-REVERSION-V4@1.0 4h**: FORMALIZED → **BACKTESTING** (only 1 trades; avg -1.09R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3@1.0 15m**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.43 (net -35.7R / max drawdown 83.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.7R - limit 17R; longest drawdown 1708 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 22.0R - limit 17R)
- **TRD-H4-BREAKOUT-S3@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.06 (net +4.2R / max drawdown 76.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.5R - limit 17R; longest drawdown 1709 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3@1.0 5m**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.81 (net -70.3R / max drawdown 86.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.2R - limit 17R; longest drawdown 679 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-10-13 01:02 UTC
- **P07-SQUEEZE-RETEST-V1@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.52 (net +18.2R / max drawdown 35.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.8R - limit 17R; not profitable in BOTH train and unseen test)
- **P07-SQUEEZE-RETEST-V2@1.0 15m**: FORMALIZED → **FAILED** (avg -0.22R/trade (needs +0.10R); profit factor 0.70; recovery factor -0.96 (net -377.3R / max drawdown 391.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 47.4R - limit 17R; longest drawdown 1692 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P07-SQUEEZE-RETEST-V2@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.25 (net +15.4R / max drawdown 62.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.7R - limit 17R)
- **P07-SQUEEZE-RETEST-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.11R/trade (needs +0.10R); profit factor 0.84; recovery factor -0.80 (net -94.0R / max drawdown 117.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 38.8R - limit 17R; longest drawdown 1719 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P07-SQUEEZE-RETEST-V3@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.05R/trade (needs +0.10R); profit factor 1.09; recovery factor 0.69 (net +13.3R / max drawdown 19.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.3R - limit 17R)
- **P07-SQUEEZE-RETEST-V4@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.06R/trade (needs +0.10R); profit factor 1.09; recovery factor 1.19 (net +44.8R / max drawdown 37.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.5R - limit 17R; not profitable in BOTH train and unseen test)
- **P07-SQUEEZE-RETEST-V5@1.0 15m**: FORMALIZED → **FAILED** (avg -0.25R/trade (needs +0.10R); profit factor 0.67; recovery factor -0.99 (net -945.0R / max drawdown 953.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 50.8R - limit 17R; longest drawdown 1822 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P07-SQUEEZE-RETEST-V5@1.0 1h**: FORMALIZED → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.55 (net -114.9R / max drawdown 209.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.1R - limit 17R; longest drawdown 2057 days = 62% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P07-SQUEEZE-RETEST-V5@1.0 30m**: FORMALIZED → **FAILED** (avg -0.17R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.96 (net -326.2R / max drawdown 340.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.6R - limit 17R; longest drawdown 1719 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P08-SESSION-BREAKOUT-V1@1.0 1h**: FORMALIZED → **FAILED** (avg -0.08R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.73 (net -94.8R / max drawdown 129.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.1R - limit 17R; longest drawdown 3138 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P08-SESSION-BREAKOUT-V2@1.0 15m**: FORMALIZED → **FAILED** (avg -0.22R/trade (needs +0.10R); profit factor 0.72; recovery factor -0.96 (net -182.4R / max drawdown 190.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 49.1R - limit 17R; longest drawdown 1799 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P08-SESSION-BREAKOUT-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.13R/trade (needs +0.10R); profit factor 0.82; recovery factor -0.84 (net -90.5R / max drawdown 107.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.0R - limit 17R; longest drawdown 1779 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P08-SESSION-BREAKOUT-V3@1.0 1h**: FORMALIZED → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.92; recovery factor -0.84 (net -21.6R / max drawdown 25.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.3R - limit 17R; longest drawdown 2000 days = 64% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P08-SESSION-BREAKOUT-V4@1.0 1h**: FORMALIZED → **FAILED** (avg -0.08R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.67 (net -94.6R / max drawdown 142.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.1R - limit 17R; longest drawdown 3168 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P08-SESSION-BREAKOUT-V5@1.0 15m**: FORMALIZED → **FAILED** (not cost-viable: fees + slippage 0.25R per trade (stop must be ≥ 4x the round-trip cost); avg -0.26R/trade (needs +0.10R); profit factor 0.67; recovery factor -0.97 (net -489.3R / max drawdown 505.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 50.5R - limit 17R; longest drawdown 1793 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P08-SESSION-BREAKOUT-V5@1.0 30m**: FORMALIZED → **FAILED** (avg -0.19R/trade (needs +0.10R); profit factor 0.73; recovery factor -0.97 (net -312.7R / max drawdown 321.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.5R - limit 17R; longest drawdown 1795 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.10 (net +3.6R / max drawdown 37.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.4R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 1h**: FORMALIZED → **BACKTESTING** (recovery factor 2.88 (net +85.3R / max drawdown 29.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.7R - limit 17R)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 30m**: FORMALIZED → **BACKTESTING** (recovery factor 2.32 (net +76.9R / max drawdown 33.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 19.9R - limit 17R)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 5m**: FORMALIZED → **FAILED** (avg -0.18R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.91 (net -180.0R / max drawdown 196.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.1R - limit 17R; longest drawdown 713 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-10-14 01:13 UTC
- **P09-SWEEP-MSS-V1@1.0 4h**: FORMALIZED → **BACKTESTING** (only 4 trades; avg -0.62R/trade (needs +0.10R); profit factor 0.22; longest drawdown 3019 days = 100% of the tested period (limit 60%); only 2 unseen-test trades; not profitable in BOTH train and unseen test)
- **P09-SWEEP-MSS-V2@1.0 15m**: FORMALIZED → **FAILED** (avg -0.25R/trade (needs +0.10R); profit factor 0.62; max drawdown 32.1R; not profitable in BOTH train and unseen test)
- **P09-SWEEP-MSS-V2@1.0 1h**: FORMALIZED → **BACKTESTING** (only 13 trades; longest drawdown 2823 days = 90% of the tested period (limit 60%); only 5 unseen-test trades; not profitable in BOTH train and unseen test)
- **P09-SWEEP-MSS-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.92; not profitable in BOTH train and unseen test)
- **P09-SWEEP-MSS-V3@1.0 4h**: FORMALIZED → **BACKTESTING** (only 1 trades; avg -1.02R/trade (needs +0.10R); profit factor 0.00; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **P09-SWEEP-MSS-V4@1.0 4h**: FORMALIZED → **BACKTESTING** (only 4 trades; avg -0.38R/trade (needs +0.10R); profit factor 0.51; longest drawdown 3019 days = 100% of the tested period (limit 60%); only 2 unseen-test trades; not profitable in BOTH train and unseen test)
- **P09-SWEEP-MSS-V5@1.0 15m**: FORMALIZED → **FAILED** (avg -0.28R/trade (needs +0.10R); profit factor 0.59; max drawdown 67.3R; not profitable in BOTH train and unseen test)
- **P09-SWEEP-MSS-V5@1.0 1h**: FORMALIZED → **FAILED** (avg -0.18R/trade (needs +0.10R); profit factor 0.70; longest drawdown 3139 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P09-SWEEP-MSS-V5@1.0 30m**: FORMALIZED → **FAILED** (avg -0.29R/trade (needs +0.10R); profit factor 0.58; max drawdown 31.9R; longest drawdown 1782 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **P10-CROWDING-FADE-V1@1.0 4h**: FORMALIZED → **BACKTESTING** (only 1 trades; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **P10-CROWDING-FADE-V2@1.0 15m**: FORMALIZED → **BACKTESTING** (only 7 trades; avg -0.20R/trade (needs +0.10R); profit factor 0.69; longest drawdown 6 days = 100% of the tested period (limit 60%); only 7 unseen-test trades; not profitable in BOTH train and unseen test)
- **P10-CROWDING-FADE-V2@1.0 1h**: FORMALIZED → **BACKTESTING** (only 2 trades; only 2 unseen-test trades; not profitable in BOTH train and unseen test)
- **P10-CROWDING-FADE-V2@1.0 30m**: FORMALIZED → **BACKTESTING** (only 6 trades; longest drawdown 10 days = 62% of the tested period (limit 60%); only 6 unseen-test trades; not profitable in BOTH train and unseen test)
- **P10-CROWDING-FADE-V3@1.0 4h**: FORMALIZED → **BACKTESTING** (only 1 trades; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **P10-CROWDING-FADE-V4@1.0 4h**: FORMALIZED → **BACKTESTING** (only 1 trades; only 1 unseen-test trades; not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 15m**: BACKTESTING → **FAILED** (avg -0.24R/trade (needs +0.15R); profit factor 0.59; max drawdown 25.9R; longest drawdown 686 days = 95% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **S5-SWEEP-MSS-FVG-noSMC@1.0 15m**: BACKTESTING → **FAILED** (not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-FDISP@1.0 15m**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.41 (net -16.1R / max drawdown 39.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.3R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-FDISP@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 22.5R - limit 17R)
- **TRD-H4-BREAKOUT-FDISP@1.0 30m**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.6R - limit 17R)
- **TRD-H4-BREAKOUT-FDISP@1.0 5m**: FORMALIZED → **FAILED** (avg -0.18R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.91 (net -196.3R / max drawdown 215.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 43.7R - limit 17R; longest drawdown 713 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 15m**: BACKTESTING → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.34 (net -13.7R / max drawdown 40.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.9R - limit 17R; longest drawdown 1602 days = 89% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.1 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.12R); profit factor 1.01; recovery factor 0.07 (net +5.0R / max drawdown 71.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.8R - limit 17R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: BACKTESTING → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.14 (net -0.8R / max drawdown 5.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.0R - limit 17R; longest drawdown 1985 days = 61% of the tested period (limit 55%); only 9 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-10-15 01:11 UTC
- **P11-MOMENTUM-C@1.0 30m**: FORMALIZED → **FAILED** (avg -0.19R/trade (needs +0.10R); profit factor 0.75; recovery factor -0.99 (net -2200.5R / max drawdown 2229.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.4R - limit 17R; longest drawdown 1784 days = 98% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P11-MOMENTUM-V1@1.0 30m**: FORMALIZED → **FAILED** (avg -0.22R/trade (needs +0.10R); profit factor 0.70; recovery factor -0.98 (net -944.0R / max drawdown 961.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 48.2R - limit 17R; longest drawdown 1812 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P11-MOMENTUM-V2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.26R/trade (needs +0.10R); profit factor 0.66; recovery factor -0.97 (net -291.6R / max drawdown 299.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 52.2R - limit 17R; longest drawdown 1791 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P11-MOMENTUM-V3@1.0 1h**: FORMALIZED → **FAILED** (avg -0.13R/trade (needs +0.10R); profit factor 0.81; recovery factor -0.92 (net -337.5R / max drawdown 368.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.6R - limit 17R; longest drawdown 2940 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P11-MOMENTUM-V4@1.0 30m**: FORMALIZED → **FAILED** (avg -0.27R/trade (needs +0.10R); profit factor 0.65; recovery factor -1.00 (net -1093.0R / max drawdown 1093.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 52.9R - limit 17R; longest drawdown 1822 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P12-LEADER-C@1.0 4h**: FORMALIZED → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.08 (net -8.4R / max drawdown 111.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.6R - limit 17R; not profitable in BOTH train and unseen test)
- **P12-LEADER-V1@1.0 4h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.8R - limit 17R)
- **P12-LEADER-V2@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 3.45 of the average trade, needs 3.67 after 416 trials; ±20% test: look 3→2 gives +0.00R; HIGH OVERFITTING RISK: 51% of the profit from window 2)
- **P12-LEADER-V3@1.0 1h**: FORMALIZED → **FAILED** (avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.51 (net -26.0R / max drawdown 51.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.1R - limit 17R; longest drawdown 2661 days = 87% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 15m**: FAILED → **BACKTESTING** (only 80 trades; avg -0.14R/trade (needs +0.15R); profit factor 0.74; max drawdown 17.8R; longest drawdown 686 days = 95% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **S5-SWEEP-MSS-FVG-noSMC@1.0 15m**: FAILED → **BACKTESTING** (only 29 trades; avg +0.07R/trade (needs +0.10R); profit factor 1.14; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 15m**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.10 (net +3.6R / max drawdown 37.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.4R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.1 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.12R); profit factor 0.99; recovery factor -0.09 (net -6.6R / max drawdown 73.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R; longest drawdown 1719 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: FAILED → **BACKTESTING** (only 29 trades; avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.11 (net -0.5R / max drawdown 4.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R; only 8 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-10-16 01:10 UTC
- **P01-BREAKOUT-V2@1.0 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.08 (net -7.2R / max drawdown 86.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 1620 days = 89% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-10-18 01:12 UTC
- **P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 4h**: FORMALIZED → **BACKTESTING** (profit factor 1.16; recovery factor 2.55 (net +184.6R / max drawdown 72.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.3R - limit 17R)

## 2026-10-19 01:14 UTC
- **TRD-H4-BREAKOUT-FDISP-FNOTEXT@1.0 15m**: FORMALIZED → **FAILED** (avg -0.15R/trade (needs +0.10R); profit factor 0.80; recovery factor -0.69 (net -30.2R / max drawdown 44.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 42.4R - limit 17R; longest drawdown 1794 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-FDISP-FNOTEXT@1.0 1h**: FORMALIZED → **FAILED** (avg -0.29R/trade (needs +0.10R); profit factor 0.59; recovery factor -0.73 (net -17.1R / max drawdown 23.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 51.2R - limit 17R; longest drawdown 3219 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-FDISP-FNOTEXT@1.0 30m**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 2.29 of the average trade, needs 3.69 after 442 trials; HIGH OVERFITTING RISK: 63% of the profit from window 5)
- **TRD-H4-BREAKOUT-FDISP-FNOTEXT@1.0 5m**: FORMALIZED → **FAILED** (avg -0.27R/trade (needs +0.10R); profit factor 0.65; recovery factor -1.00 (net -72.7R / max drawdown 72.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 50.9R - limit 17R; longest drawdown 691 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-FDISP-S2@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.39 (net +20.8R / max drawdown 54.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.4R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-FDISP-S2@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 20.7R - limit 17R)
- **TRD-H4-BREAKOUT-FDISP-S2@1.0 30m**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.0R - limit 17R)
- **TRD-H4-BREAKOUT-FDISP-S2@1.0 5m**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.93 (net -127.2R / max drawdown 137.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.9R - limit 17R; longest drawdown 707 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP-S2@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.06; recovery factor 0.62 (net +39.7R / max drawdown 63.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.0R - limit 17R; longest drawdown 1275 days = 71% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP-S2@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 20.7R - limit 17R)
- **TRD-H4-BREAKOUT-S3-FDISP-S2@1.0 30m**: FORMALIZED → **BACKTESTING** (recovery factor 2.33 (net +81.9R / max drawdown 35.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.4R - limit 17R)
- **TRD-H4-BREAKOUT-S3-FDISP-S2@1.0 5m**: FORMALIZED → **FAILED** (avg -0.06R/trade (needs +0.10R); profit factor 0.91; recovery factor -0.69 (net -88.0R / max drawdown 128.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.2R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-10-20 01:15 UTC
- **P09-SWEEP-MSS-V2@1.0 30m**: FAILED → **BACKTESTING** (only 28 trades; avg -0.07R/trade (needs +0.10R); profit factor 0.89; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT@1.0 15m**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.88; recovery factor -0.49 (net -18.8R / max drawdown 38.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.9R - limit 17R; longest drawdown 1794 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT@1.0 1h**: FORMALIZED → **FAILED** (avg -0.20R/trade (needs +0.10R); profit factor 0.71; recovery factor -0.57 (net -14.4R / max drawdown 25.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.6R - limit 17R; longest drawdown 2440 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT@1.0 30m**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 2.48 of the average trade, needs 3.69 after 450 trials; HIGH OVERFITTING RISK: 59% of the profit from window 5)
- **TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT@1.0 5m**: FORMALIZED → **FAILED** (avg -0.26R/trade (needs +0.10R); profit factor 0.66; recovery factor -0.93 (net -79.4R / max drawdown 85.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 51.4R - limit 17R; longest drawdown 691 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-10-21 01:16 UTC
- **donchian_breakout-VEXIT-FDISP@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.39 (net +26.2R / max drawdown 66.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.4R - limit 17R)
- **donchian_breakout-VEXIT-FDISP@1.0 30m**: FORMALIZED → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.13 (net -9.6R / max drawdown 75.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.5R - limit 17R; longest drawdown 1588 days = 88% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-10-24 01:21 UTC
- **TRD-H4-PULLBACK@1.0 15m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.00 (net +0.5R / max drawdown 108.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.2R - limit 17R; longest drawdown 1706 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-10-25 01:12 UTC
- **P07-SQUEEZE-RETEST-V4-S2@1.0 4h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 24.7R - limit 17R)

## 2026-10-26 05:13 UTC
- **P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.06R/trade (needs +0.10R); profit factor 1.09; recovery factor 0.87 (net +23.4R / max drawdown 27.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.7R - limit 17R)
- **S5-SWEEP-MSS-FVG-noSMC@1.0 15m**: BACKTESTING → **FAILED** (avg +0.05R/trade (needs +0.10R); profit factor 1.10; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-S2@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.05R/trade (needs +0.10R); profit factor 1.09; recovery factor 2.18 (net +142.8R / max drawdown 65.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.9R - limit 17R; longest drawdown 1326 days = 73% of the tested period (limit 55%))
- **TRD-H4-PULLBACK-S2@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 19.1R - limit 17R)
- **TRD-H4-PULLBACK-S2@1.0 30m**: FORMALIZED → **BACKTESTING** (profit factor 1.19; Monte Carlo 95% worst drawdown per 100 trades 21.3R - limit 17R)
- **TRD-H4-PULLBACK-S2@1.0 5m**: FORMALIZED → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.16 (net -23.4R / max drawdown 142.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.5R - limit 17R; longest drawdown 626 days = 87% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.05 (net +2.5R / max drawdown 55.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.5R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 1.11 (net +47.3R / max drawdown 42.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.4R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 3.62 of the average trade, needs 3.71 after 474 trials; HIGH OVERFITTING RISK: 53% of the profit from window 5)

## 2026-10-27 05:31 UTC
- **P01-BREAKOUT-V2-FDISP@1.0 15m**: FORMALIZED → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.61 (net -63.0R / max drawdown 103.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.2R - limit 17R; longest drawdown 1737 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2-FDISP@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.24 (net +9.5R / max drawdown 40.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.9R - limit 17R; not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2-FDISP@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.34 (net +20.9R / max drawdown 62.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.5R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-10-28 06:13 UTC
- **P11-MOMENTUM-V1-FDISP@1.0 30m**: FORMALIZED → **FAILED** (avg -0.23R/trade (needs +0.10R); profit factor 0.69; recovery factor -0.96 (net -554.7R / max drawdown 578.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 48.2R - limit 17R; longest drawdown 1636 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P13-TURTLE-C@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **P13-TURTLE-V1@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 3.41 of the average trade, needs 3.71 after 490 trials; HIGH OVERFITTING RISK: 50% of the profit from window 2)
- **P13-TURTLE-V2@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 3.11 of the average trade, needs 3.71 after 490 trials)
- **P13-TURTLE-V3@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 3.07 of the average trade, needs 3.71 after 490 trials)

## 2026-10-30 06:22 UTC
- **donchian_breakout-VEXIT-S4@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4-FDISP@1.0 1h**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.01 (net -0.5R / max drawdown 55.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: VALIDATION → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.2R - limit 17R)

## 2026-10-31 06:13 UTC
- **P09-SWEEP-MSS-V2@1.0 30m**: BACKTESTING → **VALIDATION** (Monte Carlo: 95% worst drawdown 9.8R over 1000 shuffles of 38 trades - above the 8R limit; multiple-testing bar: t-statistic 0.69 of the average trade, needs 3.71 after 490 trials; edge on 2 coin(s), needs 3; ±20% test: k 5→6 gives -0.01R; HIGH OVERFITTING RISK: 52% of the profit from ENA; 85% of the profit from window 3)
- **PB-B-APLUS@1.0 15m**: BACKTESTING → **FAILED** (avg -0.17R/trade (needs +0.15R); profit factor 0.71; max drawdown 27.1R; longest drawdown 712 days = 98% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **S7-SILVER-BULLET-noSMC@1.0 15m**: BACKTESTING → **FAILED** (not cost-viable: fees + slippage 0.28R per trade (stop must be ≥ 4x the round-trip cost); longest drawdown 944 days = 60% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 15m**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.07 (net -3.4R / max drawdown 47.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.6R - limit 17R; longest drawdown 1602 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK@1.0 15m**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.01 (net -1.5R / max drawdown 117.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.0R - limit 17R; longest drawdown 1732 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: BACKTESTING → **VALIDATION** (HIGH OVERFITTING RISK: 59% of the profit from window 5)

## 2026-11-01 06:46 UTC
- **P01-BREAKOUT-V2-FDISP@1.0 30m**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.06 (net -3.2R / max drawdown 51.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R; not profitable in BOTH train and unseen test)
- **P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6@1.0 4h**: FORMALIZED → **BACKTESTING** (profit factor 1.20; recovery factor 2.11 (net +69.7R / max drawdown 33.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.9R - limit 17R)
- **P09-SWEEP-MSS-V2@1.0 30m**: VALIDATION → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 15m**: FAILED → **BACKTESTING** (only 87 trades; avg -0.18R/trade (needs +0.15R); profit factor 0.68; max drawdown 22.3R; longest drawdown 704 days = 97% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **R4-AOMACD@1.0 1h**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.26 (net -14.2R / max drawdown 55.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.5R - limit 17R; not profitable in BOTH train and unseen test)
- **R4-AOMACD@1.0 30m**: FORMALIZED → **FAILED** (avg -0.18R/trade (needs +0.10R); profit factor 0.76; recovery factor -0.99 (net -220.3R / max drawdown 222.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 45.5R - limit 17R; longest drawdown 1758 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **R4-HLHB@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.09R/trade (needs +0.10R); profit factor 1.16; recovery factor 1.73 (net +26.6R / max drawdown 15.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 21.9R - limit 17R)
- **R4-HLHB@1.0 4h**: FORMALIZED → **FAILED** (recovery factor 2.00 (net +11.6R / max drawdown 5.8R) - needs 3; not profitable in BOTH train and unseen test)
- **S7-SILVER-BULLET-noSMC@1.0 15m**: FAILED → **BACKTESTING** (not cost-viable: fees + slippage 0.36R per trade (stop must be ≥ 4x the round-trip cost); only 26 trades; avg -0.50R/trade (needs +0.10R); profit factor 0.52; max drawdown 18.1R; longest drawdown 1566 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-FDISP@1.0 15m**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.16 (net +6.0R / max drawdown 38.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.5R - limit 17R; longest drawdown 1291 days = 72% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 15m**: FAILED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.33 (net +13.2R / max drawdown 40.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 1291 days = 72% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 1h**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.25 (net -9.9R / max drawdown 40.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.7R - limit 17R; longest drawdown 2992 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 1h**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.10 (net +6.0R / max drawdown 57.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.7R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: VALIDATION → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 18.8R - limit 17R)
- **macd_trend_cross@1.0 1h**: FAILED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.06; recovery factor 0.20 (net +5.3R / max drawdown 26.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.2R - limit 17R; longest drawdown 1895 days = 58% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: BACKTESTING → **FAILED** (avg +0.08R/trade (needs +0.10R); profit factor 1.18; recovery factor 0.60 (net +2.7R / max drawdown 4.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 17.5R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-11-02 06:44 UTC
- **P01-BREAKOUT-V2-FDISP@1.0 30m**: FAILED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.27 (net +16.6R / max drawdown 62.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.8R - limit 17R; not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V4-S1@1.0 4h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.7R - limit 17R)
- **P01-BREAKOUT-V5-FDISP@1.0 15m**: FORMALIZED → **FAILED** (avg -0.13R/trade (needs +0.10R); profit factor 0.82; recovery factor -0.95 (net -387.8R / max drawdown 406.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 39.9R - limit 17R; longest drawdown 1745 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V5-FDISP@1.0 1h**: FORMALIZED → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.19 (net -23.2R / max drawdown 123.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.0R - limit 17R; longest drawdown 2079 days = 62% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V5-FDISP@1.0 30m**: FORMALIZED → **FAILED** (avg -0.07R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.96 (net -151.8R / max drawdown 158.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.1R - limit 17R; longest drawdown 1745 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-FDISP@1.0 15m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.11 (net -4.2R / max drawdown 37.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.5R - limit 17R; longest drawdown 1368 days = 77% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S2@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.17 (net +19.5R / max drawdown 113.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.2R - limit 17R; longest drawdown 1538 days = 85% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S2@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 22.2R - limit 17R)
- **TRD-H4-BREAKOUT-S2@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.70 (net +34.6R / max drawdown 49.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.7R - limit 17R; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S2@1.0 5m**: FORMALIZED → **FAILED** (avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.74 (net -203.7R / max drawdown 274.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.3R - limit 17R; longest drawdown 669 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK@1.0 15m**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.11 (net +12.5R / max drawdown 108.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R; longest drawdown 1706 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **bb_squeeze_breakout@1.0 1h**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.19 (net +5.3R / max drawdown 27.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.7R - limit 17R)
- **donchian_breakout-VEXIT-S4@1.1 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 1h**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.05 (net -2.6R / max drawdown 55.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.0R - limit 17R; not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 1h**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.03 (net -0.8R / max drawdown 25.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.2R - limit 17R; longest drawdown 1862 days = 58% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: FAILED → **BACKTESTING** (only 29 trades; avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.11 (net -0.5R / max drawdown 4.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R; only 8 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-11-03 07:11 UTC
- **P11-MOMENTUM-V3-FDISP@1.0 1h**: FORMALIZED → **FAILED** (avg -0.08R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.86 (net -131.4R / max drawdown 153.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.6R - limit 17R; longest drawdown 3069 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-11-04 06:56 UTC
- **P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 15m**: FORMALIZED → **FAILED** (avg -0.16R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.76 (net -34.1R / max drawdown 45.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 41.6R - limit 17R; longest drawdown 1716 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 1h**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.59 (net -9.9R / max drawdown 16.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.4R - limit 17R; longest drawdown 3285 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 30m**: FORMALIZED → **BACKTESTING** (recovery factor 2.16 (net +28.7R / max drawdown 13.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 18.0R - limit 17R)

## 2026-11-05 07:18 UTC
- **P07-SQUEEZE-RETEST-V2@1.0 1h**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.12 (net -10.7R / max drawdown 89.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.3R - limit 17R; not profitable in BOTH train and unseen test)
- **PB-B-APLUS@1.0 15m**: BACKTESTING → **FAILED** (avg -0.18R/trade (needs +0.15R); profit factor 0.68; max drawdown 25.9R; longest drawdown 702 days = 98% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3@1.0 30m**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.01 (net -0.7R / max drawdown 73.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.6R - limit 17R; longest drawdown 1709 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 15m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.98; recovery factor -0.28 (net -11.2R / max drawdown 40.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.5R - limit 17R; longest drawdown 1602 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: BACKTESTING → **VALIDATION** (multiple-testing bar: t-statistic 3.63 of the average trade, needs 3.73 after 524 trials; HIGH OVERFITTING RISK: 56% of the profit from window 5)
- **macd_trend_cross@1.0 4h**: BACKTESTING → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.14 (net -0.8R / max drawdown 5.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.0R - limit 17R; longest drawdown 1985 days = 61% of the tested period (limit 55%); only 9 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-11-06 07:20 UTC
- **TRD-H4-BREAKOUT-S3@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.00 (net +0.2R / max drawdown 73.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R; longest drawdown 1709 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)
- **donchian_breakout-VEXIT-S4@1.0 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)

## 2026-11-07 06:31 UTC
- **PB-B-APLUS@1.0 15m**: FAILED → **BACKTESTING** (only 79 trades; avg -0.11R/trade (needs +0.15R); profit factor 0.79; max drawdown 17.8R; longest drawdown 699 days = 98% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP@1.0 15m**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.17 (net +6.2R / max drawdown 37.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.8R - limit 17R; longest drawdown 1368 days = 77% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: VALIDATION → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.1R - limit 17R)
- **macd_trend_cross@1.0 1h**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.02 (net +0.4R / max drawdown 25.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.9R - limit 17R; longest drawdown 1909 days = 58% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **macd_trend_cross@1.0 4h**: FAILED → **BACKTESTING** (only 29 trades; avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.11 (net -0.5R / max drawdown 4.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R; only 8 unseen-test trades; not profitable in BOTH train and unseen test)

## 2026-11-08 06:38 UTC
- **P02-EMA-PULLBACK-V4-S2@1.0 4h**: FORMALIZED → **FAILED** (avg +0.10R/trade (needs +0.10R); profit factor 1.15; recovery factor 1.95 (net +114.7R / max drawdown 58.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.4R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-11-09 07:06 UTC
- **P04-MACD-SUPERTREND-V3@1.0 4h**: BACKTESTING → **FAILED** (recovery factor 2.64 (net +28.2R / max drawdown 10.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 20.2R - limit 17R; not profitable in BOTH train and unseen test)
- **P11-MOMENTUM-V1-FRETEST@1.0 30m**: FORMALIZED → **FAILED** (avg -0.10R/trade (needs +0.10R); profit factor 0.85; recovery factor -0.93 (net -352.6R / max drawdown 379.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.7R - limit 17R; longest drawdown 1732 days = 95% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P13-TURTLE-V3-S2@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 3.16 of the average trade, needs 3.74 after 538 trials; HIGH OVERFITTING RISK: 51% of the profit from window 2)
- **TRD-H4-BREAKOUT-S3-S2@1.0 15m**: FORMALIZED → **FAILED** (avg -0.03R/trade (needs +0.10R); profit factor 0.95; recovery factor -0.54 (net -94.2R / max drawdown 174.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.5R - limit 17R; longest drawdown 1750 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-S2@1.0 1h**: FORMALIZED → **BACKTESTING** (profit factor 1.18; Monte Carlo 95% worst drawdown per 100 trades 22.0R - limit 17R)
- **TRD-H4-BREAKOUT-S3-S2@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.77 (net +54.8R / max drawdown 70.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.9R - limit 17R; longest drawdown 1448 days = 79% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-S2@1.0 5m**: FORMALIZED → **FAILED** (avg -0.05R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.66 (net -169.4R / max drawdown 254.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 33.5R - limit 17R; longest drawdown 705 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-11-10 07:41 UTC
- **P07-SQUEEZE-RETEST-V2@1.0 1h**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.23 (net +14.4R / max drawdown 62.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R)
- **P11-MOMENTUM-V1-FRETEST-FDISP@1.0 30m**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.86; recovery factor -0.91 (net -182.1R / max drawdown 201.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 36.2R - limit 17R; longest drawdown 1648 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.1 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-11-11 07:00 UTC
- **donchian_breakout-VEXIT-S4-FDISP-FNOTEXT@1.0 1h**: FORMALIZED → **FAILED** (avg -0.07R/trade (needs +0.10R); profit factor 0.89; recovery factor -0.48 (net -11.8R / max drawdown 24.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.5R - limit 17R; longest drawdown 3189 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP-FNOTEXT@1.0 30m**: FORMALIZED → **BACKTESTING** (recovery factor 2.69 (net +39.3R / max drawdown 14.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 18.6R - limit 17R)
- **donchian_breakout-VEXIT-S4-FDISP-FNOTEXT@1.0 4h**: FORMALIZED → **FAILED** (profit factor 1.18; recovery factor 0.52 (net +4.2R / max drawdown 8.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-11-13 07:11 UTC
- **TRD-H4-BREAKOUT-FDISP@1.0 15m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.09 (net +3.4R / max drawdown 36.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.2R - limit 17R; longest drawdown 1368 days = 75% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)
- **donchian_breakout-VEXIT-S4@1.1 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)

## 2026-11-14 06:57 UTC
- **donchian_breakout-VEXIT-FDISP@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: BACKTESTING → **VALIDATION** (multiple-testing bar: t-statistic 3.49 of the average trade, needs 3.74 after 546 trials; HIGH OVERFITTING RISK: 51% of the profit from window 5)

## 2026-11-15 07:06 UTC
- **P01-BREAKOUT-V2-FDISP-S1@1.0 15m**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.86 (net -177.3R / max drawdown 205.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.1R - limit 17R; longest drawdown 1758 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2-FDISP-S1@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.05R/trade (needs +0.10R); profit factor 1.08; recovery factor 1.71 (net +90.3R / max drawdown 52.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.3R - limit 17R)
- **P01-BREAKOUT-V2-FDISP-S1@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 0.79 (net +52.9R / max drawdown 67.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.7R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 30m**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.08 (net +5.8R / max drawdown 75.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.1R - limit 17R; longest drawdown 1650 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: VALIDATION → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.1R - limit 17R)

## 2026-11-16 07:13 UTC
- **P01-BREAKOUT-V2@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.03 (net +2.3R / max drawdown 86.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.1R - limit 17R; longest drawdown 1650 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P05-RANGE-REVERSAL-V4-S1@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.10R/trade (needs +0.10R); profit factor 1.15; max drawdown 21.7R)
- **donchian_breakout-VEXIT-FDISP-S2@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 1.26 (net +90.9R / max drawdown 72.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.9R - limit 17R)
- **donchian_breakout-VEXIT-FDISP-S2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.29 (net -34.0R / max drawdown 117.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.1R - limit 17R; longest drawdown 1758 days = 97% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S2@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.07R/trade (needs +0.10R); profit factor 1.12; recovery factor 2.46 (net +140.3R / max drawdown 57.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.1R - limit 17R)
- **donchian_breakout-VEXIT-FRETEST@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.04; recovery factor 0.93 (net +36.1R / max drawdown 38.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.6R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%))
- **donchian_breakout-VEXIT-FRETEST@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **P03-FIB-PULLBACK-V5@1.0 1h**: FAILED → **PAPER_TRADING** (promoted to PAPER by the operator (weekly review): PAPER only on SOL)

## 2026-11-17 08:25 UTC
- **P01-BREAKOUT-V2-FRETEST@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.07R/trade (needs +0.10R); profit factor 1.13; recovery factor 2.21 (net +138.7R / max drawdown 62.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.3R - limit 17R)
- **P01-BREAKOUT-V2-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.14; Monte Carlo 95% worst drawdown per 100 trades 22.7R - limit 17R)
- **P01-BREAKOUT-V2-FRETEST@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.06R/trade (needs +0.10R); profit factor 1.11; recovery factor 1.94 (net +72.4R / max drawdown 37.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.7R - limit 17R)
- **P03-FIB-PULLBACK-V4@1.0 4h**: FAILED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.12 (net +5.9R / max drawdown 49.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.3R - limit 17R; longest drawdown 2053 days = 63% of the tested period (limit 55%))
- **macd_trend_cross@1.0 1h**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.01 (net -0.3R / max drawdown 25.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.6R - limit 17R; longest drawdown 1919 days = 59% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-11-18 07:54 UTC
- **P01-BREAKOUT-V2-FDISP-FRETEST@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.14; recovery factor 2.07 (net +102.9R / max drawdown 49.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.8R - limit 17R)
- **P01-BREAKOUT-V2-FDISP-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.3R - limit 17R)
- **P01-BREAKOUT-V2-FDISP-FRETEST@1.0 30m**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 20.6R - limit 17R)
- **donchian_breakout-VEXIT-S4@1.1 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-11-19 07:51 UTC
- **P04-MACD-SUPERTREND-V3@1.0 4h**: FAILED → **BACKTESTING** (recovery factor 2.87 (net +30.7R / max drawdown 10.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 19.3R - limit 17R)
- **TRD-H4-BREAKOUT-S3@1.0 1h**: BACKTESTING → **PAPER_TRADING** (promoted to PAPER by the operator (weekly review): PAPER only on BTC)

## 2026-11-20 07:41 UTC
- **macd_trend_cross@1.0 1h**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.00 (net +0.0R / max drawdown 25.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.1R - limit 17R; longest drawdown 1922 days = 59% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-11-21 07:39 UTC
- **R4-HLHB@1.0 4h**: FAILED → **VALIDATION** (multiple-testing bar: t-statistic 1.59 of the average trade, needs 3.76 after 578 trials; HIGH OVERFITTING RISK: 64% of the profit from window 2)
- **TRD-H4-PULLBACK@1.0 1h**: FAILED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.54 (net +23.8R / max drawdown 44.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.9R - limit 17R; longest drawdown 2049 days = 62% of the tested period (limit 55%))

## 2026-11-22 07:23 UTC
- **P03-FIB-PULLBACK-V4-S2@1.0 4h**: FORMALIZED → **BACKTESTING** (profit factor 1.19; recovery factor 2.14 (net +73.6R / max drawdown 34.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.9R - limit 17R)
- **macd_trend_cross@1.0 1h**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.04 (net -1.0R / max drawdown 25.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.8R - limit 17R; longest drawdown 1924 days = 59% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2@1.0 30m**: BACKTESTING → **PAPER_TRADING** (promoted to PAPER by the operator (weekly review): PAPER only on BTC)

## 2026-11-23 08:07 UTC
- **P01-BREAKOUT-V3@1.0 4h**: BACKTESTING → **VALIDATION** (multiple-testing bar: t-statistic 2.92 of the average trade, needs 3.76 after 594 trials)
- **P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.12; recovery factor 1.74 (net +164.5R / max drawdown 94.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.0R - limit 17R)
- **P03-FIB-PULLBACK-V5-S2@1.0 15m**: FORMALIZED → **FAILED** (avg -0.24R/trade (needs +0.10R); profit factor 0.68; recovery factor -0.99 (net -2958.8R / max drawdown 2989.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 50.7R - limit 17R; longest drawdown 1829 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V5-S2@1.0 1h**: FORMALIZED → **FAILED** (avg -0.08R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.91 (net -547.5R / max drawdown 600.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.7R - limit 17R; longest drawdown 3124 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P03-FIB-PULLBACK-V5-S2@1.0 30m**: FORMALIZED → **FAILED** (avg -0.15R/trade (needs +0.10R); profit factor 0.79; recovery factor -0.97 (net -1080.1R / max drawdown 1109.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 40.6R - limit 17R; longest drawdown 1826 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: BACKTESTING → **VALIDATION** (multiple-testing bar: t-statistic 3.66 of the average trade, needs 3.76 after 594 trials; HIGH OVERFITTING RISK: 53% of the profit from window 5)
- **donchian_breakout-VEXIT-S4-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 23.1R - limit 17R)
- **donchian_breakout-VEXIT-S4-FRETEST@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 1.29 (net +51.5R / max drawdown 40.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.9R - limit 17R)
- **donchian_breakout-VEXIT-S4-FRETEST@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-11-24 10:14 UTC
- **P01-BREAKOUT-V5-FRETEST@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.46 (net +56.5R / max drawdown 123.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.4R - limit 17R)
- **P01-BREAKOUT-V5-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 22.3R - limit 17R)
- **P01-BREAKOUT-V5-FRETEST@1.0 30m**: FORMALIZED → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.10 (net -7.5R / max drawdown 75.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.1R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-11-25 09:03 UTC
- **P11-MOMENTUM-V3-FRETEST@1.0 1h**: FORMALIZED → **FAILED** (avg -0.09R/trade (needs +0.10R); profit factor 0.87; recovery factor -0.79 (net -173.3R / max drawdown 218.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.1R - limit 17R; longest drawdown 2977 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-11-26 08:50 UTC
- **P07-SQUEEZE-RETEST-V2@1.0 1h**: BACKTESTING → **FAILED** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.15 (net +9.1R / max drawdown 62.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.0R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-11-29 07:55 UTC
- **donchian_breakout-VEXIT-S4-FRETEST-S3@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.16; Monte Carlo 95% worst drawdown per 100 trades 22.0R - limit 17R)
- **donchian_breakout-VEXIT-S4-FRETEST-S3@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.07R/trade (needs +0.10R); profit factor 1.13; Monte Carlo 95% worst drawdown per 100 trades 22.8R - limit 17R)
- **donchian_breakout-VEXIT-S4-FRETEST-S3@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-11-30 08:56 UTC
- **P03-FIB-PULLBACK-V4-S2-S1@1.0 4h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 24.5R - limit 17R)
- **R4-HLHB@1.0 1h**: BACKTESTING → **FAILED** (avg +0.10R/trade (needs +0.10R); profit factor 1.18; recovery factor 2.09 (net +25.8R / max drawdown 12.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.5R - limit 17R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-S4@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.72 (net +68.9R / max drawdown 95.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.4R - limit 17R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-S4@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.06R/trade (needs +0.10R); profit factor 1.10; recovery factor 1.79 (net +52.8R / max drawdown 29.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R)
- **TRD-H4-PULLBACK-S4@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.32 (net +22.4R / max drawdown 69.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.0R - limit 17R; longest drawdown 1609 days = 88% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-S4@1.0 5m**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.30 (net -52.4R / max drawdown 174.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.8R - limit 17R; longest drawdown 721 days = 100% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout@1.0 4h**: PAPER_TRADING → **APPROVED** (operator approved on 2026-11-29)
- **donchian_breakout-VEXIT@1.0 4h**: PAPER_TRADING → **APPROVED** (operator approved on 2026-11-29)
- **donchian_breakout-VEXIT-FDISP@1.0 4h**: PAPER_TRADING → **APPROVED** (operator approved on 2026-11-29)
- **donchian_breakout-VEXIT-S4-FDISP-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.9R - limit 17R)
- **donchian_breakout-VEXIT-S4-FDISP-FRETEST@1.0 30m**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.9R - limit 17R)
- **donchian_breakout-VEXIT-S4-FDISP-FRETEST@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-12-01 11:14 UTC
- **P01-BREAKOUT-V5-FDISP-FRETEST@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.20 (net +22.4R / max drawdown 110.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.3R - limit 17R; longest drawdown 1035 days = 57% of the tested period (limit 55%))
- **P01-BREAKOUT-V5-FDISP-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.10R/trade (needs +0.10R); profit factor 1.18; Monte Carlo 95% worst drawdown per 100 trades 22.5R - limit 17R)
- **P01-BREAKOUT-V5-FDISP-FRETEST@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.63 (net +38.9R / max drawdown 62.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.8R - limit 17R; longest drawdown 1108 days = 61% of the tested period (limit 55%))

## 2026-12-01 16:35 UTC
- **donchian_breakout-VEXIT-FDISP-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.3R - limit 17R)
- **donchian_breakout-VEXIT-FDISP-FRETEST@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.09R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 23.4R - limit 17R)
- **donchian_breakout-VEXIT-FDISP-FRETEST@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4@1.0 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)

## 2026-12-02 18:40 UTC
- **R4-HLHB@1.0 1h**: FAILED → **BACKTESTING** (avg +0.10R/trade (needs +0.10R); profit factor 1.18; recovery factor 2.09 (net +25.8R / max drawdown 12.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.5R - limit 17R)

## 2026-12-04 00:16 UTC
- **P01-BREAKOUT-V3@1.0 4h**: VALIDATION → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 18.0R - limit 17R)

## 2026-12-04 01:28 UTC
- **P01-BREAKOUT-V3@1.0 4h**: BACKTESTING → **VALIDATION** (multiple-testing bar: t-statistic 2.88 of the average trade, needs 3.78 after 636 trials)
- **P04-MACD-SUPERTREND-V3@1.0 4h**: BACKTESTING → **FAILED** (Monte Carlo 95% worst drawdown per 100 trades 18.9R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-12-05 03:31 UTC
- **P01-BREAKOUT-V5-FRETEST@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.15 (net +11.1R / max drawdown 75.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.8R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%))
- **TRD-H4-BREAKOUT@1.0 15m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.04 (net +2.8R / max drawdown 64.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.7R - limit 17R; longest drawdown 1630 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-12-05 08:21 UTC
- **TRD-H4-PULLBACK-S4-S2@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.07R/trade (needs +0.10R); profit factor 1.12; recovery factor 2.84 (net +192.0R / max drawdown 67.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.3R - limit 17R; not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-S4-S2@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 20.0R - limit 17R)
- **TRD-H4-PULLBACK-S4-S2@1.0 30m**: FORMALIZED → **BACKTESTING** (profit factor 1.18; Monte Carlo 95% worst drawdown per 100 trades 24.6R - limit 17R; longest drawdown 1204 days = 66% of the tested period (limit 55%))
- **TRD-H4-PULLBACK-S4-S2@1.0 5m**: FORMALIZED → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.13 (net -18.0R / max drawdown 140.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.5R - limit 17R; longest drawdown 670 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-12-07 08:52 UTC
- **P07-SQUEEZE-RETEST-V2@1.0 1h**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.17 (net +10.5R / max drawdown 62.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R)
- **P11-MOMENTUM-V3-FDISP-FRETEST@1.0 1h**: FORMALIZED → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.06 (net -3.9R / max drawdown 66.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.5R - limit 17R; longest drawdown 1986 days = 61% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.06; recovery factor 1.24 (net +63.1R / max drawdown 51.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.1R - limit 17R)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.16 (net +13.1R / max drawdown 81.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.9R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 4h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.3R - limit 17R)
- **donchian_breakout-VEXIT-S4-FRETEST-S4@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 24.8R - limit 17R)
- **donchian_breakout-VEXIT-S4-FRETEST-S4@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 1.10 (net +46.7R / max drawdown 42.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.4R - limit 17R; longest drawdown 1367 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FRETEST-S4@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-12-08 11:01 UTC
- **TRD-H4-BREAKOUT@1.0 15m**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.00 (net -0.2R / max drawdown 64.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.9R - limit 17R; longest drawdown 1633 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1-FRETEST@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 20.6R - limit 17R)
- **donchian_breakout-VEXIT-FDISP-S1-FRETEST@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.09R/trade (needs +0.10R); profit factor 1.16; Monte Carlo 95% worst drawdown per 100 trades 23.1R - limit 17R)
- **donchian_breakout-VEXIT-FDISP-S1-FRETEST@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4@1.0 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)

## 2026-12-09 11:55 UTC
- **bb_squeeze_breakout@1.0 1h**: BACKTESTING → **FAILED** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.05 (net +1.4R / max drawdown 27.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.8R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1-FNOTEXT@1.0 1h**: FORMALIZED → **FAILED** (avg -0.03R/trade (needs +0.10R); profit factor 0.96; recovery factor -0.27 (net -4.1R / max drawdown 14.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.3R - limit 17R; longest drawdown 2665 days = 80% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1-FNOTEXT@1.0 30m**: FORMALIZED → **BACKTESTING** (profit factor 1.19; recovery factor 0.70 (net +19.6R / max drawdown 27.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.4R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1-FNOTEXT@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 2.25 of the average trade, needs 3.79 after 670 trials; ±20% test: f_ext 2.0→1.6 gives -0.02R)

## 2026-12-10 13:56 UTC
- **P01-BREAKOUT-V5-FRETEST@1.0 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.21 (net -15.9R / max drawdown 75.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.8R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **RANGE-BAND-REENTRY@1.0 4h**: FORMALIZED → **FAILED** (avg -0.08R/trade (needs +0.10R); profit factor 0.82; max drawdown 102.8R; longest drawdown 3327 days = 100% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **RANGE-CHANNEL-RECLAIM@1.0 4h**: FORMALIZED → **FAILED** (avg -0.07R/trade (needs +0.10R); profit factor 0.85; max drawdown 66.4R; longest drawdown 3279 days = 98% of the tested period (limit 60%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.11 (net -8.5R / max drawdown 75.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 1641 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.11 (net -8.8R / max drawdown 81.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.2R - limit 17R; longest drawdown 1676 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: VALIDATION → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.7R - limit 17R)

## 2026-12-11 15:42 UTC
- **donchian_breakout-VEXIT-S4@1.0 4h**: PAPER_TRADING → **RETIRED** (last 20 paper signals average -0.42R (limit -0.10R))

## 2026-12-12 15:02 UTC
- **P01-BREAKOUT-V5-FRETEST@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.10 (net +7.8R / max drawdown 75.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.2R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P07-SQUEEZE-RETEST-V2@1.0 1h**: BACKTESTING → **FAILED** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.17 (net +10.5R / max drawdown 62.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.06 (net +4.6R / max drawdown 75.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R; longest drawdown 1621 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.07 (net +5.4R / max drawdown 81.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: BACKTESTING → **VALIDATION** (multiple-testing bar: t-statistic 3.66 of the average trade, needs 3.79 after 674 trials; HIGH OVERFITTING RISK: 53% of the profit from window 5)

## 2026-12-13 05:51 UTC
- **P07-SQUEEZE-RETEST-V1-S2@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.15; Monte Carlo 95% worst drawdown per 100 trades 21.6R - limit 17R)

## 2026-12-14 01:16 UTC
- **P01-BREAKOUT-V4-FRETEST@1.0 4h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.0R - limit 17R)
- **P02-EMA-PULLBACK-V4-S1@1.0 4h**: FORMALIZED → **BACKTESTING** (avg +0.10R/trade (needs +0.10R); profit factor 1.14; recovery factor 1.64 (net +34.7R / max drawdown 21.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.1R - limit 17R)
- **P02-EMA-PULLBACK-V4-S6-FHTF@1.0 4h**: BACKTESTING → **FAILED** (avg +0.02R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.23 (net +5.3R / max drawdown 23.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 35.4R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 1h**: BACKTESTING → **FAILED** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.28 (net +19.0R / max drawdown 66.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1-S1@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.05R/trade (needs +0.10R); profit factor 1.09; recovery factor 2.37 (net +131.9R / max drawdown 55.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.9R - limit 17R)
- **donchian_breakout-VEXIT-FDISP-S1-S1@1.0 30m**: FORMALIZED → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.09 (net -10.3R / max drawdown 110.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.5R - limit 17R; longest drawdown 1786 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1-S1@1.0 4h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.8R - limit 17R)

## 2026-12-15 01:20 UTC
- **P01-BREAKOUT-V1-FRETEST@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **P01-BREAKOUT-V5-FRETEST@1.0 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.99; recovery factor -0.21 (net -16.0R / max drawdown 75.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.5R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 1h**: FAILED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.14 (net +9.5R / max drawdown 66.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.3R - limit 17R)
- **donchian_breakout-VEXIT-FDISP@1.0 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.98; recovery factor -0.22 (net -16.2R / max drawdown 75.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.5R - limit 17R; longest drawdown 1643 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 30m**: BACKTESTING → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.98; recovery factor -0.20 (net -16.5R / max drawdown 81.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.4R - limit 17R; longest drawdown 1678 days = 93% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S2@1.0 1h**: BACKTESTING → **FAILED** (avg +0.04R/trade (needs +0.10R); profit factor 1.06; recovery factor 1.12 (net +81.4R / max drawdown 72.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.7R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: VALIDATION → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.7R - limit 17R)

## 2026-12-16 08:26 UTC
- **P01-BREAKOUT-V5-FRETEST@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.14 (net +10.4R / max drawdown 75.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R; longest drawdown 1095 days = 60% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **P04-MACD-SUPERTREND-V1-FRETEST@1.0 4h**: FORMALIZED → **FAILED** (avg +0.09R/trade (needs +0.10R); profit factor 1.14; recovery factor 1.02 (net +25.4R / max drawdown 25.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.7R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 1h**: BACKTESTING → **FAILED** (avg +0.01R/trade (needs +0.10R); profit factor 1.02; recovery factor 0.26 (net +17.5R / max drawdown 66.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.6R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.07 (net +5.0R / max drawdown 75.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.4R - limit 17R; longest drawdown 1621 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.07 (net +5.8R / max drawdown 81.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.7R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP@1.0 4h**: BACKTESTING → **VALIDATION** (multiple-testing bar: t-statistic 3.66 of the average trade, needs 3.80 after 690 trials; HIGH OVERFITTING RISK: 53% of the profit from window 5)

## 2026-12-18 01:15 UTC
- **P01-BREAKOUT-V3@1.0 4h**: VALIDATION → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 17.7R - limit 17R)
- **R4-HLHB@1.0 1h**: BACKTESTING → **FAILED** (avg +0.09R/trade (needs +0.10R); profit factor 1.17; recovery factor 2.00 (net +24.7R / max drawdown 12.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 22.9R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-12-19 01:15 UTC
- **donchian_breakout-VEXIT-FDISP-S1@1.0 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)
- **donchian_breakout-VEXIT-FDISP-S2@1.0 4h**: PAPER_TRADING → **BACKTESTING** (failed the long-history test 2 runs in a row - leaves PAPER_TRADING)

## 2026-12-20 01:16 UTC
- **P02-EMA-PULLBACK-V4-S1-S5@1.0 4h**: FORMALIZED → **BACKTESTING** (recovery factor 2.70 (net +58.6R / max drawdown 21.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 27.2R - limit 17R)

## 2026-12-21 01:20 UTC
- **P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.08; recovery factor 0.96 (net +80.6R / max drawdown 84.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 25.1R - limit 17R; not profitable in BOTH train and unseen test)
- **P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 19.6R - limit 17R)
- **P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 30m**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 20.7R - limit 17R)
- **P01-BREAKOUT-V3-FRETEST@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 3.52 of the average trade, needs 3.81 after 708 trials)
- **TRD-H4-PULLBACK-S3@1.0 15m**: FORMALIZED → **FAILED** (avg -0.01R/trade (needs +0.10R); profit factor 0.98; recovery factor -0.22 (net -30.9R / max drawdown 139.2R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.8R - limit 17R; longest drawdown 1788 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-S3@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.04R/trade (needs +0.10R); profit factor 1.07; recovery factor 0.86 (net +37.7R / max drawdown 43.6R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 24.2R - limit 17R; longest drawdown 1977 days = 59% of the tested period (limit 55%))
- **TRD-H4-PULLBACK-S3@1.0 30m**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.93; recovery factor -0.46 (net -58.2R / max drawdown 125.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.1R - limit 17R; longest drawdown 1788 days = 99% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-S3@1.0 5m**: FORMALIZED → **FAILED** (avg -0.04R/trade (needs +0.10R); profit factor 0.94; recovery factor -0.56 (net -104.1R / max drawdown 186.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.9R - limit 17R; longest drawdown 682 days = 94% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-12-22 01:16 UTC
- **P04-MACD-SUPERTREND-V1-FRETEST-FNOTEXT@1.0 4h**: FORMALIZED → **FAILED** (Monte Carlo 95% worst drawdown per 100 trades 18.5R - limit 17R; not profitable in BOTH train and unseen test)

## 2026-12-23 01:16 UTC
- **P01-BREAKOUT-V3-FDISP@1.0 4h**: FORMALIZED → **VALIDATION** (multiple-testing bar: t-statistic 3.18 of the average trade, needs 3.81 after 712 trials)
- **donchian_breakout-VEXIT-FDISP@1.0 30m**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.00 (net -0.0R / max drawdown 75.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.0R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-12-27 01:26 UTC
- **TRD-H4-PULLBACK-S3-S2@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 1.32 (net +93.8R / max drawdown 71.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.9R - limit 17R; longest drawdown 1473 days = 81% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-PULLBACK-S3-S2@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 20.7R - limit 17R)
- **TRD-H4-PULLBACK-S3-S2@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.08R/trade (needs +0.10R); profit factor 1.13; Monte Carlo 95% worst drawdown per 100 trades 23.5R - limit 17R)
- **TRD-H4-PULLBACK-S3-S2@1.0 5m**: FORMALIZED → **FAILED** (avg -0.02R/trade (needs +0.10R); profit factor 0.97; recovery factor -0.37 (net -67.8R / max drawdown 182.8R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 31.6R - limit 17R; longest drawdown 682 days = 96% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-12-28 01:26 UTC
- **P03-FIB-PULLBACK-V4-S4@1.0 4h**: FORMALIZED → **FAILED** (avg +0.05R/trade (needs +0.10R); profit factor 1.07; recovery factor 0.33 (net +17.5R / max drawdown 52.3R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.9R - limit 17R; longest drawdown 2036 days = 62% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FRVOL@1.0 15m**: FORMALIZED → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.02 (net -1.1R / max drawdown 56.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 32.9R - limit 17R; longest drawdown 1630 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FRVOL@1.0 1h**: FORMALIZED → **BACKTESTING** (recovery factor 2.58 (net +112.8R / max drawdown 43.7R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 23.6R - limit 17R)
- **TRD-H4-BREAKOUT-S3-FRVOL@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.09R/trade (needs +0.10R); profit factor 1.13; recovery factor 1.58 (net +52.8R / max drawdown 33.4R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.6R - limit 17R; longest drawdown 1250 days = 69% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FRVOL@1.0 5m**: FORMALIZED → **FAILED** (avg -0.07R/trade (needs +0.10R); profit factor 0.90; recovery factor -0.90 (net -94.1R / max drawdown 105.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 34.9R - limit 17R; longest drawdown 660 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP-S3@1.0 1h**: FORMALIZED → **BACKTESTING** (avg +0.01R/trade (needs +0.10R); profit factor 1.01; recovery factor 0.16 (net +8.3R / max drawdown 52.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.4R - limit 17R)
- **donchian_breakout-VEXIT-S4-FDISP-S3@1.0 30m**: FORMALIZED → **BACKTESTING** (avg +0.03R/trade (needs +0.10R); profit factor 1.05; recovery factor 0.67 (net +29.4R / max drawdown 43.9R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 26.6R - limit 17R; not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-S4-FDISP-S3@1.0 4h**: FORMALIZED → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))

## 2026-12-29 01:21 UTC
- **TRD-H4-BREAKOUT-S3-FRVOL-FDISP@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.39 (net +14.7R / max drawdown 38.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.3R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FRVOL-FDISP@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.8R - limit 17R)
- **TRD-H4-BREAKOUT-S3-FRVOL-FDISP@1.0 30m**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 19.5R - limit 17R; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FRVOL-FDISP@1.0 5m**: FORMALIZED → **FAILED** (avg -0.17R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.97 (net -170.6R / max drawdown 176.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.1R - limit 17R; longest drawdown 521 days = 73% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 30m**: BACKTESTING → **FAILED** (avg -0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor -0.00 (net -0.3R / max drawdown 81.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 28.8R - limit 17R; longest drawdown 1656 days = 91% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2026-12-30 01:15 UTC
- **TRD-H4-BREAKOUT-S3-FDISP-FRVOL@1.0 15m**: FORMALIZED → **BACKTESTING** (avg +0.02R/trade (needs +0.10R); profit factor 1.03; recovery factor 0.39 (net +14.7R / max drawdown 38.0R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.3R - limit 17R; longest drawdown 1368 days = 76% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP-FRVOL@1.0 1h**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 21.8R - limit 17R)
- **TRD-H4-BREAKOUT-S3-FDISP-FRVOL@1.0 30m**: FORMALIZED → **BACKTESTING** (Monte Carlo 95% worst drawdown per 100 trades 19.5R - limit 17R; not profitable in BOTH train and unseen test)
- **TRD-H4-BREAKOUT-S3-FDISP-FRVOL@1.0 5m**: FORMALIZED → **FAILED** (avg -0.17R/trade (needs +0.10R); profit factor 0.77; recovery factor -0.97 (net -170.6R / max drawdown 176.5R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 44.1R - limit 17R; longest drawdown 521 days = 73% of the tested period (limit 55%); not profitable in BOTH train and unseen test)

## 2027-01-01 01:16 UTC
- **donchian_breakout-VEXIT-FDISP@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.01 (net +0.8R / max drawdown 75.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 29.0R - limit 17R; longest drawdown 1621 days = 90% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1@1.0 30m**: FAILED → **BACKTESTING** (avg +0.00R/trade (needs +0.10R); profit factor 1.00; recovery factor 0.00 (net +0.4R / max drawdown 81.1R) - needs 3; Monte Carlo 95% worst drawdown per 100 trades 30.3R - limit 17R; longest drawdown 1656 days = 92% of the tested period (limit 55%); not profitable in BOTH train and unseen test)
- **donchian_breakout-VEXIT-FDISP-S1-S1@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
- **donchian_breakout-VEXIT-FDISP-S2@1.0 4h**: BACKTESTING → **PAPER_TRADING** (passed every Phase 8 test - paper signals start (logged, PAPER emails))
