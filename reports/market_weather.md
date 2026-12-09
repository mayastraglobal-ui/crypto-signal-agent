# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-09 12:41 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH trend down, SOL downtrend on the daily chart (not confirmed), XRP downtrend on the daily chart (not confirmed), ZEC downtrend on the daily chart (not confirmed)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -36.8% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H TRANSITION / 1H RANGE (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H RANGE)); volatility extreme (higher than 98% of the last year); usual 24h move ±1.2%, 8 of 10 all days within ±2.6%; crowding neutral (funding +0.0007%/8h, OI -1.9% 24h)
- ETH: daily price trend DOWN · -32.8% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H WEAK_BEAR / 1H COMPRESSION (1D/4H bearish, 1W WEAK_BEAR); volatility high (higher than 95% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±3.9%; crowding neutral (funding -0.0036%/8h, OI +1.5% 24h)
- SOL: daily price trend DOWN · -31.0% in 30 days · lower highs and lower lows; 1D WEAK_BEAR / 4H TRANSITION / 1H RANGE (timeframes disagree (1D WEAK_BEAR, 4H TRANSITION, 1H RANGE)); volatility high (higher than 95% of the last year); usual 24h move ±2.7%, 8 of 10 similar days within ±5.7%; crowding neutral (funding +0.0029%/8h, OI -3.8% 24h)
- XRP: daily price trend DOWN · -29.1% in 30 days · lower highs and lower lows; 1D STRONG_BEAR / 4H TRANSITION / 1H RANGE (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H RANGE)); volatility high (higher than 92% of the last year); usual 24h move ±2.1%, 8 of 10 similar days within ±5.1%; crowding neutral (funding +0.0012%/8h, OI -5.8% 24h)
- ZEC: daily price trend DOWN · -36.6% in 30 days; 1D UNCLEAR / 4H RANGE / 1H COMPRESSION (timeframes disagree (1D UNCLEAR, 4H RANGE, 1H COMPRESSION)); volatility high (higher than 92% of the last year); usual 24h move ±3.4%, 8 of 10 similar days within ±8.6%; crowding neutral (funding +0.0006%/8h, OI +1.1% 24h)
- altcoins vs BTC (24h, median): -1.7%
- BTC dominance (CoinGecko): 55.94%, 24h +0.55 pt, 7d -1.76 pt - BTC up + BTC.D up: BTC leads, altcoins lag
- event: FOMC decision (Dec 8-9 meeting) + press conference 2026-12-09 19:00 UTC
- event: US CPI (Nov data) 2026-12-10 13:30 UTC
- warning: High-impact event within 24 hours: no new trades from 1 hour before to 1 hour after.
- warning: BTC's daily range is extreme (top 2% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
