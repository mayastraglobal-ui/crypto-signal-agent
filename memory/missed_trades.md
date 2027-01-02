# Missed trades

Append-only (AGENT_PROMPT.md section 17.4), written by the daily research run. A strong move = at least 5x the 1H ATR within 12 hours on a research coin. For each: did any strategy have a signal before it started - and if it was filtered out, by what? **Never change a rule just because a missed move became large.**

Every entry is a record: a `###` title, one line `- timestamp: … · source: … · evidence: … · confidence: … · strategy: … · asset: … · timeframe: … · regime: … · review: YYYY-MM-DD` (section 22), then its details. `-` = not applicable.

### LTC up +14.2% (8.0x ATR), 2026-09-24 01:00 -> 2026-09-24 14:00
- timestamp: 2026-09-25 00:49 UTC · source: engine: daily research run · evidence: FACT: move of 8.0x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: LTC · timeframe: 1h · regime: UNCLEAR · review: 2026-10-02
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - bb_squeeze_breakout v1.0 15m: blocked by the regime gate
  - ema_9_21_cross v1.0 30m: blocked by the regime gate
  - macd_trend_cross v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 4h: signal

### SOL up +4.8% (5.5x ATR), 2026-09-25 07:00 -> 2026-09-25 19:00
- timestamp: 2026-09-26 00:50 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-03
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal

### SUI up +13.4% (7.3x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00
- timestamp: 2026-09-26 00:50 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-5M v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 1h: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### ENA up +18.4% (7.5x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00
- timestamp: 2026-09-26 00:50 UTC · source: engine: daily research run · evidence: FACT: move of 7.5x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ENA · timeframe: 1h · regime: TRANSITION · review: 2026-10-03
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### UNI up +8.2% (5.3x ATR), 2026-09-25 07:00 -> 2026-09-25 13:00
- timestamp: 2026-09-26 00:50 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: UNI · timeframe: 1h · regime: COMPRESSION · review: 2026-10-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### SOL and ENA 2026-09-25 moves: "identifiable" only through failing cells
- timestamp: 2026-09-26 06:22 UTC · source: Claude daily review 2026-09-26 · evidence: MODEL_OUTPUT: reading of the engine's two missed-move entries and the failing-cell diagnosis of the same research run · confidence: medium · strategy: liquidity_sweep_reversal v1.0, trend_pullback v1.0 · asset: SOL, ENA · timeframe: 5m, 15m, 1h · regime: WEAK_BULL, TRANSITION · review: 2026-10-03
  The engine marks SOL (+4.8%, 5.5x ATR, from 2026-09-25 07:00) and ENA (+18.4%, 7.5x ATR, from 2026-09-25 08:00) as identifiable. The signals it names came from:
  - liquidity_sweep_reversal v1.0 5m (both moves): 424 backtest trades, -1.15R per trade, loses in every regime with 10+ trades (BACKTEST);
  - trend_pullback v1.0 15m (SOL): 3022 backtest trades, -0.26R per trade (BACKTEST); trend_pullback v1.0 1h (SOL): its numbers are not in today's fact sheet.
  So "identifiable" here does not mean a tested edge saw the move coming. Nothing to change: a signal from a cell that loses over hundreds of trades is not a missed trade.
### SOL up +4.8% (5.5x ATR), 2026-09-25 07:00 -> 2026-09-25 19:00
- timestamp: 2026-09-26 06:28 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-03
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal

### SUI up +13.4% (7.3x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00
- timestamp: 2026-09-26 06:28 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-5M v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 1h: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### ENA up +18.4% (7.5x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00
- timestamp: 2026-09-26 06:28 UTC · source: engine: daily research run · evidence: FACT: move of 7.5x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ENA · timeframe: 1h · regime: TRANSITION · review: 2026-10-03
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### UNI up +8.2% (5.3x ATR), 2026-09-25 07:00 -> 2026-09-25 13:00
- timestamp: 2026-09-26 06:28 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 46 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: UNI · timeframe: 1h · regime: COMPRESSION · review: 2026-10-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### ZEC up +10.4% (8.6x ATR), 2026-09-26 09:00 -> 2026-09-26 22:00
- timestamp: 2026-09-27 00:50 UTC · source: engine: daily research run · evidence: FACT: move of 8.6x the 1H ATR within 12 hours; 51 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: COMPRESSION · review: 2026-10-04
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - macd_trend_cross v1.0 30m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate

### ZEC up +7.1% (6.3x ATR), 2026-09-26 13:00 -> 2026-09-27 02:00
- timestamp: 2026-09-28 00:52 UTC · source: engine: daily research run · evidence: FACT: move of 6.3x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: COMPRESSION · review: 2026-10-05
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - macd_trend_cross v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 4h: signal

### SUI up +10.7% (6.4x ATR), 2026-09-26 20:00 -> 2026-09-27 09:00
- timestamp: 2026-09-28 00:52 UTC · source: engine: daily research run · evidence: FACT: move of 6.4x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-05
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - liquidity_sweep_reversal v1.0 15m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate

### ENA up +9.0% (5.1x ATR), 2026-09-27 08:00 -> 2026-09-27 19:00
- timestamp: 2026-09-28 00:52 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ENA · timeframe: 1h · regime: UNCLEAR · review: 2026-10-05
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: no valid stop / target
  - bb_squeeze_breakout v1.0 15m: signal
  - ema_9_21_cross v1.0 1h: signal
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - macd_trend_cross v1.0 30m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### BTC down -2.4% (7.6x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-09-29 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 7.6x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ZEC down -8.9% (7.0x ATR), 2026-09-28 12:00 -> 2026-09-28 20:00
- timestamp: 2026-09-29 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-10-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### SOL down -4.1% (5.1x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-09-29 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### LINK up +13.0% (9.3x ATR), 2026-09-28 09:00 -> 2026-09-28 21:00
- timestamp: 2026-09-29 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 9.3x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: LINK · timeframe: 1h · regime: UNCLEAR · review: 2026-10-06
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: signal
  - liquidity_sweep_reversal v1.0 15m: signal
  - liquidity_sweep_reversal v1.0 1h: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### UNI down -8.6% (5.9x ATR), 2026-09-27 23:00 -> 2026-09-28 10:00
- timestamp: 2026-09-29 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: UNI · timeframe: 1h · regime: RANGE · review: 2026-10-06
  - verdict: not identifiable: no strategy had a setup before the move (research-only coin)

### BNB down -2.6% (7.2x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-09-29 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 7.2x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-06
  - verdict: not identifiable: no strategy had a setup before the move (research-only coin)

### ZEC down -11.5% (9.0x ATR), 2026-09-28 13:00 -> 2026-09-29 02:00
- timestamp: 2026-09-30 00:55 UTC · source: engine: daily research run · evidence: FACT: move of 9.0x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-10-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate

### AVAX up +14.3% (7.0x ATR), 2026-09-29 02:00 -> 2026-09-29 12:00
- timestamp: 2026-09-30 00:55 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: AVAX · timeframe: 1h · regime: UNCLEAR · review: 2026-10-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the regime gate

### BTC up +2.7% (6.1x ATR), 2026-09-30 06:00 -> 2026-09-30 13:00
- timestamp: 2026-10-01 00:55 UTC · source: engine: daily research run · evidence: FACT: move of 6.1x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-10-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ENA up +12.9% (7.5x ATR), 2026-09-30 06:00 -> 2026-09-30 14:00
- timestamp: 2026-10-01 00:55 UTC · source: engine: daily research run · evidence: FACT: move of 7.5x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ENA · timeframe: 1h · regime: UNCLEAR · review: 2026-10-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### BTC down -2.9% (5.2x ATR), 2026-10-02 12:00 -> 2026-10-02 19:00
- timestamp: 2026-10-03 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: STRONG_BULL · review: 2026-10-10
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate

### SOL up +5.4% (6.0x ATR), 2026-10-01 16:00 -> 2026-10-02 05:00
- timestamp: 2026-10-03 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 6.0x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: RANGE · review: 2026-10-10
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 1h: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: signal
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### XRP down -4.8% (5.8x ATR), 2026-10-02 09:00 -> 2026-10-02 19:00
- timestamp: 2026-10-03 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: RANGE · review: 2026-10-10
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### AVAX down -6.2% (5.5x ATR), 2026-10-02 12:00 -> 2026-10-02 21:00
- timestamp: 2026-10-03 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: AVAX · timeframe: 1h · regime: RANGE · review: 2026-10-10
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### LINK down -6.1% (5.4x ATR), 2026-10-02 12:00 -> 2026-10-02 21:00
- timestamp: 2026-10-03 00:53 UTC · source: engine: daily research run · evidence: FACT: move of 5.4x the 1H ATR within 12 hours; 59 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: LINK · timeframe: 1h · regime: RANGE · review: 2026-10-10
  - verdict: not identifiable: no strategy had a setup before the move (research-only coin)

### BNB up +3.2% (8.0x ATR), 2026-10-03 07:00 -> 2026-10-03 20:00
- timestamp: 2026-10-04 03:56 UTC · source: engine: daily research run · evidence: FACT: move of 8.0x the 1H ATR within 12 hours; 62 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: UNCLEAR · review: 2026-10-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### BTC up +1.6% (7.7x ATR), 2026-10-04 12:00 -> 2026-10-05 00:00
- timestamp: 2026-10-05 00:57 UTC · source: engine: daily research run · evidence: FACT: move of 7.7x the 1H ATR within 12 hours; 68 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: no valid stop / target
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal

### SUI up +6.8% (7.3x ATR), 2026-10-04 08:00 -> 2026-10-04 16:00
- timestamp: 2026-10-05 00:57 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 68 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2026-10-12
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### Review: LTC up +14.2% (8.0x ATR), 2026-09-24 01:00 -> 2026-09-24 14:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record (8.0x ATR, 46 tests checked) and today's fact sheet · confidence: medium · strategy: trend_pullback v1.0 · asset: LTC · timeframe: 1h · regime: UNCLEAR · review: 2026-10-12
  - status: KEEP
  - today's evidence: no new information on this move. LTC is a research-only coin, so no live signal could have been sent. The only 'signal' named was trend_pullback v1.0 4h; the other cells were blocked by the regime gate, which is the gate doing its job.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: SOL up +4.8% (5.5x ATR), 2026-09-25 07:00 -> 2026-09-25 19:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record and the failing-cell diagnosis in today's fact sheet · confidence: medium · strategy: liquidity_sweep_reversal v1.0, trend_pullback v1.0 · asset: SOL · timeframe: 5m, 15m, 1h · regime: WEAK_BULL · review: 2026-10-12
  - status: KEEP
  - today's evidence: the 'signal' that made this move identifiable came from liquidity_sweep_reversal@1.0|5m is still a failing cell today: 346 backtest trades, -1.31R per trade, losing in every regime with 10+ trades (BACKTEST, fact sheet 2026-10-05). A signal from a cell that loses over hundreds of trades is not a missed trade.
  - action: none. (The engine wrote this move twice; this review covers both entries with the same title.)

### Review: ENA up +18.4% (7.5x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record and the failing-cell diagnosis in today's fact sheet · confidence: medium · strategy: liquidity_sweep_reversal v1.0, trend_pullback v1.0 · asset: ENA · timeframe: 5m, 15m, 1h · regime: TRANSITION · review: 2026-10-12
  - status: KEEP
  - today's evidence: the 'signal' that made this move identifiable came from liquidity_sweep_reversal@1.0|5m is still a failing cell today: 346 backtest trades, -1.31R per trade, losing in every regime with 10+ trades (BACKTEST, fact sheet 2026-10-05). A signal from a cell that loses over hundreds of trades is not a missed trade.
  - action: none. (The engine wrote this move twice; this review covers both entries with the same title.)

### Review: SUI up +13.4% (7.3x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record (setups blocked by the permission gate) · confidence: medium · strategy: S5, S7, bb_squeeze_breakout, trend_pullback v1.0 · asset: SUI · timeframe: 15m, 30m, 1h · regime: WEAK_BULL · review: 2026-10-12
  - status: KEEP
  - today's evidence: every setup was blocked by the permission gate (no approved strategy). Today no strategy is approved either (no approval pack eligible), so the gate would block the same setups again. That is intended.
  - action: none. (The engine wrote this move twice; this review covers both entries.)

### Review: UNI up +8.2% (5.3x ATR), 2026-09-25 07:00 -> 2026-09-25 13:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record (research-only coin, regime gate) · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC v1.0, liquidity_sweep_reversal v1.0 · asset: UNI · timeframe: 5m, 30m · regime: COMPRESSION · review: 2026-10-12
  - status: KEEP
  - today's evidence: both setups came from failing cells: liquidity_sweep_reversal@1.0|5m is still a failing cell today: 346 backtest trades, -1.31R per trade, losing in every regime with 10+ trades (BACKTEST, fact sheet 2026-10-05); S8-PDH-PDL-SWEEP-noSMC@1.0|30m has 414 trades at -0.46R (BACKTEST). The regime gate blocking them cost nothing.
  - action: none. (The engine wrote this move twice; this review covers both entries.)

### Review: SOL and ENA 2026-09-25 moves: "identifiable" only through failing cells
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: MODEL_OUTPUT: today's failing-cell diagnosis re-read against the 2026-09-26 record · confidence: medium · strategy: liquidity_sweep_reversal v1.0, trend_pullback v1.0 · asset: SOL, ENA · timeframe: 5m, 15m, 1h · regime: WEAK_BULL, TRANSITION · review: 2026-10-12
  - status: CONFIRMED
  - today's evidence: liquidity_sweep_reversal@1.0|5m is still a failing cell today: 346 backtest trades, -1.31R per trade, losing in every regime with 10+ trades (BACKTEST, fact sheet 2026-10-05). It is now worse per trade than in the 2026-09-26 record (-1.15R over 424 trades then; the trade count differs because the engine's test window moved). The reading still holds.
  - action: none.

### Review: ZEC up +10.4% (8.6x ATR), 2026-09-26 09:00 -> 2026-09-26 22:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record (all setups blocked by the regime gate) · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC, liquidity_sweep_reversal, macd_trend_cross, rsi2_dip_buy v1.0 · asset: ZEC · timeframe: 5m, 15m, 30m, 1h · regime: COMPRESSION · review: 2026-10-12
  - status: KEEP
  - today's evidence: the blocked setups came from cells that fail in today's diagnosis (liquidity_sweep_reversal@1.0|15m is still a failing cell today: 398 backtest trades, -0.53R per trade (BACKTEST, fact sheet 2026-10-05); rsi2_dip_buy@1.0|15m 1482 trades -0.39R, BACKTEST). The regime gate did not cost a tested edge.
  - action: none.

### Review: ZEC up +7.1% (6.3x ATR), 2026-09-26 13:00 -> 2026-09-27 02:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record (trend_pullback v1.0 4h signal) · confidence: low · strategy: trend_pullback v1.0 · asset: ZEC · timeframe: 4h · regime: COMPRESSION · review: 2026-10-12
  - status: KEEP
  - today's evidence: the only signal was trend_pullback v1.0 4h, which is not approved, and its 4h numbers are not in today's fact sheet (not available). Nothing shows it is an edge.
  - action: none.

