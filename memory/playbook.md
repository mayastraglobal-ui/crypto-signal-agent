# Regime playbook (generated - do not edit)

Written by the Sunday research run 2026-12-27 01:26 UTC (updated weekly) from backtest trades only (all coins, all history, fees included), split by the market regime at entry. A cell or family needs 30+ trades in a regime to be listed. [status] = its lifecycle status now.

**A map, not a signal.** "Made money here" is measured history, not a forecast, and is not significance-tested per regime; only APPROVED strategies send emails. Nothing here is advice.

## Which families work where (family x timeframe x regime group)

| Family | TF | BULL | BEAR | RANGE | TRANSITION |
|---|---|---|---|---|---|
| breakout | 15m | -0.11R (20059) ✗ | -0.04R (21670) | -0.07R (2322) | -0.04R (7524) |
| breakout | 1h | +0.02R (22788) ✓ | -0.09R (20235) | +0.10R (1084) ✓ | +0.14R (30768) ✓ |
| breakout | 30m | -0.02R (20043) | +0.03R (20214) ✓ | +0.04R (1727) ✓ | -0.01R (12987) |
| breakout | 4h | +0.27R (7216) ✓ | +0.11R (6423) ✓ | -0.34R (69) ✗ | +0.21R (11365) ✓ |
| breakout | 5m | -0.02R (5037) | -0.10R (8020) ✗ | -0.09R (2101) | -0.18R (3796) ✗ |
| liquidity_reversal | 15m | -0.42R (789) ✗ | -0.40R (779) ✗ | -0.35R (568) ✗ | -0.29R (766) ✗ |
| liquidity_reversal | 1h | -0.01R (24) | +0.14R (35) ✓ | -0.23R (96) ✗ | -0.20R (151) ✗ |
| liquidity_reversal | 30m | -0.30R (155) ✗ | -0.42R (136) ✗ | -0.40R (129) ✗ | -0.32R (124) ✗ |
| liquidity_reversal | 4h | +0.41R (6) | +0.02R (6) | - | -0.31R (6) |
| liquidity_reversal | 5m | -0.77R (1378) ✗ | -0.62R (1663) ✗ | -0.50R (970) ✗ | -0.37R (1258) ✗ |
| mean_reversion | 15m | - | - | -0.32R (22220) ✗ | - |
| mean_reversion | 1h | - | - | -0.16R (7967) ✗ | - |
| mean_reversion | 30m | - | - | -0.23R (12850) ✗ | - |
| mean_reversion | 4h | - | - | -0.06R (4655) | - |
| momentum | 15m | -0.18R (3385) ✗ | -0.03R (3670) | - | +0.06R (415) ✓ |
| momentum | 1h | -0.11R (2858) ✗ | -0.05R (2793) | -0.02R (3476) | -0.14R (3508) ✗ |
| momentum | 30m | -0.18R (6115) ✗ | -0.10R (7327) | -0.20R (10792) ✗ | -0.20R (12029) ✗ |
| momentum | 4h | +0.11R (1379) ✓ | -0.02R (1103) | +0.09R (967) ✓ | +0.05R (1933) ✓ |
| mtf_pullback | 15m | -0.23R (32081) ✗ | -0.16R (34099) ✗ | +0.08R (2930) ✓ | -0.02R (7064) |
| mtf_pullback | 1h | -0.09R (17758) | -0.06R (17326) | +0.11R (1140) ✓ | +0.23R (2623) ✓ |
| mtf_pullback | 30m | -0.17R (18648) ✗ | -0.09R (19866) | +0.10R (1570) ✓ | +0.06R (3677) ✓ |
| mtf_pullback | 4h | +0.08R (5417) ✓ | +0.02R (5222) ✓ | - | +0.32R (1275) ✓ |
| mtf_pullback | 5m | -0.09R (6281) | -0.04R (9104) | -0.01R (2455) | -0.03R (5245) |
| smc | 15m | +0.04R (95) ✓ | -0.31R (71) ✗ | - | -1.36R (4) |
| smc | 1h | -0.30R (29) | -0.03R (58) | -0.30R (385) ✗ | +0.06R (416) ✓ |
| smc | 30m | -0.52R (142) ✗ | -0.46R (173) ✗ | -0.37R (449) ✗ | -0.26R (356) ✗ |
| trend_following | 15m | -0.25R (704) ✗ | -0.18R (836) ✗ | - | -0.34R (24) |
| trend_following | 1h | -0.12R (335) ✗ | -0.00R (343) | - | -0.29R (84) ✗ |
| trend_following | 30m | -0.26R (327) ✗ | -0.13R (450) ✗ | - | -0.20R (44) ✗ |
| trend_following | 4h | +0.33R (419) ✓ | -0.15R (44) ✗ | +1.14R (90) ✓ | +1.60R (569) ✓ |
| trend_following | 5m | -0.54R (668) ✗ | -0.41R (880) ✗ | - | -0.34R (124) ✗ |

