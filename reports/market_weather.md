# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-22 03:59 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC bounce in a downtrend (daily), ETH turning up (not confirmed), SOL downtrend on the daily chart (not confirmed), XRP trend down, ZEC trend down
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -25.2% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H TRANSITION)); volatility high (higher than 88% of the last year); usual 24h move ±1.5%, 8 of 10 similar days within ±3.5%; crowding neutral (funding -0.0017%/8h, OI +2.7% 24h)
- ETH: daily price trend SIDEWAYS · -11.8% in 30 days; 1D WEAK_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility normal (higher than 79% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±4.1%; crowding neutral (funding +0.0033%/8h, OI -2.8% 24h)
- SOL: daily price trend DOWN · -17.5% in 30 days; 1D WEAK_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility normal (higher than 64% of the last year); usual 24h move ±2.2%, 8 of 10 similar days within ±4.6%; crowding neutral (funding +0.0052%/8h, OI +2.7% 24h)
- XRP: daily price trend DOWN · -19.1% in 30 days; 1D WEAK_BEAR / 4H UNCLEAR / 1H STRONG_BEAR (1D/1H bearish, 1W EXPANSION); volatility normal (higher than 51% of the last year); usual 24h move ±1.6%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0007%/8h, OI -1.2% 24h)
- ZEC: daily price trend DOWN · -21.8% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H STRONG_BEAR (1D/1H bearish, 1W TRANSITION); volatility normal (higher than 48% of the last year); usual 24h move ±3.4%, 8 of 10 similar days within ±7.3%; crowding neutral (funding -0.0051%/8h, OI +0.9% 24h)
- altcoins vs BTC (24h, median): -1.8%
- BTC dominance (CoinGecko): 53.34%, 24h -0.63 pt, 7d -0.27 pt - BTC up + BTC.D down: money rotating into altcoins (alt longs favored)
- event: US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC
- event: US PCE / Personal Income and Outlays (Nov data) 2026-12-23 13:30 UTC
- warning: BTC's daily range is high (top 12% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
