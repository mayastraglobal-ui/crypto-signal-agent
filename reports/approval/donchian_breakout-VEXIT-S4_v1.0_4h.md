# Approval pack: donchian_breakout-VEXIT-S4 v1.0 4h

Written by the engine on 2026-12-07 08:52 UTC (AGENT_PROMPT.md section 21). Numbers only - the decision is yours.

**Question: Approve donchian_breakout-VEXIT-S4 v1.0 4h for live emails? (yes/no)**

**This is a LAB card** (`strategies_lab.yaml`, written by Claude's reviews). A lab card never sends emails and is never approved. To say yes: FIRST copy the card unchanged into `strategies.yaml` by pull request (same id and version - its results carry over), THEN add the line below.

To say yes, add this under `approvals:` in `config.yaml` (on GitHub: open the file, pencil icon, commit):
```
  - {strategy: donchian_breakout-VEXIT-S4, version: "1.0", tf: 4h, date: 2026-12-07}
```
The next daily research run moves it to APPROVED. To undo, delete the line. Saying nothing = no.
**Check the trades before you say yes:**
- backtest chart (every trade on the candles, stop and targets, equity and drawdown): https://mayastraglobal-ui.github.io/crypto-signal-agent/chart.html#s=donchian_breakout-VEXIT-S4&v=1.0&tf=4h
- TradingView: open https://github.com/mayastraglobal-ui/crypto-signal-agent/blob/main/reports/pine/donchian_breakout-VEXIT-S4_v1.0_4h.pine (`reports/pine/donchian_breakout-VEXIT-S4_v1.0_4h.pine`), copy it into TradingView's Pine Editor and add it to a chart - it draws the same signals and trades

## 0. Bull vs bear (the engine's numbers only - Phase 18)
- Bull case: unseen part of the backtest (last 30%): +0.232R per trade over 315 trades; whole history: +0.253R per trade over 952 trades, profit factor 1.47; walk-forward: 5 of 5 time windows profitable, together +0.245R; costs +50%: +0.223R per trade; every parameter -20% / +20% stays profitable (10 variants); an edge on 7 coin(s): BNB, BTC, ETH, SOL, SUI, XRP, ZEC; paper trading: +0.12R per signal over 24 closed signals
- Bear case: worst drawdown in the backtest: 18.6R · wins 41% of trades; by bad luck alone (Monte Carlo): 95% worst drawdown 25.2R, expected worst losing streak 17 in a row; systematic loss tags: false_breakout, trend_reversal (564 losing trades); paper is 0.12R per trade below the backtest's unseen part
- Risk manager: no veto (no high-impact event within 60 min; heat 0 of 3 open live positions; data GOOD, report 0.7 h old; day -0.5R / week -0.5R, no halt; 3 of 5 signal coins are in one of its regimes on 4H now (BTC, ETH, SOL))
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
- Layer B, whole history: 952 trades · avg +0.253R · win rate 41% · profit factor 1.47 · max drawdown 18.6R
- Layer B, develop part (first 70%): 637 trades · avg +0.263R · win rate 41% · profit factor 1.50 · max drawdown 16.9R
- Layer B, unseen part (last 30%): 315 trades · avg +0.232R · win rate 39% · profit factor 1.42 · max drawdown 16.1R
- long / short: +0.250R (513) / +0.257R (439)
- coins with an edge: BNB, BTC, ETH, SOL, SUI, XRP, ZEC
- Layer A (last 15 days): 8 trades, avg +0.463R

## 3. Walk-forward (Layer C)
- 5 of 5 windows profitable, all judged windows together +0.245R over 867 trades - passed
  - window 0: 85 trades, +0.331R (warm-up)
  - window 1: 134 trades, +0.509R (profitable)
  - window 2: 181 trades, +0.239R (profitable)
  - window 3: 141 trades, +0.179R (profitable)
  - window 4: 204 trades, +0.044R (profitable)
  - window 5: 207 trades, +0.323R (profitable)

## 4. Paper trading
- 24 closed paper signals, average +0.12R, last 20 average -0.08R, drawdown 9.0R
- backtest on unseen data +0.23R vs paper +0.12R (allowed gap 0.30R)

## 5. Control twin (the same idea without its special ingredient)
- none: too few trades to compare

## 6. Sensitivity (every parameter -20% / +20%)
- stable: every variant stays profitable · worst: stop atr 2.0→1.6 +0.166R
  - n 20→16: 965 trades, +0.248R
  - vol_x 1.5→1.2: 1090 trades, +0.224R
  - exit_n 10→8: 962 trades, +0.234R
  - stop atr 2.0→1.6: 1066 trades, +0.166R
  - time_stop_bars 60→48: 953 trades, +0.257R
  - n 20→24: 938 trades, +0.256R
  - vol_x 1.5→1.8: 797 trades, +0.260R
  - exit_n 10→12: 949 trades, +0.254R
  - stop atr 2.0→2.4: 886 trades, +0.261R
  - time_stop_bars 60→72: 950 trades, +0.252R

## 6b. Rule significance (the card with ONE entry rule removed at a time)
- without rule 1 (htf_up / htf_down): 1292 trades, +0.203R - the rule improves the result
- without rule 2 (close > prev(highest(high,20)) / close < prev(lowest(low,20))): 1607 trades, +0.136R - the rule improves the result
- without rule 3 (volume > vol_sma(20) * 1.5 / volume > vol_sma(20) * 1.5): 1202 trades, +0.207R - the rule improves the result

## 7. Cost stress test
- fees, slippage and funding +50%: 952 trades · avg +0.223R · win rate 40% · profit factor 1.40 · max drawdown 19.8R
- fees, slippage and funding +100% (shown only, not a gate): 952 trades · avg +0.199R · win rate 40% · profit factor 1.35 · max drawdown 23.3R
- median cost per trade: 0.040R

## 8. Risk metrics
- max drawdown (backtest): 18.6R · average hold 15 candles
- live risk per trade: 0.5% of the account for the first 30 days, then at most 1% (risk engine, section 15)
- Monte Carlo (1000 random orders of the same 952 trades): 95% worst drawdown 25.2R (median 16.8R, as it happened 21.8R)
- **expected worst losing streak: 17 losses in a row** (95% of the random orders stay at or below it; median 12, as it happened 12) - expect it before you judge the strategy broken
- family table (trend group, active mode): verdict BACKTESTING (old rule: BACKTESTING)
  - recovery factor 12.95 (net +240.7R / max drawdown 18.6R) · Monte Carlo 95% worst drawdown per 100 trades 17.1R · longest drawdown 504 days (15% of the tested period)
  - **if approved, suspended at a live drawdown of 17R; paper retired at 17R** (own Monte Carlo 95% worst drawdown per 100 trades (cap 17R))
- lookahead / recursive check: passed

## 9. Why it loses (failure attribution)
- 564 losing / 388 winning backtest trades; systematic tags: false_breakout, trend_reversal
  - overextended_entry: 469 losers (83% of losses)
  - false_breakout: 351 losers (62% of losses)
  - late_entry: 321 losers (57% of losses)
  - no_displacement: 185 losers (33% of losses)
  - regime_mismatch: 180 losers (32% of losses)
  - volatility_spike: 119 losers (21% of losses)
  - Sample: 952 trades, +0.25R per trade - clearly above zero.
  - Regime: profitable in EXPANSION, STRONG_BEAR, STRONG_BULL, WEAK_BEAR, WEAK_BULL; losing in COMPRESSION.
  - Timing: losers rarely went our way (median best point +0.48R).
  - Stop / target: stopped out and then TP1 reached anyway in 19% of losses; target nearly reached (≥ 80%) in 6%. Measured stop changes (±20% test): stop atr 2.0→1.6 → +0.17R; stop atr 2.0→2.4 → +0.26R.
  - Costs: +0.31R per trade before fees and slippage, +0.25R after.
  - Other timeframes: best is 1h at -0.02R per trade.

## 10. Known limitations
- backtests and paper results are history, not a promise; the future can differ
- the agent never trades: real fills, slippage and funding can be worse than assumed
- known weaknesses (card): Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
- history starts 2017-10-09 - check it covers a bull and a bear market

Research signal. Not financial advice.
