# Regime playbook (generated - do not edit)

Written by the Sunday research run 2026-12-06 08:05 UTC (updated weekly) from backtest trades only (all coins, all history, fees included), split by the market regime at entry. A cell or family needs 30+ trades in a regime to be listed. [status] = its lifecycle status now.

**A map, not a signal.** "Made money here" is measured history, not a forecast, and is not significance-tested per regime; only APPROVED strategies send emails. Nothing here is advice.

## Which families work where (family x timeframe x regime group)

| Family | TF | BULL | BEAR | RANGE | TRANSITION |
|---|---|---|---|---|---|
| breakout | 15m | -0.11R (19207) ✗ | -0.04R (20451) | -0.06R (2278) | -0.04R (7232) |
| breakout | 1h | +0.01R (19787) ✓ | -0.08R (17372) | +0.10R (1051) ✓ | +0.14R (25792) ✓ |
| breakout | 30m | -0.03R (17267) | +0.04R (17120) ✓ | +0.06R (1564) ✓ | -0.01R (11069) |
| breakout | 4h | +0.29R (4719) ✓ | +0.14R (4212) ✓ | -0.30R (63) ✗ | +0.20R (7169) ✓ |
| breakout | 5m | -0.04R (5248) | -0.09R (7793) | -0.09R (2109) | -0.18R (3759) ✗ |
| liquidity_reversal | 15m | -0.42R (794) ✗ | -0.40R (772) ✗ | -0.36R (568) ✗ | -0.29R (758) ✗ |
| liquidity_reversal | 1h | -0.01R (24) | +0.17R (34) ✓ | -0.22R (95) ✗ | -0.18R (149) ✗ |
| liquidity_reversal | 30m | -0.30R (155) ✗ | -0.40R (131) ✗ | -0.39R (128) ✗ | -0.30R (116) ✗ |
| liquidity_reversal | 4h | +0.41R (6) | +0.02R (6) | - | -0.31R (6) |
| liquidity_reversal | 5m | -0.76R (1443) ✗ | -0.63R (1624) ✗ | -0.49R (975) ✗ | -0.37R (1262) ✗ |
| mean_reversion | 15m | - | - | -0.32R (22212) ✗ | - |
| mean_reversion | 1h | - | - | -0.16R (7910) ✗ | - |
| mean_reversion | 30m | - | - | -0.23R (12839) ✗ | - |
| mean_reversion | 4h | - | - | -0.05R (2723) | - |
| momentum | 15m | -0.18R (3388) ✗ | -0.04R (3632) | - | +0.05R (412) ✓ |
| momentum | 1h | -0.10R (2792) ✗ | -0.05R (2639) | -0.03R (2905) | -0.16R (3007) ✗ |
| momentum | 30m | -0.18R (6095) ✗ | -0.09R (7186) | -0.20R (10723) ✗ | -0.20R (11917) ✗ |
| momentum | 4h | +0.09R (1150) ✓ | -0.04R (876) | +0.09R (963) ✓ | +0.06R (1891) ✓ |
| mtf_pullback | 15m | -0.24R (30308) ✗ | -0.17R (31758) ✗ | +0.07R (2113) ✓ | -0.04R (5690) |
| mtf_pullback | 1h | -0.10R (16782) ✗ | -0.06R (16248) | +0.09R (912) ✓ | +0.23R (1917) ✓ |
| mtf_pullback | 30m | -0.18R (17680) ✗ | -0.10R (18575) ✗ | +0.11R (1201) ✓ | +0.04R (2840) ✓ |
| mtf_pullback | 4h | +0.08R (5064) ✓ | +0.02R (4845) ✓ | - | +0.30R (1189) ✓ |
| mtf_pullback | 5m | -0.10R (4727) | -0.04R (6391) | -0.01R (1775) | -0.04R (3725) |
| smc | 15m | +0.06R (94) ✓ | -0.32R (70) ✗ | - | -1.36R (4) |
| smc | 1h | -0.30R (29) | -0.01R (57) | -0.30R (379) ✗ | +0.11R (399) ✓ |
| smc | 30m | -0.51R (141) ✗ | -0.44R (171) ✗ | -0.37R (440) ✗ | -0.22R (338) ✗ |
| trend_following | 15m | -0.25R (704) ✗ | -0.18R (818) ✗ | - | -0.31R (23) |
| trend_following | 1h | -0.12R (335) ✗ | +0.00R (339) | - | -0.29R (84) ✗ |
| trend_following | 30m | -0.26R (326) ✗ | -0.12R (445) ✗ | - | -0.20R (44) ✗ |
| trend_following | 4h | +0.33R (419) ✓ | -0.15R (44) ✗ | +1.14R (90) ✓ | +1.60R (569) ✓ |
| trend_following | 5m | -0.54R (686) ✗ | -0.43R (830) ✗ | - | -0.34R (121) ✗ |

