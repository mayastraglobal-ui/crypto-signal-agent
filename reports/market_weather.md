# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-12 12:11 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC bounce in a downtrend (daily), ETH downtrend on the daily chart (not confirmed), SOL trend down, XRP bounce in a downtrend (daily), ZEC downtrend on the daily chart (not confirmed)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -36.5% in 30 days; 1D STRONG_BEAR / 4H RANGE / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H RANGE, 1H TRANSITION)); volatility extreme (higher than 99% of the last year); usual 24h move ±1.2%, 8 of 10 all days within ±2.6%; crowding neutral (funding -0.0013%/8h, OI +3.6% 24h)
- ETH: daily price trend DOWN · -29.5% in 30 days; 1D STRONG_BEAR / 4H RANGE / 1H COMPRESSION (timeframes disagree (1D STRONG_BEAR, 4H RANGE, 1H COMPRESSION)); volatility high (higher than 94% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±4.1%; crowding neutral (funding -0.0021%/8h, OI -1.0% 24h)
- SOL: daily price trend DOWN · -31.2% in 30 days; 1D WEAK_BEAR / 4H WEAK_BEAR / 1H UNCLEAR (1D/4H bearish, 1W TRANSITION); volatility high (higher than 95% of the last year); usual 24h move ±2.9%, 8 of 10 similar days within ±5.9%; crowding neutral (funding -0.0010%/8h, OI +1.8% 24h)
- XRP: daily price trend DOWN · -26.4% in 30 days; 1D STRONG_BEAR / 4H UNCLEAR / 1H UNCLEAR (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H UNCLEAR)); volatility high (higher than 91% of the last year); usual 24h move ±2.2%, 8 of 10 similar days within ±5.1%; crowding neutral (funding -0.0014%/8h, OI +0.4% 24h)
- ZEC: daily price trend DOWN · -25.6% in 30 days; 1D UNCLEAR / 4H WEAK_BEAR / 1H TRANSITION (timeframes disagree (1D UNCLEAR, 4H WEAK_BEAR, 1H TRANSITION)); volatility high (higher than 92% of the last year); usual 24h move ±3.4%, 8 of 10 similar days within ±8.6%; crowding neutral (funding -0.0043%/8h, OI +0.3% 24h)
- altcoins vs BTC (24h, median): -1.0%
- BTC dominance (CoinGecko): 54.33%, 24h -0.64 pt, 7d +1.48 pt - BTC up + BTC.D down: money rotating into altcoins (alt longs favored)
- warning: BTC's daily range is extreme (top 1% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
