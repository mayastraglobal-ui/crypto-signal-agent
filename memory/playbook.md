# Regime playbook (generated - do not edit)

Written by the Sunday research run 2026-11-29 07:55 UTC (updated weekly) from backtest trades only (all coins, all history, fees included), split by the market regime at entry. A cell or family needs 30+ trades in a regime to be listed. [status] = its lifecycle status now.

**A map, not a signal.** "Made money here" is measured history, not a forecast, and is not significance-tested per regime; only APPROVED strategies send emails. Nothing here is advice.

## Which families work where (family x timeframe x regime group)

| Family | TF | BULL | BEAR | RANGE | TRANSITION |
|---|---|---|---|---|---|
| breakout | 15m | -0.12R (18066) ✗ | -0.05R (18883) | -0.06R (2275) | -0.04R (6720) |
| breakout | 1h | +0.00R (18264) | -0.09R (15886) | +0.10R (1043) ✓ | +0.14R (22993) ✓ |
| breakout | 30m | -0.03R (15892) | +0.02R (15575) ✓ | +0.05R (1532) ✓ | -0.01R (9874) |
| breakout | 4h | +0.28R (4475) ✓ | +0.13R (3974) ✓ | -0.29R (60) ✗ | +0.18R (6614) ✓ |
| breakout | 5m | -0.03R (5508) | -0.11R (7361) ✗ | -0.09R (2111) | -0.16R (3710) ✗ |
| liquidity_reversal | 15m | -0.42R (795) ✗ | -0.42R (761) ✗ | -0.36R (565) ✗ | -0.29R (752) ✗ |
| liquidity_reversal | 1h | -0.01R (24) | +0.17R (34) ✓ | -0.22R (95) ✗ | -0.18R (149) ✗ |
| liquidity_reversal | 30m | -0.30R (155) ✗ | -0.41R (132) ✗ | -0.39R (128) ✗ | -0.29R (115) ✗ |
| liquidity_reversal | 4h | +0.41R (6) | +0.02R (6) | - | -0.31R (6) |
| liquidity_reversal | 5m | -0.75R (1497) ✗ | -0.65R (1550) ✗ | -0.49R (992) ✗ | -0.35R (1266) ✗ |
| mean_reversion | 15m | - | - | -0.32R (22171) ✗ | - |
| mean_reversion | 1h | - | - | -0.16R (7897) ✗ | - |
| mean_reversion | 30m | - | - | -0.23R (12839) ✗ | - |
| mean_reversion | 4h | - | - | -0.05R (2707) | - |
| momentum | 15m | -0.18R (3387) ✗ | -0.04R (3630) | - | +0.05R (410) ✓ |
| momentum | 1h | -0.10R (2791) ✗ | -0.05R (2629) | -0.03R (2895) | -0.16R (2996) ✗ |
| momentum | 30m | -0.18R (6097) ✗ | -0.10R (7149) | -0.20R (10676) ✗ | -0.20R (11904) ✗ |
| momentum | 4h | +0.09R (1150) ✓ | -0.04R (876) | +0.10R (954) ✓ | +0.06R (1891) ✓ |
| mtf_pullback | 15m | -0.25R (28834) ✗ | -0.19R (30024) ✗ | +0.04R (1510) ✓ | -0.07R (4504) |
| mtf_pullback | 1h | -0.10R (15834) ✗ | -0.07R (15387) | +0.06R (703) ✓ | +0.17R (1248) ✓ |
| mtf_pullback | 30m | -0.18R (16844) ✗ | -0.11R (17644) ✗ | +0.05R (868) ✓ | -0.01R (2105) |
| mtf_pullback | 4h | +0.07R (4492) ✓ | +0.01R (4297) ✓ | - | +0.32R (970) ✓ |
| mtf_pullback | 5m | -0.11R (3421) ✗ | -0.07R (4184) | -0.03R (1250) | -0.03R (2492) |
| smc | 15m | +0.06R (94) ✓ | -0.35R (70) ✗ | - | -1.36R (4) |
| smc | 1h | -0.30R (29) | -0.01R (57) | -0.29R (377) ✗ | +0.11R (399) ✓ |
| smc | 30m | -0.50R (142) ✗ | -0.43R (170) ✗ | -0.36R (435) ✗ | -0.22R (338) ✗ |
| trend_following | 15m | -0.25R (705) ✗ | -0.19R (804) ✗ | - | -0.34R (22) |
| trend_following | 1h | -0.12R (335) ✗ | +0.01R (337) ✓ | - | -0.29R (84) ✗ |
| trend_following | 30m | -0.26R (326) ✗ | -0.12R (442) ✗ | - | -0.20R (44) ✗ |
| trend_following | 4h | +0.33R (419) ✓ | -0.15R (44) ✗ | +1.14R (90) ✓ | +1.60R (569) ✓ |
| trend_following | 5m | -0.54R (708) ✗ | -0.45R (800) ✗ | - | -0.35R (121) ✗ |

