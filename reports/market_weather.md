# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-13 23:16 UTC): **Range day** - No trend: price moves sideways between levels on 4H and 1H.
- coins: BTC downtrend on the daily chart (not confirmed), ETH downtrend on the daily chart (not confirmed), SOL downtrend on the daily chart (not confirmed), XRP downtrend on the daily chart (not confirmed), ZEC downtrend on the daily chart (not confirmed)
- fits: waiting - the trend strategies don't trade a range · avoid: breakout trades without a retest; trend trades
- BTC: daily price trend DOWN · -33.4% in 30 days; 1D STRONG_BEAR / 4H COMPRESSION / 1H RANGE (timeframes disagree (1D STRONG_BEAR, 4H COMPRESSION, 1H RANGE)); volatility extreme (higher than 98% of the last year); usual 24h move ±1.2%, 8 of 10 all days within ±2.6%; crowding neutral (funding -0.0035%/8h, OI -55.9% 24h)
- ETH: daily price trend DOWN · -27.8% in 30 days; 1D STRONG_BEAR / 4H COMPRESSION / 1H RANGE (timeframes disagree (1D STRONG_BEAR, 4H COMPRESSION, 1H RANGE)); volatility high (higher than 93% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±3.9%; crowding neutral (funding +0.0017%/8h, OI -67.0% 24h)
- SOL: daily price trend DOWN · -30.1% in 30 days; 1D STRONG_BEAR / 4H TRANSITION / 1H COMPRESSION (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H COMPRESSION)); volatility high (higher than 95% of the last year); usual 24h move ±2.8%, 8 of 10 similar days within ±5.7%; crowding neutral (funding -0.0047%/8h, OI -67.0% 24h)
- XRP: daily price trend DOWN · -25.3% in 30 days; 1D STRONG_BEAR / 4H COMPRESSION / 1H RANGE (timeframes disagree (1D STRONG_BEAR, 4H COMPRESSION, 1H RANGE)); volatility high (higher than 91% of the last year); usual 24h move ±2.2%, 8 of 10 similar days within ±5.2%; crowding neutral (funding +0.0035%/8h, OI -62.1% 24h)
- ZEC: daily price trend DOWN · -25.3% in 30 days; 1D UNCLEAR / 4H UNCLEAR / 1H COMPRESSION (timeframes disagree (1D UNCLEAR, 4H UNCLEAR, 1H COMPRESSION)); volatility high (higher than 91% of the last year); usual 24h move ±3.5%, 8 of 10 similar days within ±8.6%; crowding neutral (funding +0.0100%/8h, OI -63.6% 24h)
- altcoins vs BTC (24h, median): +0.7%
- BTC dominance (CoinGecko): 55.21%, 24h +0.89 pt, 7d +1.52 pt - BTC up + BTC.D up: BTC leads, altcoins lag
- warning: BTC's daily range is extreme (top 2% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
