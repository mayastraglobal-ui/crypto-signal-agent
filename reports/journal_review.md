# Your own trades (journal sync)

From journal/my_trades.csv on the branch `journal` (the live watcher's Telegram buttons, the plan result of every alert and your /result replies). Plan = the backtest rules followed on 5m candles, before fees. Report only: nothing here changes a strategy, a gate or a cost.

Last journal entry: 2026-12-09 16:00 UTC
- Last 30 days: 84 alerts · took 78 · skipped 1 · no answer 5
  - plan result: took +0.76R avg over 67 · skipped +2.50R avg over 1 · no answer +0.40R avg over 5
  - your real results: +1.09R avg over 62 · gap to the plan +0.29R per trade (62)
- All time: 97 alerts · took 90 · skipped 1 · no answer 6
  - plan result: took +0.74R avg over 78 · skipped +2.50R avg over 1 · no answer +0.17R avg over 6
  - your real results: +1.00R avg over 72 · gap to the plan +0.23R per trade (72)
- Per strategy (all time): cell · alerts · took · plan avg · your avg
  - P01-BREAKOUT-V1 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P01-BREAKOUT-V2 30m · 4 · 2 · +1.62R (4) · +2.50R (2)
  - P01-BREAKOUT-V5 1h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P02-EMA-PULLBACK-V4 4h · 1 · 1 · +3.88R (1) · +3.90R (1)
  - P03-FIB-PULLBACK-V5 1h · 4 · 4 · -0.12R (4) · -0.12R (4)
  - P04-MACD-SUPERTREND-V5 30m · 1 · 1 · -1.00R (1) · -1.08R (1)
  - P05-RANGE-REVERSAL-V4 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P07-SQUEEZE-RETEST-V1 4h · 2 · 2 · +2.50R (2) · +2.50R (2)
  - P07-SQUEEZE-RETEST-V3 4h · 2 · 2 · +2.50R (1) · +2.50R (1)
  - P12-LEADER-V1 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P12-LEADER-V2 4h · 4 · 4 · -0.40R (2) · -0.40R (2)
  - TRD-H4-BREAKOUT-S3 1h · 16 · 16 · +0.77R (16) · +0.80R (14)
  - donchian_breakout-VEXIT 4h · 16 · 14 · +0.60R (15) · +1.55R (10)
  - donchian_breakout-VEXIT-FDISP 4h · 17 · 17 · +1.69R (17) · +2.02R (17)
  - donchian_breakout-VEXIT-FDISP-FRETEST 4h · 2 · 2 · +2.50R (2) · +2.50R (2)
  - donchian_breakout-VEXIT-FDISP-S2 4h · 6 · 4 · -0.42R (6) · -1.00R (4)
  - donchian_breakout-VEXIT-FRETEST 4h · 16 · 16 · -0.12R (8) · +0.29R (7)
  - donchian_breakout-VEXIT-S4 4h · 2 · 1 · -1.00R (2) · -1.00R (1)
- With vs without the 5m check (the same setups):
  - 4h: every setup without the 5m check -1.00R over 2 · the ones the 5m check passed none yet · the ones it rejected -1.00R over 2 · alerts sent (5m entry) +0.76R over 59 (plan results, before fees)
- Findings:
  - Your real results are +0.23R per trade above the plan (72 trades) - your execution adds to the strategy.