✓ = made money with 30+ trades · ✗ = lost -0.10R or worse · fewer than 30 trades = no mark (too few to say).

## Each regime

### STRONG_BULL
- families (all their trades in this regime): breakout +0.01R (21704); momentum -0.12R (3508); mtf_pullback -0.15R (22760); trend_following -0.34R (622); liquidity_reversal -0.63R (731)
- made money here: TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.54R over 105 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h (lab) +0.49R over 33 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.42R over 44 trades [APPROVED]; P01-BREAKOUT-V4-S1 v1.0 4h (lab) +0.36R over 69 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.35R over 66 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m (lab) +0.31R over 81 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.85R over 429 trades; PB-B-SWEEP v1.0 5m -0.55R over 40 trades; ema_9_21_cross v1.0 30m -0.50R over 52 trades; ema_9_21_cross v1.0 5m -0.47R over 281 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.41R over 115 trades; liquidity_sweep_reversal v1.0 15m -0.39R over 189 trades
- no trade looks like: no long setup from a strategy that fits, or price far above its averages (chasing)

### WEAK_BULL
- families (all their trades in this regime): breakout -0.03R (44252); momentum -0.15R (9815); mtf_pullback -0.17R (51573); trend_following -0.25R (1676); smc -0.38R (149); liquidity_reversal -0.65R (1463)
- made money here: P01-BREAKOUT-V3 v1.0 4h (lab) +0.51R over 85 trades [VALIDATION]; P01-BREAKOUT-V4 v1.0 4h (lab) +0.50R over 204 trades [BACKTESTING]; donchian_breakout-VEXIT-S4 v1.1 4h (lab) +0.44R over 128 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h (lab) +0.43R over 111 trades [PAPER_TRADING]; donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 4h (lab) +0.43R over 80 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.41R over 132 trades [APPROVED]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.85R over 740 trades; PB-B-SWEEP v1.0 5m -0.67R over 83 trades; liquidity_sweep_reversal v1.0 30m -0.60R over 68 trades; ema_9_21_cross v1.0 5m -0.59R over 405 trades; liquidity_sweep_reversal v1.0 15m -0.52R over 342 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.46R over 101 trades
- no trade looks like: no setup, or the higher timeframes disagree

### RANGE
- families (all their trades in this regime): trend_following +0.35R (41); mtf_pullback +0.07R (4996); breakout +0.00R (5239); momentum -0.12R (11502); mean_reversion -0.25R (40620); smc -0.35R (791); liquidity_reversal -0.44R (1552)
- made money here: TRD-H4-PULLBACK-S4 v1.0 30m (lab) +0.39R over 115 trades [BACKTESTING]; P12-LEADER-V2 v1.0 4h (lab) +0.39R over 96 trades [VALIDATION]; P13-TURTLE-C v1.0 4h (lab) +0.35R over 41 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-S2 v1.0 1h (lab) +0.32R over 111 trades [BACKTESTING]; TRD-H4-PULLBACK v1.0 30m +0.31R over 107 trades [FAILED]; TRD-H4-PULLBACK-S2 v1.0 30m (lab) +0.30R over 143 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.73R over 359 trades; PB-B-SWEEP v1.0 5m -0.58R over 235 trades; liquidity_sweep_reversal v1.0 15m -0.51R over 270 trades; PB-B-SWEEP-15M v1.0 15m -0.50R over 63 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.44R over 319 trades; liquidity_sweep_reversal v1.0 30m -0.41R over 121 trades
- no trade looks like: price in the middle of the range; breakouts without volume

