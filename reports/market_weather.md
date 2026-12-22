# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-22 21:11 UTC): **Range day** - No trend: price moves sideways between levels on 4H and 1H.
- coins: BTC downtrend on the daily chart (not confirmed), ETH trend down, SOL trend down, XRP downtrend on the daily chart (not confirmed), ZEC bounce in a downtrend (daily)
- fits: waiting - the trend strategies don't trade a range · avoid: breakout trades without a retest; trend trades
- BTC: daily price trend DOWN · -25.2% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H RANGE (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H RANGE)); volatility high (higher than 88% of the last year); usual 24h move ±1.5%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0065%/8h, OI +1.9% 24h)
- ETH: daily price trend SIDEWAYS · -11.8% in 30 days; 1D WEAK_BEAR / 4H WEAK_BEAR / 1H UNCLEAR (1D/4H bearish, 1W WEAK_BEAR); volatility normal (higher than 79% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±4.1%; crowding neutral (funding +0.0006%/8h, OI -0.0% 24h)
- SOL: daily price trend DOWN · -17.5% in 30 days; 1D WEAK_BEAR / 4H WEAK_BEAR / 1H UNCLEAR (1D/4H bearish, 1W TRANSITION); volatility normal (higher than 64% of the last year); usual 24h move ±2.2%, 8 of 10 similar days within ±4.6%; crowding neutral (funding +0.0020%/8h, OI +1.9% 24h)
- XRP: daily price trend DOWN · -19.1% in 30 days; 1D WEAK_BEAR / 4H TRANSITION / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H TRANSITION, 1H UNCLEAR)); volatility normal (higher than 51% of the last year); usual 24h move ±1.6%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0010%/8h, OI -1.4% 24h)
- ZEC: daily price trend DOWN · -21.8% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H EXPANSION (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H EXPANSION)); volatility normal (higher than 48% of the last year); usual 24h move ±3.4%, 8 of 10 similar days within ±7.3%; crowding neutral (funding -0.0055%/8h, OI +20.1% 24h)
- altcoins vs BTC (24h, median): -1.1%
- BTC dominance (CoinGecko): 53.83%, 24h +0.82 pt, 7d +0.26 pt - BTC up + BTC.D up: BTC leads, altcoins lag
- event: US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC
- event: US PCE / Personal Income and Outlays (Nov data) 2026-12-23 13:30 UTC
- warning: High-impact event within 24 hours: no new trades from 1 hour before to 1 hour after.
- warning: BTC's daily range is high (top 12% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
