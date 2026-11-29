# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-11-29 04:17 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH downtrend on the daily chart (not confirmed), SOL downtrend on the daily chart (not confirmed), XRP downtrend on the daily chart (not confirmed), ZEC downtrend on the daily chart (not confirmed)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -23.9% in 30 days · lower highs and lower lows; 1D WEAK_BEAR / 4H RANGE / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H TRANSITION)); volatility high (higher than 93% of the last year); usual 24h move ±1.5%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0053%/8h, OI +0.6% 24h)
- ETH: daily price trend DOWN · -26.9% in 30 days · lower highs and lower lows; 1D WEAK_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility high (higher than 88% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±4.0%; crowding neutral (funding +0.0054%/8h, OI +0.5% 24h)
- SOL: daily price trend DOWN · -26.3% in 30 days · lower highs and lower lows; 1D WEAK_BEAR / 4H COMPRESSION / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H COMPRESSION, 1H TRANSITION)); volatility normal (higher than 78% of the last year); usual 24h move ±2.4%, 8 of 10 similar days within ±4.7%; crowding neutral (funding +0.0070%/8h, OI -1.9% 24h)
- XRP: daily price trend DOWN · -24.1% in 30 days · lower highs and lower lows; 1D TRANSITION / 4H COMPRESSION / 1H TRANSITION (timeframes disagree (1D TRANSITION, 4H COMPRESSION, 1H TRANSITION)); volatility normal (higher than 79% of the last year); usual 24h move ±1.7%, 8 of 10 similar days within ±4.2%; crowding neutral (funding +0.0022%/8h, OI +0.0% 24h)
- ZEC: daily price trend DOWN · -41.2% in 30 days · lower highs and lower lows; 1D WEAK_BEAR / 4H UNCLEAR / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H UNCLEAR, 1H UNCLEAR)); volatility high (higher than 87% of the last year); usual 24h move ±3.4%, 8 of 10 similar days within ±8.1%; crowding neutral (funding +0.0063%/8h, OI -4.6% 24h)
- altcoins vs BTC (24h, median): -0.7%
- BTC dominance (CoinGecko): 57.73%, 24h -0.08 pt, 7d -0.06 pt - BTC.D flat - no clear rotation between BTC and the altcoins
- event: US jobs report / Employment Situation (Nov data) 2026-12-04 13:30 UTC
- warning: BTC's daily range is high (top 7% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
