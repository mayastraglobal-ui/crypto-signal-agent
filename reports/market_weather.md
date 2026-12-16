# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-16 01:30 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH trend down, SOL trend down, XRP trend down, ZEC trend down
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -32.2% in 30 days; 1D STRONG_BEAR / 4H TRANSITION / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H TRANSITION, 1H TRANSITION)); volatility extreme (higher than 99% of the last year); usual 24h move ±1.2%, 8 of 10 all days within ±2.6%; crowding neutral (funding +0.0064%/8h, OI -1.3% 24h)
- ETH: daily price trend DOWN · -24.7% in 30 days; 1D STRONG_BEAR / 4H WEAK_BEAR / 1H TRANSITION (1D/4H bearish, 1W WEAK_BEAR); volatility extreme (higher than 95% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±4.3%; crowding neutral (funding +0.0057%/8h, OI +0.1% 24h)
- SOL: daily price trend DOWN · -24.6% in 30 days; 1D STRONG_BEAR / 4H WEAK_BEAR / 1H TRANSITION (1D/4H bearish, 1W TRANSITION); volatility extreme (higher than 95% of the last year); usual 24h move ±2.7%, 8 of 10 similar days within ±5.7%; crowding neutral (funding +0.0061%/8h, OI +0.8% 24h)
- XRP: daily price trend DOWN · -23.9% in 30 days; 1D STRONG_BEAR / 4H WEAK_BEAR / 1H UNCLEAR (1D/4H bearish, 1W WEAK_BEAR); volatility high (higher than 93% of the last year); usual 24h move ±2.0%, 8 of 10 similar days within ±5.1%; crowding neutral (funding +0.0030%/8h, OI +0.8% 24h)
- ZEC: daily price trend DOWN · -32.5% in 30 days; 1D UNCLEAR / 4H STRONG_BEAR / 1H STRONG_BEAR (4H/1H bearish, 1W TRANSITION); volatility extreme (higher than 96% of the last year); usual 24h move ±4.2%, 8 of 10 similar days within ±9.9%; crowding neutral (funding +0.0033%/8h, OI -1.5% 24h)
- altcoins vs BTC (24h, median): +1.3%
- BTC dominance (CoinGecko): 53.31%, 24h -0.58 pt, 7d -1.06 pt - BTC down + BTC.D down: altcoins falling less than BTC
- warning: BTC's daily range is extreme (top 1% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
