# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-10 07:00 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH downtrend on the daily chart (not confirmed), SOL downtrend on the daily chart (not confirmed), SUI downtrend on the daily chart (not confirmed), XRP downtrend on the daily chart (not confirmed), ZEC range
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -33.1% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H TRANSITION / 1H UNCLEAR (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H UNCLEAR)); volatility extreme (higher than 98% of the last year); usual 24h move ±2.0%, 8 of 10 similar days within ±4.5%; crowding neutral (funding -0.0036%/8h, OI +0.9% 24h)
- ETH: daily price trend DOWN · -29.3% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H UNCLEAR / 1H RANGE (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H RANGE)); volatility high (higher than 94% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±3.9%; crowding neutral (funding -0.0047%/8h, OI +1.0% 24h)
- SOL: daily price trend DOWN · -28.1% in 30 days · lower highs and lower lows; 1D WEAK_BEAR / 4H TRANSITION / 1H RANGE (timeframes disagree (1D WEAK_BEAR, 4H TRANSITION, 1H RANGE)); volatility high (higher than 94% of the last year); usual 24h move ±2.6%, 8 of 10 similar days within ±5.0%; crowding neutral (funding -0.0024%/8h, OI -2.2% 24h)
- SUI: daily price trend DOWN · -29.0% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H TRANSITION / 1H RANGE (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H RANGE)); volatility normal (higher than 73% of the last year); usual 24h move ±2.7%, 8 of 10 similar days within ±5.5%; crowding neutral (funding -0.0093%/8h, OI +2.0% 24h)
- XRP: daily price trend DOWN · -25.8% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H TRANSITION / 1H RANGE (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H RANGE)); volatility high (higher than 92% of the last year); usual 24h move ±2.1%, 8 of 10 similar days within ±5.2%; crowding neutral (funding +0.0010%/8h, OI -2.2% 24h)
- ZEC: daily price trend SIDEWAYS · -31.7% in 30 days; 1D UNCLEAR / 4H RANGE / 1H RANGE (timeframes disagree (1D UNCLEAR, 4H RANGE, 1H RANGE)); volatility high (higher than 89% of the last year); usual 24h move ±3.4%, 8 of 10 similar days within ±8.3%; crowding neutral (funding +0.0070%/8h, OI +5.5% 24h)
- altcoins vs BTC (24h, median): +1.5%
- BTC dominance (CoinGecko): 54.64%, 24h -0.12 pt, 7d -2.44 pt - BTC.D flat - no clear rotation between BTC and the altcoins
- event: US CPI (Nov data) 2026-12-10 13:30 UTC
- warning: High-impact event within 24 hours: no new trades from 1 hour before to 1 hour after.
- warning: BTC's daily range is extreme (top 2% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