### Review: SUI up +10.7% (6.4x ATR), 2026-09-26 20:00 -> 2026-09-27 09:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record (liquidity_sweep_reversal v1.0 15m signal) · confidence: medium · strategy: liquidity_sweep_reversal v1.0 · asset: SUI · timeframe: 15m · regime: WEAK_BULL · review: 2026-10-12
  - status: KEEP
  - today's evidence: the signal came from a failing cell: liquidity_sweep_reversal@1.0|15m is still a failing cell today: 398 backtest trades, -0.53R per trade (BACKTEST, fact sheet 2026-10-05); it loses in every regime with 10+ trades.
  - action: none.

### Review: ENA up +9.0% (5.1x ATR), 2026-09-27 08:00 -> 2026-09-27 19:00
- timestamp: 2026-10-05 17:10 UTC · source: Claude daily review 2026-10-05 · evidence: FACT: the engine's missed-move record (research-only coin) · confidence: medium · strategy: bb_squeeze_breakout, ema_9_21_cross, macd_trend_cross, trend_pullback v1.0 · asset: ENA · timeframe: 15m, 30m, 1h · regime: UNCLEAR · review: 2026-10-12
  - status: KEEP
  - today's evidence: ENA is a research-only coin and its regime was UNCLEAR, where the playbook says no strategy has 30+ backtest trades. Of the cells that signalled, bb_squeeze_breakout@1.0|15m is failing today (384 trades, -0.41R, BACKTEST).
  - action: none.

### BTC up +1.6% (7.5x ATR), 2026-10-04 13:00 -> 2026-10-05 02:00
- timestamp: 2026-10-06 00:56 UTC · source: engine: daily research run · evidence: FACT: move of 7.5x the 1H ATR within 12 hours; 56 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-13
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: no valid stop / target
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: no valid stop / target
  - ema_9_21_cross v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### ENA up +9.5% (7.8x ATR), 2026-10-05 05:00 -> 2026-10-05 12:00
- timestamp: 2026-10-06 00:56 UTC · source: engine: daily research run · evidence: FACT: move of 7.8x the 1H ATR within 12 hours; 56 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ENA · timeframe: 1h · regime: RANGE · review: 2026-10-13
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### Review: BTC down -2.4% (7.6x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-10-06 15:30 UTC · source: Claude daily review 2026-10-06 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: ema_9_21_cross v1.0, liquidity_sweep_reversal v1.0 · asset: BTC · timeframe: 5m · regime: WEAK_BULL · review: 2026-10-13
  - status: KEEP
  - today's evidence: both blocked setups came from failing cells: ema_9_21_cross@1.0|5m 231 trades -0.59R and liquidity_sweep_reversal@1.0|5m 384 trades -0.82R (BACKTEST, fact sheet 2026-10-06). The gates cost nothing.
  - action: none.

### Review: ZEC down -8.9% (7.0x ATR), 2026-09-28 12:00 -> 2026-09-28 20:00
- timestamp: 2026-10-06 15:30 UTC · source: Claude daily review 2026-10-06 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC, liquidity_sweep_reversal, rsi2_dip_buy, trend_pullback v1.0 · asset: ZEC · timeframe: 5m, 15m, 30m · regime: TRANSITION · review: 2026-10-13
  - status: KEEP
  - today's evidence: every blocked setup came from a failing cell: S8-PDH-PDL-SWEEP-noSMC@1.0|30m 495 trades -0.40R; liquidity_sweep_reversal@1.0|15m 449 trades -0.42R and |5m 384 trades -0.82R; rsi2_dip_buy@1.0|15m 1706 trades -0.29R; trend_pullback@1.0|15m 2479 trades -0.21R (BACKTEST).
  - action: none.

### Review: SOL down -4.1% (5.1x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-10-06 15:30 UTC · source: Claude daily review 2026-10-06 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: liquidity_sweep_reversal v1.0 · asset: SOL · timeframe: 5m · regime: WEAK_BULL · review: 2026-10-13
  - status: KEEP
  - today's evidence: the only setup was liquidity_sweep_reversal@1.0|5m, 384 trades -0.82R, losing in every regime with 10+ trades (BACKTEST). The permission gate was right to block it.
  - action: none.

### Review: LINK up +13.0% (9.3x ATR), 2026-09-28 09:00 -> 2026-09-28 21:00
- timestamp: 2026-10-06 15:30 UTC · source: Claude daily review 2026-10-06 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC, liquidity_sweep_reversal v1.0 · asset: LINK · timeframe: 15m, 30m · regime: UNCLEAR · review: 2026-10-13
  - status: KEEP
  - today's evidence: 'identifiable' rests on two signals from failing cells: S8-PDH-PDL-SWEEP-noSMC@1.0|30m 495 trades -0.40R and liquidity_sweep_reversal@1.0|15m 449 trades -0.42R (BACKTEST). LINK's regime was UNCLEAR, where no strategy has 30+ backtest trades. Not a missed trade.
  - action: none.

### Review: UNI down -8.6% (5.9x ATR), 2026-09-27 23:00 -> 2026-09-28 10:00
- timestamp: 2026-10-06 15:30 UTC · source: Claude daily review 2026-10-06 · evidence: FACT: the engine's missed-move record (no setup before the move) · confidence: high · strategy: all · asset: UNI · timeframe: 1h · regime: RANGE · review: 2026-10-13
  - status: KEEP
  - today's evidence: no strategy had a setup before the move, UNI is research-only, and in RANGE no tested strategy made money (playbook today). Nothing to learn for a rule.
  - action: none.

### Review: BNB down -2.6% (7.2x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-10-06 15:30 UTC · source: Claude daily review 2026-10-06 · evidence: FACT: the engine's missed-move record (no setup before the move) · confidence: high · strategy: all · asset: BNB · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-13
  - status: KEEP
  - today's evidence: no strategy had a setup before the move. BTC, SOL and BNB all fell in the same hours (2026-09-27 21:00 to 2026-09-28 10:00), so this looks like one market-wide move, not a BNB setup that was missed. That is a reading of the three records, not a measurement.
  - action: none.

### Review: ZEC down -11.5% (9.0x ATR), 2026-09-28 13:00 -> 2026-09-29 02:00
- timestamp: 2026-10-07 15:30 UTC · source: Claude daily review 2026-10-07 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC, liquidity_sweep_reversal, rsi2_dip_buy v1.0 · asset: ZEC · timeframe: 5m, 15m, 30m · regime: TRANSITION · review: 2026-10-14
  - status: KEEP
  - today's evidence: every blocked setup came from a failing cell: S8-PDH-PDL-SWEEP-noSMC@1.0|30m 473 trades -0.48R; liquidity_sweep_reversal@1.0|15m 1030 trades -0.48R and |5m 3683 trades -0.69R; rsi2_dip_buy@1.0|15m 3551 trades -0.25R (BACKTEST, fact sheet 2026-10-07). The permission and regime gates cost nothing.
  - action: none. It overlaps the ZEC -8.9% move of 2026-09-28 (reviewed 2026-10-06): one sell-off, counted twice by the 12-hour window.

### Review: AVAX up +14.3% (7.0x ATR), 2026-09-29 02:00 -> 2026-09-29 12:00
- timestamp: 2026-10-07 15:30 UTC · source: Claude daily review 2026-10-07 · evidence: FACT: the engine's missed-move record and today's lab results · confidence: medium · strategy: S5-SWEEP-MSS-FVG-noSMC v1.0, donchian_breakout-VEXIT-S4 v1.0 · asset: AVAX · timeframe: 15m, 30m · regime: UNCLEAR · review: 2026-10-14
  - status: KEEP
  - today's evidence: donchian_breakout-VEXIT-S4@1.0|30m is FAILED (1200 trades, -0.02R, BACKTEST); only its 4h cell is positive. S5-SWEEP-MSS-FVG-noSMC 15m has no numbers in today's fact sheet (not available). AVAX's regime was UNCLEAR, where no strategy has 30+ backtest trades, so the regime gate blocking it is the intended behaviour.
  - action: none.

### BTC down -3.1% (7.0x ATR), 2026-10-06 14:00 -> 2026-10-07 03:00
- timestamp: 2026-10-08 00:58 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-10-15
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate

### ETH down -4.6% (11.8x ATR), 2026-10-07 00:00 -> 2026-10-07 13:00
- timestamp: 2026-10-08 00:58 UTC · source: engine: daily research run · evidence: FACT: move of 11.8x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: UNCLEAR · review: 2026-10-15
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### XRP down -4.0% (6.7x ATR), 2026-10-06 14:00 -> 2026-10-07 03:00
- timestamp: 2026-10-08 00:58 UTC · source: engine: daily research run · evidence: FACT: move of 6.7x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: RANGE · review: 2026-10-15
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SOL down -3.5% (5.9x ATR), 2026-10-07 00:00 -> 2026-10-07 13:00
- timestamp: 2026-10-08 00:58 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-15
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BNB down -2.7% (7.3x ATR), 2026-10-06 14:00 -> 2026-10-07 03:00
- timestamp: 2026-10-08 00:58 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-10-15
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### UNI down -7.9% (8.4x ATR), 2026-10-06 14:00 -> 2026-10-07 03:00
- timestamp: 2026-10-08 00:58 UTC · source: engine: daily research run · evidence: FACT: move of 8.4x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: UNI · timeframe: 1h · regime: UNCLEAR · review: 2026-10-15
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - bb_squeeze_breakout v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### ADA down -8.3% (5.9x ATR), 2026-10-06 14:00 -> 2026-10-07 03:00
- timestamp: 2026-10-08 00:58 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ADA · timeframe: 1h · regime: STRONG_BULL · review: 2026-10-15
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### Review: BTC up +2.7% (6.1x ATR), 2026-09-30 06:00 -> 2026-09-30 13:00
- timestamp: 2026-10-08 15:30 UTC · source: Claude daily review 2026-10-08 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: S5-SWEEP-MSS-FVG, S6-OB-FVG-noSMC, liquidity_sweep_reversal v1.0 · asset: BTC · timeframe: 5m, 15m · regime: RANGE · review: 2026-10-15
  - status: KEEP
  - today's evidence: the permission gate blocked liquidity_sweep_reversal@1.0|15m (1139 trades, -0.47R) and |5m (4042 trades, -0.67R), both failing cells (BACKTEST, fact sheet 2026-10-08). S5-SWEEP-MSS-FVG-noSMC@1.0|15m went BACKTESTING -> FAILED today. The regime gate blocked the S5/S6 cells in a RANGE hour, where the playbook shows the smc family losing (-0.35R over 694 trades). Nothing was missed.
  - action: none.

### Review: ENA up +12.9% (7.5x ATR), 2026-09-30 06:00 -> 2026-09-30 14:00
- timestamp: 2026-10-08 15:30 UTC · source: Claude daily review 2026-10-08 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC, liquidity_sweep_reversal, rsi2_dip_buy v1.0 · asset: ENA · timeframe: 5m, 30m, 1h, 4h · regime: UNCLEAR · review: 2026-10-15
  - status: KEEP
  - today's evidence: every blocked setup came from a failing cell: S8-PDH-PDL-SWEEP-noSMC@1.0|30m 523 trades -0.45R; liquidity_sweep_reversal@1.0|5m 4042 trades -0.67R (BACKTEST). The rsi2_dip_buy 1h and 4h cells have no numbers in today's fact sheet (not available), but rsi2_dip_buy@1.0|15m loses (4043 trades, -0.24R). ENA's regime was UNCLEAR, where no strategy has shown an edge.
  - action: none.

### BTC down -2.9% (5.9x ATR), 2026-10-08 09:00 -> 2026-10-08 18:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 15m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### ETH down -5.9% (9.9x ATR), 2026-10-08 09:00 -> 2026-10-08 17:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 9.9x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### SOL down -7.7% (10.8x ATR), 2026-10-08 09:00 -> 2026-10-08 18:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 10.8x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: STRONG_BEAR · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### ZEC down -14.0% (9.2x ATR), 2026-10-08 03:00 -> 2026-10-08 16:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 9.2x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: RANGE · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 15m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the regime gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - macd_trend_cross v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### XRP down -6.3% (7.4x ATR), 2026-10-08 09:00 -> 2026-10-08 18:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 7.4x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: STRONG_BEAR · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### BNB down -6.1% (12.7x ATR), 2026-10-08 09:00 -> 2026-10-08 18:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 12.7x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: TRANSITION · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-SWEEP-15M v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### SUI down -11.6% (9.1x ATR), 2026-10-08 09:00 -> 2026-10-08 18:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 9.1x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: TRANSITION · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### UNI down -10.1% (7.4x ATR), 2026-10-08 09:00 -> 2026-10-08 18:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 7.4x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: UNI · timeframe: 1h · regime: STRONG_BEAR · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### ADA down -11.4% (9.3x ATR), 2026-10-08 09:00 -> 2026-10-08 18:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 9.3x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ADA · timeframe: 1h · regime: TRANSITION · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### AVAX down -9.0% (6.4x ATR), 2026-10-08 03:00 -> 2026-10-08 16:00
- timestamp: 2026-10-09 01:00 UTC · source: engine: daily research run · evidence: FACT: move of 6.4x the 1H ATR within 12 hours; 93 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: AVAX · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-10-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - bb_squeeze_breakout v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### Review: BTC down -2.9% (5.2x ATR), 2026-10-02 12:00 -> 2026-10-02 19:00
- timestamp: 2026-10-10 15:30 UTC · source: Claude daily review 2026-10-10 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC, liquidity_sweep_reversal v1.0 · asset: BTC · timeframe: 15m, 30m, 1h · regime: RANGE · review: 2026-10-17
  - status: KEEP
  - today's evidence: the permission gate blocked failing cells only: S8-PDH-PDL-SWEEP-noSMC@1.0|30m 639 trades -0.38R; liquidity_sweep_reversal@1.0|15m 1055 trades -0.53R (BACKTEST, fact sheet 2026-10-10). The S8-noSMC 1h cell has no numbers in today's fact sheet (not available).
  - action: none.

### Review: SOL up +5.4% (6.0x ATR), 2026-10-01 16:00 -> 2026-10-02 05:00
- timestamp: 2026-10-10 15:30 UTC · source: Claude daily review 2026-10-10 · evidence: FACT: the engine's missed-move record and today's playbook · confidence: medium · strategy: S8-PDH-PDL-SWEEP, S8-PDH-PDL-SWEEP-noSMC, S5-SWEEP-MSS-FVG-noSMC, liquidity_sweep_reversal v1.0 · asset: SOL · timeframe: 5m, 15m, 30m, 1h · regime: STRONG_BULL · review: 2026-10-17
  - status: KEEP
  - today's evidence: 'identifiable' rests on S8-PDH-PDL-SWEEP v1.0 1h and its noSMC twin. Both cells are FAILED in the playbook (for example S8-PDH-PDL-SWEEP v1.0 1h +0.11R over 101 trades in TRANSITION on 2026-10-05, marked FAILED). A signal from a failed cell is not a missed trade.
  - action: none.

