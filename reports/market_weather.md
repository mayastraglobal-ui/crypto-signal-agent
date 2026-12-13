# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-13 03:13 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH downtrend on the daily chart (not confirmed), SOL trend down, XRP downtrend on the daily chart (not confirmed), ZEC downtrend on the daily chart (not confirmed)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -33.4% in 30 days; 1D STRONG_BEAR / 4H RANGE / 1H UNCLEAR (timeframes disagree (1D STRONG_BEAR, 4H RANGE, 1H UNCLEAR)); volatility extreme (higher than 98% of the last year); usual 24h move ±1.2%, 8 of 10 all days within ±2.6%; crowding neutral (funding -0.0033%/8h, OI +2.6% 24h)
- ETH: daily price trend DOWN · -27.8% in 30 days; 1D STRONG_BEAR / 4H COMPRESSION / 1H COMPRESSION (timeframes disagree (1D STRONG_BEAR, 4H COMPRESSION, 1H COMPRESSION)); volatility high (higher than 93% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±3.9%; crowding neutral (funding -0.0026%/8h, OI +4.2% 24h)
- SOL: daily price trend DOWN · -30.1% in 30 days; 1D STRONG_BEAR / 4H WEAK_BEAR / 1H COMPRESSION (1D/4H bearish, 1W TRANSITION); volatility high (higher than 95% of the last year); usual 24h move ±2.8%, 8 of 10 similar days within ±5.7%; crowding neutral (funding +0.0030%/8h, OI -0.5% 24h)
- XRP: daily price trend DOWN · -25.3% in 30 days; 1D STRONG_BEAR / 4H RANGE / 1H COMPRESSION (timeframes disagree (1D STRONG_BEAR, 4H RANGE, 1H COMPRESSION)); volatility high (higher than 91% of the last year); usual 24h move ±2.2%, 8 of 10 similar days within ±5.2%; crowding neutral (funding -0.0012%/8h, OI -1.2% 24h)
- ZEC: daily price trend DOWN · -25.3% in 30 days; 1D UNCLEAR / 4H WEAK_BEAR / 1H UNCLEAR (timeframes disagree (1D UNCLEAR, 4H WEAK_BEAR, 1H UNCLEAR)); volatility high (higher than 91% of the last year); usual 24h move ±3.5%, 8 of 10 similar days within ±8.6%; crowding neutral (funding +0.0085%/8h, OI -2.3% 24h)
- altcoins vs BTC (24h, median): -0.7%
- BTC dominance (CoinGecko): 54.41%, 24h +0.13 pt, 7d +1.50 pt - BTC.D flat - no clear rotation between BTC and the altcoins
- warning: BTC's daily range is extreme (top 2% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
