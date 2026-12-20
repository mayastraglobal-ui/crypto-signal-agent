# Your own trades (journal sync)

From journal/my_trades.csv on the branch `journal` (the live watcher's Telegram buttons, the plan result of every alert and your /result replies). Plan = the backtest rules followed on 5m candles, before fees. Report only: nothing here changes a strategy, a gate or a cost.

Last journal entry: 2026-12-19 17:30 UTC
- Telegram journal by alert label, all time. Plans are before fees. /result is self-reported.
  - LIVE · 9 alerts · plan +0.53R avg over 9 · 9 taken · /result +0.53R avg over 9
  - PAPER · 77 alerts · plan +0.43R avg over 69 · 69 taken · /result +0.72R avg over 57
  - TEST · 22 alerts · plan +0.93R avg over 19 · 22 taken · /result +0.97R avg over 18
- Combined journal labels below.
- Last 30 days: 58 alerts · took 53 · skipped 1 · no answer 4
  - plan result: took -0.30R avg over 46 · skipped +2.50R avg over 1 · no answer +0.75R avg over 4
  - self-reported results: -0.21R avg over 42 · gap to the plan +0.11R per trade (42)
- All time: 108 alerts · took 100 · skipped 1 · no answer 7
  - plan result: took +0.56R avg over 89 · skipped +2.50R avg over 1 · no answer +0.00R avg over 7
  - self-reported results: +0.76R avg over 84 · gap to the plan +0.18R per trade (84)
- Per strategy (all time): cell · alerts · took · plan avg · your avg
  - P01-BREAKOUT-V1 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P01-BREAKOUT-V2 30m · 5 · 3 · +1.10R (5) · +1.33R (3)
  - P01-BREAKOUT-V5 1h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P02-EMA-PULLBACK-V4 4h · 1 · 1 · +3.88R (1) · +3.90R (1)
  - P03-FIB-PULLBACK-V5 1h · 7 · 6 · -0.21R (7) · -0.42R (6)
  - P04-MACD-SUPERTREND-V5 30m · 1 · 1 · -1.00R (1) · -1.08R (1)
  - P05-RANGE-REVERSAL-V4 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P07-SQUEEZE-RETEST-V1 4h · 2 · 2 · +2.50R (2) · +2.50R (2)
  - P07-SQUEEZE-RETEST-V3 4h · 2 · 2 · +2.50R (1) · +2.50R (1)
  - P12-LEADER-V1 4h · 1 · 1 · -1.00R (1) · -1.20R (1)
  - P12-LEADER-V2 4h · 5 · 5 · -0.60R (3) · -0.60R (3)
  - TRD-H4-BREAKOUT-S3 1h · 16 · 16 · +0.77R (16) · +0.80R (14)
  - donchian_breakout-VEXIT 4h · 17 · 15 · +0.49R (17) · +0.92R (15)
  - donchian_breakout-VEXIT-FDISP 4h · 17 · 17 · +1.69R (17) · +2.02R (17)
  - donchian_breakout-VEXIT-FDISP-FRETEST 4h · 5 · 5 · +0.40R (5) · +1.33R (3)
  - donchian_breakout-VEXIT-FDISP-S2 4h · 8 · 6 · -0.56R (8) · -1.00R (5)
  - donchian_breakout-VEXIT-FRETEST 4h · 16 · 16 · -0.12R (8) · +0.12R (8)
  - donchian_breakout-VEXIT-S4 4h · 2 · 1 · -1.00R (2) · -1.00R (1)
- With vs without the 5m check (the same setups):
  - 4h: every setup without the 5m check -1.00R over 2 · the ones the 5m check passed none yet · the ones it rejected -1.00R over 2 · alerts sent (5m entry) +0.57R over 67 (plan results, before fees)
- Findings:
  - Self-reported results are above the plan (+0.18R per trade across 84 paired results). The gap alone cannot identify the cause. You control cost assumptions and the agent never changes them.

## LIVE scanner and watcher comparison

paired 2 · blocked by scanner 6 · watcher only 1 · scanner only 26 · ambiguous 0
Blocked matches by reason group — correlated 4, path 1, rr_tp1 1
These counts describe matching records. Unmatched records do not imply a loss or a missed alert.

Latest 30 of 35 records, UTC. Scanner R includes modeled fees. Watcher plan R is before fees. Reported R comes from Telegram. A missing match can reflect merged alerts or different exchange feeds.

| Signal / alert | Setup | Match | Scanner entry / exit / net R | Watcher entry / exit / plan R | Reported R | Alert ID |
|---|---|---|---|---|---|---|
| 2026-12-16 15:59 / 2026-12-16 16:00 | BTC SHORT donchian_breakout-VEXIT 1.0 4h | blocked by scanner / path | 42846.71 / NO_TRADE / 2026-12-16 16:16 / — | 42824.5 / plan / 2026-12-17 01:40 / -1.0 | 1.0 | 6b22b59e103 |
| 2026-12-16 15:59 / — | BTC SHORT donchian_breakout 1.0 4h | scanner only / rr_tp1;path | 42846.71 / NO_TRADE / 2026-12-16 16:16 / — | — / — / — / — | — | — |
| 2026-12-16 15:59 / — | ETH SHORT donchian_breakout 1.0 4h | scanner only / rr_tp1;path | 1315.1 / NO_TRADE / 2026-12-16 16:16 / — | — / — / — / — | — | — |
| 2026-12-16 15:59 / — | ETH SHORT donchian_breakout-VEXIT 1.0 4h | scanner only / path | 1315.1 / NO_TRADE / 2026-12-16 16:16 / — | — / — / — / — | — | — |
| 2026-12-16 15:59 / — | ETH SHORT donchian_breakout-VEXIT-FDISP 1.0 4h | scanner only / path | 1315.1 / NO_TRADE / 2026-12-16 16:16 / — | — / — / — / — | — | — |
| 2026-12-16 15:59 / — | XRP SHORT donchian_breakout 1.0 4h | scanner only / rr_tp1;path | 0.7208 / NO_TRADE / 2026-12-16 16:16 / — | — / — / — / — | — | — |
| 2026-12-16 15:59 / — | XRP SHORT donchian_breakout-VEXIT 1.0 4h | scanner only / path | 0.7208 / NO_TRADE / 2026-12-16 16:16 / — | — / — / — / — | — | — |
| 2026-12-05 15:59 / — | ETH SHORT donchian_breakout 1.0 4h | scanner only / correlated;rr_tp1 | 1288.06 / NO_TRADE / 2026-12-05 17:03 / — | — / — / — / — | — | — |
| 2026-12-05 15:59 / — | ETH SHORT donchian_breakout-VEXIT 1.0 4h | scanner only / correlated | 1288.06 / NO_TRADE / 2026-12-05 17:03 / — | — / — / — / — | — | — |
| 2026-12-05 15:59 / — | ETH SHORT donchian_breakout-VEXIT-FDISP 1.0 4h | scanner only / correlated | 1288.06 / NO_TRADE / 2026-12-05 17:03 / — | — / — / — / — | — | — |
| 2026-12-04 23:59 / 2026-12-05 00:01 | BTC SHORT donchian_breakout-VEXIT 1.0 4h | paired / — | 45500.0 / exit-rule / 2026-12-07 07:59 / -0.533 | 45463.2 / plan / 2026-12-09 14:40 / -1.0 | -1.0 | 6b135446086 |
| 2026-12-04 23:59 / 2026-12-05 00:01 | ETH SHORT donchian_breakout-VEXIT 1.0 4h | blocked by scanner / correlated | 1414.43 / NO_TRADE / 2026-12-05 00:12 / — | 1413.83 / plan / 2026-12-09 15:40 / -1.0 | -1.0 | 6b135447088 |
| 2026-12-04 23:59 / 2026-12-05 00:01 | SOL SHORT donchian_breakout-VEXIT 1.0 4h | blocked by scanner / correlated | 57.61 / NO_TRADE / 2026-12-05 00:12 / — | 57.55 / plan / 2026-12-15 00:00 / 0.286 | 0.3 | 6b135448090 |
| 2026-12-04 23:59 / 2026-12-05 00:01 | XRP SHORT donchian_breakout-VEXIT 1.0 4h | blocked by scanner / correlated | 0.7356 / NO_TRADE / 2026-12-05 00:12 / — | 0.7349 / plan / 2026-12-07 08:40 / -1.0 | -1.0 | 6b135448092 |
| 2026-12-04 23:59 / — | BTC SHORT donchian_breakout 1.0 4h | scanner only / coin;rr_tp1 | 45500.0 / NO_TRADE / 2026-12-05 00:12 / — | — / — / — / — | — | — |
| 2026-12-04 23:59 / — | ETH SHORT donchian_breakout 1.0 4h | scanner only / correlated;rr_tp1 | 1414.43 / NO_TRADE / 2026-12-05 00:12 / — | — / — / — / — | — | — |
| 2026-12-04 23:59 / — | SOL SHORT donchian_breakout 1.0 4h | scanner only / correlated;rr_tp1 | 57.61 / NO_TRADE / 2026-12-05 00:12 / — | — / — / — / — | — | — |
| 2026-12-04 23:59 / — | XRP SHORT donchian_breakout 1.0 4h | scanner only / correlated;rr_tp1 | 0.7356 / NO_TRADE / 2026-12-05 00:12 / — | — / — / — / — | — | — |
| 2026-12-04 23:59 / — | BNB SHORT donchian_breakout 1.0 4h | scanner only / correlated;rr_tp1 | 430.47 / NO_TRADE / 2026-12-05 01:17 / — | — / — / — / — | — | — |
| 2026-12-04 23:59 / — | BNB SHORT donchian_breakout-VEXIT 1.0 4h | scanner only / correlated | 430.47 / NO_TRADE / 2026-12-05 01:17 / — | — / — / — / — | — | — |
| 2026-12-04 23:59 / — | BNB SHORT donchian_breakout-VEXIT-FDISP 1.0 4h | scanner only / correlated | 430.47 / NO_TRADE / 2026-12-05 01:17 / — | — / — / — / — | — | — |
| 2026-12-04 23:59 / — | SUI SHORT donchian_breakout-VEXIT 1.0 4h | scanner only / correlated | 0.5556 / NO_TRADE / 2026-12-05 01:17 / — | — / — / — / — | — | — |
| 2026-12-04 19:59 / 2026-12-04 20:00 | BTC SHORT donchian_breakout-VEXIT 1.0 4h | blocked by scanner / correlated | 48786.33 / NO_TRADE / 2026-12-04 20:11 / — | 48761.4 / plan / 2026-12-09 10:25 / 1.0 | -1.0 | 6b131bd1082 |
| 2026-12-04 19:59 / — | BTC SHORT donchian_breakout 1.0 4h | scanner only / correlated;rr_tp1 | 48786.33 / NO_TRADE / 2026-12-04 20:11 / — | — / — / — / — | — | — |
| 2026-12-04 19:59 / — | SOL SHORT donchian_breakout 1.0 4h | scanner only / correlated;rr_tp1;path | 62.13 / NO_TRADE / 2026-12-04 20:11 / — | — / — / — / — | — | — |
| 2026-12-04 19:59 / — | SOL SHORT donchian_breakout-VEXIT 1.0 4h | scanner only / correlated;path | 62.13 / NO_TRADE / 2026-12-04 20:11 / — | — / — / — / — | — | — |
| — / 2026-12-04 08:00 | XRP SHORT donchian_breakout-VEXIT 1.0 4h | watcher only / — | — / — / — / — | 0.8298 / plan / 2026-12-04 23:10 / 2.5 | 2.5 | 6b127312079 |
| 2026-12-04 07:59 / — | BTC SHORT donchian_breakout 1.0 4h | scanner only / correlated;rr_tp1 | 50624.86 / NO_TRADE / 2026-12-04 08:11 / — | — / — / — / — | — | — |
| 2026-12-04 07:59 / — | BTC SHORT donchian_breakout-VEXIT 1.0 4h | scanner only / correlated | 50624.86 / NO_TRADE / 2026-12-04 08:11 / — | — / — / — / — | — | — |
| 2026-12-03 19:59 / 2026-12-03 20:00 | XRP SHORT donchian_breakout-VEXIT-FDISP 1.0 4h | paired / — | 0.8452 / TP2 / 2026-12-04 23:59 / 2.481 | 0.8448 / plan / 2026-12-04 22:50 / 2.5 | 2.5 | 6b11ca50077 |
