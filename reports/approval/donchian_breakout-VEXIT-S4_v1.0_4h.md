# Approval pack: donchian_breakout-VEXIT-S4 v1.0 4h

Written by the engine on 2026-12-10 13:56 UTC (AGENT_PROMPT.md section 21). Numbers only - the decision is yours.

**Question: Approve donchian_breakout-VEXIT-S4 v1.0 4h for live emails? (yes/no)**

**This is a LAB card** (`strategies_lab.yaml`, written by Claude's reviews). A lab card never sends emails and is never approved. To say yes: FIRST copy the card unchanged into `strategies.yaml` by pull request (same id and version - its results carry over), THEN add the line below.

To say yes, add this under `approvals:` in `config.yaml` (on GitHub: open the file, pencil icon, commit):
```
  - {strategy: donchian_breakout-VEXIT-S4, version: "1.0", tf: 4h, date: 2026-12-10}
```
The next daily research run moves it to APPROVED. To undo, delete the line. Saying nothing = no.
**Check the trades before you say yes:**
- backtest chart (every trade on the candles, stop and targets, equity and drawdown): https://mayastraglobal-ui.github.io/crypto-signal-agent/chart.html#s=donchian_breakout-VEXIT-S4&v=1.0&tf=4h
- TradingView: open https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/main/reports/pine/donchian_breakout-VEXIT-S4_v1.0_4h.pine (`reports/pine/donchian_breakout-VEXIT-S4_v1.0_4h.pine`), copy it into TradingView's Pine Editor and add it to a chart - it draws the same signals and trades

## 0. Bull vs bear (the engine's numbers only - Phase 18)
- Bull case: unseen part of the backtest (last 30%): +0.211R per trade over 323 trades; whole history: +0.238R per trade over 966 trades, profit factor 1.44; walk-forward: 5 of 5 time windows profitable, together +0.231R; costs +50%: +0.208R per trade; every parameter -20% / +20% stays profitable (10 variants); an edge on 7 coin(s): BNB, BTC, ETH, SOL, SUI, XRP, ZEC; paper trading: +0.04R per signal over 26 closed signals
- Bear case: worst drawdown in the backtest: 18.6R · wins 40% of trades; by bad luck alone (Monte Carlo): 95% worst drawdown 27.0R, expected worst losing streak 17 in a row; systematic loss tags: false_breakout, trend_reversal (577 losing trades); paper is 0.17R per trade below the backtest's unseen part
- Risk manager: VETO - high-impact event within 60 min: US CPI (Nov data); US CPI (Nov data) at 2026-12-10 13:30 UTC; 0 of 5 signal coins are in one of its regimes on 4H now - regime against
- A veto means "not now": wait until the risk manager has no veto before you say yes. No veto is never a reason to say yes - the decision stays yours.

## 1. Definition and lineage
- family: breakout · gate: trend · regimes: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION
- hypothesis: The rule 'adx(14) > 20 / adx(14) > 20' adds nothing to donchian_breakout-VEXIT@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
- source: engine rule-significance test: donchian_breakout-VEXIT@1.0 without one entry rule
- long: htf_up; close > prev(highest(high,20)); volume > vol_sma(20) * 1.5
- short: htf_down; close < prev(lowest(low,20)); volume > vol_sma(20) * 1.5
- stop: method atr, atr 2.0 · targets: long 2R / 3R, short 2R / 3R, split 0.5 / 0.5 · 5m confirmation: no
- lineage: v1.0 first tested 2026-09-28 (PAPER_TRADING); v1.1 first tested 2026-10-07 (PAPER_TRADING)
- edge (why it should work - a hypothesis; sections 2-7 test it): Type: forced_flow · Works in: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · Who pays: traders fading the breakout (short at the range top) whose stops then add fuel to the move · Mechanism: a close outside a 20-candle range with 1.5x volume marks new participation; trend-following has the longest published record of the idea families · Fails when: choppy ranges and low volume: most breakouts fall back inside · Kill rule: retired by the engine's paper rules (last 20 paper signals below -0.10R or 8R drawdown), or FAILED when the unseen-data part of the backtest turns negative

## 2. Backtest (Layers A / B)
- Layer B, whole history: 966 trades · avg +0.238R · win rate 40% · profit factor 1.44 · max drawdown 18.6R
- Layer B, develop part (first 70%): 643 trades · avg +0.252R · win rate 41% · profit factor 1.47 · max drawdown 16.9R
- Layer B, unseen part (last 30%): 323 trades · avg +0.211R · win rate 39% · profit factor 1.38 · max drawdown 16.1R
- long / short: +0.238R (518) / +0.239R (448)
- coins with an edge: BNB, BTC, ETH, SOL, SUI, XRP, ZEC
- Layer A (last 15 days): 10 trades, avg +0.409R

## 3. Walk-forward (Layer C)
- 5 of 5 windows profitable, all judged windows together +0.231R over 880 trades - passed
  - window 0: 86 trades, +0.315R (warm-up)
  - window 1: 134 trades, +0.536R (profitable)
  - window 2: 180 trades, +0.227R (profitable)
  - window 3: 141 trades, +0.179R (profitable)
  - window 4: 205 trades, +0.038R (profitable)
  - window 5: 220 trades, +0.261R (profitable)

## 4. Paper trading
- 26 closed paper signals, average +0.04R, last 20 average -0.42R, drawdown 10.8R
- backtest on unseen data +0.21R vs paper +0.04R (allowed gap 0.30R)

## 5. Control twin (the same idea without its special ingredient)
- none: too few trades to compare

## 6. Sensitivity (every parameter -20% / +20%)
- stable: every variant stays profitable · worst: stop atr 2.0→1.6 +0.155R
  - n 20→16: 978 trades, +0.239R
  - vol_x 1.5→1.2: 1105 trades, +0.211R
  - exit_n 10→8: 974 trades, +0.220R
  - stop atr 2.0→1.6: 1078 trades, +0.155R
  - time_stop_bars 60→48: 967 trades, +0.242R
  - n 20→24: 952 trades, +0.241R
  - vol_x 1.5→1.8: 810 trades, +0.241R
  - exit_n 10→12: 963 trades, +0.238R
  - stop atr 2.0→2.4: 899 trades, +0.253R
  - time_stop_bars 60→72: 964 trades, +0.238R

## 6b. Rule significance (the card with ONE entry rule removed at a time)
- without rule 1 (htf_up / htf_down): 1001 trades, +0.210R - the rule improves the result
- without rule 2 (close > prev(highest(high,20)) / close < prev(lowest(low,20))): 1220 trades, +0.148R - the rule improves the result
- without rule 3 (volume > vol_sma(20) * 1.5 / volume > vol_sma(20) * 1.5): 909 trades, +0.198R - the rule improves the result

## 7. Cost stress test
- fees, slippage and funding +50%: 966 trades · avg +0.208R · win rate 40% · profit factor 1.37 · max drawdown 19.8R
- fees, slippage and funding +100% (shown only, not a gate): 966 trades · avg +0.184R · win rate 39% · profit factor 1.32 · max drawdown 23.3R
- median cost per trade: 0.040R

## 8. Risk metrics
- max drawdown (backtest): 18.6R · average hold 14 candles
- live risk per trade: 0.5% of the account for the first 30 days, then at most 1% (risk engine, section 15)
- Monte Carlo (1000 random orders of the same 966 trades): 95% worst drawdown 27.0R (median 17.3R, as it happened 21.8R)
- **expected worst losing streak: 17 losses in a row** (95% of the random orders stay at or below it; median 12, as it happened 13) - expect it before you judge the strategy broken
- family table (trend group, active mode): verdict PAPER_TRADING (old rule: BACKTESTING)
  - recovery factor 12.39 (net +230.2R / max drawdown 18.6R) · Monte Carlo 95% worst drawdown per 100 trades 16.9R · longest drawdown 504 days (15% of the tested period)
  - **if approved, suspended at a live drawdown of 16.9R; paper retired at 16.9R** (own Monte Carlo 95% worst drawdown per 100 trades (cap 17R))
- lookahead / recursive check: passed

## 9. Why it loses (failure attribution)
- 577 losing / 389 winning backtest trades; systematic tags: false_breakout, trend_reversal
  - overextended_entry: 481 losers (83% of losses)
  - false_breakout: 358 losers (62% of losses)
  - late_entry: 327 losers (57% of losses)
  - no_displacement: 193 losers (33% of losses)
  - regime_mismatch: 181 losers (31% of losses)
  - volatility_spike: 122 losers (21% of losses)
  - Sample: 966 trades, +0.24R per trade - clearly above zero.
  - Regime: profitable in EXPANSION, STRONG_BULL, WEAK_BEAR, WEAK_BULL; losing in COMPRESSION, STRONG_BEAR.
  - Timing: losers rarely went our way (median best point +0.48R).
  - Stop / target: stopped out and then TP1 reached anyway in 20% of losses; target nearly reached (≥ 80%) in 6%. Measured stop changes (±20% test): stop atr 2.0→1.6 → +0.15R; stop atr 2.0→2.4 → +0.25R.
  - Costs: +0.30R per trade before fees and slippage, +0.24R after.
  - Other timeframes: best is 1h at -0.02R per trade.

## 10. Known limitations
- backtests and paper results are history, not a promise; the future can differ
- the agent never trades: real fills, slippage and funding can be worse than assumed
- known weaknesses (card): Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
- history starts 2017-10-09 - check it covers a bull and a bear market

Research signal. Not financial advice.
