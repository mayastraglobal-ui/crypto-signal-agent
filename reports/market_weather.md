# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-02 08:11 UTC): **Range day** - No trend: price moves sideways between levels on 4H and 1H.
- coins: BTC downtrend on the daily chart (not confirmed), ETH downtrend on the daily chart (not confirmed), SOL choppy, XRP downtrend on the daily chart (not confirmed), ZEC downtrend on the daily chart (not confirmed)
- fits: waiting - the trend strategies don't trade a range · avoid: breakout trades without a retest; trend trades
- BTC: daily price trend DOWN · -23.8% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H RANGE (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H RANGE)); volatility high (higher than 92% of the last year); usual 24h move ±1.5%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0048%/8h, OI -2.0% 24h)
- ETH: daily price trend DOWN · -26.9% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H RANGE (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H RANGE)); volatility high (higher than 84% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±4.2%; crowding neutral (funding +0.0018%/8h, OI -5.8% 24h)
- SOL: daily price trend SIDEWAYS · -23.3% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H UNCLEAR)); volatility normal (higher than 67% of the last year); usual 24h move ±2.1%, 8 of 10 similar days within ±4.6%; crowding neutral (funding +0.0045%/8h, OI -0.8% 24h)
- XRP: daily price trend DOWN · -24.3% in 30 days; 1D WEAK_BEAR / 4H COMPRESSION / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H COMPRESSION, 1H UNCLEAR)); volatility normal (higher than 70% of the last year); usual 24h move ±1.6%, 8 of 10 similar days within ±3.7%; crowding neutral (funding +0.0017%/8h, OI +0.0% 24h)
- ZEC: daily price trend DOWN · -33.0% in 30 days · lower highs and lower lows; 1D WEAK_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility normal (higher than 79% of the last year); usual 24h move ±3.6%, 8 of 10 similar days within ±7.5%; crowding neutral (funding +0.0041%/8h, OI -6.9% 24h)
- altcoins vs BTC (24h, median): +0.0%
- BTC dominance (CoinGecko): 57.76%, 24h -0.86 pt, 7d +0.06 pt - BTC down + BTC.D down: altcoins falling less than BTC
- event: US jobs report / Employment Situation (Nov data) 2026-12-04 13:30 UTC
- warning: BTC's daily range is high (top 8% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
