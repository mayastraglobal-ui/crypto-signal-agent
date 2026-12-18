# Market weather

What kind of day it is, from the hourly scan's own numbers (engine/weather.py). Explains the market only: it never creates a signal or changes a rule.

- verdict (2026-12-18 09:11 UTC): **Downtrend - the strategies wait for a clean 4H / 1H** - BTC is falling on the daily chart (the price trend line below). The strategy filter is stricter: it trades a SHORT only when 4H and 1H both show a clean downtrend, because a grinding fall with bounces stops out early shorts. A SHORT alert comes once they agree.
- coins: BTC downtrend on the daily chart (not confirmed), ETH downtrend on the daily chart (not confirmed), SOL downtrend on the daily chart (not confirmed), XRP trend down, ZEC downtrend on the daily chart (not confirmed)
- fits: no longs, no buying the dip; checking the stop of any open long; waiting for a SHORT alert - it often comes after a bounce fails · avoid: buying the dip (catching a falling knife); shorting by hand right after a big red candle, at the lows
- BTC: daily price trend DOWN · -31.0% in 30 days; 1D STRONG_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility extreme (higher than 96% of the last year); usual 24h move ±1.9%, 8 of 10 similar days within ±3.9%; crowding neutral (funding -0.0013%/8h, OI -1.4% 24h)
- ETH: daily price trend DOWN · -21.2% in 30 days; 1D STRONG_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility high (higher than 93% of the last year); usual 24h move ±1.8%, 8 of 10 similar days within ±4.3%; crowding neutral (funding -0.0058%/8h, OI +7.2% 24h)
- SOL: daily price trend DOWN · -25.4% in 30 days; 1D STRONG_BEAR / 4H UNCLEAR / 1H TRANSITION (timeframes disagree (1D STRONG_BEAR, 4H UNCLEAR, 1H TRANSITION)); volatility high (higher than 92% of the last year); usual 24h move ±2.6%, 8 of 10 similar days within ±5.0%; crowding neutral (funding +0.0063%/8h, OI -4.3% 24h)
- XRP: daily price trend DOWN · -22.5% in 30 days; 1D STRONG_BEAR / 4H WEAK_BEAR / 1H UNCLEAR (1D/4H bearish, 1W WEAK_BEAR); volatility high (higher than 90% of the last year); usual 24h move ±2.1%, 8 of 10 similar days within ±5.0%; crowding neutral (funding +0.0097%/8h, OI +0.5% 24h)
- ZEC: daily price trend DOWN · -32.1% in 30 days; 1D UNCLEAR / 4H TRANSITION / 1H UNCLEAR (timeframes disagree (1D UNCLEAR, 4H TRANSITION, 1H UNCLEAR)); volatility high (higher than 82% of the last year); usual 24h move ±3.6%, 8 of 10 similar days within ±7.7%; crowding neutral (funding +0.0100%/8h, OI -3.0% 24h)
- altcoins vs BTC (24h, median): -0.2%
- BTC dominance (CoinGecko): 53.12%, 24h -0.15 pt, 7d -1.78 pt - BTC.D flat - no clear rotation between BTC and the altcoins
- event: US GDP (Third Estimate), 3rd Quarter 2026 2026-12-23 13:30 UTC
- event: US PCE / Personal Income and Outlays (Nov data) 2026-12-23 13:30 UTC
- warning: BTC's daily range is extreme (top 4% of the year): stops need room - the alerts' size at your fixed % risk already gets smaller when the stop is wider.
- Explains the market. It never creates a signal and never changes a rule, a size or an approval.
