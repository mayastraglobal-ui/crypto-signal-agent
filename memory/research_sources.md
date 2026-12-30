# Research sources

Append-only (AGENT_PROMPT.md section 18). Every source behind a strategy idea: title, URL (only if known - **citations are never invented**), date, claim, evidence class (FACT · RESEARCH_FINDING · BACKTEST_EVIDENCE · CLAIM · HYPOTHESIS · MODEL_OUTPUT · UNVERIFIED_OPINION), derived hypothesis and limitations. The engine adds one record when a strategy version is first tested (from its card); the reviews add external sources. Test results live in `memory/strategy_registry.csv`.

Every entry is a record: a `###` title, one line `- timestamp: … · source: … · evidence: … · confidence: … · strategy: … · asset: … · timeframe: … · regime: … · review: YYYY-MM-DD` (section 22), then its details. `-` = not applicable.

### trend_pullback@1.0 - Buy the dip inside an up-trend: price pulls back to the 20 EMA and bounces.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card trend_pullback@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: trend_pullback v1.0 · asset: research coins · timeframe: 4h, 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2026-12-24
  - title / source: Existing library (before v3), re-versioned under spec v3
  - URL: none recorded
  - claim: In a trend confirmed by the higher timeframe, a pullback to the 20 EMA that closes strong again continues the trend.
  - derived hypothesis (tested): trend_pullback@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 4h, 1h, 30m, 15m
  - limitations: Fails in ranges (every touch of the EMA looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card donchian_breakout@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: donchian_breakout v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2026-12-24
  - title / source: Existing library (before v3), re-versioned under spec v3
  - URL: none recorded
  - claim: A close beyond the 20-candle range with 1.5x volume and ADX > 20 starts a move that is worth following.
  - derived hypothesis (tested): donchian_breakout@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### rsi2_dip_buy@1.0 - Connors RSI(2): in a long-term up-trend, buy a sharp 1-2 candle dip, sell the bounce.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card rsi2_dip_buy@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: rsi2_dip_buy v1.0 · asset: research coins · timeframe: 4h, 1h, 30m, 15m · regime: RANGE, HIGH_VOL_RANGE · review: 2026-12-24
  - title / source: Existing library (before v3), re-versioned under spec v3
  - URL: none recorded
  - claim: A sharp 1-2 candle dip (RSI(2) < 10) snaps back towards the short-term average.
  - derived hypothesis (tested): rsi2_dip_buy@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE on 4h, 1h, 30m, 15m
  - limitations: Catching a falling knife in a real breakdown; many small wins, rare large losses.
  - test results: `memory/strategy_registry.csv` / report section 3

### bb_squeeze_breakout@1.0 - Volatility squeeze: Bollinger Bands get very tight, then price breaks out with volume.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card bb_squeeze_breakout@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: bb_squeeze_breakout v1.0 · asset: research coins · timeframe: 4h, 1h, 30m, 15m · regime: COMPRESSION, EXPANSION, STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2026-12-24
  - title / source: Existing library (before v3), re-versioned under spec v3
  - URL: none recorded
  - claim: After a volatility squeeze (bandwidth in its lowest 20%), a band break with volume in the higher-timeframe direction runs.
  - derived hypothesis (tested): bb_squeeze_breakout@1.0 makes money after fees in regimes COMPRESSION, EXPANSION, STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 4h, 1h, 30m, 15m
  - limitations: Squeezes can break both ways (head fakes); rare signals.
  - test results: `memory/strategy_registry.csv` / report section 3

### macd_trend_cross@1.0 - MACD crosses up below zero while price is above the 200 EMA (trend resumes after a pullback).
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card macd_trend_cross@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: macd_trend_cross v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2026-12-24
  - title / source: Existing library (before v3), re-versioned under spec v3
  - URL: none recorded
  - claim: A MACD cross below zero inside a 200-EMA trend marks the end of a pullback and momentum resuming.
  - derived hypothesis (tested): macd_trend_cross@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 4h, 1h, 30m
  - limitations: Lagging; in sideways markets the crosses whipsaw.
  - test results: `memory/strategy_registry.csv` / report section 3

### supertrend_flip@1.0 - Supertrend(10,3) flips to up-trend while ADX shows a real trend.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card supertrend_flip@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: supertrend_flip v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2026-12-24
  - title / source: Existing library (before v3), re-versioned under spec v3
  - URL: none recorded
  - claim: A Supertrend flip in the higher-timeframe direction with ADX > 20 catches a new leg of the trend.
  - derived hypothesis (tested): supertrend_flip@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h, 1h, 30m
  - limitations: Flips late; gives back a lot before the exit flip.
  - test results: `memory/strategy_registry.csv` / report section 3

### liquidity_sweep_reversal@1.0 - Stop-hunt reversal: price dips below the 20-candle low, then closes back above it.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card liquidity_sweep_reversal@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: liquidity_sweep_reversal v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: RANGE, HIGH_VOL_RANGE, WEAK_BULL, WEAK_BEAR, STRONG_BULL, STRONG_BEAR, TRANSITION · review: 2026-12-24
  - title / source: Existing library (before v3), re-versioned under spec v3
  - URL: none recorded
  - claim: A wick through the 20-candle low (high) that closes back inside, with volume, means the stop-hunt failed and price reverses.
  - derived hypothesis (tested): liquidity_sweep_reversal@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, WEAK_BULL, WEAK_BEAR, STRONG_BULL, STRONG_BEAR, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Strong trends keep sweeping lows without reversing; low timeframes are expensive after fees.
  - test results: `memory/strategy_registry.csv` / report section 3

### ema_9_21_cross@1.0 - Classic 9/21 EMA crossover, only with the 200 EMA trend and ADX filter.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card ema_9_21_cross@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: ema_9_21_cross v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2026-12-24
  - title / source: Existing library (before v3), re-versioned under spec v3
  - URL: none recorded
  - claim: A 9/21 EMA cross with the 200 EMA trend and ADX > 20 catches trend moves.
  - derived hypothesis (tested): ema_9_21_cross@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m, 5m
  - limitations: Whipsaws a lot; kept mainly as a simple benchmark.
  - test results: `memory/strategy_registry.csv` / report section 3

### S5-SWEEP-MSS-FVG@1.0 - Sweep of liquidity -> structure shift (CHoCH with displacement) -> first pullback into the gap.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S5-SWEEP-MSS-FVG@1.0 · evidence: CLAIM: not tested when recorded · confidence: untested idea · strategy: S5-SWEEP-MSS-FVG v1.0 · asset: research coins · timeframe: 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2026-12-24
  - title / source: ICT material (CLAIM), AGENT_PROMPT.md section 9 S5
  - URL: none recorded
  - claim: With the higher timeframes aligned, a sell-side sweep followed by a market-structure shift with displacement, entered on the first retrace into a fair value gap, continues to the opposing liquidity pool.
  - derived hypothesis (tested): S5-SWEEP-MSS-FVG@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 30m, 15m, and beats its control twin S5-SWEEP-MSS-FVG-noSMC
  - limitations: Needs a clean sweep and shift; in chop the shift fails. Low timeframes pay a lot of fees per R.
  - test results: `memory/strategy_registry.csv` / report section 3

### S5-SWEEP-MSS-FVG-noSMC@1.0 - S5 without the sweep, structure shift and gap: enter after any strong candle in the trend direction.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S5-SWEEP-MSS-FVG-noSMC@1.0 · evidence: HYPOTHESIS: control twin - a benchmark, not an idea · confidence: untested idea · strategy: S5-SWEEP-MSS-FVG-noSMC v1.0 · asset: research coins · timeframe: 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2026-12-24
  - title / source: Control twin of S5 (AGENT_PROMPT.md section 9 control-twin rule)
  - URL: none recorded
  - claim: Control: a plain displacement candle in the aligned direction, same exits. S5 must beat this to keep its SMC filter.
  - derived hypothesis (tested): S5-SWEEP-MSS-FVG-noSMC@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 30m, 15m
  - limitations: A benchmark, not an idea to trade.
  - test results: `memory/strategy_registry.csv` / report section 3

### S6-OB-FVG@1.0 - Price pulls back into a 4H order block in the cheap half of the 4H range, then 15m structure turns up.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S6-OB-FVG@1.0 · evidence: CLAIM: not tested when recorded · confidence: untested idea · strategy: S6-OB-FVG v1.0 · asset: research coins · timeframe: 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2026-12-24
  - title / source: ICT material (CLAIM), AGENT_PROMPT.md section 9 S6
  - URL: none recorded
  - claim: HTF-aligned retracements into a 4H order block inside discount (premium for shorts), triggered by a 15m CHoCH, continue in the HTF direction.
  - derived hypothesis (tested): S6-OB-FVG@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 15m, and beats its control twin S6-OB-FVG-noSMC
  - limitations: Fails in ranges; order blocks are easy to over-use.
  - test results: `memory/strategy_registry.csv` / report section 3

### S6-OB-FVG-noSMC@1.0 - S6 without the 4H order block and discount filter.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S6-OB-FVG-noSMC@1.0 · evidence: HYPOTHESIS: control twin - a benchmark, not an idea · confidence: untested idea · strategy: S6-OB-FVG-noSMC v1.0 · asset: research coins · timeframe: 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2026-12-24
  - title / source: Control twin of S6 (AGENT_PROMPT.md section 9 control-twin rule)
  - URL: none recorded
  - claim: Control: the same 15m CHoCH without the 4H order-block / discount filter. S6 must beat this.
  - derived hypothesis (tested): S6-OB-FVG-noSMC@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 15m
  - limitations: A benchmark, not an idea to trade.
  - test results: `memory/strategy_registry.csv` / report section 3

### S7-SILVER-BULLET@1.0 - Killzone only: liquidity sweep -> strong candle -> entry on the first pullback into its gap.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S7-SILVER-BULLET@1.0 · evidence: CLAIM: not tested when recorded · confidence: untested idea · strategy: S7-SILVER-BULLET v1.0 · asset: research coins · timeframe: 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2026-12-24
  - title / source: ICT Silver Bullet / killzone material (CLAIM), AGENT_PROMPT.md section 9 S7
  - URL: none recorded
  - claim: Inside the London / New York killzones, a sweep followed by displacement and a first retrace into the new gap moves on to the next pool at least 2R away.
  - derived hypothesis (tested): S7-SILVER-BULLET@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 15m, and beats its control twin S7-SILVER-BULLET-noSMC
  - limitations: Few signals (short windows); 15m fees are large compared with the stop.
  - test results: `memory/strategy_registry.csv` / report section 3

### S7-SILVER-BULLET-noSMC@1.0 - S7 without the killzone time filter.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S7-SILVER-BULLET-noSMC@1.0 · evidence: HYPOTHESIS: control twin - a benchmark, not an idea · confidence: untested idea · strategy: S7-SILVER-BULLET-noSMC v1.0 · asset: research coins · timeframe: 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2026-12-24
  - title / source: Control twin of S7 (AGENT_PROMPT.md section 9 control-twin rule)
  - URL: none recorded
  - claim: Control: the same rules at any hour. S7 must beat this to keep its killzone filter.
  - derived hypothesis (tested): S7-SILVER-BULLET-noSMC@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 15m
  - limitations: A benchmark, not an idea to trade.
  - test results: `memory/strategy_registry.csv` / report section 3

### S8-PDH-PDL-SWEEP@1.0 - Price pokes below yesterday's low, then closes back inside yesterday's range: aim for the middle, then yesterday's high.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S8-PDH-PDL-SWEEP@1.0 · evidence: CLAIM: not tested when recorded · confidence: untested idea · strategy: S8-PDH-PDL-SWEEP v1.0 · asset: research coins · timeframe: 1h, 30m · regime: RANGE, HIGH_VOL_RANGE, WEAK_BULL, WEAK_BEAR, STRONG_BULL, STRONG_BEAR, TRANSITION · review: 2026-12-24
  - title / source: ICT material (CLAIM), AGENT_PROMPT.md section 9 S8
  - URL: none recorded
  - claim: A sweep of the prior-day low (high) that closes back inside the prior-day range reverses to the daily middle and then the opposite extreme.
  - derived hypothesis (tested): S8-PDH-PDL-SWEEP@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, WEAK_BULL, WEAK_BEAR, STRONG_BULL, STRONG_BEAR, TRANSITION on 1h, 30m, and beats its control twin S8-PDH-PDL-SWEEP-noSMC
  - limitations: Trend days break through yesterday's levels and never come back.
  - test results: `memory/strategy_registry.csv` / report section 3

### S8-PDH-PDL-SWEEP-noSMC@1.0 - S8 with an ordinary 20-candle low/high instead of yesterday's low/high.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S8-PDH-PDL-SWEEP-noSMC@1.0 · evidence: HYPOTHESIS: control twin - a benchmark, not an idea · confidence: untested idea · strategy: S8-PDH-PDL-SWEEP-noSMC v1.0 · asset: research coins · timeframe: 1h, 30m · regime: RANGE, HIGH_VOL_RANGE, WEAK_BULL, WEAK_BEAR, STRONG_BULL, STRONG_BEAR, TRANSITION · review: 2026-12-24
  - title / source: Control twin of S8 (AGENT_PROMPT.md section 9 control-twin rule)
  - URL: none recorded
  - claim: Control: the same reversal from a plain 20-candle low (high) instead of the prior-day level. S8 must beat this.
  - derived hypothesis (tested): S8-PDH-PDL-SWEEP-noSMC@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, WEAK_BULL, WEAK_BEAR, STRONG_BULL, STRONG_BEAR, TRANSITION on 1h, 30m
  - limitations: A benchmark, not an idea to trade.
  - test results: `memory/strategy_registry.csv` / report section 3

### S5-SWEEP-MSS-FVG-5M@1.0 - S5-SWEEP-MSS-FVG + 5-minute entry confirmation.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S5-SWEEP-MSS-FVG-5M@1.0 · evidence: CLAIM: not tested when recorded · confidence: untested idea · strategy: S5-SWEEP-MSS-FVG-5M v1.0 · asset: research coins · timeframe: 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2026-12-24
  - title / source: AGENT_PROMPT.md section 8 (5-minute entry confirmation) on top of S5-SWEEP-MSS-FVG v1.0
  - URL: none recorded
  - claim: Waiting for a closed 5m bar that confirms the direction (section 8) improves S5-SWEEP-MSS-FVG: fewer false entries and a better price, enough to beat the same strategy without the 5m check.
  - derived hypothesis (tested): S5-SWEEP-MSS-FVG-5M@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 30m, 15m, and beats its control twin S5-SWEEP-MSS-FVG
  - limitations: Misses fast moves that never look back; only 90 days of 5m history to test on; 5m fees are the same per trade but the stop is not smaller.
  - test results: `memory/strategy_registry.csv` / report section 3

### S6-OB-FVG-5M@1.0 - S6-OB-FVG + 5-minute entry confirmation.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S6-OB-FVG-5M@1.0 · evidence: CLAIM: not tested when recorded · confidence: untested idea · strategy: S6-OB-FVG-5M v1.0 · asset: research coins · timeframe: 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2026-12-24
  - title / source: AGENT_PROMPT.md section 8 (5-minute entry confirmation) on top of S6-OB-FVG v1.0
  - URL: none recorded
  - claim: Waiting for a closed 5m bar that confirms the direction (section 8) improves S6-OB-FVG: fewer false entries and a better price, enough to beat the same strategy without the 5m check.
  - derived hypothesis (tested): S6-OB-FVG-5M@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 15m, and beats its control twin S6-OB-FVG
  - limitations: Misses fast moves that never look back; only 90 days of 5m history to test on; 5m fees are the same per trade but the stop is not smaller.
  - test results: `memory/strategy_registry.csv` / report section 3

### S7-SILVER-BULLET-5M@1.0 - S7-SILVER-BULLET + 5-minute entry confirmation.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S7-SILVER-BULLET-5M@1.0 · evidence: CLAIM: not tested when recorded · confidence: untested idea · strategy: S7-SILVER-BULLET-5M v1.0 · asset: research coins · timeframe: 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2026-12-24
  - title / source: AGENT_PROMPT.md section 8 (5-minute entry confirmation) on top of S7-SILVER-BULLET v1.0
  - URL: none recorded
  - claim: Waiting for a closed 5m bar that confirms the direction (section 8) improves S7-SILVER-BULLET: fewer false entries and a better price, enough to beat the same strategy without the 5m check.
  - derived hypothesis (tested): S7-SILVER-BULLET-5M@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 15m, and beats its control twin S7-SILVER-BULLET
  - limitations: Misses fast moves that never look back; only 90 days of 5m history to test on; 5m fees are the same per trade but the stop is not smaller.
  - test results: `memory/strategy_registry.csv` / report section 3

### S8-PDH-PDL-SWEEP-5M@1.0 - S8-PDH-PDL-SWEEP + 5-minute entry confirmation.
- timestamp: 2026-09-25 00:49 UTC · source: strategies.yaml card S8-PDH-PDL-SWEEP-5M@1.0 · evidence: CLAIM: not tested when recorded · confidence: untested idea · strategy: S8-PDH-PDL-SWEEP-5M v1.0 · asset: research coins · timeframe: 30m · regime: RANGE, HIGH_VOL_RANGE, WEAK_BULL, WEAK_BEAR, STRONG_BULL, STRONG_BEAR, TRANSITION · review: 2026-12-24
  - title / source: AGENT_PROMPT.md section 8 (5-minute entry confirmation) on top of S8-PDH-PDL-SWEEP v1.0
  - URL: none recorded
  - claim: Waiting for a closed 5m bar that confirms the direction (section 8) improves S8-PDH-PDL-SWEEP: fewer false entries and a better price, enough to beat the same strategy without the 5m check.
  - derived hypothesis (tested): S8-PDH-PDL-SWEEP-5M@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, WEAK_BULL, WEAK_BEAR, STRONG_BULL, STRONG_BEAR, TRANSITION on 30m, and beats its control twin S8-PDH-PDL-SWEEP
  - limitations: Misses fast moves that never look back; only 90 days of 5m history to test on; 5m fees are the same per trade but the stop is not smaller.
  - test results: `memory/strategy_registry.csv` / report section 3

### [R1] Microsoft RD-Agent - the research loop (hypothesis -> experiment -> feedback -> next hypothesis)
- timestamp: 2026-09-25 16:00 UTC · source: https://github.com/microsoft/RD-Agent (commit 484776c211e4fbbeef03e0ec00d6bbee7362a4f4, 2026-09-23) · evidence: FACT: read in the project's own code and docs at that commit · confidence: high for what the code does; its results were not checked · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-24
  - opened (Phase 18 build session): the repository at the commit above - docs/scens/quant_agent_fin.rst, rdagent/core/proposal.py, rdagent/scenarios/qlib/proposal/bandit.py and quant_proposal.py. NOT opened: the paper arxiv.org/abs/2505.15155 and the readthedocs page (this environment could not reach them) - nothing from them is cited.
  - what it does (code): a Hypothesis has a reason; after each experiment a HypothesisFeedback records observations, an evaluation of the hypothesis, a new hypothesis, a decision (yes / no) and a reason. A Trace keeps every experiment with links to its parent experiments (a tree), so the next idea starts from a known result. In the finance scenario a bandit (Thompson sampling) chooses whether the next step works on factors or on the model.
  - what we take (Phase 18 A): every lab card names its `parent:`; after a card is tested the daily review writes a `Feedback: <id>@<version>` record in memory/experiments.md (hypothesis -> result -> what it teaches -> next hypothesis or "stop this line"); the weekly email shows the chains.
  - what we deliberately do NOT take: code written by a language model and run automatically; machine-learning forecast models; the bandit choosing the next step by itself (our idea factories keep the operator's quotas); any copied code (none was copied).
  - licence: MIT.

### [R2] TradingAgents (Tauric Research) - bull vs bear debate and a risk team
- timestamp: 2026-09-25 16:00 UTC · source: https://github.com/TauricResearch/TradingAgents (commit 35543d0248bf89fcb92b17a15858ad0c0e940687, 2026-09-24) · evidence: FACT: read in the project's own code at that commit · confidence: high for what the code does; its results were not checked · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-24
  - opened (Phase 18 build session): tradingagents/agents/researchers/bull_researcher.py and bear_researcher.py, managers/research_manager.py and portfolio_manager.py, the risk_mgmt folder (aggressive, conservative and neutral debators), graph/conditional_logic.py. NOT opened: the paper arxiv.org/abs/2412.20138 (not reachable from this environment) - nothing from it is cited.
  - what it does (code): a bull analyst and a bear analyst (language-model prompts) argue in turns for a set number of rounds; a research manager judges the debate and gives a rating (Buy / Overweight / Hold / Underweight / Sell); then three risk debators argue and a portfolio manager makes the final rating. The risk team debates - it has no hard veto; the manager weighs it.
  - what we take (Phase 18 A): every briefing verdict and every approval pack shows a Bull case and a Bear case, and a Risk manager line.
  - what we deliberately do NOT take: free-text arguments and ratings from a language model - our cases contain ONLY the engine's numbers; news / sentiment analysts as evidence; a manager who can overrule risk - our risk manager is a fixed VETO (event within 60 min, heat full, regime against, data not GOOD, day / week limit near) that only ever says "not now"; any copied code (none was copied).
  - licence: Apache-2.0.

### [R8] Microsoft Qlib - how professionals organise factor research (reading only)
- timestamp: 2026-09-25 16:00 UTC · source: https://github.com/microsoft/qlib (commit be725493eb1a6bbb42bf11b37aa7669f59610ff1, 2026-09-16) · evidence: FACT: read in the project's README and code at that commit · confidence: high for what the project describes; its results were not checked · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-24
  - opened (Phase 18 build session): README.md and qlib/workflow/recorder.py.
  - what it does: `qrun` runs a whole research workflow (dataset, model, backtest, analysis) from ONE config file; a Recorder logs every experiment with its parameters, metrics, files and a status (SCHEDULED, RUNNING, FINISHED, FAILED), modelled on mlflow; the README lists a point-in-time database so old data is seen as it was known then.
  - what we take: nothing new to build in Part A - it confirms our design: every test is recorded with its exact rules (memory/strategy_registry.csv, fingerprinted), counted (memory/trials.csv) and linked to where it came from (the research loop's `parent:`).
  - what we deliberately do NOT take: forecasting models (LightGBM and the neural networks), the Alpha158 feature set as a black box, mlflow as a dependency; any copied code (none was copied).
  - licence: MIT.

### [R3] freqtrade - lookahead-analysis and recursive-analysis (ideas only, GPL-3.0)
- timestamp: 2026-09-25 17:30 UTC · source: https://github.com/freqtrade/freqtrade (commit c0a991f5632cb900075ff2864b6671ed71a319d7, 2026-09-24) · evidence: FACT: read in the project's own documentation at that commit · confidence: high for what the tools do; their results were not checked · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-24
  - opened (Phase 18 B build session): docs/lookahead-analysis.md and docs/recursive-analysis.md in the repository (the same text the freqtrade.io pages show). The website itself was not opened.
  - what it does: lookahead-analysis runs a baseline backtest, then re-runs it separately for each entry / exit signal and compares the indicator values and signals; any change means the strategy looked at future candles (examples it names: shift(-10), whole-column mean / min / max without a rolling window). recursive-analysis computes the indicators with different amounts of start-up history and reports how much the last values differ (EMA-type indicators need enough history to settle; zero difference is not always reachable).
  - what we take (Phase 18 B): engine/bias.py - the history is cut right after 6 signal candles and every rule and stop / target level must answer exactly the same on every shared candle; the history is started 500 candles later and, after 1000 settling candles, at most 0.1% of candles may flip. A card that fails is BIASED: FAILED on every timeframe, for good.
  - what we deliberately do NOT take: its code (GPL-3.0 - nothing was copied); per-signal re-runs of the full backtest (we cut the history once per chosen signal candle and compare every rule at once, which is cheaper); reporting only percentage differences - a lookahead difference here is a hard failure.
  - licence: GPL-3.0 (ideas only).

### [R5] Jesse - Monte Carlo trade-order shuffling and rule significance testing
- timestamp: 2026-09-25 17:30 UTC · source: https://github.com/jesse-ai/docs (commit dbd653d3dea5b0c513b4a6dbcbc971e42ab50196, 2026-09-23) and https://github.com/jesse-ai/jesse (commit b6d89c21386f2d6db7403bb06f1cfadf08e4fea2) · evidence: FACT: read in the project's own documentation at that commit · confidence: high for what the tools do; their results were not checked · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-24
  - opened (Phase 18 B build session): docs/docs/monte-carlo/trade-order-shuffling.md and interpreting-results.md, docs/docs/rule-significance-testing/index.md and interpreting-results.md (the source of docs.jesse.trade). The website itself was not opened.
  - what it does: trade-order shuffling keeps every trade's result and only shuffles their order (at least 1000 scenarios recommended), rebuilds the equity curve and shows worst 5% / median / best 5% of drawdown and other metrics; an original result far better than the best 5% is read as overfitting. Its rule significance test is DIFFERENT from our Part B item 6: it asks whether an entry rule's signals predict the NEXT bar's detrended return, with a stationary-bootstrap p-value.
  - what we take (Phase 18 B): 1000 shuffles of each cell's trades -> 95% worst drawdown and the longest losing streak at the 95% level ("expected worst losing streak" in approval packs); PAPER_TRADING also needs the 95% worst drawdown within the risk limit. For rule significance we follow the operator's plan instead (each entry rule removed in turn, the whole backtest re-run; a rule that does not improve the average trade is flagged and the simpler card queued in the lab).
  - what we deliberately do NOT take: its code (nothing was copied), candle-based Monte Carlo (synthetic price paths), the next-bar bootstrap p-value (a possible later hypothesis - it would be one more trial for the trials counter).
  - licence: MIT.

### [R4] freqtrade-strategies - community strategy ideas (ideas only, GPL-3.0)
- timestamp: 2026-09-25 18:45 UTC · source: https://github.com/freqtrade/freqtrade-strategies (commit f3340ce11f5bdf62f598522e64d1f5638eaa13f5, 2026-09-08) · evidence: UNVERIFIED_OPINION: community strategy files, published without evidence of an edge · confidence: low until tested here · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-24
  - opened (Phase 18 C build session): the repository at the commit above - the entry / exit logic of BbandRsi, ClucMay72018, AdxSmas, ADXMomentum, AwesomeMacd, Simple, Quickie, MultiRSI, CCIStrategy, MACDStrategy_crossed, BinHV45, Low_BB, EMASkipPump (folder berlinguyinca), hlhb, Supertrend, Strategy001-005, SwingHighToSky, MultiMa (user_data/strategies) and VolatilitySystem, TrendFollowingStrategy (futures).
  - what we take: the 10 best-known ideas that our building blocks can express, rewritten as lab cards (queued in memory/experiments.md, `Queue: R4-...`): BbandRsi, ClucMay72018, hlhb, AwesomeMacd, VolatilitySystem, TrendFollowingStrategy, Supertrend, Strategy001, AdxSmas, Simple. Each card names its file (`source`, `source_url`) and how it differs from the file (`factory_evidence`): every card also trades the mirror-image short, uses our ATR stop and a first target of 2R instead of the file's ROI table, and the engine's regime gates.
  - what we deliberately do NOT take: any code (GPL-3.0 - nothing was copied); the files' hyperopted ROI tables and wide stops (-25% and more); ideas needing indicators we do not have (CCI, MFI, CMF, Fisher RSI, TEMA, candle-pattern libraries: CCIStrategy, Strategy002-005, Quickie, SwingHighToSky); the files in the repository's own lookahead_bias folder, which it keeps as examples of biased strategies.
  - how we test them: exactly like every idea - lab limits (the literature quota, 2 a week), the trials counter, the lookahead / recursive check, Monte Carlo and the rule-significance test (Phase 18 B).
  - licence: GPL-3.0 (ideas only).

### [R6] backtesting.py - how a backtest trade chart is laid out (ideas only, AGPL-3.0)
- timestamp: 2026-09-25 19:10 UTC · source: https://github.com/kernc/backtesting.py (commit ca2e2611621e472542ba90f7243a1fa06a7d7108, 2026-08-05) · evidence: FACT: read in the project's own code at that commit · confidence: high for what the code draws · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-24
  - opened (Phase 18 D build session): backtesting/_plotting.py (the plot() function and its options).
  - what it does: one figure with linked panes that share the time axis - the equity curve (optionally drawdown), the profit / loss of each trade, the price candles with every trade drawn from entry to exit (coloured by win / loss), then volume.
  - what we take (Phase 18 D): the layout idea only - the price chart with the trades on it, and the equity curve and drawdown in panes under it (our chart page, drawn with Lightweight Charts, R7).
  - what we deliberately do NOT take: any code (AGPL-3.0 - nothing was copied), its Bokeh charts, its optimiser.
  - licence: AGPL-3.0 (ideas only).

### [R7] TradingView Lightweight Charts - the chart library of the backtest chart page (bundled, Apache-2.0)
- timestamp: 2026-09-25 19:10 UTC · source: https://github.com/tradingview/lightweight-charts (release v5.2.1, tag commit b2ce010e4ad59f6556c9ed60e2b2b30feccdd2d1; npm package lightweight-charts 5.2.1) · evidence: FACT: the package and its README / licence read at that release · confidence: high · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-24
  - opened (Phase 18 D build session): the npm package (integrity checked against the registry: sha512-IVwoK1RL...), its README (licence and attribution section), LICENSE, and the NOTICE file of the v5.2.1 tag.
  - what we take: the library file dist/lightweight-charts.standalone.production.js, unchanged, bundled in vendor/lightweight-charts/ and published with the dashboard - candlesticks, arrow markers, price lines for entry / stop / targets, line and area series for equity and drawdown.
  - licence duties we meet: the Apache-2.0 licence and the NOTICE text are published next to the file; the page shows the attribution notice with a link to https://www.tradingview.com/ and keeps the library's attribution logo on, as its README asks.
  - what we deliberately do NOT take: loading it from a CDN (nothing is loaded from outside), TradingView's other (non-open) charting products.
  - licence: Apache-2.0.

### [R1] Microsoft RD-Agent - re-check at release 1.0.0 (the research loop)
- timestamp: 2026-09-26 06:40 UTC · source: https://github.com/microsoft/RD-Agent (commit 484776c, 2026-09-23, "release 1.0.0") · evidence: FACT: read in the project's own code at that commit · confidence: high for what the code does; its results were not checked · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-25
  - opened (weekly research 2026-09-26): the repository page, its commit list (newest commit 484776c, 2026-09-23 = the same commit the build session read on 2026-09-25) and rdagent/core/proposal.py at that commit. NOT opened: the paper arxiv.org/abs/2505.15155 (blocked by this environment's network) - nothing from it is cited. The README's performance claim (about 2x the annual return of benchmark factor libraries with over 70% fewer factors) is the project's own CLAIM, not checked.
  - what the code does: Hypothesis keeps the idea plus its reason, observation and justification; HypothesisFeedback adds observations, an evaluation of the hypothesis, a new hypothesis, a decision and an 'acceptable' flag; Trace keeps every experiment and its feedback as a tree (each node names its parent; by default the newest node), and a selector returns the best result so far so the next idea builds on it.
  - what we take: nothing new beyond the build session's record - our lab cards already name a parent and the daily review writes Feedback records. One detail worth copying as a PROCESS idea only: the next card in a chain should start from the best tested result so far, not from the newest one.
  - what we deliberately do NOT take: language-model-written code run automatically, machine-learning forecast models, automatic choice of the next step, any code (none copied).
  - licence: MIT.

### BbandRsi (freqtrade-strategies) - a range mean-reversion idea for the RANGE gap
- timestamp: 2026-09-26 06:40 UTC · source: https://github.com/freqtrade/freqtrade-strategies/blob/f3340ce11f5bdf62f598522e64d1f5638eaa13f5/user_data/strategies/berlinguyinca/BbandRsi.py · evidence: UNVERIFIED_OPINION: a community strategy file published without any evidence of an edge · confidence: low until tested here · strategy: R4-BBRSI v1.0 · asset: research coins · timeframe: 1h, 30m · regime: RANGE, HIGH_VOL_RANGE · review: 2026-12-25
  - opened (weekly research 2026-09-26): the file at commit f3340ce. As written: timeframe 1h, entry RSI < 30 and close below the lower Bollinger band, exit RSI > 70, minimal ROI 10%, stop -25%.
  - claim: in a range, a close below the lower band with an oversold RSI snaps back.
  - why now: the engine's playbook says no tested strategy made money in RANGE (mean_reversion -0.17R over 13124 backtest trades; rsi2_dip_buy 15m -0.34R over 2181). BbandRsi is a different entry (band plus RSI(14), 1h) aimed at exactly that gap.
  - derived hypothesis: R4-BBRSI@1.0 (the queued card, first target 2R, ATR stop) makes money after fees in RANGE / HIGH_VOL_RANGE on 1h and 30m.
  - limitations: no trend filter (falling knives when a range breaks); the file's -25% stop and 10% ROI are replaced by our ATR stop and 2R target, so this is our version of the idea, not the file's result; community source, zero evidentiary weight.

### smart-money-concepts (joshyattridge) - Fair Value Gap definition, with no evidence claimed
- timestamp: 2026-09-26 06:40 UTC · source: https://github.com/joshyattridge/smart-money-concepts · evidence: UNVERIFIED_OPINION: an open-source SMC indicator package; its README defines the concepts but claims no edge · confidence: high for the definitions, none for an edge · strategy: S5-SWEEP-MSS-FVG, S7-SILVER-BULLET · asset: - · timeframe: - · regime: - · review: 2026-12-25
  - opened (weekly research 2026-09-26): the repository README (commit not shown on the page; MIT licence).
  - claim (definition): a bullish Fair Value Gap is when the previous candle's high is lower than the next candle's low (bearish: the mirror). Liquidity = several highs (or lows) within a small range. The README says the project is for education only and should not be the sole decision maker - it claims no profitability.
  - fits our rule: engine/smc.py uses the same three-candle gap plus a minimum size of 0.25 ATR.
  - derived hypothesis: none new - the FVG entry is already under test in S5 and S7 against control twins without it.
  - limitations: a popular definition is not evidence; the package has no out-of-sample test of any kind.

### freqtrade backtesting docs - what a backtest assumes about fills, fees and slippage
- timestamp: 2026-09-26 06:40 UTC · source: https://github.com/freqtrade/freqtrade/blob/develop/docs/backtesting.md · evidence: FACT: the documented behaviour of a widely used open-source backtester (what it assumes, not a market result) · confidence: high for what the docs say · strategy: all · asset: - · timeframe: all · regime: - · review: 2026-12-25
  - opened (weekly research 2026-09-26): docs/backtesting.md on the develop branch (commit not noted).
  - claim: its backtests include the exchange's default fees, but assume every order fills at the requested price with no slippage as long as that price is inside the candle; the docs warn that a backtest never replaces a dry run.
  - case study (how traders lose money - fee blindness on low timeframes and backtests that assume perfect fills): a small edge per trade on 5m / 15m disappears once real slippage is paid. Our engine charges fees + slippage + funding, and its own numbers show the cost problem: the fees_slippage loss tag is systematic in 3 tests (rsi2_dip_buy 1h, 30m, 15m); rsi2_dip_buy 15m has 2181 backtest trades at -0.34R.
  - derived hypothesis (testable filter): mean-reversion entries whose stop is narrow compared with price lose most of their edge to costs; test the same entries only when the stop distance is at least 3x the round-trip cost (see experiments.md 'Hypothesis: cost share filter for mean reversion').
  - limitations: the docs describe one tool, not our engine; the link is to a moving branch.

### R4-BBRSI@1.0 - Buy when RSI is oversold AND price closes below the lower Bollinger band; sell the mirror image.
- timestamp: 2026-09-27 00:50 UTC · source: strategies_lab.yaml card R4-BBRSI@1.0 · evidence: UNVERIFIED_OPINION: a community strategy file, published without evidence; tested here like any idea: not tested when recorded · confidence: untested idea · strategy: R4-BBRSI v1.0 · asset: research coins · timeframe: 1h, 30m · regime: RANGE, HIGH_VOL_RANGE · review: 2026-12-26
  - title / source: R4 freqtrade-strategies, file user_data/strategies/berlinguyinca/BbandRsi.py (commit f3340ce) - the idea rewritten in our building blocks; no code copied (GPL-3.0)
  - URL: https://github.com/freqtrade/freqtrade-strategies/blob/f3340ce11f5bdf62f598522e64d1f5638eaa13f5/user_data/strategies/berlinguyinca/BbandRsi.py
  - claim: In a range, a close below the lower Bollinger band with RSI(14) under 30 is an over-reaction that snaps back.
  - derived hypothesis (tested): R4-BBRSI@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE on 1h, 30m
  - limitations: Catches falling knives when a range breaks into a trend; the original has no trend filter.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-09-27 00:50 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2026-12-26
  - title / source: engine variant search: one change to donchian_breakout@1.0
  - URL: none recorded
  - claim: One change to donchian_breakout@1.0: targets 2R / 3R (50 / 50) instead of a first target below 2R. It should keep the edge of donchian_breakout@1.0 and remove part of its losses; tested because it was the strongest BACKTESTING cell this week.
  - derived hypothesis (tested): donchian_breakout-VEXIT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### Short-horizon mean reversion in cryptocurrency markets (Kitron & Wengrowicz, arXiv 2608.21888)
- timestamp: 2026-09-27 02:00 UTC · source: https://arxiv.org/abs/2608.21888 · evidence: RESEARCH_FINDING: preprint (submitted 2026-08-22, not peer-reviewed), strictly out-of-sample protocol on 183 Binance pairs and 187 US stocks / ETFs, 2021 onward · confidence: medium · strategy: R4-CLUC, R4-BBRSI, rsi2_dip_buy · asset: research coins · timeframe: 15m · regime: - · review: 2026-12-26
  - opened (weekly research 2026-09-27): the arXiv abstract page (version 1).
  - claim (from the abstract): at 15-minute horizons 90% of 183 Binance pairs show significant directional reversal (2.7% of 187 US stocks / ETFs); betting against the previous candle captures most of it; the reversal is concentrated after moves driven by aggressive taker flow and grows with flow intensity; the gross edge peaks near 1.3 bp per trade against a 5 bp round-trip cost - "too small to clear" spot costs.
  - why it matters here: it explains our own numbers. Short-term reversal in crypto is real but smaller than its cost. rsi2_dip_buy 15m lost -0.30R over 1736 BACKTEST trades (fees_slippage tag), and R4-BBRSI failed on 1h (948 trades, -0.29R) and 30m (1206 trades, -0.32R).
  - derived hypothesis: a mean-reversion entry may only clear costs when it follows unusually aggressive one-sided taker flow (see experiments.md 'Hypothesis: taker-flow filter for mean reversion').
  - limitations: preprint; spot, 15m only; gross edge in basis points, not our R-based trades with ATR stops; only the abstract was read, not the full tables.

### Retail Trader's Ruin: An Anatomy of Popular Signal Failure (Darmanin, arXiv 2607.20093)
- timestamp: 2026-09-27 02:00 UTC · source: https://arxiv.org/html/2607.20093 · evidence: RESEARCH_FINDING: preprint (July 2026, not peer-reviewed), US equities and ETFs (NASDAQ-100 10,331 days; Russell 3000; SPY 8,358 days) · confidence: medium · strategy: R4-BBRSI, R4-CLUC, rsi2_dip_buy, macd_trend_cross · asset: - · timeframe: daily · regime: - · review: 2026-12-26
  - opened (weekly research 2026-09-27): the HTML version of the paper.
  - claim: five retail signal families were tested with a three-gate test (statistics, net-of-cost return, survival). Oscillator rules (RSI, MACD, Bollinger Bands), volume, calendar and candlestick rules are REFUTED; trend (50/200 cross) and a 12-1 momentum benchmark are INCONCLUSIVE. The oscillator Sharpe gap interval was [-0.608, -0.175] and its net-of-cost CAGR gap [-0.149, -0.044] after 10 bp costs.
  - why it matters here: our BACKTEST numbers agree for crypto: the oscillator-style mean-reversion cards all failed (R4-BBRSI 1h and 30m, rsi2_dip_buy on all four timeframes). Trend / breakout on 4h is the only family with positive cells so far.
  - derived hypothesis: none new - it supports spending lab slots on trend / breakout lines rather than more oscillator entries.
  - limitations: equities, daily data, not crypto; the author suggests no filter; the page was read through a summary tool, so the numbers were checked once, not line by line.

### Stop-Loss Orders and Price Cascades in Currency Markets (Osler, New York Fed Staff Report 150)
- timestamp: 2026-09-27 02:00 UTC · source: https://www.newyorkfed.org/research/staff_reports/sr150.html · evidence: RESEARCH_FINDING: central-bank staff research on dealer order data in currency markets (July 2002) · confidence: medium · strategy: S8-PDH-PDL-SWEEP, liquidity_sweep_reversal, S5-SWEEP-MSS-FVG, S7-SILVER-BULLET · asset: - · timeframe: intraday · regime: - · review: 2026-12-26
  - opened (weekly research 2026-09-27): the abstract page.
  - claim: stop-loss orders generate positive-feedback trading; exchange-rate trends accelerate when rates reach levels where stop-loss orders cluster; stop-loss orders produce stronger and longer-lasting responses than take-profit orders ('price cascades').
  - why it matters here: it supports the first half of the SMC 'liquidity sweep' story (stops do cluster and do move price), but it points the other way on the second half: hitting a stop cluster tends to ACCELERATE the move, not reverse it. Our engine's 'sweep_continued' loss tag is systematic in 2 tests (S8-PDH-PDL-SWEEP 1h and 30m).
  - derived hypothesis: none written as a card this week (lab quota); noted in smc_research.md.
  - limitations: foreign exchange, 2002, dealer order book of one bank; crypto has no such order data here.

### Liquidation, Leverage and Optimal Margin in Bitcoin Futures Markets (Cheng, Deng, Wang, Yu, arXiv 2102.04591)
- timestamp: 2026-09-27 02:00 UTC · source: https://arxiv.org/abs/2102.04591 · evidence: RESEARCH_FINDING: preprint (2021-02-09), extreme value analysis of BitMEX perpetual bitcoin futures · confidence: medium · strategy: all · asset: BTC · timeframe: daily · regime: - · review: 2026-12-26
  - opened (weekly research 2026-09-27): the arXiv abstract page.
  - claim: daily forced liquidations were 3.51% (long) and 1.89% (short) of outstanding futures; traders who got liquidated used about 60x leverage on average; margin of 33% (3x) for longs and 20% (5x) for shorts would bring the daily margin-call probability to 1%; normal-distribution assumptions badly underestimate the margin needed.
  - case study (how traders lose money): over-leverage. At leverage like that, a small ordinary move against the trade uses up the margin. The loss is forced by the exchange before any stop or thesis can play out.
  - derived rule (already in our engine, not new): risk per trade is fixed at 0.5% of the account with an ATR stop, so leverage follows from the stop and is never chosen for itself. For the operator: never size a position by leverage.
  - limitations: BitMEX 2017-2020 data; today's exchanges have different margin systems.

### Binance Futures funding rates FAQ - when funding is paid and how it is built
- timestamp: 2026-09-27 02:00 UTC · source: https://www.binance.com/en/support/faq/introduction-to-binance-futures-funding-rates-360033525031 · evidence: FACT: the exchange's own documentation of its rule · confidence: high · strategy: all · asset: all · timeframe: - · regime: - · review: 2026-12-26
  - opened (weekly research 2026-09-27): the FAQ page.
  - what it says: funding is paid every 8 hours at 00:00, 08:00 and 16:00 UTC by default (can switch to hourly in extreme volatility); positive funding = longs pay shorts; funding = average premium index + clamp(interest rate - premium index, 0.05%, -0.05%); the default interest part is 0.03% a day = 0.01% per interval; most major pairs are capped at +-0.75 x maintenance margin ratio.
  - used for: the market_mechanics.md review of 'Perpetual futures funding' (CONFIRMED) and the new record on the +0.0100% reading.
  - limitations: the page describes Binance only; the rule can change without notice.

### [R2] TradingAgents - bull vs bear debate and a risk team (studied at release v0.5.1)
- timestamp: 2026-09-27 02:00 UTC · source: https://github.com/TauricResearch/TradingAgents (release v0.5.1 = main, commit 35543d0248bf89fcb92b17a15858ad0c0e940687; paper https://arxiv.org/abs/2412.20138 v7, 2025-06-03) · evidence: FACT: read in the project's own code at that commit; the paper's performance claims are the authors' CLAIM, not checked · confidence: high for what the code does · strategy: - · asset: - · timeframe: - · regime: - · review: 2026-12-26
  - opened (weekly research 2026-09-27): the repository at commit 35543d0248bf89fcb92b17a15858ad0c0e940687 (tag v0.5.1), files tradingagents/agents/researchers/bull_researcher.py and bear_researcher.py, managers/research_manager.py, managers/portfolio_manager.py, risk_mgmt/ (aggressive, conservative, neutral debators), graph/conditional_logic.py, default_config.py; and the arXiv abstract of the paper.
  - what the code does: a bull and a bear researcher (language models) argue in turns (default 1 round each); a research manager judges the debate into Buy / Overweight / Hold / Underweight / Sell; a trader writes a plan; three risk debators (aggressive, conservative, neutral) argue (default 1 round each); a portfolio manager makes the final call. The judges are told: conflict alone is not a reason to Hold, weigh arguments on their merits 'independent of which side spoke first or last', and choose Hold only when the evidence is balanced or too thin.
  - what we take (ideas only): (1) the judge instruction against speaking-order bias - our Bull case / Bear case / Risk manager lines should be read as equals, and 'no trade' must be earned by balanced or thin evidence, not chosen because the two sides disagree; (2) 'too thin to support a call' as an explicit reason - it matches our rule that few trades = no verdict.
  - what we deliberately do NOT take: language models making the trade decision or sizing positions; the Buy/Overweight/... rating scale; a risk team that only argues - our risk manager keeps a hard VETO computed by the engine; lessons fed back from past outcomes into prompts; any code (none copied).
  - licence: Apache-2.0.

### [C01] Time Series Momentum (Moskowitz, Ooi, Pedersen 2012)
- timestamp: 2026-09-27 15:40 UTC · source: https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf (also https://www.aqr.com/Insights/Research/Journal-Article/Time-Series-Momentum) · evidence: RESEARCH_FINDING: peer-reviewed, Journal of Financial Economics 104 (2012) 228-250, 58 futures and forwards, January 1985 to December 2009 · confidence: medium · strategy: donchian_breakout, donchian_breakout-VEXIT, supertrend_flip · asset: all · timeframe: monthly (paper) · regime: - · review: 2026-12-26
  - opened (daily review 2026-09-27): the authors' PDF of the published article (read in full as text) and AQR's summary page. The ScienceDirect and SSRN pages were blocked (403). Reference checked: title, the three authors, journal, volume and pages match the plan (the plan's year 2012 is the print year; online 11 December 2011).
  - claim: in all 58 liquid futures (equity indexes, currencies, commodities, bonds) an instrument's own past 12-month excess return predicts its next month. The trend lasts about 1 to 12 months and then partly reverses over the next years. The main strategy looks back 12 months and holds 1 month, with each position sized to the same volatility. A diversified portfolio of it had a Sharpe ratio above one a year, and did best in the biggest up and down stock-market months.
  - losses: it lost sharply when a crisis ended (March to May 2009): a sudden trend reversal is the typical way trend following loses.
  - costs: the results I read are gross; I found no cost-adjusted result in the text. Our engine always tests after fees and slippage, so the paper's numbers are not a promise for us.
  - what it means for this system: (1) it supports the idea that slow trends persist, which fits our one positive breakout cell living on 4h and not on 1h / 30m; (2) the paper's horizon is months, ours is hours to days, so it is a reason to test a slow own-trend filter, not evidence that our cards work; (3) our trend_reversal tag (systematic in 7 tests) is the same failure the paper shows in 2009.
  - derived hypothesis: 'Hypothesis: slow own-trend filter for the 4h breakout (from C01, time series momentum)' in memory/experiments.md.
  - limitations: 1985-2009 futures, no crypto; volatility-scaled positions, which our fixed 0.5% risk per trade does not copy.

### donchian_breakout-VEXIT-S4@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-09-28 00:52 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2026-12-27
  - title / source: engine rule-significance test: donchian_breakout-VEXIT@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'adx(14) > 20 / adx(14) > 20' adds nothing to donchian_breakout-VEXIT@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-VRVOL@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-09-28 00:52 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-VRVOL@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-VRVOL v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2026-12-27
  - title / source: engine variant search: one change to donchian_breakout-VEXIT@1.0
  - URL: none recorded
  - claim: One change to donchian_breakout-VEXIT@1.0: only when volume is at least 1.2x normal (rel_vol filter). It should keep the edge of donchian_breakout-VEXIT@1.0 and remove part of its losses; tested because it was the strongest BACKTESTING cell this week.
  - derived hypothesis (tested): donchian_breakout-VEXIT-VRVOL@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### R4-CLUC@1.0 - Buy a deep dip: close 1.5% below the lower Bollinger band while under the 50 EMA, volume not a blow-off.
- timestamp: 2026-09-28 00:52 UTC · source: strategies_lab.yaml card R4-CLUC@1.0 · evidence: UNVERIFIED_OPINION: a community strategy file, published without evidence; tested here like any idea: not tested when recorded · confidence: untested idea · strategy: R4-CLUC v1.0 · asset: research coins · timeframe: 30m, 15m · regime: RANGE, HIGH_VOL_RANGE · review: 2026-12-27
  - title / source: R4 freqtrade-strategies, file user_data/strategies/berlinguyinca/ClucMay72018.py (commit f3340ce) - the idea rewritten in our building blocks; no code copied (GPL-3.0)
  - URL: https://github.com/freqtrade/freqtrade-strategies/blob/f3340ce11f5bdf62f598522e64d1f5638eaa13f5/user_data/strategies/berlinguyinca/ClucMay72018.py
  - claim: A close 1.5% below the lower Bollinger band, under the 50 EMA and without a 20x volume spike, is a temporary over-extension that returns to the band's middle.
  - derived hypothesis (tested): R4-CLUC@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE on 30m, 15m
  - limitations: Built for 5m altcoin dips; a strong trend can keep closing below the band.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C02] Risks and Returns of Cryptocurrency (Liu, Tsyvinski)
- timestamp: 2026-09-28 15:40 UTC · source: https://www.nber.org/papers/w24877 (and the working paper PDF https://www.nber.org/system/files/working_papers/w24877/w24877.pdf) · evidence: RESEARCH_FINDING: NBER working paper w24877 (August 2018); the NBER page lists the published version as The Review of Financial Studies 34(6), 2021, pages 2689-2727 · confidence: medium · strategy: donchian_breakout, donchian_breakout-VEXIT, supertrend_flip · asset: BTC, XRP, ETH · timeframe: daily, weekly (paper) · regime: - · review: 2026-12-27
  - opened (daily review 2026-09-28): the NBER abstract page and the NBER working paper PDF (read as text). The journal page (academic.oup.com) and SSRN were blocked (403). I read the 2018 working paper, not the final journal text; numbers may differ in the published version.
  - reference check: title and year of the plan match the published version; the NBER page names Yukun Liu and Aleh Tsyvinski as the authors.
  - claim: crypto returns (Bitcoin, Ripple, Ethereum) have little exposure to stock, currency and metal factors. They are predicted by two crypto-specific factors: time-series momentum and investor attention (e.g. Google searches). Bitcoin: today's daily return predicts the 1, 3, 5 and 6 day ahead returns; this week's return predicts the 1 to 4 week ahead returns; the top weekly quintile beat the bottom one at 1 to 4 weeks. Ripple: momentum at 1 to 5 days. Ethereum: weaker (1-day, and a negative sign at 5 days). Attention predicts 1 to 2 weeks for Bitcoin.
  - data: CoinDesk prices, Bitcoin 2011-01-01 to 2018-05-31, Ripple from 2013-08-04, Ethereum from 2015-08-07. Results are before trading costs, on daily and weekly closes.
  - what it means for this system: the horizons where they found crypto momentum (days to about 4 weeks) are longer than 30m and 1h, and closest to our 4h cells held for days. That fits our only positive cells being 4h breakouts, while every 30m and 1h breakout cell failed. It is not evidence that our cards work: it is 2011-2018 data, three coins, and no costs.
  - derived hypothesis: 'Hypothesis: 1-week own-trend filter for the 4h breakout (from C02)' in memory/experiments.md.

### donchian_breakout-VEXIT-VRVOL-S4@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-10-04 03:56 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-VRVOL-S4@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-VRVOL-S4 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-01-02
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-VRVOL@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'adx(14) > 20 / adx(14) > 20' adds nothing to donchian_breakout-VEXIT-VRVOL@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-VRVOL-S4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-VRVOL-S4-S4@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-10-05 00:57 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-VRVOL-S4-S4@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-VRVOL-S4-S4 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-01-03
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-VRVOL-S4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'rel_vol > 1.2 / rel_vol > 1.2' adds nothing to donchian_breakout-VEXIT-VRVOL-S4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-VRVOL-S4-S4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-VRVOL-S5@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-10-05 00:57 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-VRVOL-S5@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-VRVOL-S5 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-01-03
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-VRVOL@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'rel_vol > 1.2 / rel_vol > 1.2' adds nothing to donchian_breakout-VEXIT-VRVOL@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-VRVOL-S5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C03] Common Risk Factors in Cryptocurrency (Liu, Tsyvinski, Wu)
- timestamp: 2026-10-06 15:30 UTC · source: https://www.nber.org/papers/w25882 (and the working paper PDF https://www.nber.org/system/files/working_papers/w25882/w25882.pdf) · evidence: RESEARCH_FINDING: NBER working paper w25882 (May 2019); the NBER page lists the published version as The Journal of Finance 77(2), 2022, pages 1133-1177 · confidence: medium · strategy: donchian_breakout-VEXIT-S4 · asset: all coins (paper); research coins (us) · timeframe: weekly (paper) · regime: - · review: 2027-01-04
  - opened (daily review 2026-10-06): the NBER abstract page and the NBER working paper PDF (read as text). On 2026-10-05 every copy was blocked by the network. I read the 2019 working paper, not the final journal text; numbers may differ in the published version.
  - reference check: title, authors (Yukun Liu, Aleh Tsyvinski, Xi Wu), journal and year in the plan match the published version listed by NBER.
  - claim: three factors - the coin market, size and momentum - explain the cross-section of expected coin returns. Each week coins are sorted into five groups by a characteristic and held for the next week. 9 of 25 stock-market style factors give significant long-short returns, among them 1-, 2-, 3- and 4-week momentum (top minus bottom group: 2.7%, 3.3%, 4.1% and 2.5% per week). 8-, 16-, 50- and 100-week momentum are not significant. Momentum works among the larger coins (4.2% per week above median size, significant) and not among the smaller ones (0.6% per week, not significant).
  - data: Coinmarketcap daily closes turned into weekly returns, 2014 to 2018, coins above $1 million market cap (109 coins in 2014, 1,583 in 2018; 1,707 in total). Before trading costs: the paper itself says its size strategy does not account for trading costs.
  - what it means for this system: our signal coins are all large coins, the group where the paper finds momentum. The horizon is 1 to 4 weeks with weekly rebalancing, far slower than our 30m and 1h cells and closest to 4h trades held for days. It is a cross-coin (relative) finding: coins that rose MORE than the others kept doing better. Our cards only look at one coin at a time, except through btc_ret(n). It is not evidence that any of our cards works: 2014-2018 data, thousands of small coins, no costs.
  - derived hypothesis: 'Hypothesis: relative-strength filter for the 4h breakout (from C03)' in memory/experiments.md.

### PB-A-PULLBACK@1.0 - Playbook A: 1H trend + bias, 15m pullback (>= 0.8 ATR, lower volume, higher low intact) into the EMA21/VWAP zone near a level, 5m rejection/engulfing trigger above EMA9 with volume, NY session.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-A-PULLBACK@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-A-PULLBACK v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2027-01-05
  - title / source: Operator's playbook section 5.1 Strategy A: Trend Pullback (docs/playbook/Crypto_Scalping_Playbook.txt)
  - URL: none recorded
  - claim: In a 1H trend with a matching bias, a 15m pullback into the EMA21 / VWAP zone at a marked level that ends with a 5m rejection or engulfing candle resumes the trend.
  - derived hypothesis (tested): PB-A-PULLBACK@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 5m
  - limitations: Few signals (1H trend + bias + NY session + pullback + trigger must all agree); a limit at the 50% level misses the fastest moves; the playbook does not say how long the limit waits (3 candles assumed).
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-A-PULLBACK-CVD@1.0 - Playbook A + the optional CVD confirmation: the trigger candle's delta is positive (long) / negative (short).
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-A-PULLBACK-CVD@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-A-PULLBACK-CVD v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2027-01-05
  - title / source: Operator's playbook section 5.1, with its optional CVD confirmation
  - URL: none recorded
  - claim: Strategy A is better when the trigger candle's order flow agrees (aggressive buyers on a long trigger).
  - derived hypothesis (tested): PB-A-PULLBACK-CVD@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 5m, and beats its control twin PB-A-PULLBACK
  - limitations: CVD in backtests is Binance futures order flow, live it is OKX's; even fewer signals than A.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-B-SWEEP@1.0 - Playbook B: a wick >= 0.1 ATR beyond a marked level, close back inside within 3 x 5m candles, + 1 of 3 confirmations (CVD divergence, absorption, OI drop >= 1%).
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-B-SWEEP@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-B-SWEEP v1.0 · asset: research coins · timeframe: 5m · regime: RANGE, HIGH_VOL_RANGE, TRANSITION · review: 2027-01-05
  - title / source: Operator's playbook section 5.2 Strategy B: Liquidity Sweep Reversal
  - URL: none recorded
  - claim: A sweep of a marked low (high) that closes back inside within 3 candles, confirmed by order flow or an OI flush, reverses toward VWAP and the range middle.
  - derived hypothesis (tested): PB-B-SWEEP@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, TRANSITION on 5m, and beats its control twin PB-B-SWEEP-noCVD
  - limitations: OI is hourly (the 'OI drop during the sweep' is the hour's change); CVD divergence compares with the previous 15m swing on the same UTC day only; trend days run through levels.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-B-SWEEP-noCVD@1.0 - Playbook B with only the OI-drop confirmation.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-B-SWEEP-noCVD@1.0 · evidence: HYPOTHESIS: control twin - a benchmark, not an idea · confidence: untested idea · strategy: PB-B-SWEEP-noCVD v1.0 · asset: research coins · timeframe: 5m · regime: RANGE, HIGH_VOL_RANGE, TRANSITION · review: 2027-01-05
  - title / source: Control twin of PB-B-SWEEP: the OI-drop confirmation only (no CVD)
  - URL: none recorded
  - claim: Control: Strategy B confirmed only by the OI drop. PB-B-SWEEP must beat this for CVD to stay.
  - derived hypothesis (tested): PB-B-SWEEP-noCVD@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, TRANSITION on 5m
  - limitations: A benchmark; hourly OI history starts 2025-09-29, so it has no trades before that.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-C-BREAKOUT@1.0 - Playbook C: 15m compression under a level, strong 5m breakout (no entry), retest of the level zone within 12 candles with a rejection candle and CVD not making a new low.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-C-BREAKOUT@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-C-BREAKOUT v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: Operator's playbook section 5.3 Strategy C: Breakout and Retest
  - URL: none recorded
  - claim: A strong 5m breakout of a level after 15m compression, then a retest of the level zone with a rejection candle, continues by the range height.
  - derived hypothesis (tested): PB-C-BREAKOUT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 5m, and beats its control twin PB-C-BREAKOUT-noCVD
  - limitations: The compression rule as written (8 x 15m candles inside 1.2 x ATR) is rare: about 0.2% of 15m candles on BTC in 2024-2026, so very few signals; the playbook gives no time stop for C (6 candles assumed, its section 7 range is 4-6).
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-C-BREAKOUT-noCVD@1.0 - Playbook C without the CVD condition.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-C-BREAKOUT-noCVD@1.0 · evidence: HYPOTHESIS: control twin - a benchmark, not an idea · confidence: untested idea · strategy: PB-C-BREAKOUT-noCVD v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: Control twin of PB-C-BREAKOUT: without the CVD check on the retest
  - URL: none recorded
  - claim: Control: Strategy C without the CVD check. PB-C-BREAKOUT must beat this for CVD to stay.
  - derived hypothesis (tested): PB-C-BREAKOUT-noCVD@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 5m
  - limitations: A benchmark.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-A-PULLBACK-LDN@1.0 - Exactly PB-A-PULLBACK, but entries in London (07:00-10:00 UTC) as well as NY (13:00-16:00 UTC).
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-A-PULLBACK-LDN@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-A-PULLBACK-LDN v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2027-01-05
  - title / source: Operator's playbook section 5.1 Strategy A, with one change the operator asked to test: the London session too
  - URL: none recorded
  - claim: Strategy A works in the London session (07:00-10:00 UTC) as well as in New York, so it gives more trades without losing its edge.
  - derived hypothesis (tested): PB-A-PULLBACK-LDN@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 5m
  - limitations: Still few signals (the 1H trend, bias, pullback and trigger must all agree); London opens can be stop hunts before the real move.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-B-SWEEP-15M@1.0 - Exactly PB-B-SWEEP, computed on 15m candles: the sweep, the close back inside within 3 x 15m candles, the confirmation.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-B-SWEEP-15M@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-B-SWEEP-15M v1.0 · asset: research coins · timeframe: 15m · regime: RANGE, HIGH_VOL_RANGE, TRANSITION · review: 2027-01-05
  - title / source: Operator's playbook section 5.2 Strategy B, with one change the operator asked to test: 15m trigger candles
  - URL: none recorded
  - claim: Strategy B on 15m candles has wider stops, so the fees are a smaller part of each trade, and keeps its edge.
  - derived hypothesis (tested): PB-B-SWEEP-15M@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, TRANSITION on 15m
  - limitations: Slower: a 15m candle must close back inside, so the entry is later and further from the wick; fewer sweeps than on 5m.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-B-SWEEP-LIMIT@1.0 - Exactly PB-B-SWEEP, but the entry is a limit order at the signal close (maker fee, waits 2 candles) and no trade when the round-trip costs exceed 0.25R.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-B-SWEEP-LIMIT@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-B-SWEEP-LIMIT v1.0 · asset: research coins · timeframe: 5m · regime: RANGE, HIGH_VOL_RANGE, TRANSITION · review: 2027-01-05
  - title / source: Operator's playbook section 5.2 Strategy B, with the fee fix (step 3d)
  - URL: none recorded
  - claim: Strategy B loses mostly to fees (median cost 0.84R on BTC 5m); a limit entry and skipping trades whose stop is too close for the fees leave the trades that can pay.
  - derived hypothesis (tested): PB-B-SWEEP-LIMIT@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, TRANSITION on 5m
  - limitations: Misses the sweeps that leave at once (the limit is not filled); on BTC 5m most stops are too close for the 0.25R fee cap, so few trades.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-C-BREAKOUT-W20@1.0 - Exactly PB-C-BREAKOUT, but the 15m compression box may be up to 2.0 x ATR(15m) wide.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-C-BREAKOUT-W20@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-C-BREAKOUT-W20 v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: Operator's playbook section 5.3 Strategy C, with one change the operator asked to test: the compression box 2.0 x ATR
  - URL: none recorded
  - claim: A looser compression (the last 8 x 15m candles inside 2.0 x ATR instead of 1.2) still stores the energy for the breakout and gives Strategy C trades.
  - derived hypothesis (tested): PB-C-BREAKOUT-W20@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 5m
  - limitations: The box is not the only filter: a strong breakout right out of the box, the volume spike and the retest rejection are all rare (BTC 2026: about 1 setup in 7 months); a wider box is a weaker compression.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-A-GRADED@1.0 - Graded A: must-haves + at least 2 of 5 bonus points (pullback depth, lower pullback volume, trigger volume, CVD, NY session); 2 points = half size, 3+ = full size. London or NY.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-A-GRADED@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-A-GRADED v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2027-01-05
  - title / source: Operator's playbook section 5.1 Strategy A as a graded setup (step 3d, operator 2026-10-06)
  - URL: none recorded
  - claim: Strategy A's must-haves (1H trend and bias, the pullback into the EMA21 / VWAP zone at a level, the higher low intact, the trigger candle) carry the edge; the other conditions only make it stronger, so a setup with most of them is still worth a (smaller) trade.
  - derived hypothesis (tested): PB-A-GRADED@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 5m
  - limitations: The grading thresholds (2 and 3 points) are a choice, not measured; the must-haves still need a 1H trend, so no trades in ranges.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-A-APLUS@1.0 - Graded A with 3+ of 5 bonus points only (full size).
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-A-APLUS@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-A-APLUS v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2027-01-05
  - title / source: PB-A-GRADED, only its full-size (A+) setups
  - URL: none recorded
  - claim: Measures the A+ setups alone: if PB-A-GRADED does no better than this, its grade B trades add nothing.
  - derived hypothesis (tested): PB-A-APLUS@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 5m
  - limitations: Fewer trades than PB-A-GRADED.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-B-GRADED@1.0 - Graded B on 5m and 15m triggers: must-haves + at least 2 of 5 bonus points (OI drop, CVD divergence, absorption, Asia / London / NY session, a major level); 2 points = half size.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-B-GRADED@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-B-GRADED v1.0 · asset: research coins · timeframe: 5m, 15m · regime: RANGE, HIGH_VOL_RANGE, TRANSITION · review: 2027-01-05
  - title / source: Operator's playbook section 5.2 Strategy B as a graded setup (step 3d, operator 2026-10-06)
  - URL: none recorded
  - claim: The sweep of a marked level and the close back inside, in a regime the playbook allows, carry the edge; the confirmations make it stronger, so a sweep with 2 of them is still worth a half-size trade.
  - derived hypothesis (tested): PB-B-GRADED@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, TRANSITION on 5m, 15m
  - limitations: Many more sweeps than PB-B-SWEEP, so more noise; the grading thresholds are a choice; the outer time limit is 48 candles on both timeframes (4 hours on 5m, 12 hours on 15m).
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-B-APLUS@1.0 - Graded B with 3+ of 5 bonus points only.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-B-APLUS@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-B-APLUS v1.0 · asset: research coins · timeframe: 5m, 15m · regime: RANGE, HIGH_VOL_RANGE, TRANSITION · review: 2027-01-05
  - title / source: PB-B-GRADED, only its full-size (A+) setups
  - URL: none recorded
  - claim: Measures the A+ sweeps alone: if PB-B-GRADED does no better than this, its grade B trades add nothing.
  - derived hypothesis (tested): PB-B-APLUS@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, TRANSITION on 5m, 15m
  - limitations: Fewer trades than PB-B-GRADED.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-C-GRADED@1.0 - Graded C: must-haves (box within 2.0 x ATR under a level, strong breakout candle, not against a 1H trend, retest rejection) + at least 2 of 5 bonus points (tight compression, volume spike, CVD holding, London / NY, the playbook's regime rule).
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-C-GRADED@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-C-GRADED v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: Operator's playbook section 5.3 Strategy C as a graded setup (step 3d, operator 2026-10-06)
  - URL: none recorded
  - claim: A strong breakout of a level out of a quiet box and a held retest carry the edge; the playbook's tight compression, the volume spike, the CVD, the session and its regime rule make it stronger.
  - derived hypothesis (tested): PB-C-GRADED@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 5m
  - limitations: Still rare: strong breakouts right out of a quiet box with a clean retest (BTC 2026: about 1 a month); the grading thresholds are a choice.
  - test results: `memory/strategy_registry.csv` / report section 3

### PB-C-APLUS@1.0 - Graded C with 3+ of 5 bonus points only.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card PB-C-APLUS@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: PB-C-APLUS v1.0 · asset: research coins · timeframe: 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: PB-C-GRADED, only its full-size (A+) setups
  - URL: none recorded
  - claim: Measures the A+ breakouts alone: if PB-C-GRADED does no better than this, its grade B trades add nothing.
  - derived hypothesis (tested): PB-C-APLUS@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 5m
  - limitations: Very few trades.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-PULLBACK@1.0 - Inside the 4H Donchian trend window: price dips to the EMA20 and closes back above it with a bullish candle (shorts mirrored); limit entry 0.25 ATR below the close.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card TRD-H4-PULLBACK@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: TRD-H4-PULLBACK v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: Roadmap step 5: the 4H Donchian trend (the library's measured edge) with a faster pullback entry
  - URL: none recorded
  - claim: While the 4H Donchian breakout trade is open, a pullback to the EMA20 on a faster timeframe that closes back in the trend direction is a better-priced entry into the same trend.
  - derived hypothesis (tested): TRD-H4-PULLBACK@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m, and beats its control twin TRD-H4-PULLBACK-noT4
  - limitations: Only trades while a 4H breakout is active (a few windows a month per coin); on 5m most stops are too close for the fee cap; the limit misses pullbacks that turn at once.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-PULLBACK-noT4@1.0 - TRD-H4-PULLBACK without the 4H Donchian trend window (and without its exit).
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card TRD-H4-PULLBACK-noT4@1.0 · evidence: HYPOTHESIS: control twin - a benchmark, not an idea · confidence: untested idea · strategy: TRD-H4-PULLBACK-noT4 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: Control twin of TRD-H4-PULLBACK: the same entry without the 4H trend window
  - URL: none recorded
  - claim: Control: the pullback entry alone. TRD-H4-PULLBACK must beat it for the 4H window to count.
  - derived hypothesis (tested): TRD-H4-PULLBACK-noT4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: A benchmark.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card TRD-H4-BREAKOUT@1.0 · evidence: HYPOTHESIS: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: Roadmap step 5: the 4H Donchian trend (the library's measured edge) with a faster breakout entry
  - URL: none recorded
  - claim: While the 4H Donchian breakout trade is open, a new 20-candle high on a faster timeframe with volume is the trend's next leg starting.
  - derived hypothesis (tested): TRD-H4-BREAKOUT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m, and beats its control twin TRD-H4-BREAKOUT-noT4
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-noT4@1.0 - TRD-H4-BREAKOUT without the 4H Donchian trend window (and without its exit).
- timestamp: 2026-10-07 00:58 UTC · source: strategies.yaml card TRD-H4-BREAKOUT-noT4@1.0 · evidence: HYPOTHESIS: control twin - a benchmark, not an idea · confidence: untested idea · strategy: TRD-H4-BREAKOUT-noT4 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-05
  - title / source: Control twin of TRD-H4-BREAKOUT: the same entry without the 4H trend window
  - URL: none recorded
  - claim: Control: the faster breakout alone. TRD-H4-BREAKOUT must beat it for the 4H window to count.
  - derived hypothesis (tested): TRD-H4-BREAKOUT-noT4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: A benchmark.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-S4@1.1 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-10-07 00:58 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4@1.1 · evidence: RESEARCH_FINDING: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4 v1.1 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-01-05
  - title / source: Claude daily review 2026-10-06: [C03] Liu, Tsyvinski, Wu - Common Risk Factors in Cryptocurrency (NBER w25882)
  - URL: https://www.nber.org/papers/w25882
  - claim: One change to donchian_breakout-VEXIT-S4@1.0: longs only when the coin rose more than BTC over the last 126 candles (21 days on 4h), shorts only when it rose less. Coins that beat the market over 1 to 4 weeks kept beating it in the paper, among large coins; the filter should drop breakouts that go against relative strength.
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4@1.1 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C04] The Deflated Sharpe Ratio (Bailey, Lopez de Prado 2014)
- timestamp: 2026-10-07 15:30 UTC · source: https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf · evidence: RESEARCH_FINDING: paper (version of 2014-07-31, marked "Journal of Portfolio Management, Forthcoming, 2014"; SSRN abstract 2460551) · confidence: medium · strategy: all (the trials counter) · asset: - · timeframe: - · regime: - · review: 2027-01-05
  - opened (daily review 2026-10-07): the PDF on David H. Bailey's own site (read as text). The SSRN page (403) and the journal page (429, too many requests) did not open. I read the author's 2014-07-31 version, not the printed journal text.
  - reference check: title, authors (David H. Bailey, Marcos Lopez de Prado), journal and year in the plan match the PDF's title page.
  - claim: when many strategies are backtested and the best is picked, its Sharpe ratio is inflated: the expected maximum Sharpe ratio grows with the number of trials even when the true Sharpe ratio is zero. The Deflated Sharpe Ratio raises the rejection bar using five inputs: the number of INDEPENDENT trials N, the variance of the trials' Sharpe ratios, the sample length, and the skewness and kurtosis of the returns. Appendix 3: when M trials are correlated, use an implied number of independent trials between 1 (all identical) and M (all unrelated), from the average correlation between trials. The paper names Bonferroni as the classic family-wise method and builds its own correction in the spirit of the false discovery rate.
  - what it means for this system: our trials counter (engine/trials.py) is a Bonferroni bar on the t-statistic that counts EVERY strategy version x timeframe as one trial (210 tests, bar t >= 3.49 today). Two differences to the paper: (1) we count dependent trials as independent: the retired VRVOL copies took exactly the same trades as donchian_breakout-VEXIT-S4 and still count, so our bar is stricter than the paper's would be (the engine's own docstring says so); (2) we ignore skewness and kurtosis. Breakout cells with a few big winners have positive skew, which the paper treats more kindly; mean-reversion cells with rare large losses have negative skew, which it punishes. So our bar is probably too strict for clones and too loose for negatively skewed strategies. This is my reading, not a measurement.
  - derived hypothesis: 'Hypothesis: count identical trials once in the trials counter (from C04)' in memory/experiments.md.

### [C05] ... and the Cross-Section of Expected Returns (Harvey, Liu, Zhu 2016)
- timestamp: 2026-10-08 15:30 UTC · source: https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF (also opened: https://www.nber.org/papers/w20592, working paper of October 2014) · evidence: RESEARCH_FINDING: The Review of Financial Studies, volume 29, number 1, 2016 (the published text, from Campbell Harvey's Duke page) · confidence: medium · strategy: all (the trials counter) · asset: - · timeframe: - · regime: - · review: 2027-01-06
  - opened (daily review 2026-10-08): the published article PDF on the first author's Duke page, and the NBER working-paper page and PDF. The Oxford journal page was blocked (403).
  - reference check: title, authors (Campbell R. Harvey, Yan Liu, Heqing Zhu), journal (Review of Financial Studies) and year (volume 29, 2016) in the plan match the PDF.
  - claim: the authors catalogue 316 published factors that claim to explain stock returns. With so many tests, the usual t-statistic of 2.0 is far too low; they argue that most claimed findings in financial economics are likely false. They compare three multiple-testing corrections: Bonferroni and Holm (control the chance of even ONE false discovery) and BHY (controls the false discovery RATE, the share of discoveries that are false). The Bonferroni bar starts at 1.96 and rises to 3.78 by 2012 and 4.00 by 2032 as the count of tests grows; the BHY bar levels off at 3.39 (1% level) or 2.78 (5% level). Their summary: a new factor needs a t-statistic above about 3.0. They also stress that the true number of tests is larger than the published number, because failed tries are not reported, so any count is a lower bound.
  - what it means for this system: our trials counter (engine/trials.py) uses Bonferroni, the strictest of the three: it rises without limit as the lab grows (210 tests, bar t >= 3.49 today). The paper's FDR alternative would stay near 2.8 to 3.4. Our counter does log every test, including failed ones, which avoids the hidden-test problem the paper warns about. Our best cell (donchian_breakout-VEXIT-S4@1.0 4h, t 4.799) clears every bar in the paper; what blocks it is the drawdown gate, not the trials bar. This is my reading, not a measurement.
  - derived hypothesis: none new; it adds evidence to 'Hypothesis: count identical trials once in the trials counter (from C04)' in memory/experiments.md - both papers say the current bar is strict, and the paper's own advice (count every test, including failures) is already followed.

### [C06] Trading and Arbitrage in Cryptocurrency Markets (Makarov, Schoar 2020)
- timestamp: 2026-10-09 15:30 UTC · source: https://researchonline.lse.ac.uk/id/eprint/100409/1/Cryptocurrency_Markets_JFE_final_v4.pdf (record page https://researchonline.lse.ac.uk/id/eprint/100409) · evidence: RESEARCH_FINDING: Journal of Financial Economics 135(2), 2020, pages 293-319 (the authors' accepted version, dated 2019-03-19) · confidence: medium · strategy: - (data sources) · asset: BTC (paper) · timeframe: tick data, daily (paper) · regime: - · review: 2027-01-07
  - opened (daily review 2026-10-09): the accepted manuscript on LSE Research Online. The plan's NBER guess did not match (w24567 is another paper); a web search pointed to the LSE copy. The accepted version may differ from the printed text.
  - reference check: title, authors (Igor Makarov, Antoinette Schoar), journal, volume and year in the plan match the PDF's cover page.
  - claim: bitcoin prices on different exchanges can differ a lot, and these gaps last. They are much larger across countries than within one country: from December 2017 to early February 2018 Korean prices averaged more than 15% above US prices (40% on some days, the "Kimchi premium"), Japan about 10%, Europe about 3%; inside one country the gaps typically stay below 1% on average. The gaps open up when bitcoin rises fast, and capital controls stop arbitrage capital from closing them. Signed volume (buys minus sells) split into a common part and an exchange-specific part: the common part explains 80% of bitcoin returns, and the exchange-specific part helps explain the gaps. Data: tick data from 34 exchanges in 19 countries (Kaiko), mainly January 2017 to February 2018.
  - what it means for this system: our candles come from one large exchange at a time (Binance, OKX as a fallback). Two large, liquid exchanges should usually be within about 1% of each other, but the paper shows that gaps grow exactly in fast markets. A switch from Binance to OKX in the middle of a candle series could then put a small artificial jump into the data, or move a stop or breakout level by a fraction of a percent. The paper's signed-volume result is contemporaneous (volume and price move together in the same period); it is not evidence that our taker_ratio block predicts the next move. This is my reading, not a measurement.
  - derived hypothesis: 'Hypothesis: mark candle-source switches in the backtest data (from C06)' in memory/experiments.md.

### P01-BREAKOUT-V1@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 1, Breakout (Donchian + volume + ADX) - version V1
  - URL: none recorded
  - claim: When 4H and 1H trend the same way, a close outside the 20-candle range with strong volume and a trending ADX starts a move worth following.
  - derived hypothesis (tested): P01-BREAKOUT-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V2@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 1, Breakout (Donchian + volume + ADX) - version V2
  - URL: none recorded
  - claim: When 4H and 1H trend the same way, a close outside the 20-candle range with strong volume and a trending ADX starts a move worth following.
  - derived hypothesis (tested): P01-BREAKOUT-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V3@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V3 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 1, Breakout (Donchian + volume + ADX) - version V3
  - URL: none recorded
  - claim: When 4H and 1H trend the same way, a close outside the 20-candle range with strong volume and a trending ADX starts a move worth following.
  - derived hypothesis (tested): P01-BREAKOUT-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V4@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 1, Breakout (Donchian + volume + ADX) - version V4
  - URL: none recorded
  - claim: When 4H and 1H trend the same way, a close outside the 20-candle range with strong volume and a trending ADX starts a move worth following.
  - derived hypothesis (tested): P01-BREAKOUT-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V1@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 2, EMA trend pullback (EMA20/50 + RSI + VWAP) - version V1
  - URL: none recorded
  - claim: A pullback to the 20 EMA inside a 4H + 1H trend, with momentum reset but not broken and buyers since the last swing low still in profit, continues the trend.
  - derived hypothesis (tested): P02-EMA-PULLBACK-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V2@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 2, EMA trend pullback (EMA20/50 + RSI + VWAP) - version V2
  - URL: none recorded
  - claim: A pullback to the 20 EMA inside a 4H + 1H trend, with momentum reset but not broken and buyers since the last swing low still in profit, continues the trend.
  - derived hypothesis (tested): P02-EMA-PULLBACK-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V3@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V3 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 2, EMA trend pullback (EMA20/50 + RSI + VWAP) - version V3
  - URL: none recorded
  - claim: A pullback to the 20 EMA inside a 4H + 1H trend, with momentum reset but not broken and buyers since the last swing low still in profit, continues the trend.
  - derived hypothesis (tested): P02-EMA-PULLBACK-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V4@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 2, EMA trend pullback (EMA20/50 + RSI + VWAP) - version V4
  - URL: none recorded
  - claim: A pullback to the 20 EMA inside a 4H + 1H trend, with momentum reset but not broken and buyers since the last swing low still in profit, continues the trend.
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V5@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V5@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V5 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 1, Breakout (Donchian + volume + ADX) - version V5
  - URL: none recorded
  - claim: When 4H and 1H trend the same way, a close outside the 20-candle range with strong volume and a trending ADX starts a move worth following.
  - derived hypothesis (tested): P01-BREAKOUT-V5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V5@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-10 00:59 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V5@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V5 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-08
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 2, EMA trend pullback (EMA20/50 + RSI + VWAP) - version V5
  - URL: none recorded
  - claim: A pullback to the 20 EMA inside a 4H + 1H trend, with momentum reset but not broken and buyers since the last swing low still in profit, continues the trend.
  - derived hypothesis (tested): P02-EMA-PULLBACK-V5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C07] Market Liquidity and Funding Liquidity (Brunnermeier, Pedersen 2009)
- timestamp: 2026-10-10 15:30 UTC · source: https://www.princeton.edu/~markus/research/papers/liquidity.pdf (also opened: https://www.nber.org/papers/w12939) · evidence: RESEARCH_FINDING: Review of Financial Studies 22(6), 2009, pages 2201-2238 (per the NBER page); the PDF is the "RFS Advance Access published December 10, 2008" version · confidence: medium · strategy: none yet · asset: - · timeframe: - · regime: - · review: 2027-01-08
  - opened (daily review 2026-10-10): the PDF on Markus Brunnermeier's Princeton page and the NBER working-paper page. The plan's Lasse Pedersen NYU link guess gave 404.
  - reference check: title, authors (Markus K. Brunnermeier, Lasse Heje Pedersen), journal (Review of Financial Studies) and year (2009) in the plan match.
  - claim: a theory model. Traders who provide liquidity need funding (their own capital plus margin). When markets get illiquid and volatile, margins rise, which forces traders to sell, which makes markets more illiquid - a "margin spiral". Traders who hold large positions lose money on them, must sell more, and push prices down further - a "loss spiral". The two spirals reinforce each other. The model explains why liquidity can suddenly dry up, why it dries up in many assets at once, why it is linked to volatility, and why it moves with the market.
  - what it means for this system: it is the mechanism behind the 'Liquidation cascades' record in memory/market_mechanics.md (written there as a CLAIM). Crypto futures make it visible: exchanges liquidate positions automatically and open interest shows when positions are closed. It fits the 2026-10-08 sell-off, where ten coins fell at the same hours and open interest dropped sharply on 2026-10-09. It is a model, not a measured trading edge; the paper itself offers testable predictions, not a strategy.
  - derived hypothesis: 'Hypothesis: rebound after a forced-selling day (from C07)' in memory/experiments.md.

### P02-EMA-PULLBACK-V4-S6@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S6@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S6 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'rsi(close,14) < 65 / rsi(close,14) > 100 - 65' adds nothing to P02-EMA-PULLBACK-V4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S6@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V1@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 3, Fibonacci pullback (50-61.8% of the last swing) - version V1
  - URL: none recorded
  - claim: Inside a 4H + 1H trend, a retracement that holds the 61.8% level of the last swing leg is a pullback, not a reversal: the leg resumes.
  - derived hypothesis (tested): P03-FIB-PULLBACK-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V2@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 3, Fibonacci pullback (50-61.8% of the last swing) - version V2
  - URL: none recorded
  - claim: Inside a 4H + 1H trend, a retracement that holds the 61.8% level of the last swing leg is a pullback, not a reversal: the leg resumes.
  - derived hypothesis (tested): P03-FIB-PULLBACK-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V3@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V3 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 3, Fibonacci pullback (50-61.8% of the last swing) - version V3
  - URL: none recorded
  - claim: Inside a 4H + 1H trend, a retracement that holds the 61.8% level of the last swing leg is a pullback, not a reversal: the leg resumes.
  - derived hypothesis (tested): P03-FIB-PULLBACK-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V4@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 3, Fibonacci pullback (50-61.8% of the last swing) - version V4
  - URL: none recorded
  - claim: Inside a 4H + 1H trend, a retracement that holds the 61.8% level of the last swing leg is a pullback, not a reversal: the leg resumes.
  - derived hypothesis (tested): P03-FIB-PULLBACK-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### P04-MACD-SUPERTREND-V1@1.0 - Supertrend(10,3) is up and the MACD line crosses above its signal line while above zero (shorts mirrored); exit when the Supertrend flips.
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P04-MACD-SUPERTREND-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P04-MACD-SUPERTREND-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 4, Trend momentum (MACD + Supertrend) - version V1
  - URL: none recorded
  - claim: A fresh MACD momentum push in the direction of the Supertrend and of the 4H + 1H trend starts the next leg of the trend.
  - derived hypothesis (tested): P04-MACD-SUPERTREND-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Lagging indicators: entries come after part of the move; many whipsaws when the trend is flat.
  - test results: `memory/strategy_registry.csv` / report section 3

### P04-MACD-SUPERTREND-V2@1.0 - Supertrend(10,3) is up and the MACD line crosses above its signal line while above zero (shorts mirrored); exit when the Supertrend flips.
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P04-MACD-SUPERTREND-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P04-MACD-SUPERTREND-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 4, Trend momentum (MACD + Supertrend) - version V2
  - URL: none recorded
  - claim: A fresh MACD momentum push in the direction of the Supertrend and of the 4H + 1H trend starts the next leg of the trend.
  - derived hypothesis (tested): P04-MACD-SUPERTREND-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Lagging indicators: entries come after part of the move; many whipsaws when the trend is flat.
  - test results: `memory/strategy_registry.csv` / report section 3

### P04-MACD-SUPERTREND-V3@1.0 - Supertrend(10,3) is up and the MACD line crosses above its signal line while above zero (shorts mirrored); exit when the Supertrend flips.
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P04-MACD-SUPERTREND-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P04-MACD-SUPERTREND-V3 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 4, Trend momentum (MACD + Supertrend) - version V3
  - URL: none recorded
  - claim: A fresh MACD momentum push in the direction of the Supertrend and of the 4H + 1H trend starts the next leg of the trend.
  - derived hypothesis (tested): P04-MACD-SUPERTREND-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Lagging indicators: entries come after part of the move; many whipsaws when the trend is flat.
  - test results: `memory/strategy_registry.csv` / report section 3

### P04-MACD-SUPERTREND-V4@1.0 - Supertrend(10,3) is up and the MACD line crosses above its signal line while above zero (shorts mirrored); exit when the Supertrend flips.
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P04-MACD-SUPERTREND-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P04-MACD-SUPERTREND-V4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 4, Trend momentum (MACD + Supertrend) - version V4
  - URL: none recorded
  - claim: A fresh MACD momentum push in the direction of the Supertrend and of the 4H + 1H trend starts the next leg of the trend.
  - derived hypothesis (tested): P04-MACD-SUPERTREND-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Lagging indicators: entries come after part of the move; many whipsaws when the trend is flat.
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V5@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V5@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V5 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 3, Fibonacci pullback (50-61.8% of the last swing) - version V5
  - URL: none recorded
  - claim: Inside a 4H + 1H trend, a retracement that holds the 61.8% level of the last swing leg is a pullback, not a reversal: the leg resumes.
  - derived hypothesis (tested): P03-FIB-PULLBACK-V5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### P04-MACD-SUPERTREND-V5@1.0 - Supertrend(10,3) is up and the MACD line crosses above its signal line while above zero (shorts mirrored); exit when the Supertrend flips.
- timestamp: 2026-10-11 00:58 UTC · source: strategies_lab.yaml card P04-MACD-SUPERTREND-V5@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P04-MACD-SUPERTREND-V5 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-09
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 4, Trend momentum (MACD + Supertrend) - version V5
  - URL: none recorded
  - claim: A fresh MACD momentum push in the direction of the Supertrend and of the 4H + 1H trend starts the next leg of the trend.
  - derived hypothesis (tested): P04-MACD-SUPERTREND-V5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Lagging indicators: entries come after part of the move; many whipsaws when the trend is flat.
  - test results: `memory/strategy_registry.csv` / report section 3

### Bitcoin intraday time series momentum (Shen, Urquhart, Wang 2022)
- timestamp: 2026-10-11 04:00 UTC · source: https://research.birmingham.ac.uk/en/publications/bitcoin-intraday-time-series-momentum/ · evidence: RESEARCH_FINDING: peer-reviewed, Financial Review 57(2), 2022, pages 319-344 (doi 10.1111/fire.12290); only the abstract page was opened, the full text is paywalled · confidence: medium · strategy: none yet · asset: BTC · timeframe: 30m, 1h · regime: - · review: 2027-01-09
  - title / date: "Bitcoin intraday time series momentum", Dehua Shen, Andrew Urquhart, Pengfei Wang; online 2021-10-26, printed May 2022.
  - claim: bitcoin has no opening or closing bell, so the authors use trading volume to mark the "trading day". The first half-hour return positively predicts the last half-hour return. Predictability is strongest when the first session has the highest volume or volatility. Strongest in market downturns. They link it to liquidity provision, not to late-informed traders.
  - evidence class: RESEARCH_FINDING (abstract only; I did not see the sample period, the costs or the size of the effect).
  - derived hypothesis: 'Hypothesis: intraday momentum after a high-volume session (from Shen, Urquhart, Wang)' in memory/experiments.md.
  - limitations: half-hour horizons on 30m candles means very tight stops, so costs in R are large (the fees_slippage tag is already systematic on 15m and 30m); the gains may be before costs; one coin; a "volume-defined day" is not a fixed clock time, so the rule needs care to avoid looking ahead.

### The price impact of order book events (Cont, Kukanov, Stoikov 2014)
- timestamp: 2026-10-11 04:00 UTC · source: https://arxiv.org/abs/1011.6402 · evidence: RESEARCH_FINDING: peer-reviewed, Journal of Financial Econometrics 12(1), 2014, pages 47-88; NYSE TAQ data for 50 US stocks · confidence: medium · strategy: S5-SWEEP-MSS-FVG, S6-OB-FVG · asset: all · timeframe: intraday · regime: - · review: 2027-01-09
  - claim: over short time intervals, price changes are mainly driven by order flow imbalance (supply vs demand at the best bid and ask). The relation is linear, with a slope inversely proportional to market depth, and stable across time scales and stocks. The relation between price change and traded volume is noisier.
  - evidence class: RESEARCH_FINDING (stocks, not crypto).
  - what it means for SMC: a fair value gap (FVG) is the candle trace of one-sided order flow. This paper explains why price moved WHILE the imbalance happened (thin depth = big move). It says nothing about price coming BACK later to "fill" the gap - the core FVG claim.
  - derived hypothesis: none new; the engine already tests FVG cards against control twins (see memory/smc_research.md).
  - limitations: US stocks, short intervals; crypto depth and fees differ.

### Day Trading for a Living? (Chague, De-Losso, Giovannetti 2019/2020)
- timestamp: 2026-10-11 04:00 UTC · source: https://econpapers.repec.org/RePEc:fgv:eesptd:525 · evidence: RESEARCH_FINDING: working paper (FGV EESP Textos para discussao 525, 2020-02), full population of Brazilian equity-futures day traders · confidence: high for its market; medium for crypto · strategy: all · asset: - · timeframe: intraday · regime: - · review: 2027-01-09
  - claim: all individuals who began day trading Brazilian equity futures in 2013-2015 and kept at it for at least 300 days: 97% lost money, only 0.4% earned more than a bank teller (US$54 per day), the top individual earned US$310 per day with a standard deviation of US$2,560. No evidence of learning by day trading.
  - evidence class: RESEARCH_FINDING. The SSRN page (abstract_id 3423101) gave 403; I read the abstract on EconPapers.
  - derived rule (testable): see '## How traders lose money' in reports/claude/weekly/2026-10-11.md - trading more often on lower timeframes is where our own cells lose most; the test is a cap on trades per coin per day plus the existing cost-viability gate.
  - limitations: one country, one futures market; the abstract does not give costs; crypto retail may differ.

### Reconciling Open Interest with Traded Volume in Perpetual Swaps (Giagkiozis, Said 2023)
- timestamp: 2026-10-11 04:00 UTC · source: https://arxiv.org/abs/2310.14973 · evidence: RESEARCH_FINDING: preprint, tick-by-tick data from seven of the most liquid crypto derivatives exchanges, two periods in 2023 · confidence: medium · strategy: none yet (any future market_structure card with oi or oi_chg) · asset: BTC · timeframe: - · regime: - · review: 2027-01-09
  - claim: open interest = the total number of outstanding contracts at a point in time. Open interest in bitcoin perpetual swaps is systematically misquoted by some of the largest derivatives exchanges; some report wholly implausible numbers, others seem to delay messages of forced trades (liquidations).
  - evidence class: RESEARCH_FINDING (preprint; the abstract does not name the exchanges).
  - what it means for this system: an open-interest change is only as good as the exchange's report. The fact sheet of 2026-10-11 shows OI -56.8% (BTC), -68.7% (ETH) and -59.5% (SOL) in 24h on a "quiet" volatility day - that looks more like a data or reporting step than a market event. Any oi_chg card needs a data check first.
  - limitations: 2023 data; exchanges may have changed how they report.

### [R8] Microsoft Qlib - re-check at release v0.9.8 (how one experiment is recorded)
- timestamp: 2026-10-11 04:00 UTC · source: https://github.com/microsoft/qlib (release v0.9.8, commit 54355232463878d2eebb91fe0ee5fa7fa1f5976c) · evidence: FACT: read in the project's README.md and qlib/workflow/recorder.py at that commit (via raw.githubusercontent.com; the github.com page itself gave 403) · confidence: high for what the code does; its results were not checked · strategy: - · asset: - · timeframe: - · regime: - · review: 2027-01-09
  - opened: README.md and qlib/workflow/recorder.py at commit 54355232463878d2eebb91fe0ee5fa7fa1f5976c (git ls-remote: HEAD = tag v0.9.8).
  - what it does (new since the 2026-09-25 record): when a run starts, the MLflow recorder logs the exact command line, the relevant environment variables, and the uncommitted code changes (git diff, git status, git diff --cached) next to the run, because "Mlflow only log the commit id ... usually, user will have a lot of uncommitted changes". Every run carries a status (SCHEDULED, RUNNING, FINISHED, FAILED). Loading saved objects now needs an explicit trusted flag (unrestricted pickle loading is off by default). The README warns that config-driven workflows changed (per-component 'trusted: true' for local imports).
  - what we take (idea only): a test result should name the engine version that produced it. Our memory/strategy_registry.csv records fingerprint, history_from and trades, but no engine commit and no data-window end. That is why the daily review of 2026-10-10 could not explain why many cells' trade counts fell in one day (4h breakout 1301 -> 871 trades).
  - what we deliberately do NOT take: forecasting models, mlflow as a dependency, the Alpha158 features, any code (none was copied).
  - licence: MIT.
  - hypothesis: 'Hypothesis: record the engine commit and data window with every test (from R8)' in memory/experiments.md.

### [C08] A Century of Evidence on Trend-Following Investing (Hurst, Ooi, Pedersen 2017)
- timestamp: 2026-10-11 15:30 UTC · source: https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf (article page https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing) · evidence: RESEARCH_FINDING: The Journal of Portfolio Management, volume 44, number 1, Fall 2017 (the article PDF hosted by AQR, the authors' firm) · confidence: medium · strategy: donchian_breakout, donchian_breakout-VEXIT, donchian_breakout-VEXIT-S4, trend_pullback, supertrend_flip · asset: 67 futures and forward markets (paper) · timeframe: monthly (paper) · regime: - · review: 2027-01-09
  - opened (daily review 2026-10-11): the AQR article page and the journal PDF on AQR's site. The Lasse Pedersen NYU link guess gave 404.
  - reference check: title, authors (Brian Hurst, Yao Hua Ooi, Lasse Heje Pedersen), journal and year in the plan match; the PDF cover says Volume 44, Number 1, Fall 2017.
  - claim: a time-series momentum strategy (long markets that went up, short markets that went down, using 1-, 3- and 12-month trends) in 67 markets across commodities, equity indices, bonds and currencies, rebuilt back to 1880, was positive in every decade to 2016 after simulated transaction costs and a 2-and-20 fee. Each of the three horizons was positive in every decade on its own. Returns follow a "smile": best in extreme up or down years, including most deep bear markets. Its own stress periods are sharp reversals across many markets and long periods without clear trends; its drawdowns reached about 25% and lasted a long time. The authors note the paper is written by managers of trend-following funds (AQR).
  - what it means for this system: it is the strongest long-run evidence for the idea family behind our only passing cells (the 4h breakouts). It also says what to expect: trend following loses in trendless, choppy markets - our playbook shows the same (breakout and trend families lose in RANGE and TRANSITION, and the market weather has said "Choppy - stay out" for four days). The paper's horizons are 1 to 12 months on monthly data; our 4h trades last days, so this is support for the family, not proof for our cards. Conflict of interest: the authors run trend-following funds.
  - derived hypothesis: 'Hypothesis: judge paper trend signals by market weather (from C08)' in memory/experiments.md.

### TRD-H4-BREAKOUT-S3@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S3@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S3 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-10
  - title / source: engine rule-significance test: TRD-H4-BREAKOUT@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'volume > vol_sma(20) * 1.5 / volume > vol_sma(20) * 1.5' adds nothing to TRD-H4-BREAKOUT@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V4-S6-S6@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S6-S6@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S6-S6 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-10
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4-S6@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > avwap_swing_low / close < avwap_swing_high' adds nothing to P02-EMA-PULLBACK-V4-S6@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S6-S6@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V4-S6-FHTF@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S6-FHTF@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S6-FHTF v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-10
  - title / source: engine failure lab: a repair of P02-EMA-PULLBACK-V4-S6@1.0 for its loss tag regime_mismatch
  - URL: none recorded
  - claim: P02-EMA-PULLBACK-V4-S6@1.0 loses on regime_mismatch (-0.09R a trade with it, +0.72R without). One change - only when the higher timeframe trends the same way (htf_up / htf_down) - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S6-FHTF@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P05-RANGE-REVERSAL-V1@1.0 - In a range, the previous candle closed outside the Bollinger band with RSI extreme, and this candle closes back inside; exit at the middle band.
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P05-RANGE-REVERSAL-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P05-RANGE-REVERSAL-V1 v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-01-10
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 5, Range reversal (RSI + Bollinger) - version V1
  - URL: none recorded
  - claim: In a range, a close back inside the Bollinger band after an RSI extreme is the over-reaction ending: price returns to the middle band.
  - derived hypothesis (tested): P05-RANGE-REVERSAL-V1@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 4h
  - limitations: Catches falling knives when a range breaks into a trend; the exit at the middle band often comes before 2R.
  - test results: `memory/strategy_registry.csv` / report section 3

### P05-RANGE-REVERSAL-V2@1.0 - In a range, the previous candle closed outside the Bollinger band with RSI extreme, and this candle closes back inside; exit at the middle band.
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P05-RANGE-REVERSAL-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P05-RANGE-REVERSAL-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-01-10
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 5, Range reversal (RSI + Bollinger) - version V2
  - URL: none recorded
  - claim: In a range, a close back inside the Bollinger band after an RSI extreme is the over-reaction ending: price returns to the middle band.
  - derived hypothesis (tested): P05-RANGE-REVERSAL-V2@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 1h, 30m, 15m
  - limitations: Catches falling knives when a range breaks into a trend; the exit at the middle band often comes before 2R.
  - test results: `memory/strategy_registry.csv` / report section 3

### P05-RANGE-REVERSAL-V3@1.0 - In a range, the previous candle closed outside the Bollinger band with RSI extreme, and this candle closes back inside; exit at the middle band.
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P05-RANGE-REVERSAL-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P05-RANGE-REVERSAL-V3 v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-01-10
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 5, Range reversal (RSI + Bollinger) - version V3
  - URL: none recorded
  - claim: In a range, a close back inside the Bollinger band after an RSI extreme is the over-reaction ending: price returns to the middle band.
  - derived hypothesis (tested): P05-RANGE-REVERSAL-V3@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 4h
  - limitations: Catches falling knives when a range breaks into a trend; the exit at the middle band often comes before 2R.
  - test results: `memory/strategy_registry.csv` / report section 3

### P05-RANGE-REVERSAL-V4@1.0 - In a range, the previous candle closed outside the Bollinger band with RSI extreme, and this candle closes back inside; exit at the middle band.
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P05-RANGE-REVERSAL-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P05-RANGE-REVERSAL-V4 v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-01-10
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 5, Range reversal (RSI + Bollinger) - version V4
  - URL: none recorded
  - claim: In a range, a close back inside the Bollinger band after an RSI extreme is the over-reaction ending: price returns to the middle band.
  - derived hypothesis (tested): P05-RANGE-REVERSAL-V4@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 4h
  - limitations: Catches falling knives when a range breaks into a trend; the exit at the middle band often comes before 2R.
  - test results: `memory/strategy_registry.csv` / report section 3

### P06-VWAP-REVERSION-V1@1.0 - Price is stretched more than 2 ATR below today's VWAP with RSI under 35 and the candle closes green; exit back at the VWAP (shorts mirrored).
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P06-VWAP-REVERSION-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P06-VWAP-REVERSION-V1 v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-01-10
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 6, VWAP reversion - version V1
  - URL: none recorded
  - claim: In a range, a stretch far from the day's volume-weighted average price snaps back to it.
  - derived hypothesis (tested): P06-VWAP-REVERSION-V1@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 4h
  - limitations: The VWAP resets every UTC day (00:00): on 4H it has few candles; a trend day keeps price away from it.
  - test results: `memory/strategy_registry.csv` / report section 3

### P06-VWAP-REVERSION-V2@1.0 - Price is stretched more than 2 ATR below today's VWAP with RSI under 35 and the candle closes green; exit back at the VWAP (shorts mirrored).
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P06-VWAP-REVERSION-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P06-VWAP-REVERSION-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-01-10
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 6, VWAP reversion - version V2
  - URL: none recorded
  - claim: In a range, a stretch far from the day's volume-weighted average price snaps back to it.
  - derived hypothesis (tested): P06-VWAP-REVERSION-V2@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 1h, 30m, 15m
  - limitations: The VWAP resets every UTC day (00:00): on 4H it has few candles; a trend day keeps price away from it.
  - test results: `memory/strategy_registry.csv` / report section 3

### P06-VWAP-REVERSION-V3@1.0 - Price is stretched more than 2 ATR below today's VWAP with RSI under 35 and the candle closes green; exit back at the VWAP (shorts mirrored).
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P06-VWAP-REVERSION-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P06-VWAP-REVERSION-V3 v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-01-10
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 6, VWAP reversion - version V3
  - URL: none recorded
  - claim: In a range, a stretch far from the day's volume-weighted average price snaps back to it.
  - derived hypothesis (tested): P06-VWAP-REVERSION-V3@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 4h
  - limitations: The VWAP resets every UTC day (00:00): on 4H it has few candles; a trend day keeps price away from it.
  - test results: `memory/strategy_registry.csv` / report section 3

### P06-VWAP-REVERSION-V4@1.0 - Price is stretched more than 2 ATR below today's VWAP with RSI under 35 and the candle closes green; exit back at the VWAP (shorts mirrored).
- timestamp: 2026-10-12 01:01 UTC · source: strategies_lab.yaml card P06-VWAP-REVERSION-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P06-VWAP-REVERSION-V4 v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-01-10
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 6, VWAP reversion - version V4
  - URL: none recorded
  - claim: In a range, a stretch far from the day's volume-weighted average price snaps back to it.
  - derived hypothesis (tested): P06-VWAP-REVERSION-V4@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 4h
  - limitations: The VWAP resets every UTC day (00:00): on 4H it has few candles; a trend day keeps price away from it.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C09] Foundations of Technical Analysis (Lo, Mamaysky, Wang 2000)
- timestamp: 2026-10-12 15:30 UTC · source: https://www.nber.org/papers/w7613 (and the working paper PDF https://www.nber.org/system/files/working_papers/w7613/w7613.pdf) · evidence: RESEARCH_FINDING: NBER working paper w7613; the NBER page lists the published version as Journal of Finance 55(4), August 2000, pages 1705-1765 · confidence: medium · strategy: smc_* and candle-pattern blocks (reports/feature_evidence.json) · asset: US stocks (paper) · timeframe: daily (paper) · regime: - · review: 2027-01-10
  - opened (daily review 2026-10-12): the NBER page and the working paper PDF (read as text). The MIT copy I tried first gave 404. I read the working paper, not the printed journal text.
  - reference check: title, authors (Andrew W. Lo, Harry Mamaysky, Jiang Wang), journal and year in the plan match the version NBER lists.
  - claim: chart patterns can be found by a fixed computer rule instead of by eye (smoothing prices with kernel regression, then finding 10 patterns such as head-and-shoulders and double bottoms). On US stocks 1962-1996, the return distribution after a pattern differs from the normal return distribution: for 7 of the 10 patterns on NYSE/AMEX and all 10 on Nasdaq (goodness-of-fit test). With the stricter Kolmogorov-Smirnov test, 5 of 10 on NYSE/AMEX. Adding volume trends changed little. The authors stress that "informativeness does not guarantee a profitable trading strategy".
  - what it means for this system: it is the right test for our SMC and candle-pattern blocks: compare what happens after a pattern with what happens after a random candle, before asking whether it makes money after costs. Our engine already does a version of this (reports/feature_evidence.json and the noSMC control twins). The paper's patterns carried some information on 1962-1996 stocks; that says nothing yet about crypto 15m charts, and a small change in the return distribution may not pay for our fees (the cost test, e.g. 0.25R to 0.31R per trade on 15m cards this week).
  - derived hypothesis: none new; the control-twin rule in strategies_lab.yaml already makes every SMC card face a pattern-free twin.

### TRD-H4-BREAKOUT-S3-FDISP@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S3-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S3-FDISP v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-11
  - title / source: engine failure lab: a repair of TRD-H4-BREAKOUT-S3@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: TRD-H4-BREAKOUT-S3@1.0 loses on false_breakout (-0.24R a trade with it, +0.57R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S3-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### P07-SQUEEZE-RETEST-V1@1.0 - After a Bollinger squeeze (width in its lowest 20%), price breaks the 20-candle range, comes back to the broken level and closes above it again with a green candle (shorts mirrored).
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P07-SQUEEZE-RETEST-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P07-SQUEEZE-RETEST-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 7, Squeeze breakout & retest - version V1
  - URL: none recorded
  - claim: A breakout out of a volatility squeeze that survives its first retest is real: the new move continues.
  - derived hypothesis (tested): P07-SQUEEZE-RETEST-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Few signals (a squeeze, a breakout AND a retest); a deep retest is often a failed breakout.
  - test results: `memory/strategy_registry.csv` / report section 3

### P07-SQUEEZE-RETEST-V2@1.0 - After a Bollinger squeeze (width in its lowest 20%), price breaks the 20-candle range, comes back to the broken level and closes above it again with a green candle (shorts mirrored).
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P07-SQUEEZE-RETEST-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P07-SQUEEZE-RETEST-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 7, Squeeze breakout & retest - version V2
  - URL: none recorded
  - claim: A breakout out of a volatility squeeze that survives its first retest is real: the new move continues.
  - derived hypothesis (tested): P07-SQUEEZE-RETEST-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Few signals (a squeeze, a breakout AND a retest); a deep retest is often a failed breakout.
  - test results: `memory/strategy_registry.csv` / report section 3

### P07-SQUEEZE-RETEST-V3@1.0 - After a Bollinger squeeze (width in its lowest 20%), price breaks the 20-candle range, comes back to the broken level and closes above it again with a green candle (shorts mirrored).
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P07-SQUEEZE-RETEST-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P07-SQUEEZE-RETEST-V3 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 7, Squeeze breakout & retest - version V3
  - URL: none recorded
  - claim: A breakout out of a volatility squeeze that survives its first retest is real: the new move continues.
  - derived hypothesis (tested): P07-SQUEEZE-RETEST-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Few signals (a squeeze, a breakout AND a retest); a deep retest is often a failed breakout.
  - test results: `memory/strategy_registry.csv` / report section 3

### P07-SQUEEZE-RETEST-V4@1.0 - After a Bollinger squeeze (width in its lowest 20%), price breaks the 20-candle range, comes back to the broken level and closes above it again with a green candle (shorts mirrored).
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P07-SQUEEZE-RETEST-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P07-SQUEEZE-RETEST-V4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 7, Squeeze breakout & retest - version V4
  - URL: none recorded
  - claim: A breakout out of a volatility squeeze that survives its first retest is real: the new move continues.
  - derived hypothesis (tested): P07-SQUEEZE-RETEST-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Few signals (a squeeze, a breakout AND a retest); a deep retest is often a failed breakout.
  - test results: `memory/strategy_registry.csv` / report section 3

### P08-SESSION-BREAKOUT-V1@1.0 - During London or New York (08:00-21:00 UTC), price closes for the first time above today's Asia high (00:00-08:00 UTC) with 1.3x volume (shorts: below the Asia low); exit back at the middle of the Asia range.
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P08-SESSION-BREAKOUT-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P08-SESSION-BREAKOUT-V1 v1.0 · asset: research coins · timeframe: 1h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 8, Session open breakout (Asia range -> London / New York) - version V1
  - URL: none recorded
  - claim: The quiet Asia session builds a range; the first break of it when London / New York volume arrives, in the 4H + 1H trend direction, runs.
  - derived hypothesis (tested): P08-SESSION-BREAKOUT-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h
  - limitations: Fixed UTC session hours (no summer-time shift); a wide Asia range leaves little room; false breaks at the London open are common.
  - test results: `memory/strategy_registry.csv` / report section 3

### P08-SESSION-BREAKOUT-V2@1.0 - During London or New York (08:00-21:00 UTC), price closes for the first time above today's Asia high (00:00-08:00 UTC) with 1.3x volume (shorts: below the Asia low); exit back at the middle of the Asia range.
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P08-SESSION-BREAKOUT-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P08-SESSION-BREAKOUT-V2 v1.0 · asset: research coins · timeframe: 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 8, Session open breakout (Asia range -> London / New York) - version V2
  - URL: none recorded
  - claim: The quiet Asia session builds a range; the first break of it when London / New York volume arrives, in the 4H + 1H trend direction, runs.
  - derived hypothesis (tested): P08-SESSION-BREAKOUT-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 30m, 15m
  - limitations: Fixed UTC session hours (no summer-time shift); a wide Asia range leaves little room; false breaks at the London open are common.
  - test results: `memory/strategy_registry.csv` / report section 3

### P08-SESSION-BREAKOUT-V3@1.0 - During London or New York (08:00-21:00 UTC), price closes for the first time above today's Asia high (00:00-08:00 UTC) with 1.3x volume (shorts: below the Asia low); exit back at the middle of the Asia range.
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P08-SESSION-BREAKOUT-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P08-SESSION-BREAKOUT-V3 v1.0 · asset: research coins · timeframe: 1h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 8, Session open breakout (Asia range -> London / New York) - version V3
  - URL: none recorded
  - claim: The quiet Asia session builds a range; the first break of it when London / New York volume arrives, in the 4H + 1H trend direction, runs.
  - derived hypothesis (tested): P08-SESSION-BREAKOUT-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h
  - limitations: Fixed UTC session hours (no summer-time shift); a wide Asia range leaves little room; false breaks at the London open are common.
  - test results: `memory/strategy_registry.csv` / report section 3

### P08-SESSION-BREAKOUT-V4@1.0 - During London or New York (08:00-21:00 UTC), price closes for the first time above today's Asia high (00:00-08:00 UTC) with 1.3x volume (shorts: below the Asia low); exit back at the middle of the Asia range.
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P08-SESSION-BREAKOUT-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P08-SESSION-BREAKOUT-V4 v1.0 · asset: research coins · timeframe: 1h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 8, Session open breakout (Asia range -> London / New York) - version V4
  - URL: none recorded
  - claim: The quiet Asia session builds a range; the first break of it when London / New York volume arrives, in the 4H + 1H trend direction, runs.
  - derived hypothesis (tested): P08-SESSION-BREAKOUT-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h
  - limitations: Fixed UTC session hours (no summer-time shift); a wide Asia range leaves little room; false breaks at the London open are common.
  - test results: `memory/strategy_registry.csv` / report section 3

### P07-SQUEEZE-RETEST-V5@1.0 - After a Bollinger squeeze (width in its lowest 20%), price breaks the 20-candle range, comes back to the broken level and closes above it again with a green candle (shorts mirrored).
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P07-SQUEEZE-RETEST-V5@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P07-SQUEEZE-RETEST-V5 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 7, Squeeze breakout & retest - version V5
  - URL: none recorded
  - claim: A breakout out of a volatility squeeze that survives its first retest is real: the new move continues.
  - derived hypothesis (tested): P07-SQUEEZE-RETEST-V5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Few signals (a squeeze, a breakout AND a retest); a deep retest is often a failed breakout.
  - test results: `memory/strategy_registry.csv` / report section 3

### P08-SESSION-BREAKOUT-V5@1.0 - During London or New York (08:00-21:00 UTC), price closes for the first time above today's Asia high (00:00-08:00 UTC) with 1.3x volume (shorts: below the Asia low); exit back at the middle of the Asia range.
- timestamp: 2026-10-13 01:02 UTC · source: strategies_lab.yaml card P08-SESSION-BREAKOUT-V5@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P08-SESSION-BREAKOUT-V5 v1.0 · asset: research coins · timeframe: 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-11
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 8, Session open breakout (Asia range -> London / New York) - version V5
  - URL: none recorded
  - claim: The quiet Asia session builds a range; the first break of it when London / New York volume arrives, in the 4H + 1H trend direction, runs.
  - derived hypothesis (tested): P08-SESSION-BREAKOUT-V5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 30m, 15m
  - limitations: Fixed UTC session hours (no summer-time shift); a wide Asia range leaves little room; false breaks at the London open are common.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C10] Simple Technical Trading Rules and the Stochastic Properties of Stock Returns (Brock, Lakonishok, LeBaron 1992)
- timestamp: 2026-10-13 15:30 UTC · source: https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html (abstract and citation; follow-up: https://ideas.repec.org/a/bla/jfinan/v54y1999i5p1647-1691.html) · evidence: RESEARCH_FINDING: abstract only - Journal of Finance 47(5), December 1992, pages 1731-1764 (per RePEc); full text not opened · confidence: low · strategy: ema_9_21_cross, macd_trend_cross, donchian_breakout · asset: Dow Jones index (paper) · timeframe: daily (paper) · regime: - · review: 2027-01-11
  - opened (daily review 2026-10-13): the RePEc record with the abstract, and the RePEc record of the follow-up by Sullivan, Timmermann and White (Journal of Finance 54(5), 1999, pages 1647-1691). The full texts are behind JSTOR / Wiley; the author's Wisconsin copy gave 403 and the NBER number I tried was a different paper. Only the abstracts were read.
  - reference check: title, authors (William Brock, Josef Lakonishok, Blake LeBaron), journal and year in the plan match the RePEc record.
  - claim (abstract): moving-average and trading-range-break rules on the Dow Jones index 1897-1986, tested with bootstrap methods, gave returns that do not fit four standard random models (random walk, AR(1), GARCH-M, EGARCH); buy signals were followed by higher and less volatile returns than sell signals, and returns after sell signals were negative. The follow-up abstract says it re-tests the same 26 rules, expanded, on 100 years of daily Dow data with White's Reality Check to correct for data-snooping; its result is not stated in the abstract, so I cite none.
  - what it means for this system: this is the classic evidence for the rule families behind ema_9_21_cross, macd_trend_cross and donchian_breakout. It is from one stock index, daily data, before costs, mostly before the rules were widely known; and the very next major study was about data-snooping - the same multiple-testing worry as our trials counter. Our own results agree only in part: daily-style trend rules on slow timeframes (4h breakouts) hold up, the fast versions (5m to 1h crosses) lose after costs.
  - derived hypothesis: none (abstract only; a hypothesis from an unread full text would be a guess).

### TRD-H4-BREAKOUT-FDISP@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-FDISP v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-12
  - title / source: engine failure lab: a repair of TRD-H4-BREAKOUT@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: TRD-H4-BREAKOUT@1.0 loses on false_breakout (-0.18R a trade with it, +0.64R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): TRD-H4-BREAKOUT-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### P09-SWEEP-MSS-V1@1.0 - Inside the trend, price dips below the 20-candle low (a sweep of the stops there), then within 5 candles a strong candle closes above the highest high of the last 5 (structure shift); stop below the sweep low (shorts mirrored). Plain building blocks, no SMC detector.
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P09-SWEEP-MSS-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P09-SWEEP-MSS-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 9, Liquidity sweep + structure shift - version V1
  - URL: none recorded
  - claim: A sweep of the stops under a pullback low followed by a strong close above the recent highs is the end of the pullback: the trend resumes.
  - derived hypothesis (tested): P09-SWEEP-MSS-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: A sweep can be the start of a real breakdown; the structure-shift candle is often large, so the stop is wide.
  - test results: `memory/strategy_registry.csv` / report section 3

### P09-SWEEP-MSS-V2@1.0 - Inside the trend, price dips below the 20-candle low (a sweep of the stops there), then within 5 candles a strong candle closes above the highest high of the last 5 (structure shift); stop below the sweep low (shorts mirrored). Plain building blocks, no SMC detector.
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P09-SWEEP-MSS-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P09-SWEEP-MSS-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 9, Liquidity sweep + structure shift - version V2
  - URL: none recorded
  - claim: A sweep of the stops under a pullback low followed by a strong close above the recent highs is the end of the pullback: the trend resumes.
  - derived hypothesis (tested): P09-SWEEP-MSS-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: A sweep can be the start of a real breakdown; the structure-shift candle is often large, so the stop is wide.
  - test results: `memory/strategy_registry.csv` / report section 3

### P09-SWEEP-MSS-V3@1.0 - Inside the trend, price dips below the 20-candle low (a sweep of the stops there), then within 5 candles a strong candle closes above the highest high of the last 5 (structure shift); stop below the sweep low (shorts mirrored). Plain building blocks, no SMC detector.
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P09-SWEEP-MSS-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P09-SWEEP-MSS-V3 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 9, Liquidity sweep + structure shift - version V3
  - URL: none recorded
  - claim: A sweep of the stops under a pullback low followed by a strong close above the recent highs is the end of the pullback: the trend resumes.
  - derived hypothesis (tested): P09-SWEEP-MSS-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: A sweep can be the start of a real breakdown; the structure-shift candle is often large, so the stop is wide.
  - test results: `memory/strategy_registry.csv` / report section 3

### P09-SWEEP-MSS-V4@1.0 - Inside the trend, price dips below the 20-candle low (a sweep of the stops there), then within 5 candles a strong candle closes above the highest high of the last 5 (structure shift); stop below the sweep low (shorts mirrored). Plain building blocks, no SMC detector.
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P09-SWEEP-MSS-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P09-SWEEP-MSS-V4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 9, Liquidity sweep + structure shift - version V4
  - URL: none recorded
  - claim: A sweep of the stops under a pullback low followed by a strong close above the recent highs is the end of the pullback: the trend resumes.
  - derived hypothesis (tested): P09-SWEEP-MSS-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: A sweep can be the start of a real breakdown; the structure-shift candle is often large, so the stop is wide.
  - test results: `memory/strategy_registry.csv` / report section 3

### P10-CROWDING-FADE-V1@1.0 - Longs are crowded (funding above 0.03% and open interest up 3%) and price starts to fall (a red candle closing below the previous low): short. Mirrored for crowded shorts (funding below -0.01%).
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P10-CROWDING-FADE-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P10-CROWDING-FADE-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 10, Crowding fade (funding + open interest) - version V1
  - URL: none recorded
  - claim: When one side is crowded (high funding, rising open interest) and price turns against it, their forced exits push price further the other way.
  - derived hypothesis (tested): P10-CROWDING-FADE-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION on 4h
  - limitations: Futures data (funding, open interest) only goes back about 1 year, so the backtest has few trades; crowding can stay extreme for a long time.
  - test results: `memory/strategy_registry.csv` / report section 3

### P10-CROWDING-FADE-V2@1.0 - Longs are crowded (funding above 0.03% and open interest up 3%) and price starts to fall (a red candle closing below the previous low): short. Mirrored for crowded shorts (funding below -0.01%).
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P10-CROWDING-FADE-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P10-CROWDING-FADE-V2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 10, Crowding fade (funding + open interest) - version V2
  - URL: none recorded
  - claim: When one side is crowded (high funding, rising open interest) and price turns against it, their forced exits push price further the other way.
  - derived hypothesis (tested): P10-CROWDING-FADE-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION on 1h, 30m, 15m
  - limitations: Futures data (funding, open interest) only goes back about 1 year, so the backtest has few trades; crowding can stay extreme for a long time.
  - test results: `memory/strategy_registry.csv` / report section 3

### P10-CROWDING-FADE-V3@1.0 - Longs are crowded (funding above 0.03% and open interest up 3%) and price starts to fall (a red candle closing below the previous low): short. Mirrored for crowded shorts (funding below -0.01%).
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P10-CROWDING-FADE-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P10-CROWDING-FADE-V3 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 10, Crowding fade (funding + open interest) - version V3
  - URL: none recorded
  - claim: When one side is crowded (high funding, rising open interest) and price turns against it, their forced exits push price further the other way.
  - derived hypothesis (tested): P10-CROWDING-FADE-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION on 4h
  - limitations: Futures data (funding, open interest) only goes back about 1 year, so the backtest has few trades; crowding can stay extreme for a long time.
  - test results: `memory/strategy_registry.csv` / report section 3

### P10-CROWDING-FADE-V4@1.0 - Longs are crowded (funding above 0.03% and open interest up 3%) and price starts to fall (a red candle closing below the previous low): short. Mirrored for crowded shorts (funding below -0.01%).
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P10-CROWDING-FADE-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P10-CROWDING-FADE-V4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 10, Crowding fade (funding + open interest) - version V4
  - URL: none recorded
  - claim: When one side is crowded (high funding, rising open interest) and price turns against it, their forced exits push price further the other way.
  - derived hypothesis (tested): P10-CROWDING-FADE-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION on 4h
  - limitations: Futures data (funding, open interest) only goes back about 1 year, so the backtest has few trades; crowding can stay extreme for a long time.
  - test results: `memory/strategy_registry.csv` / report section 3

### P09-SWEEP-MSS-V5@1.0 - Inside the trend, price dips below the 20-candle low (a sweep of the stops there), then within 5 candles a strong candle closes above the highest high of the last 5 (structure shift); stop below the sweep low (shorts mirrored). Plain building blocks, no SMC detector.
- timestamp: 2026-10-14 01:13 UTC · source: strategies_lab.yaml card P09-SWEEP-MSS-V5@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P09-SWEEP-MSS-V5 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-12
  - title / source: Forward Test Program (operator plan 2026-10-09): strategy 9, Liquidity sweep + structure shift - version V5
  - URL: none recorded
  - claim: A sweep of the stops under a pullback low followed by a strong close above the recent highs is the end of the pullback: the trend resumes.
  - derived hypothesis (tested): P09-SWEEP-MSS-V5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: A sweep can be the start of a real breakdown; the structure-shift candle is often large, so the stop is wide.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C11] Market Wizards (Schwager 1989) - principles from public summaries
- timestamp: 2026-10-14 15:30 UTC · source: https://www.shortform.com/pdf/market-wizards-pdf-jack-d-schwager (summary preview) and https://www.ninjatrader.com/futures/blogs/futures-trading-book-review-5-takeaways-from-the-little-book-of-market-wizards/ (review of The Little Book of Market Wizards, 2014) · evidence: CLAIM: two secondary summaries by commercial sites; the book itself was not read · confidence: low · strategy: all (risk engine) · asset: - · timeframe: - · regime: - · review: 2027-01-12
  - opened (daily review 2026-10-14): the two summary pages above, and Jack Schwager's Wikipedia page (which lists "Market Wizards: Interviews with Top Traders", 1989, as book 1 of the series). Both summary sites sell products (a summary service, a futures broker). No text of the book is copied here.
  - reference check: title, author (Jack D. Schwager) and year (1989) in the plan match the Wikipedia list.
  - claim (as the summaries report it): the interviewed traders share a few habits. They cap the risk of every trade (the summary credits Bruce Kovner with a limit of 1% of capital per trade); they decide the exit before they enter and cut losing trades quickly; they are selective and pass on trades that do not fit their criteria; they use rules to keep emotions out; and they adapt when markets change. Success comes from protecting the downside and a few large winners, not from being right often.
  - what it means for this system: most of these principles are already enforced by the engine - risk per trade 0.5% of capital (half the 1% the summary credits to Kovner), a stop on every trade, day and week loss limits (-3R / -6R), at most 3 open positions and 1 per direction in a correlated coin group, the event blackout, and "no trade is a valid result". What is missing is the same discipline in how TEST and PAPER results are counted: correlated signals are scored as separate trades. Evidence class is CLAIM: these are summaries, not the book, and interviews with winners are a survivor sample.
  - derived hypothesis: 'Hypothesis: score TEST and PAPER signals by correlated group, as the risk engine does (from C11)' in memory/experiments.md.

### P11-MOMENTUM-V1@1.0 - 30m close below the 20-candle low with 1.5x volume, at least 3 of the operator's coins breaking down within 2 candles, BTC falling and this coin falling at least as hard as BTC (4 hours), only the 1st or 2nd breakdown step in 12 hours, RSI(14) still above 30 and price not more than 2.5 ATR below the EMA20 (longs mirrored).
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V1 v1.0 · asset: research coins · timeframe: 30m · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 11, operator request 2026-10-13 after the 11-12 Oct moves (1H / 30m fell for hours on every coin, no alert because the 4H had not turned) - version V1
  - URL: none recorded
  - claim: When most of the coins break their 20-candle low (high) together, BTC moves the same way and the 1H is already moving, the first one or two breaks of the move still run - before the 4H has turned.
  - derived hypothesis (tested): P11-MOMENTUM-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 30m, and beats its control twin P11-MOMENTUM-C
  - limitations: Fake breaks when only a few coins move; a sudden reversal after a news spike; misses moves that start stretched (one huge candle).
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-V2@1.0 - V1, plus the close is beyond the 24-hour low / high (48 candles) and the Bollinger width was in its lowest 25% of 100 candles within the last 12 candles (a squeeze before the move).
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V2 v1.0 · asset: research coins · timeframe: 30m · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 11, operator request 2026-10-13 after the 11-12 Oct moves (1H / 30m fell for hours on every coin, no alert because the 4H had not turned) - version V2
  - URL: none recorded
  - claim: V1 is stronger when the break also takes out the 24-hour low (high), where many stops sit, and comes out of a quiet squeeze (fresh energy).
  - derived hypothesis (tested): P11-MOMENTUM-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 30m
  - limitations: Fewer signals; the 24-hour level can be far away, so some good early breaks are skipped.
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-V3@1.0 - V2 on 1H candles: the level is the 24-hour low / high (24 candles), the step count looks back 24 hours.
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V3 v1.0 · asset: research coins · timeframe: 1h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 11, operator request 2026-10-13 after the 11-12 Oct moves (1H / 30m fell for hours on every coin, no alert because the 4H had not turned) - version V3
  - URL: none recorded
  - claim: The same as V2 on 1H closes: later than 30m but steadier, fewer fake breaks.
  - derived hypothesis (tested): P11-MOMENTUM-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 1h
  - limitations: Later entries than 30m (the first step can be half over); fewer signals.
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-V4@1.0 - Within 8 candles after a 30m breakdown (a close below the 20-candle low) while at least 3 coins broke down, price pulls back up to the EMA20 and this candle closes red below it; only the 1st or 2nd step (longs mirrored). Stop 0.3 ATR beyond the candle's high (low).
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V4@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V4 v1.0 · asset: research coins · timeframe: 30m · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 11, operator request 2026-10-13 after the 11-12 Oct moves (1H / 30m fell for hours on every coin, no alert because the 4H had not turned) - version V4
  - URL: none recorded
  - claim: After a fresh market-wide break, the first pullback to the 30m EMA20 that is rejected continues the move at a better price - instead of selling the low (buying the high).
  - derived hypothesis (tested): P11-MOMENTUM-V4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 30m
  - limitations: Strong moves often never pull back to the EMA20 (missed); a pullback can turn into the bounce.
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-C@1.0 - 30m close below the 20-candle low with 1.5x volume, the 1H moving down and the 4H not strongly up (longs mirrored). No market-wide, BTC, step or stretch check.
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P11-MOMENTUM-C@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: control twin - a benchmark, not an idea · confidence: untested idea · strategy: P11-MOMENTUM-C v1.0 · asset: research coins · timeframe: 30m · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 11, operator request 2026-10-13 after the 11-12 Oct moves (1H / 30m fell for hours on every coin, no alert because the 4H had not turned) - version C
  - URL: none recorded
  - claim: Control: the plain 30m breakout under the same gate - V1 must beat it, or its extras add nothing.
  - derived hypothesis (tested): P11-MOMENTUM-C@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 30m
  - limitations: A benchmark, never an alert: many fake breaks.
  - test results: `memory/strategy_registry.csv` / report section 3

### P12-LEADER-V1@1.0 - BTC closes up at least 3% over the last 24 hours (6 candles of 4H) for the first candle, and this coin is the one rising the most compared with BTC over those 24 hours among the operator's coins: buy it. Long only (its short rule close < 0 never fires: the short mirror lost in the study).
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P12-LEADER-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P12-LEADER-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 12, operator request 2026-10-14 ("build strategy 12") after the 5-year study of idea (b): when BTC jumps, the coin already rising the most vs BTC kept rising - version V1
  - URL: none recorded
  - claim: When BTC jumps, the coin already leading the jump keeps rising for a day or two - more than BTC and more than the coins that have not moved yet.
  - derived hypothesis (tested): P12-LEADER-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 4h, and beats its control twin P12-LEADER-C
  - limitations: Long only; at most one coin per BTC jump (the leader); a leader pushed by its own news can reverse fast; few trades (about 1 a week on 4H).
  - test results: `memory/strategy_registry.csv` / report section 3

### P12-LEADER-V2@1.0 - V1 measured over 12 hours (3 candles of 4H): BTC up at least 3% in 12 hours for the first candle, buy the coin leading over those 12 hours. A faster, sharper jump. Long only (its short rule close < 0 never fires: the short mirror lost in the study).
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P12-LEADER-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P12-LEADER-V2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 12, operator request 2026-10-14 ("build strategy 12") after the 5-year study of idea (b): when BTC jumps, the coin already rising the most vs BTC kept rising - version V2
  - URL: none recorded
  - claim: A sharper BTC jump (3% in 12 hours) shows the leader more clearly than a slow 24-hour rise.
  - derived hypothesis (tested): P12-LEADER-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 4h
  - limitations: Long only; at most one coin per BTC jump (the leader); a leader pushed by its own news can reverse fast; few trades (about 1 a week on 4H).
  - test results: `memory/strategy_registry.csv` / report section 3

### P12-LEADER-V3@1.0 - V1 on 1H closes: BTC up at least 3% over the last 24 hours (24 candles of 1H) for the first candle, buy the leader of those 24 hours at the 1H close - up to 3 hours earlier than V1. Long only (its short rule close < 0 never fires: the short mirror lost in the study).
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P12-LEADER-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P12-LEADER-V3 v1.0 · asset: research coins · timeframe: 1h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 12, operator request 2026-10-14 ("build strategy 12") after the 5-year study of idea (b): when BTC jumps, the coin already rising the most vs BTC kept rising - version V3
  - URL: none recorded
  - claim: The same leader effect, entered at the 1H close: earlier than V1.
  - derived hypothesis (tested): P12-LEADER-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 1h
  - limitations: Long only; at most one coin per BTC jump (the leader); a leader pushed by its own news can reverse fast; few trades (about 1 a week on 4H).
  - test results: `memory/strategy_registry.csv` / report section 3

### P12-LEADER-C@1.0 - Control: V1 without the leader rank - buy every coin when BTC closes up at least 3% in 24 hours. V1 must beat it, or picking the leader adds nothing.
- timestamp: 2026-10-15 01:11 UTC · source: strategies_lab.yaml card P12-LEADER-C@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: control twin - a benchmark, not an idea · confidence: untested idea · strategy: P12-LEADER-C v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-13
  - title / source: Forward Test Program: strategy 12, operator request 2026-10-14 ("build strategy 12") after the 5-year study of idea (b): when BTC jumps, the coin already rising the most vs BTC kept rising - version C
  - URL: none recorded
  - claim: Control: buying any coin after a BTC jump - the benchmark the leader pick must beat.
  - derived hypothesis (tested): P12-LEADER-C@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 4h
  - limitations: A benchmark, never an alert: buys every coin after a BTC jump, the laggards too.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C12] Trading and Exchanges (Harris 2003) - who is on the other side, from reviews
- timestamp: 2026-10-15 15:30 UTC · source: https://dailyspeculations.com/reviews/books/trading-exchanges-harris.html (review by Victor Niederhoffer's site) and https://www.turtletrader.com/larry-harris-review (review by a trend-following education site) · evidence: CLAIM: two opinionated book reviews; the book itself was not read · confidence: low · strategy: all (edge blocks, who_pays) · asset: - · timeframe: - · regime: - · review: 2027-01-13
  - opened (daily review 2026-10-15): the two review pages above. No lecture notes or text of the book were opened; nothing of the book is copied here.
  - reference check: title, author (Larry Harris) and subject in the plan match both reviews; the TurtleTrader page quotes Harris saying the book grew out of his paper "Winners and Losers of the Zero-Sum Game". The year (2003) was not shown on the pages I opened.
  - claim (as the reviews report it): the book sorts market participants into informed traders, news traders, dealers (who supply liquidity), order anticipators (who front-run others), bluffers, and utilitarian traders (investors, borrowers, hedgers) plus gamblers. Trading is largely a zero-sum game: profit-motivated traders can only win, in total, from traders who trade for other reasons. The two reviewers draw opposite conclusions - one says chart and trend traders are mostly the losers ("futile traders"), the other says trend followers profit from hedgers, emotional traders and mandate-driven institutions. Both are interested parties.
  - what it means for this system: every card's edge block has a who_pays line; Harris's question is whether that counterparty is someone who has to trade (a stopped-out or liquidated trader, a hedger) or just another speculator who is supposed to be wrong. Our breakout cards name "traders fading the breakout whose stops then add fuel" - a forced counterparty once their stops trigger, which fits; our failed mean-reversion cards named "traders who panic-sell" - profit-seekers, not forced. The disagreement between the two reviewers is itself a warning: whether trend followers win is an empirical question, which is why the engine tests it.
  - derived hypothesis: 'Hypothesis: who_pays lines should name a forced or utilitarian counterparty (from C12)' in memory/experiments.md.

### [C13] Evidence-Based Technical Analysis (Aronson 2006) - from a chapter-by-chapter review
- timestamp: 2026-10-17 15:30 UTC · source: https://www.cxoadvisory.com/technical-trading/evidence-based-technical-analysis-applying-the-scientific-method-and-statistical-inference-to-trading-signals-chapter-by-chapter-review · evidence: CLAIM: a chapter-by-chapter review on CXO Advisory; the book itself was not read · confidence: low · strategy: all (variant search, trials counter), P12-LEADER-V2 · asset: S&P 500 index (book) · timeframe: daily (book) · regime: - · review: 2027-01-15
  - opened (daily review 2026-10-17): the CXO Advisory review above. A web search also listed publisher and reader pages, which I did not use. Nothing of the book is copied here.
  - reference check: title and author (David Aronson) match the review; the year (2006) was not shown on the page I opened.
  - claim (as the review reports it): the best rule found by back-testing many rules looks better than it will perform, because data mining finds luck as well as real effects ("data mining bias"). The bias is larger the more rules are tested and the more outliers the data holds; it is smaller with longer samples, with more similar (correlated) rules and with a wider spread of results. Tests should benchmark against detrended data (so a long-only rule does not get credit for a rising market), avoid look-ahead and include costs; bootstrap and Monte Carlo methods help. The book's case study tested 6,402 simple rules (trend, reversal, divergence) on the S&P 500: after adjusting for data mining bias, none showed statistically significant outperformance.
  - what it means for this system: it is the same lesson as C04 and C05, with one new practical point - detrending. A long-only card in a market that rose over the test years earns part of its result from the drift alone. P12-LEADER-V2 (VALIDATION since 2026-10-15) is long-only (its short rule never fires), was picked from several lead-lag variants, and the engine already flags 51% of its profit from one window. The point about correlated rules also supports the C04 hypothesis that near-copies should count as fewer trials.
  - derived hypothesis: 'Hypothesis: benchmark long-only cards against a random long on the same coins and candles (from C13)' in memory/experiments.md.

### P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-18 01:12 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S6-FHTF-S2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-16
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4-S6-FHTF@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'low <= ema(close,20) / high >= ema(close,20)' adds nothing to P02-EMA-PULLBACK-V4-S6-FHTF@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S6-FHTF-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### Currency Orders and Exchange-Rate Dynamics (Osler, NY Fed Staff Report 125 / Journal of Finance 2003)
- timestamp: 2026-10-18 04:00 UTC · source: https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.html · evidence: RESEARCH_FINDING: stop-loss and take-profit orders at a large foreign-exchange dealing bank (the staff report PDF, March 2001; published in the Journal of Finance 2003) · confidence: medium · strategy: donchian_breakout, TRD-H4-BREAKOUT-FDISP, S8-PDH-PDL-SWEEP, liquidity_sweep_reversal · asset: all · timeframe: intraday · regime: - · review: 2027-01-16
  - claim: two technical predictions have a microstructure cause. (1) Trends tend to reverse at support and resistance levels, because take-profit orders cluster at round numbers. (2) Trends gain momentum once those levels are crossed, because stop-loss orders cluster just beyond them (stop buys just above, stop sells just below).
  - evidence class: RESEARCH_FINDING (currency market, one bank's orders).
  - derived hypothesis: a breakout that really runs into resting stops should show it at once, as a fast, large candle. That fits the engine's Failure Lab result 'DISP helped 2 of 2' (a displacement candle filter on the false_breakout losses). No new card.
  - limitations: currencies, 1999-2000, one dealer; crypto order books and stop habits may differ; round numbers are not a building block here.

### Stop-Loss Orders and Price Cascades in Currency Markets (Osler, NY Fed Staff Report 150) - re-opened
- timestamp: 2026-10-18 04:00 UTC · source: https://www.newyorkfed.org/research/staff_reports/sr150.html · evidence: RESEARCH_FINDING: minute-by-minute quotes for dollar-mark, dollar-yen and dollar-pound, 1996-1998 · confidence: medium · strategy: S8-PDH-PDL-SWEEP, liquidity_sweep_reversal, S5-SWEEP-MSS-FVG · asset: all · timeframe: intraday · regime: - · review: 2027-01-16
  - claim: trends are unusually rapid when rates reach levels where stop-loss orders cluster; the response to stop-loss orders is larger and lasts longer than the response to take-profit orders; most results are significant for hours, not for days.
  - evidence class: RESEARCH_FINDING. First used on 2026-09-27 (memory/smc_research.md); re-opened this run for the market-mechanics review of 'Stop clusters and liquidity pools'.
  - new detail: the effect lasts hours, not days - relevant to the timeframe of any card built on it.

### Technical Analysis and Liquidity Provision (Kavajecz, Odders-White, Review of Financial Studies 2004)
- timestamp: 2026-10-18 04:00 UTC · source: https://ideas.repec.org/a/oup/rfinst/v17y2004i4p1043-1071.html · evidence: RESEARCH_FINDING: peer-reviewed, Review of Financial Studies 17(4), pages 1043-1071; abstract only (the full text is paywalled) · confidence: medium · strategy: S6-OB-FVG, S5-SWEEP-MSS-FVG · asset: - · timeframe: intraday · regime: - · review: 2027-01-16
  - claim: support and resistance levels coincide with peaks in depth on the limit order book, and moving-average forecasts reveal where depth sits; the link comes from technical rules LOCATING depth that is already on the book, not from them predicting new information.
  - evidence class: RESEARCH_FINDING (US stocks).
  - what it means for SMC: an 'order block' can mark where resting orders are. That says where price may slow down, not which way it goes next, and not that 'institutions' will defend it.
  - limitations: stocks; abstract only; crypto books are thinner and change faster.

### Just How Much Do Individual Investors Lose by Trading? (Barber, Lee, Liu, Odean, Review of Financial Studies 2009)
- timestamp: 2026-10-18 04:00 UTC · source: https://ideas.repec.org/a/oup/rfinst/v22y2009i2p609-632.html (also opened: the authors' PDF at https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/justhowmuchdoindividualinvestorslose_rfs_2009.pdf) · evidence: RESEARCH_FINDING: peer-reviewed, Review of Financial Studies 22(2), pages 609-632; the complete trading history of all investors in Taiwan · confidence: high for its market · strategy: all · asset: - · timeframe: - · regime: - · review: 2027-01-16
  - claim: the aggregate portfolio of individuals suffers an annual performance penalty of 3.8 percentage points (2.2% of Taiwan's GDP). Virtually all individual trading losses trace to their aggressive orders (orders that take liquidity at the market). Institutions gain 1.5 points a year, on both aggressive and passive trades.
  - evidence class: RESEARCH_FINDING.
  - derived hypothesis: 'Hypothesis: a limit entry instead of a market entry on the 30m breakout repair (from Barber, Lee, Liu, Odean)' in memory/experiments.md.
  - limitations: Taiwan stocks, 1995-1999, with a transaction tax; crypto fees and spreads differ.

### [R3] freqtrade - re-check at release 2026.9 (lookahead and recursive checks, the website docs)
- timestamp: 2026-10-18 04:00 UTC · source: https://www.freqtrade.io/en/stable/lookahead-analysis/ and https://www.freqtrade.io/en/stable/recursive-analysis/ (the 'stable' docs = release 2026.9, commit 1f394eaebc2f46a83d26971388628707802f8602 per git ls-remote: refs/heads/stable = refs/tags/2026.9) · evidence: FACT: read in the project's documentation at that release · confidence: high for what the tools do; their results were not checked · strategy: all · asset: - · timeframe: - · regime: - · review: 2027-01-16
  - opened: the two documentation pages on freqtrade.io (the 2026-09-25 record read the same docs in the repository at commit c0a991f5632cb900075ff2864b6671ed71a319d7).
  - new points: (1) 'Signals that are not triggered will not have been verified' - a false negative: a strategy can be reported as non-biased only because a signal type never fired in the check. (2) A biased strategy found online can rarely be salvaged: 'Usually the bias in the strategy is THE driving factor for too good to be true profits'. (3) Pair-list-dependent rules (ranking against other coins) give false positives when the check runs on one pair. (4) Recursive check: only the last row is compared; the aim is a variance low enough not to change decisions, not zero.
  - what we take (idea only): a card with too few signal candles on the bias-check coin should be reported as 'not verified', not as clean. engine/bias.py picks its cuts from signal times on one coin (report line 'on <coin>'); I did not see in the code how a card with 0 signals there is reported. Cross-coin cards (btc_ret, P12-LEADER 'leader' rules) are the false-positive risk named in point (3).
  - what we deliberately do NOT take: its code (GPL-3.0 - nothing was copied); per-signal re-runs of the full backtest; the percentage-only recursive report.
  - licence: GPL-3.0 (ideas only).
  - hypothesis: 'Hypothesis: a card with no signal on the bias-check coin is not verified (from R3)' in memory/experiments.md.

### TRD-H4-BREAKOUT-FDISP-S2@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-10-19 01:14 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-FDISP-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-FDISP-S2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-17
  - title / source: engine rule-significance test: TRD-H4-BREAKOUT-FDISP@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to TRD-H4-BREAKOUT-FDISP@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-BREAKOUT-FDISP-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-S3-FDISP-S2@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-10-19 01:14 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S3-FDISP-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-17
  - title / source: engine rule-significance test: TRD-H4-BREAKOUT-S3-FDISP@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to TRD-H4-BREAKOUT-S3-FDISP@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S3-FDISP-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-FDISP-FNOTEXT@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-10-19 01:14 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-FDISP-FNOTEXT@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-17
  - title / source: engine failure lab: a repair of TRD-H4-BREAKOUT-FDISP@1.0 for its loss tag overextended_entry
  - URL: none recorded
  - claim: TRD-H4-BREAKOUT-FDISP@1.0 loses on overextended_entry (+0.11R a trade with it, +0.57R without). One change - no entry more than 2 ATR beyond the 20 EMA (not overextended) - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): TRD-H4-BREAKOUT-FDISP-FNOTEXT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-10-20 01:15 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-18
  - title / source: engine failure lab: a repair of TRD-H4-BREAKOUT-S3-FDISP@1.0 for its loss tag overextended_entry
  - URL: none recorded
  - claim: TRD-H4-BREAKOUT-S3-FDISP@1.0 loses on overextended_entry (+0.11R a trade with it, +0.52R without). One change - no entry more than 2 ATR beyond the 20 EMA (not overextended) - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-FDISP@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-10-21 01:16 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-FDISP v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-01-19
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: donchian_breakout-VEXIT@1.0 loses on false_breakout (-0.36R a trade with it, +0.43R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C14] Fooled by Randomness (Taleb 2001) - from a book summary
- timestamp: 2026-10-23 18:10 UTC · source: Claude daily review 2026-10-23 · evidence: CLAIM: a summary of the book, not the book · confidence: low · strategy: - · asset: - · timeframe: - · regime: - · review: 2027-01-21
  - title / source: James Clear, 'Fooled by Randomness - book summary'
  - URL: https://jamesclear.com/book-summaries/fooled-by-randomness (opened in this run)
  - claim: outsized success is mostly variance and luck; survivorship bias hides the failures; judge a bet by its payoff and downside, not only its odds.
  - what it means for us: the 456-test trials counter (t >= 3.70) already fights luck among many tests. The new point is rare large losses: see 'Hypothesis: add a tail-loss check to the drawdown test (from C14)'.
  - limitations: a secondary summary; I did not read the book and the year 2001 was not on the page.

### [C15] Options expiries and max pain - from a news explainer
- timestamp: 2026-10-24 15:35 UTC · source: Claude daily review 2026-10-24 · evidence: CLAIM: a news article, not Deribit's own research · confidence: low · strategy: - · asset: BTC, ETH · timeframe: - · regime: - · review: 2027-01-22
  - title / source: Decrypt, 'Billion Bitcoin Options Expire: What It Means' (dated 2026-08-27 on the page)
  - URL: https://decrypt.co/376752/billion-bitcoin-options-expire-what-it-means (opened in this run)
  - claim: max pain is the strike where most contracts expire worthless; a big gap between spot and max pain raises dealer hedging; the article does not claim pinning, and says a $15bn expiry in June 2025 and a $13.3bn one in December barely moved Bitcoin.
  - what it means for us: the evidence for a max-pain 'magnet' is weak. The Deribit expiry data in feeds.json is context for the operator, not a filter. I could not open a Deribit research article, so none is cited.
  - limitations: a secondary news source; sizes and dates are the article's claims, not checked.

### P07-SQUEEZE-RETEST-V4-S2@1.0 - After a Bollinger squeeze (width in its lowest 20%), price breaks the 20-candle range, comes back to the broken level and closes above it again with a green candle (shorts mirrored).
- timestamp: 2026-10-25 01:12 UTC · source: strategies_lab.yaml card P07-SQUEEZE-RETEST-V4-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P07-SQUEEZE-RETEST-V4-S2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-23
  - title / source: engine rule-significance test: P07-SQUEEZE-RETEST-V4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'retest_up / retest_down' adds nothing to P07-SQUEEZE-RETEST-V4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P07-SQUEEZE-RETEST-V4-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Few signals (a squeeze, a breakout AND a retest); a deep retest is often a failed breakout.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C16] Intraday return predictability in cryptocurrency markets: momentum, reversal, or both (Wen, Bouri, Xu, Zhao)
- timestamp: 2026-10-25 04:00 UTC · source: Claude weekly research 2026-10-25 · evidence: RESEARCH_FINDING: peer-reviewed paper, abstract opened (full text not read) · confidence: medium · strategy: - · asset: BTC, ETH, LTC, XRP · timeframe: intraday · regime: - · review: 2027-01-23
  - title / source: Wen, Bouri, Xu, Zhao (2022), North American Journal of Economics and Finance 62
  - URL: https://ideas.repec.org:443/a/eee/ecofin/v62y2022ics1062940822000833.html (opened in this run)
  - claim: Bitcoin shows both intraday momentum and intraday reversal (March 2013 to May 2020 high-frequency data). Which one shows up changes around large price jumps, FOMC announcements, liquidity levels and the COVID-19 outbreak. The same holds for Ethereum, Litecoin and Ripple. A timing strategy built on the predictors beat always-long and buy-and-hold. Reversal is called a feature of crypto markets.
  - what it means for us: after a sudden move the next hours can go either way, and the paper says the size of the jump, the FOMC and the liquidity decide which. This matches the engine's shock alarm this week: 34 shocks kept going and 40 reversed 4 hours later.
  - derived hypothesis: see 'Hypothesis: shock alarm moves reverse more often when the jump is large (from C16)' in memory/experiments.md.
  - limitations: only the abstract was opened, so the sampling frequency, the hours and the strategy's costs are unknown. Data ends in 2020. Fees and slippage are not in the abstract.

### [C17] Day trading for a living? (Chague, De-Losso, Giovannetti)
- timestamp: 2026-10-25 04:00 UTC · source: Claude weekly research 2026-10-25 · evidence: RESEARCH_FINDING: working paper, abstract page opened · confidence: medium · strategy: - · asset: Brazilian equity index futures (not crypto) · timeframe: intraday · regime: - · review: 2027-01-23
  - title / source: Chague, De-Losso, Giovannetti, FGV EESP Textos para discussao 525, February 2020
  - URL: https://econpapers.repec.org/RePEc:fgv:eesptd:525 (opened in this run)
  - claim: of everyone who began day trading Brazilian equity futures in 2013-2015 and kept going for at least 300 days, 97% lost money, only 0.4% earned more than a bank teller (US$54 a day), and the best trader made about US$310 a day with a standard deviation of US$2,560. No sign that traders improved over time. The authors say individuals can barely compete with high-frequency traders.
  - what it means for us: persistence does not turn a losing method into a winning one. Our own scoreboard looks the same: the shorter the timeframe, the worse the result (liquidity_sweep_reversal 5m -0.66R to -0.78R over 358 to 683 trades in the weak-trend regimes, against 4h cells that stay positive).
  - derived hypothesis: no new card; the existing cost-viability gate (round-trip cost at most 0.25R) already is the matching rule. The weekly research asks the operator to read TEST alerts on 5m and 15m as test records only.
  - limitations: one country, one market, 2013-2015, a selected group (those who lasted 300 days). A CXO Advisory summary reports other percentages, so only the paper's own page is cited here. Crypto is not covered.

### [C18] Dynamic time series momentum of cryptocurrencies (Borgards)
- timestamp: 2026-10-25 04:00 UTC · source: Claude weekly research 2026-10-25 · evidence: RESEARCH_FINDING: peer-reviewed paper, abstract page opened · confidence: medium · strategy: donchian_breakout family, P01-BREAKOUT, P12-LEADER · asset: 20 coins · timeframe: interday and intraday · regime: - · review: 2027-01-23
  - title / source: Borgards (2021), North American Journal of Economics and Finance 57
  - URL: https://econpapers.repec.org/RePEc:eee:ecofin:v:57:y:2021:i:c:s1062940821000590 (opened in this run)
  - claim: in 20 coins, large shares of formation periods are followed by momentum periods; crypto momentum periods are larger and longer than in US stocks at all frequencies, which the author puts down to a weak link to intrinsic value and more noise traders. A momentum strategy beat buy-and-hold in crypto with higher risk-adjusted return and lower downside risk. At turning points volatility rises briefly and sharply, giving an impulse in the momentum direction.
  - what it means for us: a second source behind the trend idea of the 4h breakout cards (donchian_breakout-VEXIT 4h PAPER_TRADING, +0.25R over 815 trades in BACKTEST). It also fits why short timeframes need a displacement filter: the impulse at a turn is what the FDISP repair asks for.
  - derived hypothesis: none new (the 4h breakout line already exists; a new card would be a duplicate).
  - limitations: only the abstract was opened; the strategy's costs and the sample years are not on the page. A published momentum edge may have shrunk since the paper.

### [R5] Jesse - Monte Carlo documentation, re-read at release v3.4.0
- timestamp: 2026-10-25 04:00 UTC · source: https://docs.jesse.trade/docs/monte-carlo/ and https://docs.jesse.trade/docs/monte-carlo/interpreting-results and https://github.com/jesse-ai/jesse (release v3.4.0 = commit 34dc9dfc369958fc613782662f4e20436f5a1388 per git ls-remote; master head 9a3ebe075d9d0af5f012f921f46c2286f234af68) · evidence: FACT: read in the project's documentation; I did not open its code · confidence: high for what the docs say; the engine's own numbers were not re-tested · strategy: all · asset: - · timeframe: - · regime: - · review: 2027-01-23
  - opened: the two documentation pages on docs.jesse.trade and the repository front page on github.com. The front page shows no release; the tag list gives v3.4.0 as the newest tag, so the commit above is the tag's, and the docs are the live site (the docs version is not shown).
  - new points: (1) two methods: trade-order shuffling (does the timing of trades matter?) and candle-based (does the strategy hold up on slightly different price data?). (2) The result table has four columns: Original, Worst 5%, Median, Best 5%. (3) 'Original better than Best 5%' = likely overfitted; 'near the median' = the target; a narrow spread between Worst 5% and Best 5% = consistent. (4) at least 1,000 scenarios for shuffling and 100 or more for candles; accept the numbers as they come out, no cherry-picking.
  - what we take (idea only): show WHERE the real backtest sits among the shuffled runs (a percentile), not only the 95% worst drawdown. A real drawdown far better than the shuffled median is a warning, not a bonus. The pages do not say how to read an Original worse than the Worst 5%, and they do not list drawdown or losing streak as metrics, so I do not claim Jesse reports them.
  - what we deliberately do NOT take: its code (nothing was copied); its candle-based method for now (our engine would need new data paths); its live-trading parts.
  - licence: MIT (shown on the repository front page).
  - hypothesis: 'Hypothesis: report where the real drawdown sits among the shuffled drawdowns (from R5)' in memory/experiments.md.

### [C19] The 12 March 2020 crypto crash - from a Coin Metrics analysis
- timestamp: 2026-10-25 15:40 UTC · source: Claude daily review 2026-10-25 · evidence: CLAIM: one analysis, not an official post-mortem · confidence: low · strategy: - · asset: BTC · timeframe: 1h · regime: - · review: 2027-01-23
  - title / source: Coin Metrics, 'State of the Network: Issue 43 - The BitMEX Liquidation Spiral'
  - URL: https://coinmetrics.substack.com/p/coin-metrics-state-of-the-network-bf8?open=false (opened in this run)
  - claim: on March 12-13, 2020 Bitcoin fell from about 7,300 to 5,690 and later from about 5,800 to 3,900. Forced liquidations on BitMEX pushed the price down, which caused more liquidations. About 1.1 billion contracts of longs were liquidated. The price recovered after BitMEX slowed to a crawl at 02:16 UTC on March 13. Spreads stayed wider afterwards. The article does not discuss funding.
  - what it means for us: a fast fall can be driven by forced selling and not by news. The volatility_spike loss tag and the data-quality halts are the right protections; I cannot say from this article if they would have worked. See 'Hypothesis: add a liquidation-cascade halt test to the risk engine (from C19)'.
  - limitations: one analysis, the numbers are the article's claims; I found no official BitMEX post-mortem, and the exchange outage cause (DDoS) is the article's account.

### TRD-H4-PULLBACK-S2@1.0 - Inside the 4H Donchian trend window: price dips to the EMA20 and closes back above it with a bullish candle (shorts mirrored); limit entry 0.25 ATR below the close.
- timestamp: 2026-10-26 05:13 UTC · source: strategies_lab.yaml card TRD-H4-PULLBACK-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-PULLBACK-S2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-24
  - title / source: engine rule-significance test: TRD-H4-PULLBACK@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'low <= ema(close,20) / high >= ema(close,20)' adds nothing to TRD-H4-PULLBACK@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-PULLBACK-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Only trades while a 4H breakout is active (a few windows a month per coin); on 5m most stops are too close for the fee cap; the limit misses pullbacks that turn at once.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-10-26 05:13 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S6-FHTF-S4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-24
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4-S6-FHTF@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > open / close < open' adds nothing to P02-EMA-PULLBACK-V4-S6-FHTF@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-S4-FDISP@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-10-26 05:13 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4-FDISP v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-01-24
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT-S4@1.1 for its loss tag false_breakout
  - URL: https://www.nber.org/papers/w25882
  - claim: donchian_breakout-VEXIT-S4@1.1 loses on false_breakout (-0.32R a trade with it, +0.47R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C20] Terra / LUNA (May 2022) - from a Harvard Law School forum analysis
- timestamp: 2026-10-26 15:45 UTC · source: Claude daily review 2026-10-26 · evidence: CLAIM: one analysis of a paper, not the paper · confidence: low · strategy: - · asset: LUNA, UST · timeframe: - · regime: - · review: 2027-01-24
  - title / source: 'Anatomy of a Run: The Terra Luna Crash' (Liu, Schoar, Makarov), Harvard Law School Forum on Corporate Governance, 2023-05-22
  - URL: https://corpgov.law.harvard.edu/2023/05/22/anatomy-of-a-run-the-terra-luna-crash/ (opened in this run)
  - claim: UST was held at 1 USD by a swap contract with LUNA, not by off-chain assets; Anchor's 19.5% yield was subsidized (about 6 million USD a day by April 2022); LUNA fell from its 5 April peak; the first signs of the run were on 7 May 2022 (two large addresses withdrew 375M UST); wealthier, more sophisticated investors ran first and lost less; LUNA supply rose from about 1 billion to 6 trillion in three days.
  - what it means for us: warning signs existed for weeks (subsidy, falling collateral, falling Anchor deposits). Our USDT pairs have a different risk (a centralised issuer), and I did not see in this article anything about USDT. See 'Hypothesis: add a stablecoin-peg check to the data-quality halts (from C20)'.
  - limitations: a forum summary of a paper; the numbers are the article's claims and I did not open the SSRN paper.

### P01-BREAKOUT-V2-FDISP@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-10-27 05:31 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V2-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V2-FDISP v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-25
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V2@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V2@1.0 loses on false_breakout (-0.32R a trade with it, +0.51R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V2-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C21] FTX (November 2022) - from a law-firm summary of press reports
- timestamp: 2026-10-27 15:45 UTC · source: Claude daily review 2026-10-27 · evidence: CLAIM: secondary reporting, not the court filings · confidence: low · strategy: - · asset: FTT, exchange risk · timeframe: - · regime: - · review: 2027-01-25
  - title / source: BakerHostetler, 'Stunning Collapse of Global Cryptocurrency Exchange FTX Leads to Bankruptcy'
  - URL: https://www.bakerlaw.com/insights/stunning-collapse-of-global-cryptocurrency-exchange-ftx-leads-to-bankruptcy/ (opened in this run)
  - claim: reports cited by the firm say FTX had about 900 million USD in easy-to-sell assets against about 9 billion USD in liabilities the day before it filed for Chapter 11 (with more than 130 affiliates, in Delaware, around 11 November 2022); the Bahamas commission appointed a provisional liquidator; about 662 million USD of unauthorized withdrawals reportedly followed on about 12 November. The page does not say when withdrawals were paused.
  - what it means for us: customer money on an exchange is counterparty risk, and the end came within days. Our engine only reads market data and the operator keeps the account; a rule on exchange notices is the closest check. See 'Hypothesis: check the exchange before trading, with a withdrawal-status warning (from C21)'.
  - limitations: a secondary summary of press reports; the figures are reported, not court-verified. Axios and Blockworks pages returned 403 and were not read, so none is cited.

### P11-MOMENTUM-V1-FDISP@1.0 - 30m close below the 20-candle low with 1.5x volume, at least 3 of the operator's coins breaking down within 2 candles, BTC falling and this coin falling at least as hard as BTC (4 hours), only the 1st or 2nd breakdown step in 12 hours, RSI(14) still above 30 and price not more than 2.5 ATR below the EMA20 (longs mirrored).
- timestamp: 2026-10-28 06:13 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V1-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V1-FDISP v1.0 · asset: research coins · timeframe: 30m · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-26
  - title / source: engine failure lab: a repair of P11-MOMENTUM-V1@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P11-MOMENTUM-V1@1.0 loses on false_breakout (-0.51R a trade with it, +0.38R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P11-MOMENTUM-V1-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 30m
  - limitations: Fake breaks when only a few coins move; a sudden reversal after a news spike; misses moves that start stretched (one huge candle).
  - test results: `memory/strategy_registry.csv` / report section 3

### P13-TURTLE-V1@1.0 - A 4H close above the highest high of the last 55 days (330 candles): buy at the next open, one trade per coin at a time. Stop 5 ATR (about 2 daily ATR). Exit at a 4H close below the lowest low of the last 20 days (120 candles). No fixed target. Long only.
- timestamp: 2026-10-28 06:13 UTC · source: strategies_lab.yaml card P13-TURTLE-V1@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P13-TURTLE-V1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-26
  - title / source: Forward Test Program: strategy 13, operator request 2026-10-27 ("build strategy 13") after the daily Turtle study (since 2017, 7 coins, long only) - version V1
  - URL: none recorded
  - claim: A close above the 55-day high starts a trend often enough that holding until a close below the 20-day low makes money, although most breakouts fail.
  - derived hypothesis (tested): P13-TURTLE-V1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 4h, and beats its control twin P13-TURTLE-C
  - limitations: Most trades lose (about 2 in 3) - a small loss or the full stop; long losing streaks in sideways years; the exit gives back part of the profit at the end of every trend; long only, so nothing in a bear market.
  - test results: `memory/strategy_registry.csv` / report section 3

### P13-TURTLE-V2@1.0 - V1, and only while BTC closes above its 200-day average (1200 4H candles) - the standard bull-market filter. In a bear market it waits.
- timestamp: 2026-10-28 06:13 UTC · source: strategies_lab.yaml card P13-TURTLE-V2@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P13-TURTLE-V2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-26
  - title / source: Forward Test Program: strategy 13, operator request 2026-10-27 ("build strategy 13") after the daily Turtle study (since 2017, 7 coins, long only) - version V2
  - URL: none recorded
  - claim: Breakouts work in a bull market and fail in a bear market; only buying while BTC is above its 200-day average skips the bear years.
  - derived hypothesis (tested): P13-TURTLE-V2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 4h
  - limitations: Fewer trades; misses the first part of a new bull market (BTC must first get back above its 200-day average); the other V1 weaknesses.
  - test results: `memory/strategy_registry.csv` / report section 3

### P13-TURTLE-V3@1.0 - V1, and the last 24 hours (6 candles) closed in the top 25% of their range, that range bigger than its 20-day average (a strong breakout day), and the coin above its own 200-day average (1200 candles).
- timestamp: 2026-10-28 06:13 UTC · source: strategies_lab.yaml card P13-TURTLE-V3@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: not tested when recorded · confidence: untested idea · strategy: P13-TURTLE-V3 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-26
  - title / source: Forward Test Program: strategy 13, operator request 2026-10-27 ("build strategy 13") after the daily Turtle study (since 2017, 7 coins, long only) - version V3
  - URL: none recorded
  - claim: A breakout that closes strong on a big range has real buyers behind it (fewer fake breaks), and a coin above its own 200-day average is in its own bull market.
  - derived hypothesis (tested): P13-TURTLE-V3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 4h
  - limitations: Fewer trades; a weak-looking start of a real trend is skipped; the other V1 weaknesses.
  - test results: `memory/strategy_registry.csv` / report section 3

### P13-TURTLE-C@1.0 - Control: the V1 breakout with quick fixed targets (TP 2R / 3R, half at each, 30 candles = 5 days max hold), no 20-day exit.
- timestamp: 2026-10-28 06:13 UTC · source: strategies_lab.yaml card P13-TURTLE-C@1.0 · evidence: HYPOTHESIS: an idea family to be tested; no evidence until the backtest and the live tracking say so: control twin - a benchmark, not an idea · confidence: untested idea · strategy: P13-TURTLE-C v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-01-26
  - title / source: Forward Test Program: strategy 13, operator request 2026-10-27 ("build strategy 13") after the daily Turtle study (since 2017, 7 coins, long only) - version C
  - URL: none recorded
  - claim: Control: the same breakout with quick fixed targets - V1 must beat it, or riding the trend adds nothing.
  - derived hypothesis (tested): P13-TURTLE-C@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 4h
  - limitations: A benchmark, never an alert: takes quick profits from moves that may run much further.
  - test results: `memory/strategy_registry.csv` / report section 3

### [C22] Three Arrows Capital (2022) - from a news-site summary
- timestamp: 2026-10-28 15:50 UTC · source: Claude daily review 2026-10-28 · evidence: CLAIM: one secondary article · confidence: low · strategy: - · asset: BTC, crypto funds · timeframe: - · regime: - · review: 2027-01-26
  - title / source: The Fintech Report (thefr.com), 'Learning from Three Arrows Capital's collapse'
  - URL: https://thefr.com/news/learning-from-three-arrows-capitals-collapse (opened in this run)
  - claim: few lenders received collateral, so the article estimates 3AC was leveraged at least three times its assets; some collateral was promised to more than one lender; the fund's returns came in rising markets and not in bearish ones; it filed for bankruptcy in July 2022 owing more than 2.8 billion USD. The article does not discuss Luna or margin calls.
  - what it means for us: leverage and correlated bets turn a normal drawdown into a failure. Our risk per trade is 0.5%, heat is capped at 3, and the day/week limits are -3R and -6R: that is the right shape. See 'Hypothesis: cap the number of coins that can be open in the same direction (from C22)'.
  - limitations: one secondary article; figures are its estimates. CNBC returned 403 and Learnsignal 429, so neither is cited. Search results also mention a 27 June 2022 BVI liquidation order, which I did not open and do not cite.

### [C23] A systematic trader on process - not opened
- timestamp: 2026-10-29 15:45 UTC · source: Claude daily review 2026-10-29 · evidence: CLAIM: nothing was read, so nothing is claimed · confidence: low · strategy: - · asset: - · timeframe: - · regime: - · review: 2027-01-27
  - title / source: none. The plan asks for one long interview with a systematic or crypto trader.
  - URL: none. I searched and found a Toby Crabel interview article (Interactive Brokers) and a Better System Trader episode page, but the first returned 403 and the second showed no description, guest or date. I read no interview, so I cite nothing.
  - claim: none.
  - what it means for us: nothing yet. The item stays 'not studied'; try again with another source (the plan's question: how they decide an edge is dead and how they size positions).
  - limitations: no source opened. Search-result snippets are not evidence and are not recorded as a finding.

### [C24] A discretionary trader on risk - not opened
- timestamp: 2026-10-30 15:45 UTC · source: Claude daily review 2026-10-30 · evidence: CLAIM: nothing was read, so nothing is claimed · confidence: low · strategy: - · asset: - · timeframe: - · regime: - · review: 2027-01-28
  - title / source: none. The plan asks for one interview with a professional discretionary trader (who, where, when).
  - URL: none. I searched; the results were summaries of the Market Wizards books and trading-education pages. The one page I opened (turtletrader.com quotes) holds a few Richard Dennis and Michael Covel quotes but no interview and nothing on position size after losses. I read no interview and cite nothing.
  - claim: none.
  - what it means for us: nothing yet. The item stays 'not studied'. Plain words for the operator, from the engine's own limits (not from a source): the engine stops for the day at -3R and for the week at -6R, and risks 0.5% per trade.
  - limitations: no source opened. Names in search snippets (for example Schwartz, McKay, Lipschutz) are not evidence and are not recorded.

### [C25] A century of evidence on trend-following investing (Hurst, Ooi, Pedersen)
- timestamp: 2026-11-01 04:30 UTC · source: Claude weekly research 2026-11-01 · evidence: RESEARCH_FINDING: peer-reviewed journal article, publisher summary page opened (the PDF was not read) · confidence: medium · strategy: P13-TURTLE-C, donchian_breakout family · asset: futures markets, not crypto · timeframe: monthly · regime: - · review: 2027-01-30
  - title / source: Hurst, Ooi, Pedersen (2017), Journal of Portfolio Management, fall issue
  - URL: https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing (opened in this run)
  - claim: a time series momentum strategy (long markets with positive recent returns, short those with negative) built back to 1880 was consistently profitable over the next 110 years. The authors set out to test whether trend-following's recent strength was a fluke.
  - what it means for us: a long record behind the idea of the 4h trend and breakout cards (P13-TURTLE-C is in PAPER_TRADING, donchian_breakout-VEXIT-S4 and -FDISP too). It is the source a missing edge block for P13-TURTLE could name: trends persist, so late traders add fuel.
  - derived hypothesis: none new; the 4h breakout line already exists.
  - limitations: the page does not list the markets, Sharpe ratios or drawdowns, and says nothing about sideways markets. The data are monthly futures, not crypto 4h candles. The article is from 2017, so it cannot show whether the edge shrank since.

### [C26] Support for resistance: technical analysis and intraday exchange rates (Osler)
- timestamp: 2026-11-01 04:30 UTC · source: Claude weekly research 2026-11-01 · evidence: RESEARCH_FINDING: Federal Reserve Bank of New York economists' article, abstract page opened · confidence: medium · strategy: S5-SWEEP-MSS-FVG, S8-PDH-PDL-SWEEP · asset: exchange rates (not crypto) · timeframe: intraday · regime: - · review: 2027-01-30
  - title / source: Osler (2000), Economic Policy Review 6(2), Federal Reserve Bank of New York
  - URL: https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html (opened in this run)
  - claim: support and resistance levels given to customers by six firms active in the foreign exchange market 'help to predict intraday trend interruptions'. The predictive power varies across exchange rates and firms.
  - what it means for us: published levels do carry some information about where a move may pause. That is weaker than a claim that price reverses there. It supports treating levels as places to be careful, and keeping the SMC 'key level' cards in testing against their no-SMC twins.
  - derived hypothesis: none new.
  - limitations: only the abstract was opened; no hit rate, no currency pairs, no costs. Levels from professional firms are not the same as levels drawn by a retail trader on a chart. Crypto is not covered.

### [C27] Are investors reluctant to realize their losses? (Odean)
- timestamp: 2026-11-01 04:30 UTC · source: Claude weekly research 2026-11-01 · evidence: RESEARCH_FINDING: Journal of Finance article (1998), the author's own web page with the abstract opened; the journal page was not opened · confidence: medium · strategy: - · asset: US stocks (not crypto) · timeframe: - · regime: - · review: 2027-01-30
  - title / source: Odean (1998), Journal of Finance 53(5); journal and year are from a search result, the opened page does not state them
  - URL: https://faculty.haas.berkeley.edu/odean/papers/disposition/disposition.html (opened in this run)
  - claim: in the trading records of 10,000 accounts at a large discount broker, investors strongly prefer to sell winners over losers (the 'disposition effect'). Rebalancing and trading costs do not explain it, and later performance does not justify it.
  - what it means for us: the human habit is to cut winners early and hold losers. A system with fixed stops and targets avoids the second half but the first half still shows in our data: the fact sheet's closed signals include SUI 30m P01-BREAKOUT-V5 -0.64R with a best point of +1.791R, and BTC 4h ones that never passed +0.3R.
  - derived hypothesis: see 'Hypothesis: how many losing trades first reached +1R (from C27)' in memory/experiments.md.
  - limitations: US stock accounts from an earlier era; the page gives no years or proportions. It is a human habit, so it does not apply to a rule-based exit directly.

### [C28] The intraday dynamics of bitcoin (Eross, McGroarty, Urquhart, Wolfe)
- timestamp: 2026-11-01 04:30 UTC · source: Claude weekly research 2026-11-01 · evidence: RESEARCH_FINDING: peer-reviewed article, abstract page opened (full text not read) · confidence: medium · strategy: S7-SILVER-BULLET, all intraday cards · asset: BTC · timeframe: 5m · regime: - · review: 2027-01-30
  - title / source: Eross, McGroarty, Urquhart, Wolfe (2019), Research in International Business and Finance 49
  - URL: https://econpapers.repec.org/RePEc:eee:riibaf:v:49:y:2019:i:c:p:71-81 (opened in this run)
  - claim: four years of tick data from the leading bitcoin exchange (GMT timestamps, 5-minute bars): volume rises through the day and falls from about 4 pm until midnight; volatility is fairly steady but peaks around the opening hours of the three major stock markets; liquidity is highest at those opens and lowest in the early morning.
  - what it means for us: bitcoin does have a daily rhythm that follows the stock-market opens, which is the sort of thing a 'session' idea needs. It does not say a setup works better in a given hour, only that volume, volatility and liquidity differ by hour. See the 'Review: Trading sessions and weekends' record in memory/market_mechanics.md.
  - derived hypothesis: none new.
  - limitations: the abstract is a summary; the exact hours and sample years are not on the page. It does not address weekends. Old data (before 2019).

### [R4] freqtrade-strategies - re-check at commit f3340ce (HLHB, AwesomeMacd and the README)
- timestamp: 2026-11-01 04:30 UTC · source: https://github.com/freqtrade/freqtrade-strategies (HEAD = commit f3340ce11f5bdf62f598522e64d1f5638eaa13f5 per git ls-remote on 2026-11-01, unchanged since the 2026-09-25 record) · evidence: FACT: read in the project's files at that commit; the strategies themselves are UNVERIFIED_OPINION (no results published) · confidence: high for what the files say; low for their edge · strategy: R4-HLHB, R4-AOMACD · asset: - · timeframe: 4h, 1h · regime: - · review: 2027-01-30
  - opened: the repository front page, user_data/strategies/hlhb.py and user_data/strategies/berlinguyinca/AwesomeMacd.py at the commit above.
  - new points: (1) the README says the strategies are 'for educational purposes only' and 'mostly should serve as a starting point', and that results depend heavily on pairs, timeframe and timerange. (2) hlhb.py: 4h candles; entry when RSI(10) crosses 50, EMA 5 crosses EMA 10 and ADX is above 25. The file's price series is labelled 'hl2' but, in the page summary I got, it is an average of open and close; the queued card R4-HLHB uses the high-low midpoint. I did not see the file's lines myself, so this is unconfirmed. (3) AwesomeMacd.py: 1h candles; entry when MACD is above 0 and the Awesome Oscillator crosses above 0; the file credits Gert Wohlgemuth and says it was converted from a C# strategy in the Mynt project. Neither file publishes backtest results.
  - what we take (idea only): the two queued cards, R4-HLHB and R4-AOMACD, were added to the lab unchanged (the guard refuses a changed queue card). They carry factory literature and parent 'source: [R4] freqtrade-strategies'.
  - what we deliberately do NOT take: the files' code (nothing copied); their wide stops (about 32% and 25%) and ROI tables, which are tuned for a different risk model; their exits, which our engine replaces with an ATR stop and 2R / 3R targets.
  - licence: GPL-3.0 (ideas only).
  - hypothesis: none this week. The two earlier R4 cards (BBRSI, CLUC) both FAILED, so the expectation is low.

### P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-11-01 06:46 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-30
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'htf_up / htf_down' adds nothing to P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### R4-HLHB@1.0 - The 'HLHB' system: EMA 5 crosses EMA 10 while RSI(10) crosses 50 and ADX is above 25.
- timestamp: 2026-11-01 06:46 UTC · source: strategies_lab.yaml card R4-HLHB@1.0 · evidence: UNVERIFIED_OPINION: a community strategy file, published without evidence; tested here like any idea: not tested when recorded · confidence: untested idea · strategy: R4-HLHB v1.0 · asset: research coins · timeframe: 4h, 1h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2027-01-30
  - title / source: R4 freqtrade-strategies, file user_data/strategies/hlhb.py (commit f3340ce) - the idea rewritten in our building blocks; no code copied (GPL-3.0)
  - URL: https://github.com/freqtrade/freqtrade-strategies/blob/f3340ce11f5bdf62f598522e64d1f5638eaa13f5/user_data/strategies/hlhb.py
  - claim: When a fast EMA cross and an RSI cross of 50 happen together with ADX above 25, a new trend leg starts.
  - derived hypothesis (tested): R4-HLHB@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 4h, 1h
  - limitations: Two crosses on the same candle are rare - few trades; whipsaws when ADX is high but fading.
  - test results: `memory/strategy_registry.csv` / report section 3

### R4-AOMACD@1.0 - MACD above zero and the Awesome Oscillator crossing above zero.
- timestamp: 2026-11-01 06:46 UTC · source: strategies_lab.yaml card R4-AOMACD@1.0 · evidence: UNVERIFIED_OPINION: a community strategy file, published without evidence; tested here like any idea: not tested when recorded · confidence: untested idea · strategy: R4-AOMACD v1.0 · asset: research coins · timeframe: 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR · review: 2027-01-30
  - title / source: R4 freqtrade-strategies, file user_data/strategies/berlinguyinca/AwesomeMacd.py (commit f3340ce) - the idea rewritten in our building blocks; no code copied (GPL-3.0)
  - URL: https://github.com/freqtrade/freqtrade-strategies/blob/f3340ce11f5bdf62f598522e64d1f5638eaa13f5/user_data/strategies/berlinguyinca/AwesomeMacd.py
  - claim: When the Awesome Oscillator turns positive while MACD is already above zero, momentum resumes in the trend.
  - derived hypothesis (tested): R4-AOMACD@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR on 1h, 30m
  - limitations: Two lagging momentum indicators - late entries after the move is under way.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V4-S1@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-11-02 06:44 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V4-S1@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V4-S1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-31
  - title / source: engine rule-significance test: P01-BREAKOUT-V4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to P01-BREAKOUT-V4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P01-BREAKOUT-V4-S1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-S2@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-11-02 06:44 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-01-31
  - title / source: engine rule-significance test: TRD-H4-BREAKOUT@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to TRD-H4-BREAKOUT@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V5-FDISP@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-11-02 06:44 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V5-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V5-FDISP v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-01-31
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V5@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V5@1.0 loses on false_breakout (-0.44R a trade with it, +0.32R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V5-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-V3-FDISP@1.0 - V2 on 1H candles: the level is the 24-hour low / high (24 candles), the step count looks back 24 hours.
- timestamp: 2026-11-03 07:11 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V3-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V3-FDISP v1.0 · asset: research coins · timeframe: 1h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-02-01
  - title / source: engine failure lab: a repair of P11-MOMENTUM-V3@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P11-MOMENTUM-V3@1.0 loses on false_breakout (-0.44R a trade with it, +0.34R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P11-MOMENTUM-V3-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 1h
  - limitations: Later entries than 30m (the first step can be half over); fewer signals.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-11-04 06:56 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V2-FDISP-FNOTEXT v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-02
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V2-FDISP@1.0 for its loss tag overextended_entry
  - URL: none recorded
  - claim: P01-BREAKOUT-V2-FDISP@1.0 loses on overextended_entry (-0.01R a trade with it, +0.23R without). One change - no entry more than 2 ATR beyond the 20 EMA (not overextended) - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V2-FDISP-FNOTEXT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V4-S2@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-11-08 06:38 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-06
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'low <= ema(close,20) / high >= ema(close,20)' adds nothing to P02-EMA-PULLBACK-V4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P13-TURTLE-V3-S2@1.0 - V1, and the last 24 hours (6 candles) closed in the top 25% of their range, that range bigger than its 20-day average (a strong breakout day), and the coin above its own 200-day average (1200 candles).
- timestamp: 2026-11-09 07:06 UTC · source: strategies_lab.yaml card P13-TURTLE-V3-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P13-TURTLE-V3-S2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-02-07
  - title / source: engine rule-significance test: P13-TURTLE-V3@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'highest(high,6) - close <= 0.25 * (highest(high,6) - lowest(low,6))' adds nothing to P13-TURTLE-V3@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P13-TURTLE-V3-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 4h
  - limitations: Fewer trades; a weak-looking start of a real trend is skipped; the other V1 weaknesses.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-S3-S2@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-11-09 07:06 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S3-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S3-S2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-02-07
  - title / source: engine rule-significance test: TRD-H4-BREAKOUT-S3@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to TRD-H4-BREAKOUT-S3@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S3-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-V1-FRETEST@1.0 - 30m close below the 20-candle low with 1.5x volume, at least 3 of the operator's coins breaking down within 2 candles, BTC falling and this coin falling at least as hard as BTC (4 hours), only the 1st or 2nd breakdown step in 12 hours, RSI(14) still above 30 and price not more than 2.5 ATR below the EMA20 (longs mirrored).
- timestamp: 2026-11-09 07:06 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V1-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V1-FRETEST v1.0 · asset: research coins · timeframe: 30m · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-02-07
  - title / source: engine failure lab: a repair of P11-MOMENTUM-V1@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P11-MOMENTUM-V1@1.0 loses on false_breakout (-0.51R a trade with it, +0.39R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P11-MOMENTUM-V1-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 30m
  - limitations: Fake breaks when only a few coins move; a sudden reversal after a news spike; misses moves that start stretched (one huge candle).
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-V1-FRETEST-FDISP@1.0 - 30m close below the 20-candle low with 1.5x volume, at least 3 of the operator's coins breaking down within 2 candles, BTC falling and this coin falling at least as hard as BTC (4 hours), only the 1st or 2nd breakdown step in 12 hours, RSI(14) still above 30 and price not more than 2.5 ATR below the EMA20 (longs mirrored).
- timestamp: 2026-11-10 07:41 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V1-FRETEST-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V1-FRETEST-FDISP v1.0 · asset: research coins · timeframe: 30m · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-02-08
  - title / source: engine failure lab: a repair of P11-MOMENTUM-V1-FRETEST@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P11-MOMENTUM-V1-FRETEST@1.0 loses on false_breakout (-0.28R a trade with it, +0.29R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P11-MOMENTUM-V1-FRETEST-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 30m
  - limitations: Fake breaks when only a few coins move; a sudden reversal after a news spike; misses moves that start stretched (one huge candle).
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-S4-FDISP-FNOTEXT@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-11-11 07:00 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4-FDISP-FNOTEXT@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4-FDISP-FNOTEXT v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-02-09
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT-S4-FDISP@1.0 for its loss tag overextended_entry
  - URL: https://www.nber.org/papers/w25882
  - claim: donchian_breakout-VEXIT-S4-FDISP@1.0 loses on overextended_entry (+0.00R a trade with it, +0.23R without). One change - no entry more than 2 ATR beyond the 20 EMA (not overextended) - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4-FDISP-FNOTEXT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V2-FDISP-S1@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-11-15 07:06 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V2-FDISP-S1@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V2-FDISP-S1 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-13
  - title / source: engine rule-significance test: P01-BREAKOUT-V2-FDISP@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to P01-BREAKOUT-V2-FDISP@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P01-BREAKOUT-V2-FDISP-S1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P05-RANGE-REVERSAL-V4-S1@1.0 - In a range, the previous candle closed outside the Bollinger band with RSI extreme, and this candle closes back inside; exit at the middle band.
- timestamp: 2026-11-16 07:13 UTC · source: strategies_lab.yaml card P05-RANGE-REVERSAL-V4-S1@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P05-RANGE-REVERSAL-V4-S1 v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE, COMPRESSION · review: 2027-02-14
  - title / source: engine rule-significance test: P05-RANGE-REVERSAL-V4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'prev(close) < prev(bb_lower(close,20,2.0)) / prev(close) > prev(bb_upper(close,20,2.0))' adds nothing to P05-RANGE-REVERSAL-V4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P05-RANGE-REVERSAL-V4-S1@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE, COMPRESSION on 4h
  - limitations: Catches falling knives when a range breaks into a trend; the exit at the middle band often comes before 2R.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-FDISP-S2@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-11-16 07:13 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-FDISP-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-FDISP-S2 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-02-14
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-FDISP@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to donchian_breakout-VEXIT-FDISP@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-FDISP-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-FRETEST@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-11-16 07:13 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-FRETEST v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-02-14
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: donchian_breakout-VEXIT@1.0 loses on false_breakout (-0.36R a trade with it, +0.44R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V2-FRETEST@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-11-17 08:25 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V2-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V2-FRETEST v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-15
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V2@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V2@1.0 loses on false_breakout (-0.32R a trade with it, +0.52R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V2-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V2-FDISP-FRETEST@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-11-18 07:54 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V2-FDISP-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V2-FDISP-FRETEST v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-16
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V2-FDISP@1.0 for its loss tag overextended_entry
  - URL: none recorded
  - claim: P01-BREAKOUT-V2-FDISP@1.0 loses on overextended_entry (+0.01R a trade with it, +0.28R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V2-FDISP-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V4-S2@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-11-22 07:23 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V4-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V4-S2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-20
  - title / source: engine rule-significance test: P03-FIB-PULLBACK-V4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'low <= fib_500 / high >= fib_500' adds nothing to P03-FIB-PULLBACK-V4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P03-FIB-PULLBACK-V4-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V5-S2@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-11-23 08:07 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V5-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V5-S2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-21
  - title / source: engine rule-significance test: P03-FIB-PULLBACK-V5@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'low <= fib_500 / high >= fib_500' adds nothing to P03-FIB-PULLBACK-V5@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P03-FIB-PULLBACK-V5-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-11-23 08:07 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-21
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'low <= ema(close,20) / high >= ema(close,20)' adds nothing to P02-EMA-PULLBACK-V4-S6-FHTF-S4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S6-FHTF-S4-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-S4-FRETEST@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-11-23 08:07 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4-FRETEST v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-02-21
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT-S4@1.1 for its loss tag false_breakout
  - URL: https://www.nber.org/papers/w25882
  - claim: donchian_breakout-VEXIT-S4@1.1 loses on false_breakout (-0.33R a trade with it, +0.47R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V5-FRETEST@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-11-24 10:14 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V5-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V5-FRETEST v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-22
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V5@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V5@1.0 loses on false_breakout (-0.41R a trade with it, +0.33R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V5-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-V3-FRETEST@1.0 - V2 on 1H candles: the level is the 24-hour low / high (24 candles), the step count looks back 24 hours.
- timestamp: 2026-11-25 09:03 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V3-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V3-FRETEST v1.0 · asset: research coins · timeframe: 1h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-02-23
  - title / source: engine failure lab: a repair of P11-MOMENTUM-V3@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P11-MOMENTUM-V3@1.0 loses on false_breakout (-0.44R a trade with it, +0.34R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P11-MOMENTUM-V3-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 1h
  - limitations: Later entries than 30m (the first step can be half over); fewer signals.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-S4-FRETEST-S3@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-11-29 07:55 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4-FRETEST-S3@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-02-27
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-S4-FRETEST@1.0 without one entry rule
  - URL: https://www.nber.org/papers/w25882
  - claim: The rule 'volume > vol_sma(20) * 1.5 / volume > vol_sma(20) * 1.5' adds nothing to donchian_breakout-VEXIT-S4-FRETEST@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4-FRETEST-S3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-PULLBACK-S4@1.0 - Inside the 4H Donchian trend window: price dips to the EMA20 and closes back above it with a bullish candle (shorts mirrored); limit entry 0.25 ATR below the close.
- timestamp: 2026-11-30 08:56 UTC · source: strategies_lab.yaml card TRD-H4-PULLBACK-S4@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-PULLBACK-S4 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-02-28
  - title / source: engine rule-significance test: TRD-H4-PULLBACK@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > open / close < open' adds nothing to TRD-H4-PULLBACK@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-PULLBACK-S4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Only trades while a 4H breakout is active (a few windows a month per coin); on 5m most stops are too close for the fee cap; the limit misses pullbacks that turn at once.
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V4-S2-S1@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-11-30 08:56 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V4-S2-S1@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V4-S2-S1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-02-28
  - title / source: engine rule-significance test: P03-FIB-PULLBACK-V4-S2@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'fib_dir > 0 / fib_dir < 0' adds nothing to P03-FIB-PULLBACK-V4-S2@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P03-FIB-PULLBACK-V4-S2-S1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-S4-FDISP-FRETEST@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-11-30 08:56 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4-FDISP-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-02-28
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT-S4-FDISP@1.0 for its loss tag false_breakout
  - URL: https://www.nber.org/papers/w25882
  - claim: donchian_breakout-VEXIT-S4-FDISP@1.0 loses on false_breakout (-0.28R a trade with it, +0.47R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4-FDISP-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V5-FDISP-FRETEST@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-12-01 11:14 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V5-FDISP-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V5-FDISP-FRETEST v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-01
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V5-FDISP@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V5-FDISP@1.0 loses on false_breakout (-0.42R a trade with it, +0.28R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V5-FDISP-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-FDISP-FRETEST@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-12-01 16:35 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-FDISP-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-FDISP-FRETEST v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-03-01
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT-FDISP@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: donchian_breakout-VEXIT-FDISP@1.0 loses on false_breakout (-0.30R a trade with it, +0.41R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-FDISP-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-PULLBACK-S4-S2@1.0 - Inside the 4H Donchian trend window: price dips to the EMA20 and closes back above it with a bullish candle (shorts mirrored); limit entry 0.25 ATR below the close.
- timestamp: 2026-12-05 08:21 UTC · source: strategies_lab.yaml card TRD-H4-PULLBACK-S4-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-PULLBACK-S4-S2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-03-05
  - title / source: engine rule-significance test: TRD-H4-PULLBACK-S4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'low <= ema(close,20) / high >= ema(close,20)' adds nothing to TRD-H4-PULLBACK-S4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-PULLBACK-S4-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Only trades while a 4H breakout is active (a few windows a month per coin); on 5m most stops are too close for the fee cap; the limit misses pullbacks that turn at once.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-S4-FRETEST-S4@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-12-07 08:52 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4-FRETEST-S4@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-03-07
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-S4-FRETEST@1.0 without one entry rule
  - URL: https://www.nber.org/papers/w25882
  - claim: The rule '(close / shift(close,126) - 1) * 100 > btc_ret(126) / (close / shift(close,126) - 1) * 100 < btc_ret(126)' adds nothing to donchian_breakout-VEXIT-S4-FRETEST@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4-FRETEST-S4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-FDISP-S1@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-12-07 08:52 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-FDISP-S1@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-FDISP-S1 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-03-07
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-FDISP@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'htf_up / htf_down' adds nothing to donchian_breakout-VEXIT-FDISP@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-FDISP-S1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P11-MOMENTUM-V3-FDISP-FRETEST@1.0 - V2 on 1H candles: the level is the 24-hour low / high (24 candles), the step count looks back 24 hours.
- timestamp: 2026-12-07 08:52 UTC · source: strategies_lab.yaml card P11-MOMENTUM-V3-FDISP-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P11-MOMENTUM-V3-FDISP-FRETEST v1.0 · asset: research coins · timeframe: 1h · regime: STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR · review: 2027-03-07
  - title / source: engine failure lab: a repair of P11-MOMENTUM-V3-FDISP@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P11-MOMENTUM-V3-FDISP@1.0 loses on false_breakout (-0.40R a trade with it, +0.31R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P11-MOMENTUM-V3-FDISP-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, RANGE, HIGH_VOL_RANGE, WEAK_BEAR, STRONG_BEAR, EXPANSION, COMPRESSION, TRANSITION, UNCLEAR on 1h
  - limitations: Later entries than 30m (the first step can be half over); fewer signals.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-FDISP-S1-FRETEST@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-12-08 11:01 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-FDISP-S1-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-03-08
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT-FDISP-S1@1.0 for its loss tag overextended_entry
  - URL: none recorded
  - claim: donchian_breakout-VEXIT-FDISP-S1@1.0 loses on overextended_entry (+0.23R a trade with it, +0.59R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-FDISP-S1-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-FDISP-S1-FNOTEXT@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-12-09 11:55 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-FDISP-S1-FNOTEXT@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-03-09
  - title / source: engine failure lab: a repair of donchian_breakout-VEXIT-FDISP-S1@1.0 for its loss tag overextended_entry
  - URL: none recorded
  - claim: donchian_breakout-VEXIT-FDISP-S1@1.0 loses on overextended_entry (+0.23R a trade with it, +0.59R without). One change - no entry more than 2 ATR beyond the 20 EMA (not overextended) - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): donchian_breakout-VEXIT-FDISP-S1-FNOTEXT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### RANGE-CHANNEL-RECLAIM@1.0 - RANGE-CHANNEL-RECLAIM
- timestamp: 2026-12-10 13:56 UTC · source: strategies_lab.yaml card RANGE-CHANNEL-RECLAIM@1.0 · evidence: HYPOTHESIS: forward results pending: not tested when recorded · confidence: untested idea · strategy: RANGE-CHANNEL-RECLAIM v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE · review: 2027-03-10
  - title / source: Schwab, How to Read Stock Charts and Trading Patterns
  - URL: https://international.schwab.com/story/how-to-read-stock-charts-and-trading-patterns
  - claim: A failed break of the previous 20-bar extreme in a four-hour range may revert toward its center.
  - derived hypothesis (tested): RANGE-CHANNEL-RECLAIM@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE on 4h
  - limitations: A transition into a trend can produce repeated failed reversals. Fees can consume small moves.
  - test results: `memory/strategy_registry.csv` / report section 3

### RANGE-BAND-REENTRY@1.0 - RANGE-BAND-REENTRY
- timestamp: 2026-12-10 13:56 UTC · source: strategies_lab.yaml card RANGE-BAND-REENTRY@1.0 · evidence: HYPOTHESIS: forward results pending: not tested when recorded · confidence: untested idea · strategy: RANGE-BAND-REENTRY v1.0 · asset: research coins · timeframe: 4h · regime: RANGE, HIGH_VOL_RANGE · review: 2027-03-10
  - title / source: John Bollinger, Bollinger Band Rules
  - URL: https://www.bollingerbands.com/bollinger-band-rules
  - claim: A close back inside the band after an outside close in a four-hour range may revert toward its moving average.
  - derived hypothesis (tested): RANGE-BAND-REENTRY@1.0 makes money after fees in regimes RANGE, HIGH_VOL_RANGE on 4h
  - limitations: A transition into a trend can produce repeated failed reversals. Fees can consume small moves.
  - test results: `memory/strategy_registry.csv` / report section 3

### P07-SQUEEZE-RETEST-V1-S2@1.0 - After a Bollinger squeeze (width in its lowest 20%), price breaks the 20-candle range, comes back to the broken level and closes above it again with a green candle (shorts mirrored).
- timestamp: 2026-12-13 05:51 UTC · source: strategies_lab.yaml card P07-SQUEEZE-RETEST-V1-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P07-SQUEEZE-RETEST-V1-S2 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-13
  - title / source: engine rule-significance test: P07-SQUEEZE-RETEST-V1@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'retest_up / retest_down' adds nothing to P07-SQUEEZE-RETEST-V1@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P07-SQUEEZE-RETEST-V1-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Few signals (a squeeze, a breakout AND a retest); a deep retest is often a failed breakout.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V4-S1@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-12-14 01:16 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S1@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S1 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-14
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'ema(close,20) > ema(close,50) / ema(close,20) < ema(close,50)' adds nothing to P02-EMA-PULLBACK-V4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-FDISP-S1-S1@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-12-14 01:16 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-FDISP-S1-S1@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-FDISP-S1-S1 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-03-14
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-FDISP-S1@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to donchian_breakout-VEXIT-FDISP-S1@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-FDISP-S1-S1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V4-FRETEST@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-12-14 01:16 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V4-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V4-FRETEST v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-14
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V4@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V4@1.0 loses on false_breakout (-0.14R a trade with it, +0.59R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V4-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V1-FRETEST@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-12-15 01:20 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V1-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V1-FRETEST v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-15
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V1@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V1@1.0 loses on false_breakout (-0.14R a trade with it, +0.56R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V1-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P04-MACD-SUPERTREND-V1-FRETEST@1.0 - Supertrend(10,3) is up and the MACD line crosses above its signal line while above zero (shorts mirrored); exit when the Supertrend flips.
- timestamp: 2026-12-16 08:26 UTC · source: strategies_lab.yaml card P04-MACD-SUPERTREND-V1-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P04-MACD-SUPERTREND-V1-FRETEST v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-16
  - title / source: engine failure lab: a repair of P04-MACD-SUPERTREND-V1@1.0 for its loss tag overextended_entry
  - URL: none recorded
  - claim: P04-MACD-SUPERTREND-V1@1.0 loses on overextended_entry (-0.07R a trade with it, +0.28R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P04-MACD-SUPERTREND-V1-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Lagging indicators: entries come after part of the move; many whipsaws when the trend is flat.
  - test results: `memory/strategy_registry.csv` / report section 3

### P02-EMA-PULLBACK-V4-S1-S5@1.0 - In a trend (EMA20 above EMA50) price dips to the 20 EMA and closes back above it with RSI 40-65, above the VWAP anchored at the last swing low (shorts mirrored).
- timestamp: 2026-12-20 01:16 UTC · source: strategies_lab.yaml card P02-EMA-PULLBACK-V4-S1-S5@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P02-EMA-PULLBACK-V4-S1-S5 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-20
  - title / source: engine rule-significance test: P02-EMA-PULLBACK-V4-S1@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'rsi(close,14) < 65 / rsi(close,14) > 100 - 65' adds nothing to P02-EMA-PULLBACK-V4-S1@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P02-EMA-PULLBACK-V4-S1-S5@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Fails in ranges (every EMA touch looks like a pullback); late in a trend the bounce is often the last one.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-12-21 01:20 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V2-FDISP-FRETEST-S1 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-21
  - title / source: engine rule-significance test: P01-BREAKOUT-V2-FDISP-FRETEST@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > prev(highest(high,20)) / close < prev(lowest(low,20))' adds nothing to P01-BREAKOUT-V2-FDISP-FRETEST@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P01-BREAKOUT-V2-FDISP-FRETEST-S1@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 1h, 30m, 15m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-PULLBACK-S3@1.0 - Inside the 4H Donchian trend window: price dips to the EMA20 and closes back above it with a bullish candle (shorts mirrored); limit entry 0.25 ATR below the close.
- timestamp: 2026-12-21 01:20 UTC · source: strategies_lab.yaml card TRD-H4-PULLBACK-S3@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-PULLBACK-S3 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-03-21
  - title / source: engine rule-significance test: TRD-H4-PULLBACK@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > ema(close,20) / close < ema(close,20)' adds nothing to TRD-H4-PULLBACK@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-PULLBACK-S3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Only trades while a 4H breakout is active (a few windows a month per coin); on 5m most stops are too close for the fee cap; the limit misses pullbacks that turn at once.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V3-FRETEST@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-12-21 01:20 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V3-FRETEST@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V3-FRETEST v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-21
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V3@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V3@1.0 loses on false_breakout (-0.13R a trade with it, +0.67R without). One change - wait for a retest: limit order 0.5 ATR back from the signal close, valid 5 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V3-FRETEST@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### P04-MACD-SUPERTREND-V1-FRETEST-FNOTEXT@1.0 - Supertrend(10,3) is up and the MACD line crosses above its signal line while above zero (shorts mirrored); exit when the Supertrend flips.
- timestamp: 2026-12-22 01:16 UTC · source: strategies_lab.yaml card P04-MACD-SUPERTREND-V1-FRETEST-FNOTEXT@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P04-MACD-SUPERTREND-V1-FRETEST-FNOTEXT v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-22
  - title / source: engine failure lab: a repair of P04-MACD-SUPERTREND-V1-FRETEST@1.0 for its loss tag overextended_entry
  - URL: none recorded
  - claim: P04-MACD-SUPERTREND-V1-FRETEST@1.0 loses on overextended_entry (-0.13R a trade with it, +0.27R without). One change - no entry more than 2 ATR beyond the 20 EMA (not overextended) - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P04-MACD-SUPERTREND-V1-FRETEST-FNOTEXT@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Lagging indicators: entries come after part of the move; many whipsaws when the trend is flat.
  - test results: `memory/strategy_registry.csv` / report section 3

### P01-BREAKOUT-V3-FDISP@1.0 - Price closes above the highest high of the last 20 candles with 1.5x volume and ADX above 20 (shorts: below the lowest low).
- timestamp: 2026-12-23 01:16 UTC · source: strategies_lab.yaml card P01-BREAKOUT-V3-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P01-BREAKOUT-V3-FDISP v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-23
  - title / source: engine failure lab: a repair of P01-BREAKOUT-V3@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: P01-BREAKOUT-V3@1.0 loses on false_breakout (-0.13R a trade with it, +0.67R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): P01-BREAKOUT-V3-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-PULLBACK-S3-S2@1.0 - Inside the 4H Donchian trend window: price dips to the EMA20 and closes back above it with a bullish candle (shorts mirrored); limit entry 0.25 ATR below the close.
- timestamp: 2026-12-27 01:26 UTC · source: strategies_lab.yaml card TRD-H4-PULLBACK-S3-S2@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-PULLBACK-S3-S2 v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-03-27
  - title / source: engine rule-significance test: TRD-H4-PULLBACK-S3@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'low <= ema(close,20) / high >= ema(close,20)' adds nothing to TRD-H4-PULLBACK-S3@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): TRD-H4-PULLBACK-S3-S2@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Only trades while a 4H breakout is active (a few windows a month per coin); on 5m most stops are too close for the fee cap; the limit misses pullbacks that turn at once.
  - test results: `memory/strategy_registry.csv` / report section 3

### P03-FIB-PULLBACK-V4-S4@1.0 - After an up-leg, price retraces into the 50% - 61.8% Fibonacci zone and closes back up above 61.8% with a green candle, EMA20 above EMA50; stop below 78.6% (shorts mirrored).
- timestamp: 2026-12-28 01:26 UTC · source: strategies_lab.yaml card P03-FIB-PULLBACK-V4-S4@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: P03-FIB-PULLBACK-V4-S4 v1.0 · asset: research coins · timeframe: 4h · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION · review: 2027-03-28
  - title / source: engine rule-significance test: P03-FIB-PULLBACK-V4@1.0 without one entry rule
  - URL: none recorded
  - claim: The rule 'close > open / close < open' adds nothing to P03-FIB-PULLBACK-V4@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): P03-FIB-PULLBACK-V4-S4@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION on 4h
  - limitations: The 'right' swing is ambiguous; in a real reversal the 61.8% breaks; first tested here (Fibonacci building blocks existed but were never used).
  - test results: `memory/strategy_registry.csv` / report section 3

### donchian_breakout-VEXIT-S4-FDISP-S3@1.0 - Turtle-style breakout: price closes above the highest high of the last 20 candles with strong volume.
- timestamp: 2026-12-28 01:26 UTC · source: strategies_lab.yaml card donchian_breakout-VEXIT-S4-FDISP-S3@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: donchian_breakout-VEXIT-S4-FDISP-S3 v1.0 · asset: research coins · timeframe: 4h, 1h, 30m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION · review: 2027-03-28
  - title / source: engine rule-significance test: donchian_breakout-VEXIT-S4-FDISP@1.0 without one entry rule
  - URL: https://www.nber.org/papers/w25882
  - claim: The rule 'volume > vol_sma(20) * 1.5 / volume > vol_sma(20) * 1.5' adds nothing to donchian_breakout-VEXIT-S4-FDISP@1.0: the simpler card without it should do at least as well on new data (fewer rules = less room for overfitting).
  - derived hypothesis (tested): donchian_breakout-VEXIT-S4-FDISP-S3@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION on 4h, 1h, 30m
  - limitations: Many false breakouts in chop; wide stops; most of the profit comes from a few big trends.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-S3-FRVOL@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-12-28 01:26 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S3-FRVOL@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S3-FRVOL v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-03-28
  - title / source: engine failure lab: a repair of TRD-H4-BREAKOUT-S3@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: TRD-H4-BREAKOUT-S3@1.0 loses on false_breakout (-0.23R a trade with it, +0.57R without). One change - volume at least 1.5x normal on the signal candle - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S3-FRVOL@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-S3-FRVOL-FDISP@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-12-29 01:21 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S3-FRVOL-FDISP@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S3-FRVOL-FDISP v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-03-29
  - title / source: engine failure lab: a repair of TRD-H4-BREAKOUT-S3-FRVOL@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: TRD-H4-BREAKOUT-S3-FRVOL@1.0 loses on false_breakout (-0.26R a trade with it, +0.53R without). One change - a strong candle (displacement) in the trade direction within the last 3 candles - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S3-FRVOL-FDISP@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3

### TRD-H4-BREAKOUT-S3-FDISP-FRVOL@1.0 - Inside the 4H Donchian trend window: a close above the previous 20-candle high with 1.5x volume (shorts mirrored); limit entry at the close.
- timestamp: 2026-12-30 01:15 UTC · source: strategies_lab.yaml card TRD-H4-BREAKOUT-S3-FDISP-FRVOL@1.0 · evidence: BACKTEST_EVIDENCE: not tested when recorded · confidence: untested idea · strategy: TRD-H4-BREAKOUT-S3-FDISP-FRVOL v1.0 · asset: research coins · timeframe: 1h, 30m, 15m, 5m · regime: STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION · review: 2027-03-30
  - title / source: engine failure lab: a repair of TRD-H4-BREAKOUT-S3-FDISP@1.0 for its loss tag false_breakout
  - URL: none recorded
  - claim: TRD-H4-BREAKOUT-S3-FDISP@1.0 loses on false_breakout (-0.07R a trade with it, +0.70R without). One change - volume at least 1.5x normal on the signal candle - should remove part of those losses and keep the rest.
  - derived hypothesis (tested): TRD-H4-BREAKOUT-S3-FDISP-FRVOL@1.0 makes money after fees in regimes STRONG_BULL, WEAK_BULL, STRONG_BEAR, WEAK_BEAR, EXPANSION, COMPRESSION, RANGE, TRANSITION on 1h, 30m, 15m, 5m
  - limitations: Buys strength after a move: late entries in an old 4H trend; the limit at the close misses breakouts that never look back.
  - test results: `memory/strategy_registry.csv` / report section 3