### HIGH_VOL_RANGE
- families (all their trades in this regime): momentum -0.08R (425); mean_reversion -0.15R (2263)
- made money here: R4-CLUC v1.0 15m (lab) +0.17R over 40 trades [FAILED]; P11-MOMENTUM-C v1.0 30m (lab) +0.03R over 162 trades [FAILED]; R4-CLUC v1.0 30m (lab) +0.02R over 40 trades [FAILED]
- lost money here: P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.32R over 58 trades; P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.31R over 211 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.27R over 39 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.22R over 445 trades; P11-MOMENTUM-V1-FRETEST-FDISP v1.0 30m (lab) -0.21R over 33 trades; P05-RANGE-REVERSAL-V2 v1.0 30m (lab) -0.20R over 191 trades
- no trade looks like: candles several ATRs wide: stops get hit by noise

### WEAK_BEAR
- families (all their trades in this regime): breakout -0.02R (47071); momentum -0.08R (11202); mtf_pullback -0.11R (55481); trend_following -0.21R (1757); smc -0.29R (176); liquidity_reversal -0.58R (1646)
- made money here: P01-BREAKOUT-V2-FDISP-FNOTEXT v1.0 30m (lab) +0.55R over 44 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FDISP-FNOTEXT v1.0 30m (lab) +0.48R over 66 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FDISP v1.0 4h (lab) +0.47R over 109 trades [VALIDATION]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.42R over 116 trades [APPROVED]; donchian_breakout-VEXIT-FDISP-S2 v1.0 4h (lab) +0.35R over 147 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m (lab) +0.32R over 45 trades [FAILED]
- lost money here: PB-B-SWEEP v1.0 5m -0.86R over 132 trades; liquidity_sweep_reversal v1.0 5m -0.72R over 769 trades; PB-B-SWEEP-15M v1.0 15m -0.71R over 39 trades; liquidity_sweep_reversal v1.0 15m -0.58R over 280 trades; P09-SWEEP-MSS-V5 v1.0 30m (lab) -0.47R over 36 trades; ema_9_21_cross v1.0 5m -0.40R over 519 trades
- no trade looks like: no setup, or the higher timeframes disagree

### STRONG_BEAR
- families (all their trades in this regime): breakout -0.02R (19581); momentum -0.03R (3044); mtf_pullback -0.10R (22161); trend_following -0.32R (637); liquidity_reversal -0.54R (673)
- made money here: TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.50R over 47 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP v1.0 30m (lab) +0.47R over 48 trades [BACKTESTING]; donchian_breakout-VEXIT-FRETEST v1.0 4h (lab) +0.41R over 36 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m (lab) +0.33R over 63 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.62R over 406 trades; PB-B-SWEEP v1.0 5m -0.57R over 47 trades; ema_9_21_cross v1.0 5m -0.48R over 311 trades; liquidity_sweep_reversal v1.0 15m -0.47R over 136 trades; PB-B-GRADED v1.0 5m -0.29R over 54 trades; P07-SQUEEZE-RETEST-V5 v1.0 30m (lab) -0.28R over 128 trades
- no trade looks like: no short setup from a strategy that fits, or buying dips against the trend

