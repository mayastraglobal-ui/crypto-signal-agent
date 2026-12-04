# Your own trades (journal sync)

From journal/my_trades.csv on the branch `journal` (the live watcher's Telegram buttons, the plan result of every alert and your /result replies). Plan = the backtest rules followed on 5m candles, before fees. Report only: nothing here changes a strategy, a gate or a cost.

Last journal entry: 2026-12-04 21:30 UTC
- Last 30 days: 75 alerts · took 69 · skipped 1 · no answer 5
  - plan result: took +0.94R avg over 55 · skipped +2.50R avg over 1 · no answer -0.12R avg over 4
  - your real results: +1.26R avg over 53 · gap to the plan +0.29R per trade (53)
- All time: 82 alerts · took 75 · skipped 1 · no answer 6
  - plan result: took +0.75R avg over 61 · skipped +2.50R avg over 1 · no answer -0.30R avg over 5
  - your real results: +1.01R avg over 59 · gap to the plan +0.24R per trade (59)
- Per strategy (all time): cell · alerts · took · plan avg · your avg
  - P01-BREAKOUT-V1 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P01-BREAKOUT-V2 30m · 4 · 2 · +1.33R (3) · -
  - P01-BREAKOUT-V5 1h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P02-EMA-PULLBACK-V4 4h · 1 · 1 · +3.88R (1) · +3.90R (1)
  - P03-FIB-PULLBACK-V5 1h · 4 · 4 · -0.12R (4) · -0.12R (4)
  - P04-MACD-SUPERTREND-V5 30m · 1 · 1 · -1.00R (1) · -1.08R (1)
  - P05-RANGE-REVERSAL-V4 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P07-SQUEEZE-RETEST-V1 4h · 2 · 2 · +2.50R (2) · +2.50R (2)
  - P07-SQUEEZE-RETEST-V3 4h · 2 · 2 · +2.50R (1) · +2.50R (1)
  - P12-LEADER-V1 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P12-LEADER-V2 4h · 1 · 1 · -1.00R (1) · -1.00R (1)
  - TRD-H4-BREAKOUT-S3 1h · 13 · 13 · +0.97R (12) · +1.29R (11)
  - donchian_breakout-VEXIT 4h · 12 · 10 · +0.85R (10) · +1.75R (8)
  - donchian_breakout-VEXIT-FDISP 4h · 17 · 17 · +1.59R (15) · +1.95R (15)
  - donchian_breakout-VEXIT-FDISP-FRETEST 4h · 2 · 2 · - · -
  - donchian_breakout-VEXIT-FDISP-S2 4h · 5 · 3 · -1.00R (4) · -1.00R (3)
  - donchian_breakout-VEXIT-FRETEST 4h · 12 · 12 · +0.00R (7) · +0.29R (7)
  - donchian_breakout-VEXIT-S4 4h · 2 · 1 · -1.00R (2) · -1.00R (1)
- With vs without the 5m check (the same setups):
  - 4h: every setup without the 5m check -1.00R over 2 · the ones the 5m check passed none yet · the ones it rejected -1.00R over 2 · alerts sent (5m entry) +0.73R over 46 (plan results, before fees)
- Findings:
  - Your real results are +0.24R per trade above the plan (59 trades) - your execution adds to the strategy.