✓ = made money with 30+ trades · ✗ = lost -0.10R or worse · fewer than 30 trades = no mark (too few to say).

## Each regime

### STRONG_BULL
- families (all their trades in this regime): breakout +0.00R (20542); momentum -0.12R (3508); mtf_pullback -0.17R (20564); trend_following -0.34R (628); liquidity_reversal -0.63R (742)
- made money here: TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.54R over 105 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP v1.0 4h (lab) +0.42R over 44 trades [PAPER_TRADING]; P01-BREAKOUT-V4-S1 v1.0 4h (lab) +0.36R over 69 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.35R over 66 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m (lab) +0.31R over 81 trades [BACKTESTING]; P01-BREAKOUT-V2-FDISP-FRETEST v1.0 30m (lab) +0.31R over 123 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.82R over 441 trades; PB-B-SWEEP v1.0 5m -0.61R over 40 trades; ema_9_21_cross v1.0 30m -0.50R over 52 trades; ema_9_21_cross v1.0 5m -0.46R over 286 trades; liquidity_sweep_reversal v1.0 15m -0.39R over 189 trades; P07-SQUEEZE-RETEST-V3 v1.0 4h (lab) -0.39R over 31 trades
- no trade looks like: no long setup from a strategy that fits, or price far above its averages (chasing)

