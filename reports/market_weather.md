# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-18 23:02 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH bounce in a downtrend (daily), SOL bounce in a downtrend (daily), XRP downtrend on the daily chart (not confirmed), ZEC bounce in a downtrend (daily)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -31.0% in 30 days; 1D STRONG_BEAR / 4H RANGE / 1H UNCLEAR (timeframes disagree (1D STRONG_BEAR, 4H RANGE, 1H UNCLEAR)); volatility extreme (higher than 96% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±3.9%; crowding neutral (funding +0.0043%/8h, OI -2.3% 24h)
- ETH: daily price trend DOWN · -21.2% in 30 days; 1D STRONG_BEAR / 4H UNCLEAR / 1H EXPANSION (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H EXPANSION)); volatility high (higher than 93% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±4.3%; crowding neutral (funding +0.0020%/8h, OI -2.8% 24h)
- SOL: daily price trend DOWN · -25.4% in 30 days; 1D STRONG_BEAR / 4H RANGE / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H RANGE, 1H TRANSITION)); volatility high (higher than 92% of the last year); usual 24h move ±2.6%, 8 of 10 similar days within ±5.0%; crowding neutral (funding +0.0059%/8h, OI -0.3% 24h)
- XRP: daily price trend DOWN · -22.5% in 30 days; 1D STRONG_BEAR / 4H TRANSITION / 1H UNCLEAR (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H UNCLEAR)); volatility high (higher than 90% of the last year); usual 24h move ±2.1%, 8 of 10 similar days within ±5.0%; crowding neutral (funding +0.0066%/8h, OI +1.2% 24h)
- ZEC: daily price trend DOWN · -32.1% in 30 days; 1D UNCLEAR / 4H TRANSITION / 1H TRANSITION (timeframes disagree (1D UNCLEAR, 4H TRANSITION, 1H TRANSITION)); volatility high (higher than 82% of the last year); usual 24h move ±3.6%, 8 of 10 similar days within ±7.7%; crowding neutral (funding +0.0100%/8h, OI -0.7% 24h)
- altcoins vs BTC (24h, median): +0.8%
- BTC dominance (CoinGecko): 53.02%, 24h -0.21 pt, 7d -1.08 pt - BTC up + BTC.D down: money rotating into altcoins (alt longs favored)
- event: US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC
- event: US PCE / Personal Income and Outlays (Nov data) 2026-12-23 13:30 UTC
- warning: BTC's daily range is extreme (top 4% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