### Review: XRP down -4.8% (5.8x ATR), 2026-10-02 09:00 -> 2026-10-02 19:00
- timestamp: 2026-10-10 15:30 UTC · source: Claude daily review 2026-10-10 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC, liquidity_sweep_reversal v1.0 · asset: XRP · timeframe: 5m, 30m, 1h · regime: RANGE · review: 2026-10-17
  - status: KEEP
  - today's evidence: the permission gate blocked failing cells only: S8-PDH-PDL-SWEEP-noSMC@1.0|30m 639 trades -0.38R; liquidity_sweep_reversal@1.0|5m 2376 trades -0.85R (BACKTEST).
  - action: none.

### Review: AVAX down -6.2% (5.5x ATR), 2026-10-02 12:00 -> 2026-10-02 21:00
- timestamp: 2026-10-10 15:30 UTC · source: Claude daily review 2026-10-10 · evidence: FACT: the engine's missed-move record and today's failing-cell diagnosis · confidence: medium · strategy: S8-PDH-PDL-SWEEP-noSMC, liquidity_sweep_reversal v1.0 · asset: AVAX · timeframe: 5m, 30m, 1h · regime: RANGE · review: 2026-10-17
  - status: KEEP
  - today's evidence: research-only coin; the blocked cells fail (S8-PDH-PDL-SWEEP-noSMC@1.0|30m 639 trades -0.38R; liquidity_sweep_reversal@1.0|5m 2376 trades -0.85R; BACKTEST). The liquidity_sweep_reversal 1h cell has no numbers in today's fact sheet (not available).
  - action: none.

### Review: LINK down -6.1% (5.4x ATR), 2026-10-02 12:00 -> 2026-10-02 21:00
- timestamp: 2026-10-10 15:30 UTC · source: Claude daily review 2026-10-10 · evidence: FACT: the engine's missed-move record (no setup before the move) · confidence: high · strategy: all · asset: LINK · timeframe: 1h · regime: RANGE · review: 2026-10-17
  - status: KEEP
  - today's evidence: no setup existed, LINK is research-only, and BTC, AVAX and LINK all fell from 2026-10-02 12:00: one market-wide move, not a coin setup (my reading of the three records).
  - action: none.

### The 2026-10-08 sell-off: ten missed-move records, one event, not shown in the fact sheet
- timestamp: 2026-10-10 15:30 UTC · source: Claude daily review 2026-10-10 · evidence: MODEL_OUTPUT: reading of the ten engine records written at 2026-10-09 01:00 UTC (93 strategy / timeframe tests checked) and the fact sheets of 2026-10-09 and 2026-10-10 · confidence: medium · strategy: all · asset: BTC, ETH, SOL, ZEC, XRP, BNB, SUI, UNI, ADA, AVAX · timeframe: 1h · regime: STRONG_BEAR, TRANSITION, RANGE · review: 2026-10-17
  The engine wrote ten strong-move records for 2026-10-08 (BTC -2.9%, ETH -5.9%, SOL -7.7%, ZEC -14.0%, XRP -6.3%, BNB -6.1%, SUI -11.6%, UNI -10.1%, ADA -11.4%, AVAX -9.0%). Eight of them run 09:00 -> 17:00 or 18:00 UTC, so this was one market-wide sell-off, not ten separate chances.
  - what the engine's entries do not say: every setup in them was blocked by the permission gate (no approved strategy) or the regime gate, and the cells involved (trend_pullback, ema_9_21_cross, TRD-H4-*-noT4, liquidity_sweep_reversal) are FAILED or below the bar in the fact sheets of these days. Nothing to change.
  - process note for the operator: the fact sheets of 2026-10-09 and 2026-10-10 both say 'Missed strong moves: none in this period', although these records exist in memory/missed_trades.md. The daily review of 2026-10-09 therefore did not discuss them. The fact sheet's missed-move list seems to read a different source than the file.

### Review: BNB up +3.2% (8.0x ATR), 2026-10-03 07:00 -> 2026-10-03 20:00
- timestamp: 2026-10-11 04:00 UTC · source: Claude weekly research 2026-10-11 · evidence: FACT: the engine's missed-move record and memory/strategy_registry.csv (2026-10-11 00:58 UTC) · confidence: high · strategy: liquidity_sweep_reversal v1.0 · asset: BNB · timeframe: 5m, 15m · regime: UNCLEAR · review: 2026-10-18
  - status: KEEP
  - today's evidence: the blocked cells fail (BACKTEST): liquidity_sweep_reversal@1.0|15m 1440 trades -0.455R; |5m 3258 trades -0.725R. The regime gate was right to block them.
  - action: none.

### Review: BNB up +3.2% (8.0x ATR), 2026-10-03 07:00 -> 2026-10-03 20:00
- timestamp: 2026-10-11 15:30 UTC · source: Claude daily review 2026-10-11 · evidence: FACT: the engine's missed-move record (setups blocked by the regime gate) and the failing-cell diagnoses of 2026-10-09 and 2026-10-10 · confidence: medium · strategy: liquidity_sweep_reversal v1.0 · asset: BNB · timeframe: 5m, 15m · regime: UNCLEAR · review: 2026-10-18
  - status: KEEP
  - today's evidence: both blocked setups came from liquidity_sweep_reversal, a failing cell (5m 2376 trades -0.85R and 15m 1055 trades -0.53R in the 2026-10-10 fact sheet, BACKTEST), and the regime was UNCLEAR, where no strategy has shown an edge. BNB left the signal list on 2026-10-10 (24h volume below $50M).
  - action: none.

### BTC up +1.3% (6.6x ATR), 2026-10-11 03:00 -> 2026-10-11 16:00
- timestamp: 2026-10-12 01:01 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 112 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: COMPRESSION · review: 2026-10-19
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ETH up +2.0% (7.0x ATR), 2026-10-11 10:00 -> 2026-10-11 17:00
- timestamp: 2026-10-12 01:01 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 112 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: COMPRESSION · review: 2026-10-19
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### SOL up +2.7% (5.9x ATR), 2026-10-11 10:00 -> 2026-10-11 17:00
- timestamp: 2026-10-12 01:01 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 112 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-19
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### XRP up +2.6% (6.1x ATR), 2026-10-11 03:00 -> 2026-10-11 16:00
- timestamp: 2026-10-12 01:01 UTC · source: engine: daily research run · evidence: FACT: move of 6.1x the 1H ATR within 12 hours; 112 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: COMPRESSION · review: 2026-10-19
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P05-RANGE-REVERSAL-V2 v1.0 15m: signal
  - P05-RANGE-REVERSAL-V2 v1.0 30m: signal
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### ZEC up +5.2% (6.1x ATR), 2026-10-11 05:00 -> 2026-10-11 18:00
- timestamp: 2026-10-12 01:01 UTC · source: engine: daily research run · evidence: FACT: move of 6.1x the 1H ATR within 12 hours; 112 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: COMPRESSION · review: 2026-10-19
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate

### BTC down -1.9% (5.6x ATR), 2026-10-12 04:00 -> 2026-10-12 17:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 5.6x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: UNCLEAR · review: 2026-10-20
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### ETH up +1.6% (5.7x ATR), 2026-10-11 14:00 -> 2026-10-12 03:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: COMPRESSION · review: 2026-10-20
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate

### ETH down -4.7% (7.8x ATR), 2026-10-12 13:00 -> 2026-10-13 01:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 7.8x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2026-10-20
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P08-SESSION-BREAKOUT-V2 v1.0 30m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V5 v1.0 30m: blocked by the regime gate
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - donchian_breakout v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the regime gate
  - macd_trend_cross v1.0 1h: blocked by the regime gate
  - supertrend_flip v1.0 30m: blocked by the regime gate

### SOL down -6.8% (9.0x ATR), 2026-10-12 13:00 -> 2026-10-13 01:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 9.0x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: RANGE · review: 2026-10-20
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V1 v1.0 1h: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V2 v1.0 15m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V4 v1.0 1h: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V5 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the regime gate

### XRP down -5.0% (7.5x ATR), 2026-10-12 13:00 -> 2026-10-13 01:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 7.5x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: RANGE · review: 2026-10-20
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V2 v1.0 15m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V2 v1.0 30m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V5 v1.0 15m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V5 v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 1h: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 1h: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.1 1h: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.1 30m: blocked by the regime gate

### ZEC up +7.0% (5.7x ATR), 2026-10-11 21:00 -> 2026-10-12 05:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-10-20
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ZEC down -11.2% (7.5x ATR), 2026-10-12 13:00 -> 2026-10-13 01:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 7.5x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-20
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SUI down -8.7% (7.2x ATR), 2026-10-12 13:00 -> 2026-10-13 01:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 7.2x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2026-10-20
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V5 v1.0 30m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V1 v1.0 1h: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V2 v1.0 15m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V2 v1.0 30m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V4 v1.0 1h: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V5 v1.0 15m: blocked by the regime gate
  - P08-SESSION-BREAKOUT-V5 v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S6-OB-FVG v1.0 15m: blocked by the regime gate
  - S6-OB-FVG-5M v1.0 15m: blocked by the regime gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 1h: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 1h: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.1 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: signal

### BNB down -2.9% (7.0x ATR), 2026-10-12 12:00 -> 2026-10-13 01:00
- timestamp: 2026-10-13 01:02 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 120 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-10-20
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V2 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V5 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 1h: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 1h: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.1 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BTC up +3.0% (5.3x ATR), 2026-10-13 00:00 -> 2026-10-13 08:00
- timestamp: 2026-10-14 01:13 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 123 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-10-21
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### ETH up +4.7% (5.5x ATR), 2026-10-13 00:00 -> 2026-10-13 07:00
- timestamp: 2026-10-14 01:13 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 123 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-21
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### UNI up +9.6% (5.4x ATR), 2026-10-13 00:00 -> 2026-10-13 09:00
- timestamp: 2026-10-14 01:13 UTC · source: engine: daily research run · evidence: FACT: move of 5.4x the 1H ATR within 12 hours; 123 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: UNI · timeframe: 1h · regime: EXPANSION · review: 2026-10-21
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BTC down -2.5% (5.4x ATR), 2026-10-14 04:00 -> 2026-10-14 16:00
- timestamp: 2026-10-15 01:11 UTC · source: engine: daily research run · evidence: FACT: move of 5.4x the 1H ATR within 12 hours; 117 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-10-22
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ETH down -3.6% (5.7x ATR), 2026-10-14 08:00 -> 2026-10-14 21:00
- timestamp: 2026-10-15 01:11 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 117 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: RANGE · review: 2026-10-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the permission gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - macd_trend_cross v1.0 30m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: signal
  - rsi2_dip_buy v1.0 30m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### ZEC down -9.5% (5.8x ATR), 2026-10-14 04:00 -> 2026-10-14 16:00
- timestamp: 2026-10-15 01:11 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 117 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: UNCLEAR · review: 2026-10-22
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### BNB down -2.2% (5.2x ATR), 2026-10-14 04:00 -> 2026-10-14 16:00
- timestamp: 2026-10-15 01:11 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 117 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-10-22
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - rsi2_dip_buy v1.0 30m: signal

### ZEC up +14.3% (6.4x ATR), 2026-10-15 12:00 -> 2026-10-15 22:00
- timestamp: 2026-10-16 01:10 UTC · source: engine: daily research run · evidence: FACT: move of 6.4x the 1H ATR within 12 hours; 130 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-10-23
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### BTC up +1.8% (5.1x ATR), 2026-10-18 19:00 -> 2026-10-19 01:00
- timestamp: 2026-10-19 01:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 141 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: UNCLEAR · review: 2026-10-26
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### ETH down -3.6% (6.6x ATR), 2026-10-18 09:00 -> 2026-10-18 20:00
- timestamp: 2026-10-19 01:14 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 141 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: UNCLEAR · review: 2026-10-26
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### XRP up +3.7% (5.1x ATR), 2026-10-18 19:00 -> 2026-10-19 00:00
- timestamp: 2026-10-19 01:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 141 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-26
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BNB down -2.3% (6.3x ATR), 2026-10-18 12:00 -> 2026-10-18 20:00
- timestamp: 2026-10-19 01:14 UTC · source: engine: daily research run · evidence: FACT: move of 6.3x the 1H ATR within 12 hours; 141 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-10-26
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - rsi2_dip_buy v1.0 30m: signal

### BNB up +2.5% (5.5x ATR), 2026-10-18 19:00 -> 2026-10-19 01:00
- timestamp: 2026-10-19 01:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 141 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: UNCLEAR · review: 2026-10-26
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### BTC up +2.4% (7.1x ATR), 2026-10-18 19:00 -> 2026-10-19 07:00
- timestamp: 2026-10-20 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 7.1x the 1H ATR within 12 hours; 144 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: UNCLEAR · review: 2026-10-27
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### ETH up +4.0% (5.7x ATR), 2026-10-18 19:00 -> 2026-10-19 06:00
- timestamp: 2026-10-20 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 144 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2026-10-27
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SOL up +4.9% (6.0x ATR), 2026-10-18 19:00 -> 2026-10-19 07:00
- timestamp: 2026-10-20 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 6.0x the 1H ATR within 12 hours; 144 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-27
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### XRP up +4.3% (5.9x ATR), 2026-10-18 19:00 -> 2026-10-19 07:00
- timestamp: 2026-10-20 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 144 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-27
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ZEC up +11.6% (6.6x ATR), 2026-10-18 19:00 -> 2026-10-19 03:00
- timestamp: 2026-10-20 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 144 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-27
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SUI up +7.5% (6.2x ATR), 2026-10-18 19:00 -> 2026-10-19 08:00
- timestamp: 2026-10-20 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 6.2x the 1H ATR within 12 hours; 144 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-27
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BNB up +3.1% (6.8x ATR), 2026-10-18 19:00 -> 2026-10-19 05:00
- timestamp: 2026-10-20 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 6.8x the 1H ATR within 12 hours; 144 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: UNCLEAR · review: 2026-10-27
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### BTC up +2.2% (5.3x ATR), 2026-10-20 11:00 -> 2026-10-20 15:00
- timestamp: 2026-10-21 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 146 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: UNCLEAR · review: 2026-10-28
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ETH up +3.7% (6.1x ATR), 2026-10-20 11:00 -> 2026-10-20 15:00
- timestamp: 2026-10-21 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.1x the 1H ATR within 12 hours; 146 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-28
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: no valid stop / target
  - PB-B-SWEEP-15M v1.0 15m: no valid stop / target
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SOL up +3.5% (5.1x ATR), 2026-10-20 11:00 -> 2026-10-20 15:00
- timestamp: 2026-10-21 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 146 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: RANGE · review: 2026-10-28
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### XRP up +3.8% (6.1x ATR), 2026-10-20 10:00 -> 2026-10-20 15:00
- timestamp: 2026-10-21 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.1x the 1H ATR within 12 hours; 146 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-10-28
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ZEC up +11.9% (7.6x ATR), 2026-10-20 09:00 -> 2026-10-20 22:00
- timestamp: 2026-10-21 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.6x the 1H ATR within 12 hours; 146 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: RANGE · review: 2026-10-28
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BNB up +1.9% (5.3x ATR), 2026-10-20 11:00 -> 2026-10-20 23:00
- timestamp: 2026-10-21 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 146 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-10-28
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal

### BTC up +2.4% (5.7x ATR), 2026-10-21 05:00 -> 2026-10-21 18:00
- timestamp: 2026-10-22 01:13 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 150 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: TRANSITION · review: 2026-10-29
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### XRP up +4.1% (6.0x ATR), 2026-10-21 06:00 -> 2026-10-21 18:00
- timestamp: 2026-10-22 01:13 UTC · source: engine: daily research run · evidence: FACT: move of 6.0x the 1H ATR within 12 hours; 150 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: TRANSITION · review: 2026-10-29
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### BTC down -3.5% (7.4x ATR), 2026-10-21 21:00 -> 2026-10-22 09:00
- timestamp: 2026-10-23 01:18 UTC · source: engine: daily research run · evidence: FACT: move of 7.4x the 1H ATR within 12 hours; 147 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: STRONG_BULL · review: 2026-10-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ETH down -3.6% (5.2x ATR), 2026-10-21 21:00 -> 2026-10-22 10:00
- timestamp: 2026-10-23 01:18 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 147 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: STRONG_BULL · review: 2026-10-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P05-RANGE-REVERSAL-V1 v1.0 4h: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 1h: blocked by the regime gate
  - P05-RANGE-REVERSAL-V4 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SOL down -4.1% (5.2x ATR), 2026-10-21 21:00 -> 2026-10-22 09:00
- timestamp: 2026-10-23 01:18 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 147 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BULL · review: 2026-10-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P05-RANGE-REVERSAL-V2 v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate

### SUI down -6.0% (5.6x ATR), 2026-10-21 21:00 -> 2026-10-22 09:00
- timestamp: 2026-10-23 01:18 UTC · source: engine: daily research run · evidence: FACT: move of 5.6x the 1H ATR within 12 hours; 147 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2026-10-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BNB down -2.4% (6.3x ATR), 2026-10-21 21:00 -> 2026-10-22 09:00
- timestamp: 2026-10-23 01:18 UTC · source: engine: daily research run · evidence: FACT: move of 6.3x the 1H ATR within 12 hours; 147 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: STRONG_BULL · review: 2026-10-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### Review: LTC up +14.2% (8.0x ATR), 2026-09-24 01:00 -> 2026-09-24 14:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: SOL up +4.8% (5.5x ATR), 2026-09-25 07:00 -> 2026-09-25 19:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: SUI up +13.4% (7.3x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: ENA up +18.4% (7.5x ATR), 2026-09-25 08:00 -> 2026-09-25 21:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: UNI up +8.2% (5.3x ATR), 2026-09-25 07:00 -> 2026-09-25 13:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: SOL and ENA 2026-09-25 moves: "identifiable" only through failing cells
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: ZEC up +10.4% (8.6x ATR), 2026-09-26 09:00 -> 2026-09-26 22:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: ZEC up +7.1% (6.3x ATR), 2026-09-26 13:00 -> 2026-09-27 02:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: SUI up +10.7% (6.4x ATR), 2026-09-26 20:00 -> 2026-09-27 09:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: ENA up +9.0% (5.1x ATR), 2026-09-27 08:00 -> 2026-09-27 19:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: BTC down -2.4% (7.6x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: ZEC down -8.9% (7.0x ATR), 2026-09-28 12:00 -> 2026-09-28 20:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: SOL down -4.1% (5.1x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: LINK up +13.0% (9.3x ATR), 2026-09-28 09:00 -> 2026-09-28 21:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: UNI down -8.6% (5.9x ATR), 2026-09-27 23:00 -> 2026-09-28 10:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: BNB down -2.6% (7.2x ATR), 2026-09-27 21:00 -> 2026-09-28 10:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: ZEC down -11.5% (9.0x ATR), 2026-09-28 13:00 -> 2026-09-29 02:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: AVAX up +14.3% (7.0x ATR), 2026-09-29 02:00 -> 2026-09-29 12:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: BTC up +2.7% (6.1x ATR), 2026-09-30 06:00 -> 2026-09-30 13:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: ENA up +12.9% (7.5x ATR), 2026-09-30 06:00 -> 2026-09-30 14:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: BTC down -2.9% (5.2x ATR), 2026-10-02 12:00 -> 2026-10-02 19:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: SOL up +5.4% (6.0x ATR), 2026-10-01 16:00 -> 2026-10-02 05:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: XRP down -4.8% (5.8x ATR), 2026-10-02 09:00 -> 2026-10-02 19:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: AVAX down -6.2% (5.5x ATR), 2026-10-02 12:00 -> 2026-10-02 21:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: LINK down -6.1% (5.4x ATR), 2026-10-02 12:00 -> 2026-10-02 21:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### Review: BNB up +3.2% (8.0x ATR), 2026-10-03 07:00 -> 2026-10-03 20:00
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: FACT: the engine's missed-move record and today's fact sheet (no new move listed) · confidence: medium · strategy: - · asset: research coins · timeframe: 1h · regime: - · review: 2026-10-30
  - status: KEEP
  - today's evidence: the fact sheet lists no new information on this move; the daily research run reports no strong missed move in its latest period.
  - action: none. One large move is not a reason to change a rule (section 17.4).

### BNB up +2.2% (5.3x ATR), 2026-10-22 23:00 -> 2026-10-23 12:00
- timestamp: 2026-10-24 01:21 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 147 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: TRANSITION · review: 2026-10-31
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SUI down -5.0% (5.2x ATR), 2026-10-23 13:00 -> 2026-10-23 23:00
- timestamp: 2026-10-24 01:21 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 147 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2026-10-31
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### ETH down -2.6% (5.0x ATR), 2026-10-24 13:00 -> 2026-10-24 16:00
- timestamp: 2026-10-25 01:12 UTC · source: engine: daily research run · evidence: FACT: move of 5.0x the 1H ATR within 12 hours; 149 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2026-11-01
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### BNB down -2.5% (5.1x ATR), 2026-10-24 04:00 -> 2026-10-24 16:00
- timestamp: 2026-10-25 01:12 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 149 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: TRANSITION · review: 2026-11-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate

### BNB up +2.8% (5.5x ATR), 2026-10-24 15:00 -> 2026-10-25 01:00
- timestamp: 2026-10-25 01:12 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 149 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: TRANSITION · review: 2026-11-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ZEC up +7.3% (5.2x ATR), 2026-10-27 06:00 -> 2026-10-27 17:00
- timestamp: 2026-10-28 06:13 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 158 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: RANGE · review: 2026-11-04
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - rsi2_dip_buy v1.0 1h: signal
  - rsi2_dip_buy v1.0 30m: signal

### BNB up +2.2% (5.2x ATR), 2026-10-28 06:00 -> 2026-10-28 12:00
- timestamp: 2026-10-29 06:23 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: WEAK_BULL · review: 2026-11-05
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - rsi2_dip_buy v1.0 30m: signal
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 1h: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate
  - trend_pullback v1.0 4h: blocked by the regime gate

### BTC down -6.0% (10.9x ATR), 2026-10-29 15:00 -> 2026-10-30 02:00
- timestamp: 2026-10-30 06:22 UTC · source: engine: daily research run · evidence: FACT: move of 10.9x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 1h: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### ETH down -7.3% (10.1x ATR), 2026-10-29 15:00 -> 2026-10-30 02:00
- timestamp: 2026-10-30 06:22 UTC · source: engine: daily research run · evidence: FACT: move of 10.1x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: RANGE · review: 2026-11-06
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P06-VWAP-REVERSION-V2 v1.0 15m: signal
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG v1.0 15m: blocked by the permission gate
  - S5-SWEEP-MSS-FVG-5M v1.0 15m: blocked by the permission gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-5M v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: signal
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 1h: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### SOL down -8.5% (10.6x ATR), 2026-10-29 15:00 -> 2026-10-30 02:00
- timestamp: 2026-10-30 06:22 UTC · source: engine: daily research run · evidence: FACT: move of 10.6x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-11-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-5M v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate

### XRP down -7.6% (10.1x ATR), 2026-10-29 15:00 -> 2026-10-30 02:00
- timestamp: 2026-10-30 06:22 UTC · source: engine: daily research run · evidence: FACT: move of 10.1x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: EXPANSION · review: 2026-11-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### ZEC up +9.5% (6.2x ATR), 2026-10-29 07:00 -> 2026-10-29 16:00
- timestamp: 2026-10-30 06:22 UTC · source: engine: daily research run · evidence: FACT: move of 6.2x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-11-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### ZEC down -10.0% (5.9x ATR), 2026-10-29 15:00 -> 2026-10-30 00:00
- timestamp: 2026-10-30 06:22 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: UNCLEAR · review: 2026-11-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate

### SUI down -10.4% (8.3x ATR), 2026-10-29 15:00 -> 2026-10-30 01:00
- timestamp: 2026-10-30 06:22 UTC · source: engine: daily research run · evidence: FACT: move of 8.3x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2026-11-06
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P06-VWAP-REVERSION-V2 v1.0 15m: signal
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: signal

### BNB down -7.2% (10.4x ATR), 2026-10-29 08:00 -> 2026-10-29 21:00
- timestamp: 2026-10-30 06:22 UTC · source: engine: daily research run · evidence: FACT: move of 10.4x the 1H ATR within 12 hours; 164 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-11-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate

### BTC down -3.3% (5.9x ATR), 2026-10-29 19:00 -> 2026-10-30 08:00
- timestamp: 2026-10-31 06:13 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 165 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate

### ETH down -4.3% (5.6x ATR), 2026-10-29 19:00 -> 2026-10-30 08:00
- timestamp: 2026-10-31 06:13 UTC · source: engine: daily research run · evidence: FACT: move of 5.6x the 1H ATR within 12 hours; 165 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: RANGE · review: 2026-11-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 4h: blocked by the regime gate

### BNB down -4.9% (7.1x ATR), 2026-10-29 19:00 -> 2026-10-30 08:00
- timestamp: 2026-10-31 06:13 UTC · source: engine: daily research run · evidence: FACT: move of 7.1x the 1H ATR within 12 hours; 165 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-11-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - ema_9_21_cross v1.0 15m: blocked by the regime gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ETH up +2.2% (6.3x ATR), 2026-11-01 19:00 -> 2026-11-02 04:00
- timestamp: 2026-11-02 06:44 UTC · source: engine: daily research run · evidence: FACT: move of 6.3x the 1H ATR within 12 hours; 176 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2026-11-09
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ZEC up +5.1% (5.1x ATR), 2026-11-01 19:00 -> 2026-11-02 05:00
- timestamp: 2026-11-02 06:44 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 176 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: UNCLEAR · review: 2026-11-09
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### BTC down -1.9% (5.2x ATR), 2026-11-02 08:00 -> 2026-11-02 21:00
- timestamp: 2026-11-03 07:11 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 181 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-11-10
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - macd_trend_cross v1.0 1h: blocked by the regime gate
  - macd_trend_cross v1.0 30m: blocked by the regime gate

### ZEC down -9.3% (7.9x ATR), 2026-11-02 11:00 -> 2026-11-03 00:00
- timestamp: 2026-11-03 07:11 UTC · source: engine: daily research run · evidence: FACT: move of 7.9x the 1H ATR within 12 hours; 181 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: RANGE · review: 2026-11-10
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 30m: blocked by the regime gate

### BTC up +5.0% (8.1x ATR), 2026-11-04 03:00 -> 2026-11-04 16:00
- timestamp: 2026-11-05 07:18 UTC · source: engine: daily research run · evidence: FACT: move of 8.1x the 1H ATR within 12 hours; 182 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: UNCLEAR · review: 2026-11-12
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the permission gate
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ETH up +7.8% (10.7x ATR), 2026-11-04 03:00 -> 2026-11-04 16:00
- timestamp: 2026-11-05 07:18 UTC · source: engine: daily research run · evidence: FACT: move of 10.7x the 1H ATR within 12 hours; 182 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: UNCLEAR · review: 2026-11-12
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SOL up +6.2% (6.6x ATR), 2026-11-04 03:00 -> 2026-11-04 16:00
- timestamp: 2026-11-05 07:18 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 182 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: UNCLEAR · review: 2026-11-12
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the permission gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate

### BNB up +4.5% (6.6x ATR), 2026-11-04 03:00 -> 2026-11-04 16:00
- timestamp: 2026-11-05 07:18 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 182 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-11-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the regime gate
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: signal
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 1h: signal
  - R4-BBRSI v1.0 30m: signal
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate

### XRP up +5.4% (6.9x ATR), 2026-11-04 02:00 -> 2026-11-04 15:00
- timestamp: 2026-11-05 07:18 UTC · source: engine: daily research run · evidence: FACT: move of 6.9x the 1H ATR within 12 hours; 182 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: EXPANSION · review: 2026-11-12
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate

### ZEC up +12.4% (6.1x ATR), 2026-11-04 02:00 -> 2026-11-04 15:00
- timestamp: 2026-11-05 07:18 UTC · source: engine: daily research run · evidence: FACT: move of 6.1x the 1H ATR within 12 hours; 182 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-11-12
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate

### SUI up +7.9% (6.8x ATR), 2026-11-04 03:00 -> 2026-11-04 16:00
- timestamp: 2026-11-05 07:18 UTC · source: engine: daily research run · evidence: FACT: move of 6.8x the 1H ATR within 12 hours; 182 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: EXPANSION · review: 2026-11-12
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate

### UNI up +7.9% (5.0x ATR), 2026-11-04 03:00 -> 2026-11-04 16:00
- timestamp: 2026-11-05 07:18 UTC · source: engine: daily research run · evidence: FACT: move of 5.0x the 1H ATR within 12 hours; 182 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: UNI · timeframe: 1h · regime: RANGE · review: 2026-11-12
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate

### BTC down -5.8% (11.5x ATR), 2026-11-05 11:00 -> 2026-11-05 23:00
- timestamp: 2026-11-06 07:20 UTC · source: engine: daily research run · evidence: FACT: move of 11.5x the 1H ATR within 12 hours; 184 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BULL · review: 2026-11-13
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### ETH down -7.9% (11.0x ATR), 2026-11-05 11:00 -> 2026-11-05 22:00
- timestamp: 2026-11-06 07:20 UTC · source: engine: daily research run · evidence: FACT: move of 11.0x the 1H ATR within 12 hours; 184 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: WEAK_BULL · review: 2026-11-13
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SOL down -7.6% (8.5x ATR), 2026-11-05 11:00 -> 2026-11-05 18:00
- timestamp: 2026-11-06 07:20 UTC · source: engine: daily research run · evidence: FACT: move of 8.5x the 1H ATR within 12 hours; 184 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: TRANSITION · review: 2026-11-13
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### BNB down -4.0% (7.8x ATR), 2026-11-05 11:00 -> 2026-11-05 23:00
- timestamp: 2026-11-06 07:20 UTC · source: engine: daily research run · evidence: FACT: move of 7.8x the 1H ATR within 12 hours; 184 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-11-13
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### XRP down -8.4% (11.5x ATR), 2026-11-05 11:00 -> 2026-11-06 00:00
- timestamp: 2026-11-06 07:20 UTC · source: engine: daily research run · evidence: FACT: move of 11.5x the 1H ATR within 12 hours; 184 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BULL · review: 2026-11-13
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SUI down -9.0% (7.6x ATR), 2026-11-05 11:00 -> 2026-11-05 23:00
- timestamp: 2026-11-06 07:20 UTC · source: engine: daily research run · evidence: FACT: move of 7.6x the 1H ATR within 12 hours; 184 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2026-11-13
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-AOMACD v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### UNI down -12.1% (7.1x ATR), 2026-11-05 03:00 -> 2026-11-05 16:00
- timestamp: 2026-11-06 07:20 UTC · source: engine: daily research run · evidence: FACT: move of 7.1x the 1H ATR within 12 hours; 184 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: UNI · timeframe: 1h · regime: WEAK_BULL · review: 2026-11-13
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BTC down -2.5% (12.6x ATR), 2026-11-08 15:00 -> 2026-11-08 22:00
- timestamp: 2026-11-09 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 12.6x the 1H ATR within 12 hours; 188 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: COMPRESSION · review: 2026-11-16
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P05-RANGE-REVERSAL-V2 v1.0 15m: signal
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP-15M v1.0 15m: no valid stop / target
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### ETH down -5.1% (17.6x ATR), 2026-11-08 15:00 -> 2026-11-08 22:00
- timestamp: 2026-11-09 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 17.6x the 1H ATR within 12 hours; 188 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: COMPRESSION · review: 2026-11-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: no valid stop / target
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - S5-SWEEP-MSS-FVG v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S7-SILVER-BULLET v1.0 15m: blocked by the regime gate
  - S7-SILVER-BULLET-5M v1.0 15m: blocked by the regime gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### SOL down -4.2% (8.7x ATR), 2026-11-08 11:00 -> 2026-11-08 22:00
- timestamp: 2026-11-09 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 8.7x the 1H ATR within 12 hours; 188 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: UNCLEAR · review: 2026-11-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### XRP down -5.8% (9.6x ATR), 2026-11-08 18:00 -> 2026-11-09 07:00
- timestamp: 2026-11-09 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 9.6x the 1H ATR within 12 hours; 188 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: TRANSITION · review: 2026-11-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the permission gate
  - P04-MACD-SUPERTREND-V2 v1.0 1h: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 1h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - R4-AOMACD v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - bb_squeeze_breakout v1.0 30m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BNB down -2.7% (10.6x ATR), 2026-11-08 12:00 -> 2026-11-08 22:00
- timestamp: 2026-11-09 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 10.6x the 1H ATR within 12 hours; 188 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-11-16
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - macd_trend_cross v1.0 30m: blocked by the regime gate

### SUI down -4.8% (8.2x ATR), 2026-11-08 11:00 -> 2026-11-08 22:00
- timestamp: 2026-11-09 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 8.2x the 1H ATR within 12 hours; 188 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-16
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the permission gate
  - P04-MACD-SUPERTREND-V2 v1.0 15m: signal
  - P04-MACD-SUPERTREND-V2 v1.0 30m: signal
  - P04-MACD-SUPERTREND-V5 v1.0 15m: signal
  - P04-MACD-SUPERTREND-V5 v1.0 30m: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 30m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - bb_squeeze_breakout v1.0 15m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### BTC down -1.6% (6.8x ATR), 2026-11-08 20:00 -> 2026-11-09 09:00
- timestamp: 2026-11-10 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 6.8x the 1H ATR within 12 hours; 189 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-11-17
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - P11-MOMENTUM-V1-FDISP v1.0 30m: signal
  - P11-MOMENTUM-V1-FRETEST v1.0 30m: signal
  - P11-MOMENTUM-V1-FRETEST-FDISP v1.0 30m: signal
  - R4-AOMACD v1.0 1h: blocked by the regime gate
  - R4-AOMACD v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### ETH down -4.7% (14.5x ATR), 2026-11-08 20:00 -> 2026-11-09 09:00
- timestamp: 2026-11-10 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 14.5x the 1H ATR within 12 hours; 189 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: COMPRESSION · review: 2026-11-17
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V5 v1.0 30m: blocked by the regime gate
  - P11-MOMENTUM-V1-FDISP v1.0 30m: signal
  - P11-MOMENTUM-V1-FRETEST v1.0 30m: signal
  - P11-MOMENTUM-V1-FRETEST-FDISP v1.0 30m: signal
  - R4-AOMACD v1.0 1h: blocked by the regime gate
  - R4-AOMACD v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.1 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FDISP v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### XRP down -4.8% (7.9x ATR), 2026-11-08 20:00 -> 2026-11-09 09:00
- timestamp: 2026-11-10 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 7.9x the 1H ATR within 12 hours; 189 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: TRANSITION · review: 2026-11-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the permission gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### SUI up +7.2% (5.5x ATR), 2026-11-09 07:00 -> 2026-11-09 16:00
- timestamp: 2026-11-10 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 189 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the permission gate
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BNB down -1.9% (7.0x ATR), 2026-11-08 20:00 -> 2026-11-09 09:00
- timestamp: 2026-11-10 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 189 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-11-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### ETH down -4.7% (6.6x ATR), 2026-11-10 08:00 -> 2026-11-10 17:00
- timestamp: 2026-11-11 07:00 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 193 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-18
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### SOL down -4.8% (5.8x ATR), 2026-11-10 07:00 -> 2026-11-10 17:00
- timestamp: 2026-11-11 07:00 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 193 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: RANGE · review: 2026-11-18
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### ZEC down -14.8% (8.3x ATR), 2026-11-10 14:00 -> 2026-11-10 17:00
- timestamp: 2026-11-11 07:00 UTC · source: engine: daily research run · evidence: FACT: move of 8.3x the 1H ATR within 12 hours; 193 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-18
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### BNB down -2.9% (6.0x ATR), 2026-11-10 08:00 -> 2026-11-10 17:00
- timestamp: 2026-11-11 07:00 UTC · source: engine: daily research run · evidence: FACT: move of 6.0x the 1H ATR within 12 hours; 193 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-11-18
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BTC down -5.2% (7.6x ATR), 2026-11-12 17:00 -> 2026-11-13 06:00
- timestamp: 2026-11-13 07:11 UTC · source: engine: daily research run · evidence: FACT: move of 7.6x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-20
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V2-FDISP v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP v1.0 1h: signal
  - P01-BREAKOUT-V2-FDISP v1.0 30m: signal
  - P01-BREAKOUT-V4-S1 v1.0 4h: signal
  - P01-BREAKOUT-V5-FDISP v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5-FDISP v1.0 1h: signal
  - P01-BREAKOUT-V5-FDISP v1.0 30m: signal
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: signal
  - P03-FIB-PULLBACK-V2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: signal
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT v1.0 1h: signal
  - TRD-H4-BREAKOUT v1.0 30m: signal
  - TRD-H4-BREAKOUT v1.0 5m: blocked by the permission gate
  - TRD-H4-BREAKOUT-FDISP v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-FDISP v1.0 1h: signal
  - TRD-H4-BREAKOUT-FDISP v1.0 30m: signal
  - TRD-H4-BREAKOUT-FDISP v1.0 5m: blocked by the permission gate
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: blocked by the permission gate
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-S3 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3 v1.0 5m: blocked by the permission gate
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 5m: blocked by the permission gate
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - donchian_breakout v1.0 1h: signal
  - donchian_breakout v1.0 30m: signal
  - donchian_breakout v1.0 4h: signal
  - donchian_breakout-VEXIT v1.0 1h: signal
  - donchian_breakout-VEXIT v1.0 30m: signal
  - donchian_breakout-VEXIT v1.0 4h: signal
  - donchian_breakout-VEXIT-FDISP v1.0 1h: signal
  - donchian_breakout-VEXIT-FDISP v1.0 30m: signal
  - donchian_breakout-VEXIT-FDISP v1.0 4h: signal
  - donchian_breakout-VEXIT-S4 v1.0 1h: signal
  - donchian_breakout-VEXIT-S4 v1.0 30m: signal
  - donchian_breakout-VEXIT-S4 v1.0 4h: signal
  - ema_9_21_cross v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ETH down -5.3% (6.8x ATR), 2026-11-12 23:00 -> 2026-11-13 06:00
- timestamp: 2026-11-13 07:11 UTC · source: engine: daily research run · evidence: FACT: move of 6.8x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-20
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P03-FIB-PULLBACK-V2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: no valid stop / target
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - ema_9_21_cross v1.0 5m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### BNB down -4.7% (7.5x ATR), 2026-11-12 23:00 -> 2026-11-13 06:00
- timestamp: 2026-11-13 07:11 UTC · source: engine: daily research run · evidence: FACT: move of 7.5x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-20
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P03-FIB-PULLBACK-V2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - ema_9_21_cross v1.0 5m: signal
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### BTC down -4.0% (6.5x ATR), 2026-11-12 23:00 -> 2026-11-13 08:00
- timestamp: 2026-11-14 06:57 UTC · source: engine: daily research run · evidence: FACT: move of 6.5x the 1H ATR within 12 hours; 191 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-21
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: signal
  - TRD-H4-BREAKOUT v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - trend_pullback v1.0 15m: signal

### ETH down -4.3% (5.5x ATR), 2026-11-12 23:00 -> 2026-11-13 09:00
- timestamp: 2026-11-14 06:57 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 191 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-21
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P04-MACD-SUPERTREND-V2 v1.0 15m: signal
  - P04-MACD-SUPERTREND-V5 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - ema_9_21_cross v1.0 5m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### SOL down -6.5% (5.7x ATR), 2026-11-13 19:00 -> 2026-11-14 04:00
- timestamp: 2026-11-14 06:57 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 191 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: UNCLEAR · review: 2026-11-21
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - R4-AOMACD v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - ema_9_21_cross v1.0 30m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BNB down -4.1% (6.5x ATR), 2026-11-12 23:00 -> 2026-11-13 08:00
- timestamp: 2026-11-14 06:57 UTC · source: engine: daily research run · evidence: FACT: move of 6.5x the 1H ATR within 12 hours; 191 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-21
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - ema_9_21_cross v1.0 5m: signal
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### SUI up +6.9% (5.1x ATR), 2026-11-13 04:00 -> 2026-11-13 15:00
- timestamp: 2026-11-14 06:57 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 191 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-21
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the regime gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BTC down -6.3% (8.1x ATR), 2026-11-14 13:00 -> 2026-11-15 02:00
- timestamp: 2026-11-15 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 8.1x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V2-FDISP v1.0 15m: signal
  - P01-BREAKOUT-V2-FDISP-FNOTEXT v1.0 15m: signal
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 15m: signal
  - P01-BREAKOUT-V5-FDISP v1.0 15m: signal
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - bb_squeeze_breakout v1.0 15m: signal
  - bb_squeeze_breakout v1.0 30m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### ETH down -8.6% (8.8x ATR), 2026-11-14 13:00 -> 2026-11-15 02:00
- timestamp: 2026-11-15 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 8.8x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-BREAKOUT v1.0 15m: signal
  - TRD-H4-BREAKOUT v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - bb_squeeze_breakout v1.0 15m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### SOL down -10.1% (9.0x ATR), 2026-11-14 13:00 -> 2026-11-15 02:00
- timestamp: 2026-11-15 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 9.0x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-BREAKOUT v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - bb_squeeze_breakout v1.0 15m: signal
  - ema_9_21_cross v1.0 15m: signal
  - liquidity_sweep_reversal v1.0 5m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### BNB down -6.9% (7.8x ATR), 2026-11-14 11:00 -> 2026-11-14 23:00
- timestamp: 2026-11-15 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 7.8x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### XRP down -9.7% (9.1x ATR), 2026-11-14 13:00 -> 2026-11-14 23:00
- timestamp: 2026-11-15 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 9.1x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### SUI down -11.5% (8.7x ATR), 2026-11-14 11:00 -> 2026-11-14 23:00
- timestamp: 2026-11-15 07:06 UTC · source: engine: daily research run · evidence: FACT: move of 8.7x the 1H ATR within 12 hours; 192 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal

### BTC down -3.9% (5.4x ATR), 2026-11-19 13:00 -> 2026-11-19 22:00
- timestamp: 2026-11-20 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 5.4x the 1H ATR within 12 hours; 214 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-11-27
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: signal
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - liquidity_sweep_reversal v1.0 15m: signal
  - liquidity_sweep_reversal v1.0 5m: signal

### ETH down -4.3% (5.1x ATR), 2026-11-19 13:00 -> 2026-11-20 02:00
- timestamp: 2026-11-20 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 214 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: RANGE · review: 2026-11-27
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: signal
  - TRD-H4-BREAKOUT v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - liquidity_sweep_reversal v1.0 15m: signal
  - macd_trend_cross v1.0 30m: blocked by the regime gate

### ZEC down -8.4% (5.5x ATR), 2026-11-19 13:00 -> 2026-11-20 02:00
- timestamp: 2026-11-20 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 214 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: RANGE · review: 2026-11-27
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 30m: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 15m: signal
  - P06-VWAP-REVERSION-V2 v1.0 15m: signal
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-S2 v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 1h: signal
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### BNB down -3.4% (5.7x ATR), 2026-11-19 13:00 -> 2026-11-20 02:00
- timestamp: 2026-11-20 07:41 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 214 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: UNCLEAR · review: 2026-11-27
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 30m: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - P06-VWAP-REVERSION-V2 v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT v1.0 5m: blocked by the regime gate
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S2 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S2 v1.0 1h: blocked by the regime gate
  - TRD-H4-BREAKOUT-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S2 v1.0 5m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S3 v1.0 5m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: blocked by the regime gate
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-S2 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-S2 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - donchian_breakout-VEXIT-FDISP-S2 v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### BTC down -5.8% (6.0x ATR), 2026-11-20 10:00 -> 2026-11-20 19:00
- timestamp: 2026-11-21 07:39 UTC · source: engine: daily research run · evidence: FACT: move of 6.0x the 1H ATR within 12 hours; 220 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-28
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: signal
  - P03-FIB-PULLBACK-V2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P07-SQUEEZE-RETEST-V1 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V3 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V4 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: signal
  - TRD-H4-BREAKOUT v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### ETH down -8.8% (7.8x ATR), 2026-11-20 10:00 -> 2026-11-20 21:00
- timestamp: 2026-11-21 07:39 UTC · source: engine: daily research run · evidence: FACT: move of 7.8x the 1H ATR within 12 hours; 220 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-28
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P03-FIB-PULLBACK-V2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 1h: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### SOL down -6.8% (5.6x ATR), 2026-11-20 10:00 -> 2026-11-20 21:00
- timestamp: 2026-11-21 07:39 UTC · source: engine: daily research run · evidence: FACT: move of 5.6x the 1H ATR within 12 hours; 220 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-28
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### XRP down -7.7% (6.6x ATR), 2026-11-20 10:00 -> 2026-11-20 21:00
- timestamp: 2026-11-21 07:39 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 220 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: RANGE · review: 2026-11-28
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - R4-AOMACD v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: blocked by the regime gate

### ZEC down -13.3% (7.2x ATR), 2026-11-20 08:00 -> 2026-11-20 21:00
- timestamp: 2026-11-21 07:39 UTC · source: engine: daily research run · evidence: FACT: move of 7.2x the 1H ATR within 12 hours; 220 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-11-28
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate

### SUI down -8.5% (6.6x ATR), 2026-11-20 09:00 -> 2026-11-20 21:00
- timestamp: 2026-11-21 07:39 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 220 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-28
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: signal
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: signal
  - P03-FIB-PULLBACK-V2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P07-SQUEEZE-RETEST-V2 v1.0 1h: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V5 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### BNB down -6.8% (7.8x ATR), 2026-11-20 10:00 -> 2026-11-20 21:00
- timestamp: 2026-11-21 07:39 UTC · source: engine: daily research run · evidence: FACT: move of 7.8x the 1H ATR within 12 hours; 220 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: WEAK_BEAR · review: 2026-11-28
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: signal
  - P03-FIB-PULLBACK-V2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P07-SQUEEZE-RETEST-V1 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V3 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V4 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: signal
  - TRD-H4-BREAKOUT-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 5m: no valid stop / target
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - ema_9_21_cross v1.0 5m: signal
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### BTC up +8.5% (5.7x ATR), 2026-11-21 05:00 -> 2026-11-21 14:00
- timestamp: 2026-11-22 07:23 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 219 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: EXPANSION · review: 2026-11-29
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the permission gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 15m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### ETH up +8.9% (5.3x ATR), 2026-11-21 05:00 -> 2026-11-21 14:00
- timestamp: 2026-11-22 07:23 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 219 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-11-29
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the permission gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 15m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### BNB up +7.5% (5.2x ATR), 2026-11-21 05:00 -> 2026-11-21 14:00
- timestamp: 2026-11-22 07:23 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 219 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: EXPANSION · review: 2026-11-29
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the permission gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 15m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### BTC up +5.3% (6.2x ATR), 2026-11-23 02:00 -> 2026-11-23 14:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 6.2x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: TRANSITION · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ETH up +6.1% (7.2x ATR), 2026-11-23 02:00 -> 2026-11-23 14:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 7.2x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V2 v1.0 15m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ETH down -5.8% (5.2x ATR), 2026-11-23 13:00 -> 2026-11-24 02:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SOL up +9.0% (10.8x ATR), 2026-11-23 02:00 -> 2026-11-23 14:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 10.8x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: COMPRESSION · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P04-MACD-SUPERTREND-V2 v1.0 1h: blocked by the regime gate
  - P04-MACD-SUPERTREND-V2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 1h: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### SOL down -6.2% (5.1x ATR), 2026-11-23 13:00 -> 2026-11-24 02:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: UNCLEAR · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### XRP up +8.3% (9.9x ATR), 2026-11-23 02:00 -> 2026-11-23 15:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 9.9x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: COMPRESSION · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### ZEC up +10.0% (6.4x ATR), 2026-11-23 02:00 -> 2026-11-23 15:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 6.4x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: COMPRESSION · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate

### ZEC down -12.3% (5.3x ATR), 2026-11-23 14:00 -> 2026-11-24 03:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: UNCLEAR · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 30m: blocked by the regime gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 15m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-S2 v1.0 30m: blocked by the regime gate
  - ema_9_21_cross v1.0 15m: blocked by the regime gate
  - ema_9_21_cross v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - macd_trend_cross v1.0 30m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate

### SUI up +11.1% (11.2x ATR), 2026-11-23 02:00 -> 2026-11-23 15:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 11.2x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate

### BNB up +4.4% (5.8x ATR), 2026-11-23 02:00 -> 2026-11-23 14:00
- timestamp: 2026-11-24 10:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 236 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: TRANSITION · review: 2026-12-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P01-BREAKOUT-V2 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FRETEST v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5-FRETEST v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V2 v1.0 15m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### BTC up +4.8% (5.1x ATR), 2026-11-25 13:00 -> 2026-11-26 02:00
- timestamp: 2026-11-26 08:50 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 241 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SOL up +6.3% (5.4x ATR), 2026-11-25 13:00 -> 2026-11-26 02:00
- timestamp: 2026-11-26 08:50 UTC · source: engine: daily research run · evidence: FACT: move of 5.4x the 1H ATR within 12 hours; 241 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### XRP up +6.5% (6.0x ATR), 2026-11-25 13:00 -> 2026-11-26 02:00
- timestamp: 2026-11-26 08:50 UTC · source: engine: daily research run · evidence: FACT: move of 6.0x the 1H ATR within 12 hours; 241 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: no valid stop / target
  - PB-B-SWEEP-15M v1.0 15m: no valid stop / target
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - PB-B-SWEEP-noCVD v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate

### ZEC up +12.2% (6.1x ATR), 2026-11-25 13:00 -> 2026-11-26 02:00
- timestamp: 2026-11-26 08:50 UTC · source: engine: daily research run · evidence: FACT: move of 6.1x the 1H ATR within 12 hours; 241 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: no valid stop / target
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - R4-CLUC v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SUI up +9.1% (7.0x ATR), 2026-11-25 13:00 -> 2026-11-26 02:00
- timestamp: 2026-11-26 08:50 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 241 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate

### BNB up +4.4% (5.3x ATR), 2026-11-25 13:00 -> 2026-11-26 02:00
- timestamp: 2026-11-26 08:50 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 241 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-03
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BTC down -3.9% (6.0x ATR), 2026-11-27 12:00 -> 2026-11-27 15:00
- timestamp: 2026-11-28 08:22 UTC · source: engine: daily research run · evidence: FACT: move of 6.0x the 1H ATR within 12 hours; 238 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: TRANSITION · review: 2026-12-05
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: no valid stop / target
  - PB-B-SWEEP-15M v1.0 15m: no valid stop / target
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - PB-B-SWEEP-noCVD v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 4h: signal

### ETH down -5.0% (5.8x ATR), 2026-11-27 05:00 -> 2026-11-27 15:00
- timestamp: 2026-11-28 08:22 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 238 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: RANGE · review: 2026-12-05
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - R4-BBRSI v1.0 1h: signal
  - R4-BBRSI v1.0 30m: signal
  - S8-PDH-PDL-SWEEP v1.0 1h: signal
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: signal
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: signal
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 1h: signal

### XRP up +3.9% (5.0x ATR), 2026-11-26 23:00 -> 2026-11-27 11:00
- timestamp: 2026-11-28 08:22 UTC · source: engine: daily research run · evidence: FACT: move of 5.0x the 1H ATR within 12 hours; 238 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: COMPRESSION · review: 2026-12-05
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V2 v1.0 15m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### XRP down -4.3% (5.2x ATR), 2026-11-27 10:00 -> 2026-11-27 15:00
- timestamp: 2026-11-28 08:22 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 238 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BULL · review: 2026-12-05
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 4h: signal

### BNB down -3.6% (5.6x ATR), 2026-11-27 05:00 -> 2026-11-27 15:00
- timestamp: 2026-11-28 08:22 UTC · source: engine: daily research run · evidence: FACT: move of 5.6x the 1H ATR within 12 hours; 238 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-12-05
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - R4-BBRSI v1.0 1h: signal
  - R4-BBRSI v1.0 30m: signal
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 4h: signal

### BTC up +3.6% (6.5x ATR), 2026-11-29 10:00 -> 2026-11-29 19:00
- timestamp: 2026-11-30 08:56 UTC · source: engine: daily research run · evidence: FACT: move of 6.5x the 1H ATR within 12 hours; 249 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the permission gate
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SOL up +4.5% (5.7x ATR), 2026-11-29 10:00 -> 2026-11-29 19:00
- timestamp: 2026-11-30 08:56 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 249 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: TRANSITION · review: 2026-12-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### XRP up +3.6% (5.7x ATR), 2026-11-29 10:00 -> 2026-11-29 19:00
- timestamp: 2026-11-30 08:56 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 249 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: TRANSITION · review: 2026-12-07
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - P06-VWAP-REVERSION-V2 v1.0 30m: blocked by the regime gate
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: signal
  - PB-B-SWEEP-15M v1.0 15m: signal
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ZEC up +9.0% (5.6x ATR), 2026-11-29 10:00 -> 2026-11-29 20:00
- timestamp: 2026-11-30 08:56 UTC · source: engine: daily research run · evidence: FACT: move of 5.6x the 1H ATR within 12 hours; 249 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: UNCLEAR · review: 2026-12-07
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P06-VWAP-REVERSION-V2 v1.0 15m: signal
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate

### BNB up +3.2% (6.3x ATR), 2026-11-29 10:00 -> 2026-11-29 19:00
- timestamp: 2026-11-30 08:56 UTC · source: engine: daily research run · evidence: FACT: move of 6.3x the 1H ATR within 12 hours; 249 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: UNCLEAR · review: 2026-12-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - P06-VWAP-REVERSION-V2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate

### ZEC up +13.4% (5.8x ATR), 2026-11-30 14:00 -> 2026-12-01 03:00
- timestamp: 2026-12-01 11:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 253 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-12-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V2 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V5 v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### SUI up +6.4% (5.4x ATR), 2026-11-30 19:00 -> 2026-12-01 04:00
- timestamp: 2026-12-01 11:14 UTC · source: engine: daily research run · evidence: FACT: move of 5.4x the 1H ATR within 12 hours; 253 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2026-12-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - S5-SWEEP-MSS-FVG v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ZEC up +13.4% (5.8x ATR), 2026-11-30 14:00 -> 2026-12-01 03:00
- timestamp: 2026-12-01 16:35 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 258 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-12-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### SUI up +6.4% (5.4x ATR), 2026-11-30 19:00 -> 2026-12-01 04:00
- timestamp: 2026-12-01 16:35 UTC · source: engine: daily research run · evidence: FACT: move of 5.4x the 1H ATR within 12 hours; 258 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2026-12-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - S5-SWEEP-MSS-FVG v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BTC down -13.4% (19.1x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 19.1x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-11
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: signal
  - P03-FIB-PULLBACK-V2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - S5-SWEEP-MSS-FVG v1.0 30m: no valid stop / target
  - S5-SWEEP-MSS-FVG-5M v1.0 30m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### ETH down -9.2% (11.1x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 11.1x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-11
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### ETH up +8.4% (5.1x ATR), 2026-12-03 12:00 -> 2026-12-03 22:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - P06-VWAP-REVERSION-V2 v1.0 30m: blocked by the regime gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SOL down -11.1% (12.3x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 12.3x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: RANGE · review: 2026-12-11
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V2 v1.0 1h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V5 v1.0 1h: blocked by the regime gate
  - S5-SWEEP-MSS-FVG v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - rsi2_dip_buy v1.0 30m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate

### SOL up +10.2% (5.8x ATR), 2026-12-03 12:00 -> 2026-12-03 23:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P06-VWAP-REVERSION-V2 v1.0 15m: blocked by the regime gate
  - P06-VWAP-REVERSION-V2 v1.0 30m: blocked by the regime gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### BNB down -10.5% (16.3x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 16.3x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### XRP down -8.1% (10.6x ATR), 2026-12-03 01:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 10.6x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-11
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - bb_squeeze_breakout v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 1h: signal
  - donchian_breakout-VEXIT-S4 v1.1 1h: signal
  - donchian_breakout-VEXIT-S4-FRETEST v1.0 1h: signal
  - donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 1h: signal
  - ema_9_21_cross v1.0 5m: signal
  - liquidity_sweep_reversal v1.0 5m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 4h: blocked by the regime gate

### ZEC down -10.0% (6.2x ATR), 2026-12-03 03:00 -> 2026-12-03 12:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.2x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ZEC up +36.8% (14.5x ATR), 2026-12-03 11:00 -> 2026-12-03 23:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 14.5x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SUI down -9.8% (9.5x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 00:16 UTC · source: engine: daily research run · evidence: FACT: move of 9.5x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BTC down -13.4% (19.1x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 19.1x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-11
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: signal
  - P03-FIB-PULLBACK-V2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - S5-SWEEP-MSS-FVG v1.0 30m: no valid stop / target
  - S5-SWEEP-MSS-FVG-5M v1.0 30m: no valid stop / target
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - liquidity_sweep_reversal v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### ETH down -9.2% (11.1x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 11.1x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-11
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### ETH up +8.4% (5.1x ATR), 2026-12-03 12:00 -> 2026-12-03 22:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: EXPANSION · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SOL down -11.1% (12.3x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 12.3x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: RANGE · review: 2026-12-11
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - rsi2_dip_buy v1.0 30m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate

### SOL up +10.2% (5.8x ATR), 2026-12-03 12:00 -> 2026-12-03 23:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### XRP down -8.1% (10.6x ATR), 2026-12-03 01:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 10.6x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-11
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P04-MACD-SUPERTREND-V2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - bb_squeeze_breakout v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-S4 v1.0 1h: signal
  - donchian_breakout-VEXIT-S4 v1.1 1h: signal
  - donchian_breakout-VEXIT-S4-FRETEST v1.0 1h: signal
  - donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 1h: signal
  - ema_9_21_cross v1.0 5m: signal
  - liquidity_sweep_reversal v1.0 5m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 4h: blocked by the regime gate

### ZEC down -10.0% (6.2x ATR), 2026-12-03 03:00 -> 2026-12-03 12:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 6.2x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ZEC up +36.8% (14.5x ATR), 2026-12-03 11:00 -> 2026-12-03 23:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 14.5x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### BNB down -10.5% (16.3x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 16.3x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SUI down -9.8% (9.5x ATR), 2026-12-03 03:00 -> 2026-12-03 13:00
- timestamp: 2026-12-04 01:28 UTC · source: engine: daily research run · evidence: FACT: move of 9.5x the 1H ATR within 12 hours; 256 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2026-12-11
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BTC down -16.4% (7.4x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 03:31 UTC · source: engine: daily research run · evidence: FACT: move of 7.4x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V4-S1 v1.0 4h: signal
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: signal
  - P03-FIB-PULLBACK-V2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 1h: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: signal
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK-S4 v1.0 15m: signal
  - TRD-H4-PULLBACK-S4 v1.0 1h: signal
  - TRD-H4-PULLBACK-S4 v1.0 30m: signal
  - TRD-H4-PULLBACK-S4 v1.0 5m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### ETH down -13.6% (7.8x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 03:31 UTC · source: engine: daily research run · evidence: FACT: move of 7.8x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: signal
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### SOL down -16.5% (8.3x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 03:31 UTC · source: engine: daily research run · evidence: FACT: move of 8.3x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - donchian_breakout-VEXIT-S4 v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: blocked by the regime gate

### BNB down -16.8% (10.2x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 03:31 UTC · source: engine: daily research run · evidence: FACT: move of 10.2x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### XRP down -14.0% (7.3x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 03:31 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT v1.0 5m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: signal
  - TRD-H4-BREAKOUT-S3 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3 v1.0 5m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: signal
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: signal
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK-S4 v1.0 15m: signal
  - TRD-H4-PULLBACK-S4 v1.0 30m: signal
  - TRD-H4-PULLBACK-S4 v1.0 5m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### SUI down -16.2% (7.6x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 03:31 UTC · source: engine: daily research run · evidence: FACT: move of 7.6x the 1H ATR within 12 hours; 255 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BTC down -16.4% (7.4x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 08:21 UTC · source: engine: daily research run · evidence: FACT: move of 7.4x the 1H ATR within 12 hours; 259 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V4-S1 v1.0 4h: signal
  - P02-EMA-PULLBACK-V2 v1.0 15m: signal
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: signal
  - P02-EMA-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 1h: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: signal
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK-S4 v1.0 15m: signal
  - TRD-H4-PULLBACK-S4 v1.0 1h: signal
  - TRD-H4-PULLBACK-S4 v1.0 30m: signal
  - TRD-H4-PULLBACK-S4 v1.0 5m: signal
  - TRD-H4-PULLBACK-S4-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S4-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S4-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S4-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal

### ETH down -13.6% (7.8x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 08:21 UTC · source: engine: daily research run · evidence: FACT: move of 7.8x the 1H ATR within 12 hours; 259 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: signal
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### SOL down -16.5% (8.3x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 08:21 UTC · source: engine: daily research run · evidence: FACT: move of 8.3x the 1H ATR within 12 hours; 259 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - donchian_breakout-VEXIT-S4 v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: blocked by the regime gate

### BNB down -16.8% (10.2x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 08:21 UTC · source: engine: daily research run · evidence: FACT: move of 10.2x the 1H ATR within 12 hours; 259 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### XRP down -14.0% (7.3x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 08:21 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 259 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: signal
  - P02-EMA-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT v1.0 5m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S2 v1.0 5m: signal
  - TRD-H4-BREAKOUT-S3 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3 v1.0 5m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 15m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 1h: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-S3-S2 v1.0 5m: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: signal
  - TRD-H4-PULLBACK v1.0 15m: signal
  - TRD-H4-PULLBACK v1.0 30m: signal
  - TRD-H4-PULLBACK v1.0 5m: signal
  - TRD-H4-PULLBACK-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK-S4 v1.0 15m: signal
  - TRD-H4-PULLBACK-S4 v1.0 30m: signal
  - TRD-H4-PULLBACK-S4 v1.0 5m: signal
  - TRD-H4-PULLBACK-S4-S2 v1.0 15m: signal
  - TRD-H4-PULLBACK-S4-S2 v1.0 1h: signal
  - TRD-H4-PULLBACK-S4-S2 v1.0 30m: signal
  - TRD-H4-PULLBACK-S4-S2 v1.0 5m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: signal
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal

### SUI down -16.2% (7.6x ATR), 2026-12-04 13:00 -> 2026-12-05 02:00
- timestamp: 2026-12-05 08:21 UTC · source: engine: daily research run · evidence: FACT: move of 7.6x the 1H ATR within 12 hours; 259 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: HIGH_VOL_RANGE · review: 2026-12-12
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BTC up +6.9% (6.7x ATR), 2026-12-09 06:00 -> 2026-12-09 19:00
- timestamp: 2026-12-10 13:56 UTC · source: engine: daily research run · evidence: FACT: move of 6.7x the 1H ATR within 12 hours; 271 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-12-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - R4-AOMACD v1.0 1h: blocked by the regime gate
  - R4-AOMACD v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### ETH up +7.8% (7.7x ATR), 2026-12-09 06:00 -> 2026-12-09 16:00
- timestamp: 2026-12-10 13:56 UTC · source: engine: daily research run · evidence: FACT: move of 7.7x the 1H ATR within 12 hours; 271 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### SOL up +6.5% (5.5x ATR), 2026-12-09 02:00 -> 2026-12-09 15:00
- timestamp: 2026-12-10 13:56 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 271 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: COMPRESSION · review: 2026-12-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### XRP up +5.6% (5.9x ATR), 2026-12-09 06:00 -> 2026-12-09 15:00
- timestamp: 2026-12-10 13:56 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 271 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate

### BNB up +5.2% (5.5x ATR), 2026-12-09 02:00 -> 2026-12-09 15:00
- timestamp: 2026-12-10 13:56 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 271 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-12-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### NVDAB up +6.6% (6.8x ATR), 2026-12-09 11:00 -> 2026-12-10 00:00
- timestamp: 2026-12-10 13:56 UTC · source: engine: daily research run · evidence: FACT: move of 6.8x the 1H ATR within 12 hours; 271 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: NVDAB · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-17
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ETH down -5.5% (6.7x ATR), 2026-12-14 10:00 -> 2026-12-14 23:00
- timestamp: 2026-12-15 01:20 UTC · source: engine: daily research run · evidence: FACT: move of 6.7x the 1H ATR within 12 hours; 281 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: RANGE · review: 2026-12-22
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V2 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FRETEST v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5-FRETEST v1.0 15m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V2 v1.0 30m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 30m: blocked by the regime gate
  - PB-C-GRADED v1.0 5m: no valid stop / target
  - R4-AOMACD v1.0 1h: blocked by the regime gate
  - R4-AOMACD v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate

### XRP down -4.2% (6.2x ATR), 2026-12-14 13:00 -> 2026-12-14 23:00
- timestamp: 2026-12-15 01:20 UTC · source: engine: daily research run · evidence: FACT: move of 6.2x the 1H ATR within 12 hours; 281 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: RANGE · review: 2026-12-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S1 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 4h: blocked by the regime gate

### ZEC down -11.5% (8.8x ATR), 2026-12-14 10:00 -> 2026-12-14 23:00
- timestamp: 2026-12-15 01:20 UTC · source: engine: daily research run · evidence: FACT: move of 8.8x the 1H ATR within 12 hours; 281 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-22
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P04-MACD-SUPERTREND-V2 v1.0 15m: blocked by the permission gate
  - P04-MACD-SUPERTREND-V5 v1.0 15m: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### BNB down -3.4% (5.3x ATR), 2026-12-14 13:00 -> 2026-12-14 23:00
- timestamp: 2026-12-15 01:20 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 281 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-22
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: no valid stop / target
  - P03-FIB-PULLBACK-V5 v1.0 30m: no valid stop / target
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: no valid stop / target
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: no valid stop / target
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 30m: signal
  - trend_pullback v1.0 4h: blocked by the regime gate

### SUI down -5.5% (6.7x ATR), 2026-12-14 13:00 -> 2026-12-15 01:00
- timestamp: 2026-12-15 01:20 UTC · source: engine: daily research run · evidence: FACT: move of 6.7x the 1H ATR within 12 hours; 281 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-22
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V4-S1 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-S6 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P04-MACD-SUPERTREND-V1 v1.0 4h: blocked by the regime gate
  - P04-MACD-SUPERTREND-V3 v1.0 4h: blocked by the regime gate
  - P04-MACD-SUPERTREND-V4 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 1h: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: signal
  - rsi2_dip_buy v1.0 30m: signal
  - trend_pullback v1.0 15m: signal
  - trend_pullback v1.0 1h: signal
  - trend_pullback v1.0 30m: signal
  - trend_pullback v1.0 4h: blocked by the regime gate

### NVDAB down -3.8% (6.7x ATR), 2026-12-14 09:00 -> 2026-12-14 21:00
- timestamp: 2026-12-15 01:20 UTC · source: engine: daily research run · evidence: FACT: move of 6.7x the 1H ATR within 12 hours; 281 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: NVDAB · timeframe: 1h · regime: RANGE · review: 2026-12-22
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 1h: signal
  - rsi2_dip_buy v1.0 30m: signal
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### ETH down -6.9% (6.3x ATR), 2026-12-16 04:00 -> 2026-12-16 17:00
- timestamp: 2026-12-17 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.3x the 1H ATR within 12 hours; 285 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: UNCLEAR · review: 2026-12-24
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the permission gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 30m: signal
  - TRD-H4-PULLBACK-noT4 v1.0 5m: no valid stop / target
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### ETH up +6.4% (6.3x ATR), 2026-12-17 08:00 -> 2026-12-17 18:00
- timestamp: 2026-12-18 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 6.3x the 1H ATR within 12 hours; 280 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2026-12-25
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S1 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the permission gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - R4-HLHB v1.0 4h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### XRP up +4.5% (5.3x ATR), 2026-12-17 09:00 -> 2026-12-17 21:00
- timestamp: 2026-12-18 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 5.3x the 1H ATR within 12 hours; 280 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: UNCLEAR · review: 2026-12-25
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V2 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2 v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-FRETEST v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-FRETEST v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V2-FRETEST v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FRETEST v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V5 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5 v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V5-FDISP v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5-FDISP v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V5-FDISP-FRETEST v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5-FDISP-FRETEST v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V5-FRETEST v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5-FRETEST v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S1 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the permission gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - donchian_breakout-VEXIT-FDISP-S1 v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 30m: blocked by the regime gate

### SUI up +6.6% (5.9x ATR), 2026-12-17 05:00 -> 2026-12-17 18:00
- timestamp: 2026-12-18 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 280 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2026-12-25
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the permission gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### ETH up +8.1% (7.3x ATR), 2026-12-18 13:00 -> 2026-12-19 01:00
- timestamp: 2026-12-19 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 285 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: UNCLEAR · review: 2026-12-26
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S5-SWEEP-MSS-FVG v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-5M v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - bb_squeeze_breakout v1.0 15m: blocked by the regime gate
  - donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 30m: blocked by the regime gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate

### SOL up +7.6% (7.6x ATR), 2026-12-18 13:00 -> 2026-12-19 01:00
- timestamp: 2026-12-19 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 7.6x the 1H ATR within 12 hours; 285 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-26
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### ZEC up +7.4% (5.0x ATR), 2026-12-18 13:00 -> 2026-12-19 01:00
- timestamp: 2026-12-19 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 5.0x the 1H ATR within 12 hours; 285 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: UNCLEAR · review: 2026-12-26
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate

### SUI up +7.1% (6.4x ATR), 2026-12-18 13:00 -> 2026-12-19 01:00
- timestamp: 2026-12-19 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 6.4x the 1H ATR within 12 hours; 285 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2026-12-26
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: signal
  - PB-B-SWEEP-15M v1.0 15m: signal
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - PB-B-SWEEP-noCVD v1.0 5m: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate

### SOL up +6.7% (5.8x ATR), 2026-12-18 14:00 -> 2026-12-19 03:00
- timestamp: 2026-12-20 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 280 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-27
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V2 v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-FRETEST v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FRETEST v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V5 v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V5-FDISP v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V5-FDISP-FRETEST v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V5-FRETEST v1.0 15m: blocked by the permission gate
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 30m: blocked by the regime gate
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### ZEC up +6.2% (5.1x ATR), 2026-12-20 04:00 -> 2026-12-20 14:00
- timestamp: 2026-12-21 01:20 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 290 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: COMPRESSION · review: 2026-12-28
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate

### ZEC down -6.6% (5.0x ATR), 2026-12-20 13:00 -> 2026-12-20 23:00
- timestamp: 2026-12-21 01:20 UTC · source: engine: daily research run · evidence: FACT: move of 5.0x the 1H ATR within 12 hours; 290 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: COMPRESSION · review: 2026-12-28
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - R4-BBRSI v1.0 1h: signal
  - R4-BBRSI v1.0 30m: signal
  - R4-CLUC v1.0 15m: signal
  - R4-CLUC v1.0 30m: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BTC up +8.2% (9.1x ATR), 2026-12-22 17:00 -> 2026-12-22 23:00
- timestamp: 2026-12-23 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 9.1x the 1H ATR within 12 hours; 294 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-12-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the permission gate
  - P04-MACD-SUPERTREND-V2 v1.0 15m: blocked by the permission gate
  - P04-MACD-SUPERTREND-V5 v1.0 15m: blocked by the permission gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the permission gate

### ETH up +7.1% (6.7x ATR), 2026-12-22 17:00 -> 2026-12-22 23:00
- timestamp: 2026-12-23 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.7x the 1H ATR within 12 hours; 294 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: UNCLEAR · review: 2026-12-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### SOL up +8.4% (8.0x ATR), 2026-12-22 17:00 -> 2026-12-22 23:00
- timestamp: 2026-12-23 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 8.0x the 1H ATR within 12 hours; 294 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: UNCLEAR · review: 2026-12-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V1 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V4 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V4-S2 v1.0 4h: blocked by the permission gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the permission gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the permission gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the permission gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the permission gate

### XRP up +7.1% (8.5x ATR), 2026-12-22 17:00 -> 2026-12-22 23:00
- timestamp: 2026-12-23 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 8.5x the 1H ATR within 12 hours; 294 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the regime gate
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the permission gate
  - S6-OB-FVG v1.0 15m: blocked by the permission gate
  - S6-OB-FVG-5M v1.0 15m: blocked by the permission gate
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BNB up +6.0% (7.9x ATR), 2026-12-22 17:00 -> 2026-12-22 23:00
- timestamp: 2026-12-23 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.9x the 1H ATR within 12 hours; 294 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2026-12-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the permission gate
  - P04-MACD-SUPERTREND-V2 v1.0 15m: blocked by the regime gate
  - P04-MACD-SUPERTREND-V5 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-5M v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the permission gate

### ZEC up +33.0% (20.8x ATR), 2026-12-22 13:00 -> 2026-12-22 23:00
- timestamp: 2026-12-23 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 20.8x the 1H ATR within 12 hours; 294 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-30
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P05-RANGE-REVERSAL-V4-S1 v1.0 4h: signal
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - RANGE-BAND-REENTRY v1.0 4h: signal
  - RANGE-CHANNEL-RECLAIM v1.0 4h: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the permission gate

### SUI up +7.6% (7.3x ATR), 2026-12-22 17:00 -> 2026-12-22 23:00
- timestamp: 2026-12-23 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 294 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: STRONG_BEAR · review: 2026-12-30
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: no valid stop / target
  - PB-B-SWEEP-15M v1.0 15m: no valid stop / target
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BTC up +5.3% (5.9x ATR), 2026-12-22 17:00 -> 2026-12-23 03:00
- timestamp: 2026-12-24 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.9x the 1H ATR within 12 hours; 293 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2026-12-31
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the permission gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the permission gate

### ZEC up +22.9% (13.3x ATR), 2026-12-22 17:00 -> 2026-12-23 03:00
- timestamp: 2026-12-24 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 13.3x the 1H ATR within 12 hours; 293 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: WEAK_BEAR · review: 2026-12-31
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V2-FDISP-FRETEST-S1 v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 15m: blocked by the permission gate
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: signal
  - PB-B-SWEEP-15M v1.0 15m: no valid stop / target
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - PB-B-SWEEP-noCVD v1.0 5m: signal
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-5M v1.0 15m: blocked by the permission gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### BTC up +5.5% (7.1x ATR), 2026-12-24 04:00 -> 2026-12-24 17:00
- timestamp: 2026-12-25 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.1x the 1H ATR within 12 hours; 293 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: RANGE · review: 2027-01-01
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### XRP up +5.2% (6.4x ATR), 2026-12-24 03:00 -> 2026-12-24 16:00
- timestamp: 2026-12-25 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.4x the 1H ATR within 12 hours; 293 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: UNCLEAR · review: 2027-01-01
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V2 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2 v1.0 1h: blocked by the regime gate
  - P01-BREAKOUT-V2-FRETEST v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FRETEST v1.0 1h: blocked by the regime gate
  - P01-BREAKOUT-V5 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5 v1.0 1h: blocked by the regime gate
  - P01-BREAKOUT-V5-FRETEST v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V5-FRETEST v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - bb_squeeze_breakout v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### BNB up +3.3% (5.0x ATR), 2026-12-24 04:00 -> 2026-12-24 17:00
- timestamp: 2026-12-25 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.0x the 1H ATR within 12 hours; 293 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2027-01-01
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P02-EMA-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: signal
  - P02-EMA-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: signal
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 1h: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BTC down -4.4% (6.8x ATR), 2026-12-27 19:00 -> 2026-12-28 08:00
- timestamp: 2026-12-29 01:21 UTC · source: engine: daily research run · evidence: FACT: move of 6.8x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: WEAK_BULL · review: 2027-01-05
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### ETH down -4.8% (6.7x ATR), 2026-12-27 19:00 -> 2026-12-28 08:00
- timestamp: 2026-12-29 01:21 UTC · source: engine: daily research run · evidence: FACT: move of 6.7x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: RANGE · review: 2027-01-05
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SOL down -4.3% (6.0x ATR), 2026-12-27 19:00 -> 2026-12-28 08:00
- timestamp: 2026-12-29 01:21 UTC · source: engine: daily research run · evidence: FACT: move of 6.0x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: WEAK_BULL · review: 2027-01-05
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### XRP down -4.8% (7.0x ATR), 2026-12-27 19:00 -> 2026-12-28 08:00
- timestamp: 2026-12-29 01:21 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: RANGE · review: 2027-01-05
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### BNB down -3.8% (7.4x ATR), 2026-12-27 19:00 -> 2026-12-28 08:00
- timestamp: 2026-12-29 01:21 UTC · source: engine: daily research run · evidence: FACT: move of 7.4x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2027-01-05
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate

### SUI down -4.9% (5.8x ATR), 2026-12-27 19:00 -> 2026-12-28 08:00
- timestamp: 2026-12-29 01:21 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2027-01-05
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### ZEC up +6.9% (5.5x ATR), 2026-12-29 11:00 -> 2026-12-29 23:00
- timestamp: 2026-12-30 01:15 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 310 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: TRANSITION · review: 2027-01-06
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S2 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V4-S2-S1 v1.0 4h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 1h: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BTC up +5.7% (7.9x ATR), 2026-12-30 20:00 -> 2026-12-31 01:00
- timestamp: 2026-12-31 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.9x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: UNCLEAR · review: 2027-01-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ETH up +5.0% (5.7x ATR), 2026-12-30 20:00 -> 2026-12-31 01:00
- timestamp: 2026-12-31 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.7x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2027-01-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate

### SOL up +4.7% (5.2x ATR), 2026-12-30 20:00 -> 2026-12-31 01:00
- timestamp: 2026-12-31 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: UNCLEAR · review: 2027-01-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate

### XRP up +3.7% (5.0x ATR), 2026-12-30 20:00 -> 2026-12-31 01:00
- timestamp: 2026-12-31 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.0x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: UNCLEAR · review: 2027-01-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate

### ZEC up +12.4% (6.2x ATR), 2026-12-29 19:00 -> 2026-12-30 08:00
- timestamp: 2026-12-31 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.2x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: EXPANSION · review: 2027-01-07
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V2 v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2 v1.0 1h: blocked by the permission gate
  - P01-BREAKOUT-V2 v1.0 30m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP v1.0 30m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-FRETEST v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-FRETEST v1.0 30m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-FRETEST-S1 v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-FRETEST-S1 v1.0 30m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 30m: blocked by the permission gate
  - P01-BREAKOUT-V2-FRETEST v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FRETEST v1.0 1h: blocked by the permission gate
  - P01-BREAKOUT-V2-FRETEST v1.0 30m: blocked by the permission gate
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the regime gate
  - P01-BREAKOUT-V5 v1.0 15m: signal
  - P01-BREAKOUT-V5 v1.0 1h: signal
  - P01-BREAKOUT-V5 v1.0 30m: signal
  - P01-BREAKOUT-V5-FDISP v1.0 15m: signal
  - P01-BREAKOUT-V5-FDISP v1.0 30m: signal
  - P01-BREAKOUT-V5-FDISP-FRETEST v1.0 15m: signal
  - P01-BREAKOUT-V5-FDISP-FRETEST v1.0 30m: signal
  - P01-BREAKOUT-V5-FRETEST v1.0 15m: signal
  - P01-BREAKOUT-V5-FRETEST v1.0 1h: signal
  - P01-BREAKOUT-V5-FRETEST v1.0 30m: signal
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the permission gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - P11-MOMENTUM-C v1.0 30m: signal
  - S6-OB-FVG-noSMC v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - donchian_breakout v1.0 1h: blocked by the permission gate
  - donchian_breakout v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT v1.0 1h: blocked by the permission gate
  - donchian_breakout-VEXIT v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-FRETEST v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-S1 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 4h: blocked by the regime gate
  - donchian_breakout-VEXIT-FDISP-S2 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-FRETEST v1.0 1h: blocked by the permission gate
  - donchian_breakout-VEXIT-FRETEST v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.0 1h: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.1 1h: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.1 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FDISP v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FDISP-S3 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST v1.0 1h: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 1h: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 1h: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the regime gate
  - trend_pullback v1.0 30m: blocked by the regime gate

### BNB up +3.6% (6.1x ATR), 2026-12-30 20:00 -> 2026-12-31 01:00
- timestamp: 2026-12-31 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.1x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2027-01-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SUI down -5.1% (5.2x ATR), 2026-12-30 13:00 -> 2026-12-30 21:00
- timestamp: 2026-12-31 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.2x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2027-01-07
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - PB-B-SWEEP v1.0 5m: signal
  - PB-B-SWEEP-15M v1.0 15m: no valid stop / target
  - PB-B-SWEEP-LIMIT v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### SUI up +6.8% (5.8x ATR), 2026-12-30 20:00 -> 2026-12-31 01:00
- timestamp: 2026-12-31 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.8x the 1H ATR within 12 hours; 312 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2027-01-07
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### BTC up +6.5% (8.9x ATR), 2026-12-30 20:00 -> 2026-12-31 06:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 8.9x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: UNCLEAR · review: 2027-01-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### ETH up +6.2% (7.0x ATR), 2026-12-30 20:00 -> 2026-12-31 06:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: TRANSITION · review: 2027-01-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate

### SOL up +4.6% (5.1x ATR), 2026-12-30 20:00 -> 2026-12-31 03:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: UNCLEAR · review: 2027-01-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 30m: blocked by the regime gate
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate

### SOL down -5.6% (5.4x ATR), 2026-12-31 13:00 -> 2026-12-31 19:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.4x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: EXPANSION · review: 2027-01-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V2 v1.0 15m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V5 v1.0 15m: blocked by the regime gate
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate

### XRP up +4.0% (5.5x ATR), 2026-12-30 20:00 -> 2026-12-31 05:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: UNCLEAR · review: 2027-01-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 1h: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 30m: blocked by the regime gate
  - PB-B-APLUS v1.0 15m: no valid stop / target
  - PB-B-APLUS v1.0 5m: no valid stop / target
  - PB-B-GRADED v1.0 15m: no valid stop / target
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate

### XRP down -4.6% (5.1x ATR), 2026-12-31 04:00 -> 2026-12-31 17:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.1x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: TRANSITION · review: 2027-01-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P01-BREAKOUT-V2-FDISP-FRETEST-S1 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-FRETEST-S1 v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 30m: blocked by the regime gate
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the permission gate
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 1h: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 30m: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S5-SWEEP-MSS-FVG-noSMC v1.0 30m: blocked by the regime gate
  - S7-SILVER-BULLET-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 30m: blocked by the regime gate
  - donchian_breakout-VEXIT-FDISP-S2 v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 1h: blocked by the permission gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 4h: blocked by the regime gate

### ZEC up +11.5% (5.5x ATR), 2026-12-30 17:00 -> 2026-12-31 06:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 5.5x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ZEC · timeframe: 1h · regime: STRONG_BULL · review: 2027-01-08
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - P01-BREAKOUT-V2 v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2 v1.0 30m: blocked by the permission gate
  - P01-BREAKOUT-V2-FRETEST v1.0 15m: blocked by the permission gate
  - P01-BREAKOUT-V2-FRETEST v1.0 30m: blocked by the permission gate
  - P01-BREAKOUT-V4-S1 v1.0 4h: blocked by the regime gate
  - P01-BREAKOUT-V5 v1.0 15m: signal
  - P01-BREAKOUT-V5 v1.0 30m: signal
  - P01-BREAKOUT-V5-FRETEST v1.0 15m: signal
  - P01-BREAKOUT-V5-FRETEST v1.0 30m: signal
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the permission gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: signal
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: signal
  - TRD-H4-BREAKOUT-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - donchian_breakout v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 4h: blocked by the regime gate
  - donchian_breakout-VEXIT-FRETEST v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4 v1.1 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 30m: blocked by the permission gate
  - donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate
  - trend_pullback v1.0 15m: blocked by the permission gate
  - trend_pullback v1.0 30m: blocked by the permission gate

### BNB up +5.1% (8.7x ATR), 2026-12-30 20:00 -> 2026-12-31 06:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 8.7x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2027-01-08
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P05-RANGE-REVERSAL-V2 v1.0 15m: signal
  - P05-RANGE-REVERSAL-V2 v1.0 30m: signal
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate

### SUI up +7.8% (6.6x ATR), 2026-12-30 20:00 -> 2026-12-31 05:00
- timestamp: 2027-01-01 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.6x the 1H ATR within 12 hours; 313 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: UNCLEAR · review: 2027-01-08
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P05-RANGE-REVERSAL-V2 v1.0 15m: blocked by the regime gate
  - P05-RANGE-REVERSAL-V2 v1.0 30m: blocked by the regime gate
  - R4-BBRSI v1.0 1h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-5M v1.0 30m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### BTC down -5.5% (9.6x ATR), 2027-01-01 13:00 -> 2027-01-02 01:00
- timestamp: 2027-01-02 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 9.6x the 1H ATR within 12 hours; 314 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BTC · timeframe: 1h · regime: COMPRESSION · review: 2027-01-09
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - PB-B-GRADED v1.0 5m: no valid stop / target
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate

### ETH down -5.3% (7.7x ATR), 2027-01-01 13:00 -> 2027-01-02 01:00
- timestamp: 2027-01-02 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.7x the 1H ATR within 12 hours; 314 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: ETH · timeframe: 1h · regime: UNCLEAR · review: 2027-01-09
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the regime gate

### SOL down -5.7% (7.0x ATR), 2027-01-01 13:00 -> 2027-01-02 01:00
- timestamp: 2027-01-02 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.0x the 1H ATR within 12 hours; 314 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SOL · timeframe: 1h · regime: RANGE · review: 2027-01-09
  - verdict: identifiable: at least one strategy had a valid signal before the move
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the permission gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - rsi2_dip_buy v1.0 4h: signal

### XRP down -4.3% (7.3x ATR), 2027-01-01 13:00 -> 2027-01-02 01:00
- timestamp: 2027-01-02 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 7.3x the 1H ATR within 12 hours; 314 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: XRP · timeframe: 1h · regime: UNCLEAR · review: 2027-01-09
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move
  - P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 4h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 1h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the regime gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the regime gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the regime gate
  - rsi2_dip_buy v1.0 15m: blocked by the regime gate
  - rsi2_dip_buy v1.0 1h: blocked by the regime gate
  - rsi2_dip_buy v1.0 30m: blocked by the regime gate

### BNB down -4.3% (8.4x ATR), 2027-01-01 13:00 -> 2027-01-02 01:00
- timestamp: 2027-01-02 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 8.4x the 1H ATR within 12 hours; 314 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: BNB · timeframe: 1h · regime: RANGE · review: 2027-01-09
  - verdict: a setup existed but was filtered out (see which gate) - do NOT change a rule because of one move (research-only coin)
  - P02-EMA-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S1 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V4-S1-S5 v1.0 4h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P02-EMA-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V2 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5 v1.0 30m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 1h: blocked by the regime gate
  - P03-FIB-PULLBACK-V5-S2 v1.0 30m: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V1-S2 v1.0 4h: blocked by the regime gate
  - P07-SQUEEZE-RETEST-V4-S2 v1.0 4h: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 15m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 1h: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 30m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - ema_9_21_cross v1.0 15m: blocked by the regime gate
  - ema_9_21_cross v1.0 5m: blocked by the regime gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - trend_pullback v1.0 15m: blocked by the regime gate

### SUI down -6.6% (6.8x ATR), 2027-01-01 13:00 -> 2027-01-02 01:00
- timestamp: 2027-01-02 01:16 UTC · source: engine: daily research run · evidence: FACT: move of 6.8x the 1H ATR within 12 hours; 314 strategy / timeframe tests checked · confidence: measured on closed candles · strategy: all · asset: SUI · timeframe: 1h · regime: RANGE · review: 2027-01-09
  - verdict: identifiable: at least one strategy had a valid signal before the move (research-only coin)
  - P01-BREAKOUT-V2-FDISP-FRETEST-S1 v1.0 15m: blocked by the regime gate
  - P01-BREAKOUT-V2-FDISP-S1 v1.0 15m: blocked by the regime gate
  - P03-FIB-PULLBACK-V4-S4 v1.0 4h: blocked by the regime gate
  - R4-BBRSI v1.0 30m: signal
  - S5-SWEEP-MSS-FVG-noSMC v1.0 15m: blocked by the regime gate
  - S8-PDH-PDL-SWEEP-noSMC v1.0 30m: blocked by the permission gate
  - TRD-H4-BREAKOUT-noT4 v1.0 5m: blocked by the permission gate
  - TRD-H4-PULLBACK-noT4 v1.0 5m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 15m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 30m: blocked by the permission gate
  - liquidity_sweep_reversal v1.0 5m: blocked by the permission gate
  - rsi2_dip_buy v1.0 1h: signal
