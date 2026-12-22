# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-22 22:11 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC bounce in a downtrend (daily), ETH trend down, SOL trend down, XRP downtrend on the daily chart (not confirmed)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -25.2% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H EXPANSION (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H EXPANSION)); volatility high (higher than 88% of the last year); usual 24h move ±1.5%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0065%/8h, OI +3.0% 24h)
- ETH: daily price trend SIDEWAYS · -11.8% in 30 days; 1D WEAK_BEAR / 4H WEAK_BEAR / 1H UNCLEAR (1D/4H bearish, 1W WEAK_BEAR); volatility normal (higher than 79% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±4.1%; crowding neutral (funding +0.0006%/8h, OI -0.9% 24h)
- SOL: daily price trend DOWN · -17.5% in 30 days; 1D WEAK_BEAR / 4H WEAK_BEAR / 1H TRANSITION (1D/4H bearish, 1W TRANSITION); volatility normal (higher than 64% of the last year); usual 24h move ±2.2%, 8 of 10 similar days within ±4.6%; crowding neutral (funding +0.0020%/8h, OI +2.3% 24h)
- XRP: daily price trend DOWN · -19.1% in 30 days; 1D WEAK_BEAR / 4H TRANSITION / 1H EXPANSION (timeframes disagree (1D WEAK_BEAR, 4H TRANSITION, 1H EXPANSION)); volatility normal (higher than 51% of the last year); usual 24h move ±1.6%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0010%/8h, OI -3.0% 24h)
- altcoins vs BTC (24h, median): -1.9%
- BTC dominance (CoinGecko): 54.03%, 24h +0.98 pt, 7d +0.46 pt - BTC up + BTC.D up: BTC leads, altcoins lag
- event: US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC
- event: US PCE / Personal Income and Outlays (Nov data) 2026-12-23 13:30 UTC
- warning: High-impact event within 24 hours: no new trades from 1 hour before to 1 hour after.
- warning: BTC's daily range is high (top 12% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
