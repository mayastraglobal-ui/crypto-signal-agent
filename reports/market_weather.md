# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-15 21:54 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH downtrend on the daily chart (not confirmed), SOL trend down, XRP downtrend on the daily chart (not confirmed), ZEC trend down
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -28.7% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility extreme (higher than 99% of the last year); usual 24h move ±1.2%, 8 of 10 all days within ±2.6%; crowding neutral (funding +0.0036%/8h, OI -3.2% 24h)
- ETH: daily price trend DOWN · -21.7% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility extreme (higher than 96% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±4.4%; crowding neutral (funding +0.0000%/8h, OI -1.2% 24h)
- SOL: daily price trend DOWN · -20.5% in 30 days; 1D STRONG_BEAR / 4H WEAK_BEAR / 1H TRANSITION (1D/4H bearish, 1W TRANSITION); volatility high (higher than 95% of the last year); usual 24h move ±2.8%, 8 of 10 similar days within ±5.9%; crowding neutral (funding +0.0002%/8h, OI +0.0% 24h)
- XRP: daily price trend DOWN · -18.4% in 30 days; 1D STRONG_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility high (higher than 92% of the last year); usual 24h move ±2.0%, 8 of 10 similar days within ±5.1%; crowding neutral (funding -0.0003%/8h, OI -1.8% 24h)
- ZEC: daily price trend DOWN · -26.7% in 30 days; 1D UNCLEAR / 4H STRONG_BEAR / 1H WEAK_BEAR (4H/1H bearish, 1W TRANSITION); volatility extreme (higher than 95% of the last year); usual 24h move ±3.9%, 8 of 10 similar days within ±9.6%; crowding neutral (funding +0.0093%/8h, OI -6.7% 24h)
- altcoins vs BTC (24h, median): +0.9%
- BTC dominance (CoinGecko): 53.57%, 24h -0.41 pt, 7d -0.74 pt - BTC down + BTC.D down: altcoins falling less than BTC
- warning: BTC's daily range is extreme (top 1% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
