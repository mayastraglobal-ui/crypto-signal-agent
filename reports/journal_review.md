# Your own trades (journal sync)

From journal/my_trades.csv on the branch `journal` (the live watcher's Telegram buttons, the plan result of every alert and your /result replies). Plan = the backtest rules followed on 5m candles, before fees. Report only: nothing here changes a strategy, a gate or a cost.

Last journal entry: 2026-12-04 23:10 UTC
- Last 30 days: 76 alerts · took 70 · skipped 1 · no answer 5
  - plan result: took +1.12R avg over 62 · skipped +2.50R avg over 1 · no answer +0.40R avg over 5
  - your real results: +1.34R avg over 57 · gap to the plan +0.33R per trade (57)
- All time: 83 alerts · took 76 · skipped 1 · no answer 6
  - plan result: took +0.93R avg over 68 · skipped +2.50R avg over 1 · no answer +0.17R avg over 6
  - your real results: +1.10R avg over 63 · gap to the plan +0.28R per trade (63)
- Per strategy (all time): cell · alerts · took · plan avg · your avg
  - P01-BREAKOUT-V1 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P01-BREAKOUT-V2 30m · 4 · 2 · +1.62R (4) · +2.50R (1)
  - P01-BREAKOUT-V5 1h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P02-EMA-PULLBACK-V4 4h · 1 · 1 · +3.88R (1) · +3.90R (1)
  - P03-FIB-PULLBACK-V5 1h · 4 · 4 · -0.12R (4) · -0.12R (4)
  - P04-MACD-SUPERTREND-V5 30m · 1 · 1 · -1.00R (1) · -1.08R (1)
  - P05-RANGE-REVERSAL-V4 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P07-SQUEEZE-RETEST-V1 4h · 2 · 2 · +2.50R (2) · +2.50R (2)
  - P07-SQUEEZE-RETEST-V3 4h · 2 · 2 · +2.50R (1) · +2.50R (1)
  - P12-LEADER-V1 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P12-LEADER-V2 4h · 1 · 1 · -1.00R (1) · -1.00R (1)
  - TRD-H4-BREAKOUT-S3 1h · 14 · 14 · +1.09R (13) · +1.29R (11)
  - donchian_breakout-VEXIT 4h · 12 · 10 · +1.00R (11) · +1.75R (8)
  - donchian_breakout-VEXIT-FDISP 4h · 17 · 17 · +1.69R (17) · +1.99R (16)
  - donchian_breakout-VEXIT-FDISP-FRETEST 4h · 2 · 2 · +2.50R (2) · +2.50R (2)
  - donchian_breakout-VEXIT-FDISP-S2 4h · 5 · 3 · -0.30R (5) · -1.00R (3)
  - donchian_breakout-VEXIT-FRETEST 4h · 12 · 12 · +0.00R (7) · +0.29R (7)
  - donchian_breakout-VEXIT-S4 4h · 2 · 1 · -1.00R (2) · -1.00R (1)
- With vs without the 5m check (the same setups):
  - 4h: every setup without the 5m check -1.00R over 2 · the ones the 5m check passed none yet · the ones it rejected -1.00R over 2 · alerts sent (5m entry) +0.94R over 52 (plan results, before fees)
- Findings:
  - Your real results are +0.28R per trade above the plan (63 trades) - your execution adds to the strategy.
