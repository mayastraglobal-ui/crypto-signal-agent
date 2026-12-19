# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-19 00:11 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH turning up (not confirmed), SOL bounce in a downtrend (daily), XRP downtrend on the daily chart (not confirmed), ZEC bounce in a downtrend (daily)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -27.5% in 30 days; 1D STRONG_BEAR / 4H RANGE / 1H UNCLEAR (timeframes disagree (1D STRONG_BEAR, 4H RANGE, 1H UNCLEAR)); volatility high (higher than 92% of the last year); usual 24h move ±1.7%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0056%/8h, OI +2.7% 24h)
- ETH: daily price trend SIDEWAYS · -14.7% in 30 days; 1D STRONG_BEAR / 4H UNCLEAR / 1H EXPANSION (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H EXPANSION)); volatility high (higher than 87% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±4.1%; crowding neutral (funding +0.0024%/8h, OI +3.5% 24h)
- SOL: daily price trend DOWN · -21.6% in 30 days; 1D STRONG_BEAR / 4H RANGE / 1H EXPANSION (timeframes disagree (1D STRONG_BEAR, 4H RANGE, 1H EXPANSION)); volatility normal (higher than 77% of the last year); usual 24h move ±2.4%, 8 of 10 similar days within ±4.7%; crowding neutral (funding +0.0096%/8h, OI +4.0% 24h)
- XRP: daily price trend DOWN · -20.4% in 30 days; 1D STRONG_BEAR / 4H TRANSITION / 1H UNCLEAR (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H UNCLEAR)); volatility normal (higher than 62% of the last year); usual 24h move ±1.5%, 8 of 10 similar days within ±3.6%; crowding neutral (funding +0.0100%/8h, OI +4.7% 24h)
- ZEC: daily price trend DOWN · -26.1% in 30 days; 1D UNCLEAR / 4H TRANSITION / 1H TRANSITION (timeframes disagree (1D UNCLEAR, 4H TRANSITION, 1H TRANSITION)); volatility normal (higher than 71% of the last year); usual 24h move ±3.5%, 8 of 10 similar days within ±7.5%; crowding neutral (funding +0.0100%/8h, OI -61.6% 24h)
- altcoins vs BTC (24h, median): +1.1%
- BTC dominance (CoinGecko): 53.11%, 24h -0.06 pt, 7d -0.98 pt - BTC.D flat - no clear rotation between BTC and the altcoins
- event: US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC
- event: US PCE / Personal Income and Outlays (Nov data) 2026-12-23 13:30 UTC
- warning: BTC's daily range is high (top 8% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
