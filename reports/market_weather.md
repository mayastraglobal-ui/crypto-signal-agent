# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-02 02:11 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH downtrend on the daily chart (not confirmed), SOL turning down (not confirmed), XRP downtrend on the daily chart (not confirmed), ZEC downtrend on the daily chart (not confirmed)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -23.8% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H UNCLEAR)); volatility high (higher than 92% of the last year); usual 24h move ±1.5%, 8 of 10 similar days within ±3.5%; crowding neutral (funding +0.0084%/8h, OI -1.0% 24h)
- ETH: daily price trend DOWN · -26.9% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H UNCLEAR)); volatility high (higher than 84% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±4.2%; crowding neutral (funding +0.0057%/8h, OI -0.5% 24h)
- SOL: daily price trend SIDEWAYS · -23.3% in 30 days; 1D WEAK_BEAR / 4H RANGE / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H RANGE, 1H UNCLEAR)); volatility normal (higher than 67% of the last year); usual 24h move ±2.1%, 8 of 10 similar days within ±4.6%; crowding neutral (funding +0.0045%/8h, OI +0.8% 24h)
- XRP: daily price trend DOWN · -24.3% in 30 days; 1D WEAK_BEAR / 4H COMPRESSION / 1H UNCLEAR (timeframes disagree (1D WEAK_BEAR, 4H COMPRESSION, 1H UNCLEAR)); volatility normal (higher than 70% of the last year); usual 24h move ±1.6%, 8 of 10 similar days within ±3.7%; crowding neutral (funding +0.0100%/8h, OI -0.9% 24h)
- ZEC: daily price trend DOWN · -33.0% in 30 days · lower highs and lower lows; 1D WEAK_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D WEAK_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility normal (higher than 79% of the last year); usual 24h move ±3.6%, 8 of 10 similar days within ±7.5%; crowding neutral (funding +0.0019%/8h, OI +0.8% 24h)
- altcoins vs BTC (24h, median): -0.8%
- BTC dominance (CoinGecko): 57.67%, 24h +0.04 pt, 7d -0.05 pt - BTC.D flat - no clear rotation between BTC and the altcoins
- event: US jobs report / Employment Situation (Nov data) 2026-12-04 13:30 UTC
- warning: BTC's daily range is high (top 8% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