### EXPANSION
- families (all their trades in this regime): trend_following +0.98R (576); breakout +0.08R (49601); mtf_pullback +0.02R (9513); momentum -0.08R (2239); liquidity_reversal -0.13R (89)
- made money here: P13-TURTLE-V2 v1.0 4h (lab) +2.65R over 57 trades [VALIDATION]; P13-TURTLE-V1 v1.0 4h (lab) +2.44R over 64 trades [VALIDATION]; P13-TURTLE-V3 v1.0 4h (lab) +2.36R over 59 trades [VALIDATION]; P13-TURTLE-V3-S2 v1.0 4h (lab) +2.35R over 61 trades [VALIDATION]; P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h (lab) +1.00R over 31 trades [BACKTESTING]; TRD-H4-PULLBACK-S4-S2 v1.0 1h (lab) +0.40R over 419 trades [BACKTESTING]
- lost money here: P11-MOMENTUM-V1 v1.0 30m (lab) -0.52R over 45 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.47R over 36 trades; supertrend_flip v1.0 1h -0.40R over 37 trades; P02-EMA-PULLBACK-V5 v1.0 30m (lab) -0.38R over 43 trades; P02-EMA-PULLBACK-V5 v1.0 1h (lab) -0.37R over 50 trades; ema_9_21_cross v1.0 5m -0.34R over 121 trades
- no trade looks like: the move is already several ATRs old (late entry)

### COMPRESSION
- families (all their trades in this regime): mtf_pullback -0.03R (923); breakout -0.10R (937); momentum -0.28R (2528); mean_reversion -0.48R (2680); liquidity_reversal -0.94R (33)
- made money here: donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 30m (lab) +0.45R over 61 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FRETEST v1.0 30m (lab) +0.36R over 41 trades [BACKTESTING]; TRD-H4-PULLBACK-noT4 v1.0 1h +0.14R over 86 trades [FAILED]; P12-LEADER-C v1.0 4h (lab) +0.14R over 114 trades [FAILED]; bb_squeeze_breakout v1.0 1h +0.10R over 57 trades [BACKTESTING]; TRD-H4-PULLBACK-S4-S2 v1.0 15m (lab) +0.10R over 62 trades [BACKTESTING]
- lost money here: PB-B-SWEEP v1.0 5m -0.94R over 33 trades; bb_squeeze_breakout v1.0 15m -0.73R over 65 trades; P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.59R over 38 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.52R over 1726 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.45R over 174 trades; P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.43R over 429 trades
- no trade looks like: before the break: wait for a close outside the range

### TRANSITION
- families (all their trades in this regime): trend_following +0.20R (49); mtf_pullback +0.04R (5633); breakout -0.02R (5231); smc -0.04R (732); momentum -0.15R (8099); liquidity_reversal -0.34R (1592)
- made money here: TRD-H4-BREAKOUT-FDISP-S2 v1.0 1h (lab) +0.59R over 60 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 1h (lab) +0.52R over 70 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.47R over 30 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.47R over 63 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m (lab) +0.45R over 54 trades [BACKTESTING]; TRD-H4-BREAKOUT-S2 v1.0 1h (lab) +0.41R over 143 trades [BACKTESTING]
- lost money here: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 5m (lab) -0.73R over 35 trades; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 5m (lab) -0.69R over 32 trades; PB-B-SWEEP-15M v1.0 15m -0.61R over 39 trades; PB-B-SWEEP v1.0 5m -0.60R over 174 trades; TRD-H4-BREAKOUT-S3-FDISP v1.0 5m (lab) -0.53R over 102 trades; TRD-H4-BREAKOUT-FDISP v1.0 5m (lab) -0.52R over 101 trades
- no trade looks like: the trend is changing: most trend and range strategies are unreliable here

### UNCLEAR
- families (all their trades in this regime): trend_following -0.12R (49); momentum -0.20R (6791); liquidity_reversal -0.33R (435)
- made money here: P12-LEADER-V2 v1.0 4h (lab) +0.18R over 81 trades [VALIDATION]; P12-LEADER-V3 v1.0 1h (lab) +0.07R over 106 trades [FAILED]; P12-LEADER-V1 v1.0 4h (lab) +0.05R over 99 trades [BACKTESTING]
- lost money here: PB-B-SWEEP v1.0 5m -0.55R over 133 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.40R over 426 trades; P11-MOMENTUM-V2 v1.0 30m (lab) -0.32R over 202 trades; P11-MOMENTUM-V1 v1.0 30m (lab) -0.30R over 740 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.28R over 632 trades; PB-B-GRADED v1.0 15m -0.26R over 145 trades
- no trade looks like: the data does not show a regime - stand aside