✓ = made money with 30+ trades · ✗ = lost -0.10R or worse · fewer than 30 trades = no mark (too few to say).

## Each regime

### STRONG_BULL
- families (all their trades in this regime): breakout +0.01R (24180); momentum -0.12R (3558); mtf_pullback -0.13R (25240); trend_following -0.34R (616); liquidity_reversal -0.63R (715)
- made money here: TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.54R over 105 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h (lab) +0.49R over 33 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.42R over 44 trades [APPROVED]; donchian_breakout-VEXIT-FDISP-S1 v1.0 4h (lab) +0.38R over 51 trades [BACKTESTING]; P01-BREAKOUT-V4-S1 v1.0 4h (lab) +0.36R over 69 trades [BACKTESTING]; donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 4h (lab) +0.35R over 39 trades [PAPER_TRADING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.87R over 412 trades; PB-B-SWEEP v1.0 5m -0.54R over 41 trades; donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 30m (lab) -0.52R over 37 trades; ema_9_21_cross v1.0 30m -0.50R over 52 trades; ema_9_21_cross v1.0 5m -0.46R over 275 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.40R over 114 trades
- no trade looks like: no long setup from a strategy that fits, or price far above its averages (chasing)

### WEAK_BULL
- families (all their trades in this regime): breakout -0.01R (50579); momentum -0.15R (10059); mtf_pullback -0.16R (54698); trend_following -0.25R (1665); smc -0.38R (150); liquidity_reversal -0.66R (1410)
- made money here: P01-BREAKOUT-V3-FDISP v1.0 4h (lab) +0.54R over 64 trades [VALIDATION]; P01-BREAKOUT-V3 v1.0 4h (lab) +0.51R over 85 trades [BACKTESTING]; P01-BREAKOUT-V4 v1.0 4h (lab) +0.50R over 204 trades [BACKTESTING]; P01-BREAKOUT-V3-FRETEST v1.0 4h (lab) +0.44R over 72 trades [VALIDATION]; donchian_breakout-VEXIT-S4 v1.1 4h (lab) +0.44R over 128 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h (lab) +0.43R over 111 trades [PAPER_TRADING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.87R over 695 trades; PB-B-SWEEP v1.0 5m -0.70R over 81 trades; liquidity_sweep_reversal v1.0 30m -0.60R over 68 trades; ema_9_21_cross v1.0 5m -0.59R over 393 trades; liquidity_sweep_reversal v1.0 15m -0.52R over 342 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.46R over 101 trades
- no trade looks like: no setup, or the higher timeframes disagree

### RANGE
- families (all their trades in this regime): trend_following +0.35R (41); mtf_pullback +0.08R (6733); breakout -0.01R (5265); momentum -0.11R (12023); mean_reversion -0.24R (42499); smc -0.35R (806); liquidity_reversal -0.44R (1540)
- made money here: TRD-H4-PULLBACK-S4 v1.0 30m (lab) +0.39R over 115 trades [BACKTESTING]; P12-LEADER-V2 v1.0 4h (lab) +0.39R over 96 trades [VALIDATION]; P13-TURTLE-C v1.0 4h (lab) +0.35R over 41 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-S2 v1.0 1h (lab) +0.32R over 111 trades [BACKTESTING]; TRD-H4-PULLBACK v1.0 30m +0.31R over 107 trades [FAILED]; TRD-H4-PULLBACK-S2 v1.0 30m (lab) +0.30R over 143 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.74R over 357 trades; PB-B-SWEEP v1.0 5m -0.60R over 232 trades; liquidity_sweep_reversal v1.0 15m -0.49R over 272 trades; PB-B-SWEEP-15M v1.0 15m -0.47R over 65 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.44R over 325 trades; liquidity_sweep_reversal v1.0 30m -0.42R over 122 trades
- no trade looks like: price in the middle of the range; breakouts without volume

### HIGH_VOL_RANGE
- families (all their trades in this regime): momentum -0.08R (428); mean_reversion -0.15R (2353)
- made money here: R4-CLUC v1.0 15m (lab) +0.17R over 40 trades [FAILED]; RANGE-CHANNEL-RECLAIM v1.0 4h (lab) +0.04R over 38 trades [FAILED]; P11-MOMENTUM-C v1.0 30m (lab) +0.03R over 164 trades [FAILED]; R4-CLUC v1.0 30m (lab) +0.02R over 40 trades [FAILED]
- lost money here: P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.32R over 214 trades; P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.32R over 59 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.27R over 39 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.22R over 447 trades; P11-MOMENTUM-V1-FRETEST-FDISP v1.0 30m (lab) -0.21R over 33 trades; P05-RANGE-REVERSAL-V2 v1.0 30m (lab) -0.20R over 193 trades
- no trade looks like: candles several ATRs wide: stops get hit by noise

### WEAK_BEAR
- families (all their trades in this regime): breakout -0.02R (54271); momentum -0.08R (11624); mtf_pullback -0.10R (59685); trend_following -0.21R (1810); smc -0.31R (177); liquidity_reversal -0.57R (1695)
- made money here: P01-BREAKOUT-V2-FDISP-FNOTEXT v1.0 30m (lab) +0.52R over 45 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FDISP v1.0 4h (lab) +0.47R over 109 trades [VALIDATION]; donchian_breakout-VEXIT-S4-FDISP-FNOTEXT v1.0 30m (lab) +0.44R over 68 trades [BACKTESTING]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.40R over 118 trades [APPROVED]; donchian_breakout-VEXIT-FDISP-S2 v1.0 4h (lab) +0.34R over 149 trades [BACKTESTING]; donchian_breakout-VEXIT-FDISP-S1 v1.0 4h (lab) +0.33R over 136 trades [BACKTESTING]
- lost money here: PB-B-SWEEP v1.0 5m -0.84R over 132 trades; PB-B-SWEEP-15M v1.0 15m -0.76R over 38 trades; liquidity_sweep_reversal v1.0 5m -0.72R over 784 trades; liquidity_sweep_reversal v1.0 15m -0.59R over 282 trades; P09-SWEEP-MSS-V5 v1.0 30m (lab) -0.47R over 36 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.41R over 125 trades
- no trade looks like: no setup, or the higher timeframes disagree

### STRONG_BEAR
- families (all their trades in this regime): breakout -0.04R (21933); momentum -0.04R (3162); mtf_pullback -0.09R (25746); trend_following -0.31R (659); liquidity_reversal -0.54R (695)
- made money here: TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.50R over 47 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP v1.0 30m (lab) +0.47R over 48 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; donchian_breakout-VEXIT-FRETEST v1.0 4h (lab) +0.37R over 37 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m (lab) +0.33R over 63 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.65R over 416 trades; PB-B-SWEEP v1.0 5m -0.52R over 51 trades; ema_9_21_cross v1.0 5m -0.45R over 324 trades; liquidity_sweep_reversal v1.0 15m -0.45R over 139 trades; P07-SQUEEZE-RETEST-V5 v1.0 30m (lab) -0.29R over 129 trades; donchian_breakout-VEXIT-S4 v1.0 1h (lab) -0.27R over 157 trades
- no trade looks like: no short setup from a strategy that fits, or buying dips against the trend

### EXPANSION
- families (all their trades in this regime): trend_following +0.98R (579); breakout +0.10R (60913); mtf_pullback +0.05R (11768); momentum -0.08R (2256); liquidity_reversal -0.13R (84)
- made money here: P13-TURTLE-V2 v1.0 4h (lab) +2.65R over 57 trades [VALIDATION]; P13-TURTLE-V1 v1.0 4h (lab) +2.44R over 64 trades [VALIDATION]; P13-TURTLE-V3 v1.0 4h (lab) +2.36R over 59 trades [VALIDATION]; P13-TURTLE-V3-S2 v1.0 4h (lab) +2.35R over 61 trades [VALIDATION]; P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h (lab) +1.00R over 31 trades [BACKTESTING]; P02-EMA-PULLBACK-V4-S1-S5 v1.0 4h (lab) +0.62R over 50 trades [BACKTESTING]
- lost money here: P11-MOMENTUM-V1 v1.0 30m (lab) -0.48R over 46 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.43R over 37 trades; supertrend_flip v1.0 1h -0.40R over 37 trades; P02-EMA-PULLBACK-V5 v1.0 30m (lab) -0.38R over 43 trades; ema_9_21_cross v1.0 5m -0.34R over 124 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.34R over 96 trades
- no trade looks like: the move is already several ATRs old (late entry)

### COMPRESSION
- families (all their trades in this regime): mtf_pullback -0.02R (1162); breakout -0.10R (1090); momentum -0.29R (2632); mean_reversion -0.46R (2718); liquidity_reversal -0.58R (66)
- made money here: donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 30m (lab) +0.38R over 64 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FRETEST v1.0 30m (lab) +0.26R over 44 trades [BACKTESTING]; TRD-H4-PULLBACK-S3-S2 v1.0 5m (lab) +0.16R over 44 trades [FAILED]; P12-LEADER-C v1.0 4h (lab) +0.14R over 114 trades [FAILED]; TRD-H4-PULLBACK-S4-S2 v1.0 15m (lab) +0.13R over 63 trades [BACKTESTING]; TRD-H4-PULLBACK-noT4 v1.0 1h +0.11R over 88 trades [FAILED]
- lost money here: PB-B-SWEEP v1.0 5m -0.91R over 34 trades; bb_squeeze_breakout v1.0 15m -0.67R over 68 trades; P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.59R over 38 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.51R over 1742 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.47R over 180 trades; P11-MOMENTUM-V2 v1.0 30m (lab) -0.41R over 118 trades
- no trade looks like: before the break: wait for a close outside the range

### TRANSITION
- families (all their trades in this regime): trend_following +0.20R (49); mtf_pullback +0.03R (7875); breakout -0.02R (5310); smc -0.09R (765); momentum -0.15R (8403); liquidity_reversal -0.34R (1605)
- made money here: TRD-H4-BREAKOUT-FDISP-S2 v1.0 1h (lab) +0.59R over 60 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 1h (lab) +0.52R over 70 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.47R over 30 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.47R over 63 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m (lab) +0.45R over 54 trades [BACKTESTING]; TRD-H4-BREAKOUT-S2 v1.0 1h (lab) +0.41R over 144 trades [BACKTESTING]
- lost money here: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 5m (lab) -0.72R over 36 trades; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 5m (lab) -0.69R over 33 trades; PB-B-SWEEP v1.0 5m -0.56R over 174 trades; TRD-H4-BREAKOUT-S3-FDISP v1.0 5m (lab) -0.54R over 104 trades; PB-B-SWEEP-15M v1.0 15m -0.53R over 41 trades; TRD-H4-BREAKOUT-FDISP v1.0 5m (lab) -0.53R over 103 trades
- no trade looks like: the trend is changing: most trend and range strategies are unreliable here

### UNCLEAR
- families (all their trades in this regime): trend_following -0.12R (49); momentum -0.19R (7110); liquidity_reversal -0.36R (437)
- made money here: P12-LEADER-V2 v1.0 4h (lab) +0.16R over 83 trades [VALIDATION]; P12-LEADER-V3 v1.0 1h (lab) +0.07R over 109 trades [FAILED]; P11-MOMENTUM-V3-FDISP-FRETEST v1.0 1h (lab) +0.07R over 245 trades [FAILED]; P12-LEADER-V1 v1.0 4h (lab) +0.03R over 101 trades [BACKTESTING]
- lost money here: PB-B-SWEEP-15M v1.0 15m -0.81R over 31 trades; PB-B-SWEEP v1.0 5m -0.50R over 140 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.40R over 431 trades; P11-MOMENTUM-V2 v1.0 30m (lab) -0.32R over 202 trades; P11-MOMENTUM-V1 v1.0 30m (lab) -0.29R over 745 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.28R over 639 trades
- no trade looks like: the data does not show a regime - stand aside