### WEAK_BULL
- families (all their trades in this regime): breakout -0.04R (41411); momentum -0.15R (9815); mtf_pullback -0.18R (48633); trend_following -0.26R (1693); smc -0.37R (150); liquidity_reversal -0.64R (1510)
- made money here: P01-BREAKOUT-V3 v1.0 4h (lab) +0.51R over 85 trades [VALIDATION]; P01-BREAKOUT-V4 v1.0 4h (lab) +0.50R over 204 trades [BACKTESTING]; donchian_breakout-VEXIT-S4 v1.1 4h (lab) +0.44R over 128 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP v1.0 4h (lab) +0.41R over 132 trades [PAPER_TRADING]; donchian_breakout-VEXIT-S4-FRETEST v1.0 4h (lab) +0.41R over 108 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-S2 v1.0 4h (lab) +0.40R over 168 trades [PAPER_TRADING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.82R over 782 trades; PB-B-SWEEP v1.0 5m -0.67R over 84 trades; liquidity_sweep_reversal v1.0 30m -0.60R over 68 trades; ema_9_21_cross v1.0 5m -0.60R over 422 trades; liquidity_sweep_reversal v1.0 15m -0.52R over 343 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.45R over 102 trades
- no trade looks like: no setup, or the higher timeframes disagree

### RANGE
- families (all their trades in this regime): trend_following +0.35R (41); mtf_pullback +0.03R (3602); breakout +0.00R (5236); momentum -0.12R (11440); mean_reversion -0.24R (40570); smc -0.34R (786); liquidity_reversal -0.44R (1563)
- made money here: P12-LEADER-V2 v1.0 4h (lab) +0.41R over 95 trades [VALIDATION]; P13-TURTLE-C v1.0 4h (lab) +0.35R over 41 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-S2 v1.0 1h (lab) +0.32R over 111 trades [BACKTESTING]; TRD-H4-PULLBACK v1.0 30m +0.31R over 107 trades [FAILED]; TRD-H4-PULLBACK-S2 v1.0 30m (lab) +0.30R over 143 trades [BACKTESTING]; P12-LEADER-V1 v1.0 4h (lab) +0.25R over 103 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.72R over 373 trades; PB-B-SWEEP v1.0 5m -0.59R over 234 trades; PB-B-SWEEP-15M v1.0 15m -0.52R over 64 trades; liquidity_sweep_reversal v1.0 15m -0.50R over 267 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.43R over 317 trades; liquidity_sweep_reversal v1.0 30m -0.41R over 121 trades
- no trade looks like: price in the middle of the range; breakouts without volume

### HIGH_VOL_RANGE
- families (all their trades in this regime): momentum -0.10R (422); mean_reversion -0.15R (2244)
- made money here: R4-CLUC v1.0 15m (lab) +0.17R over 40 trades [FAILED]; R4-CLUC v1.0 30m (lab) +0.02R over 40 trades [FAILED]; P11-MOMENTUM-C v1.0 30m (lab) +0.01R over 161 trades [FAILED]
- lost money here: P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.32R over 58 trades; P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.30R over 209 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.27R over 39 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.23R over 438 trades; P11-MOMENTUM-V1-FRETEST-FDISP v1.0 30m (lab) -0.21R over 33 trades; rsi2_dip_buy v1.0 15m -0.19R over 366 trades
- no trade looks like: candles several ATRs wide: stops get hit by noise

### WEAK_BEAR
- families (all their trades in this regime): breakout -0.04R (43421); momentum -0.08R (11164); mtf_pullback -0.13R (52220); trend_following -0.21R (1740); smc -0.28R (175); liquidity_reversal -0.59R (1646)
- made money here: P01-BREAKOUT-V2-FDISP-FNOTEXT v1.0 30m (lab) +0.55R over 44 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FDISP v1.0 4h (lab) +0.47R over 109 trades [VALIDATION]; donchian_breakout-VEXIT-S4-FDISP-FNOTEXT v1.0 30m (lab) +0.45R over 65 trades [BACKTESTING]; donchian_breakout-VEXIT-FDISP v1.0 4h (lab) +0.42R over 116 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m (lab) +0.38R over 43 trades [FAILED]; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m (lab) +0.37R over 41 trades [FAILED]
- lost money here: PB-B-SWEEP v1.0 5m -0.88R over 128 trades; PB-B-SWEEP-15M v1.0 15m -0.76R over 38 trades; liquidity_sweep_reversal v1.0 5m -0.74R over 755 trades; liquidity_sweep_reversal v1.0 15m -0.59R over 278 trades; P09-SWEEP-MSS-V5 v1.0 30m (lab) -0.48R over 37 trades; ema_9_21_cross v1.0 5m -0.42R over 509 trades
- no trade looks like: no setup, or the higher timeframes disagree

### STRONG_BEAR
- families (all their trades in this regime): momentum -0.03R (3033); breakout -0.03R (18011); mtf_pullback -0.13R (19146); trend_following -0.34R (606); liquidity_reversal -0.57R (610)
- made money here: TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.53R over 44 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP v1.0 30m (lab) +0.49R over 45 trades [BACKTESTING]; donchian_breakout-VEXIT-FRETEST v1.0 4h (lab) +0.41R over 36 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m (lab) +0.34R over 60 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.64R over 390 trades; PB-B-SWEEP v1.0 5m -0.56R over 39 trades; ema_9_21_cross v1.0 5m -0.51R over 291 trades; liquidity_sweep_reversal v1.0 15m -0.48R over 135 trades; P07-SQUEEZE-RETEST-V5 v1.0 30m (lab) -0.28R over 128 trades; donchian_breakout-VEXIT-S4 v1.0 1h (lab) -0.27R over 148 trades
- no trade looks like: no short setup from a strategy that fits, or buying dips against the trend

### EXPANSION
- families (all their trades in this regime): trend_following +0.98R (576); breakout +0.08R (44501); mtf_pullback -0.00R (7085); momentum -0.08R (2226); liquidity_reversal -0.10R (84)
- made money here: P13-TURTLE-V2 v1.0 4h (lab) +2.65R over 57 trades [VALIDATION]; P13-TURTLE-V1 v1.0 4h (lab) +2.44R over 64 trades [VALIDATION]; P13-TURTLE-V3 v1.0 4h (lab) +2.36R over 59 trades [VALIDATION]; P13-TURTLE-V3-S2 v1.0 4h (lab) +2.35R over 61 trades [VALIDATION]; P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h (lab) +1.00R over 31 trades [BACKTESTING]; TRD-H4-PULLBACK-S2 v1.0 1h (lab) +0.39R over 357 trades [BACKTESTING]
- lost money here: P11-MOMENTUM-V1 v1.0 30m (lab) -0.52R over 45 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.47R over 36 trades; supertrend_flip v1.0 1h -0.40R over 37 trades; P02-EMA-PULLBACK-V5 v1.0 30m (lab) -0.38R over 43 trades; P02-EMA-PULLBACK-V5 v1.0 1h (lab) -0.37R over 50 trades; P08-SESSION-BREAKOUT-V5 v1.0 30m (lab) -0.36R over 127 trades
- no trade looks like: the move is already several ATRs old (late entry)

### COMPRESSION
- families (all their trades in this regime): mtf_pullback -0.04R (672); breakout -0.10R (937); momentum -0.28R (2527); mean_reversion -0.47R (2681); liquidity_reversal -0.94R (33)
- made money here: donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 30m (lab) +0.45R over 61 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FRETEST v1.0 30m (lab) +0.36R over 41 trades [BACKTESTING]; P12-LEADER-C v1.0 4h (lab) +0.15R over 113 trades [FAILED]; TRD-H4-PULLBACK-noT4 v1.0 1h +0.14R over 86 trades [FAILED]; bb_squeeze_breakout v1.0 1h +0.10R over 57 trades [BACKTESTING]; donchian_breakout-VEXIT-S4 v1.1 30m (lab) +0.08R over 47 trades [FAILED]
- lost money here: PB-B-SWEEP v1.0 5m -0.94R over 33 trades; bb_squeeze_breakout v1.0 15m -0.73R over 65 trades; P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.59R over 38 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.52R over 1729 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.45R over 175 trades; P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.43R over 427 trades
- no trade looks like: before the break: wait for a close outside the range

### TRANSITION
- families (all their trades in this regime): trend_following +0.20R (49); mtf_pullback +0.01R (4022); breakout -0.01R (5221); smc -0.04R (732); momentum -0.14R (8079); liquidity_reversal -0.32R (1599)
- made money here: TRD-H4-BREAKOUT-FDISP-S2 v1.0 1h (lab) +0.59R over 60 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 1h (lab) +0.52R over 70 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.47R over 30 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.47R over 63 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m (lab) +0.45R over 54 trades [BACKTESTING]; TRD-H4-BREAKOUT-S2 v1.0 1h (lab) +0.41R over 143 trades [BACKTESTING]
- lost money here: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 5m (lab) -0.73R over 35 trades; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 5m (lab) -0.69R over 32 trades; PB-B-SWEEP-15M v1.0 15m -0.61R over 39 trades; PB-B-SWEEP v1.0 5m -0.58R over 177 trades; TRD-H4-BREAKOUT-S3-FDISP v1.0 5m (lab) -0.53R over 101 trades; TRD-H4-BREAKOUT-FDISP v1.0 5m (lab) -0.52R over 100 trades
- no trade looks like: the trend is changing: most trend and range strategies are unreliable here

### UNCLEAR
- families (all their trades in this regime): trend_following -0.12R (49); momentum -0.20R (6798); liquidity_reversal -0.33R (437)
- made money here: P12-LEADER-V2 v1.0 4h (lab) +0.18R over 81 trades [VALIDATION]; P12-LEADER-V3 v1.0 1h (lab) +0.07R over 106 trades [FAILED]; P12-LEADER-V1 v1.0 4h (lab) +0.05R over 99 trades [BACKTESTING]
- lost money here: PB-B-SWEEP v1.0 5m -0.56R over 131 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.40R over 429 trades; P11-MOMENTUM-V2 v1.0 30m (lab) -0.31R over 204 trades; P11-MOMENTUM-V1 v1.0 30m (lab) -0.29R over 742 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.28R over 634 trades; PB-B-GRADED v1.0 15m -0.27R over 147 trades
- no trade looks like: the data does not show a regime - stand aside

