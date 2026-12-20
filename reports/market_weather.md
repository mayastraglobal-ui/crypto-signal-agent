# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-20 07:01 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH turning up (not confirmed), SOL downtrend on the daily chart (not confirmed), XRP downtrend on the daily chart (not confirmed), ZEC downtrend on the daily chart (not confirmed)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -24.1% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H UNCLEAR)); volatility high (higher than 90% of the last year); usual 24h move ±1.6%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0047%/8h, OI -1.6% 24h)
- ETH: daily price trend SIDEWAYS · -11.0% in 30 days; 1D WEAK_BEAR / 4H TRANSITION / 1H WEAK_BULL (timeframes disagree (1D WEAK_BEAR, 4H TRANSITION, 1H WEAK_BULL)); volatility high (higher than 82% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±4.2%; crowding neutral (funding +0.0029%/8h, OI -2.2% 24h)
- SOL: daily price trend DOWN · -17.6% in 30 days; 1D WEAK_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility normal (higher than 70% of the last year); usual 24h move ±2.3%, 8 of 10 similar days within ±4.6%; crowding neutral (funding +0.0053%/8h, OI -1.6% 24h)
- XRP: daily price trend DOWN · -17.4% in 30 days; 1D WEAK_BEAR / 4H TRANSITION / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H TRANSITION, 1H UNCLEAR)); volatility normal (higher than 52% of the last year); usual 24h move ±1.5%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0100%/8h, OI -0.2% 24h)
- ZEC: daily price trend DOWN · -23.8% in 30 days; 1D UNCLEAR / 4H COMPRESSION / 1H COMPRESSION (timeframes disagree (1D UNCLEAR, 4H COMPRESSION, 1H COMPRESSION)); volatility normal (higher than 42% of the last year); usual 24h move ±3.3%, 8 of 10 similar days within ±7.1%; crowding neutral (funding +0.0100%/8h, OI -1.3% 24h)
- altcoins vs BTC (24h, median): -0.2%
- BTC dominance (CoinGecko): 53.25%, 24h -0.13 pt, 7d -1.25 pt - BTC.D flat - no clear rotation between BTC and the altcoins
- event: US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC
- event: US PCE / Personal Income and Outlays (Nov data) 2026-12-23 13:30 UTC
- warning: BTC's daily range is high (top 10% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
