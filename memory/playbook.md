# Regime playbook (generated - do not edit)

Written by the Sunday research run 2026-12-20 01:16 UTC (updated weekly) from backtest trades only (all coins, all history, fees included), split by the market regime at entry. A cell or family needs 30+ trades in a regime to be listed. [status] = its lifecycle status now.

**A map, not a signal.** "Made money here" is measured history, not a forecast, and is not significance-tested per regime; only APPROVED strategies send emails. Nothing here is advice.

## Which families work where (family x timeframe x regime group)

| Family | TF | BULL | BEAR | RANGE | TRANSITION |
|---|---|---|---|---|---|
| breakout | 15m | -0.11R (19198) ✗ | -0.04R (20821) | -0.07R (2322) | -0.04R (7260) |
| breakout | 1h | +0.02R (22286) ✓ | -0.09R (19750) | +0.10R (1084) ✓ | +0.14R (29902) ✓ |
| breakout | 30m | -0.02R (19546) | +0.03R (19707) ✓ | +0.04R (1727) ✓ | -0.01R (12684) |
| breakout | 4h | +0.27R (7031) ✓ | +0.12R (6268) ✓ | -0.34R (69) ✗ | +0.21R (11075) ✓ |
| breakout | 5m | -0.02R (5118) | -0.10R (8016) ✗ | -0.09R (2101) | -0.18R (3796) ✗ |
| liquidity_reversal | 15m | -0.42R (789) ✗ | -0.41R (774) ✗ | -0.35R (566) ✗ | -0.29R (764) ✗ |
| liquidity_reversal | 1h | -0.01R (24) | +0.17R (34) ✓ | -0.23R (96) ✗ | -0.20R (151) ✗ |
| liquidity_reversal | 30m | -0.30R (155) ✗ | -0.41R (135) ✗ | -0.40R (129) ✗ | -0.32R (124) ✗ |
| liquidity_reversal | 4h | +0.41R (6) | +0.02R (6) | - | -0.31R (6) |
| liquidity_reversal | 5m | -0.77R (1387) ✗ | -0.62R (1667) ✗ | -0.49R (976) ✗ | -0.37R (1267) ✗ |
| mean_reversion | 15m | - | - | -0.32R (22233) ✗ | - |
| mean_reversion | 1h | - | - | -0.16R (7948) ✗ | - |
| mean_reversion | 30m | - | - | -0.23R (12842) ✗ | - |
| mean_reversion | 4h | - | - | -0.06R (4642) | - |
| momentum | 15m | -0.18R (3375) ✗ | -0.03R (3670) | - | +0.06R (415) ✓ |
| momentum | 1h | -0.11R (2852) ✗ | -0.05R (2787) | -0.02R (3469) | -0.14R (3485) ✗ |
| momentum | 30m | -0.18R (6089) ✗ | -0.10R (7294) | -0.20R (10783) ✗ | -0.20R (11950) ✗ |
| momentum | 4h | +0.10R (1295) ✓ | -0.04R (1023) | +0.09R (965) ✓ | +0.06R (1911) ✓ |
| mtf_pullback | 15m | -0.24R (30272) ✗ | -0.17R (32064) ✗ | +0.07R (2147) ✓ | -0.05R (5721) |
| mtf_pullback | 1h | -0.10R (16783) ✗ | -0.06R (16434) | +0.09R (917) ✓ | +0.22R (1936) ✓ |
| mtf_pullback | 30m | -0.18R (17672) ✗ | -0.10R (18790) | +0.11R (1210) ✓ | +0.04R (2851) ✓ |
| mtf_pullback | 4h | +0.08R (5417) ✓ | +0.02R (5222) ✓ | - | +0.32R (1275) ✓ |
| mtf_pullback | 5m | -0.09R (4591) | -0.05R (6625) | -0.05R (1773) | -0.04R (3771) |
| smc | 15m | +0.06R (94) ✓ | -0.31R (71) ✗ | - | -1.36R (4) |
| smc | 1h | -0.30R (29) | -0.03R (58) | -0.30R (385) ✗ | +0.06R (416) ✓ |
| smc | 30m | -0.51R (141) ✗ | -0.46R (173) ✗ | -0.37R (449) ✗ | -0.27R (355) ✗ |
| trend_following | 15m | -0.25R (704) ✗ | -0.18R (832) ✗ | - | -0.34R (24) |
| trend_following | 1h | -0.12R (335) ✗ | -0.00R (343) | - | -0.29R (84) ✗ |
| trend_following | 30m | -0.26R (327) ✗ | -0.13R (450) ✗ | - | -0.20R (44) ✗ |
| trend_following | 4h | +0.33R (419) ✓ | -0.15R (44) ✗ | +1.14R (90) ✓ | +1.60R (569) ✓ |
| trend_following | 5m | -0.53R (677) ✗ | -0.42R (868) ✗ | - | -0.34R (124) ✗ |

✓ = made money with 30+ trades · ✗ = lost -0.10R or worse · fewer than 30 trades = no mark (too few to say).

## Each regime

### STRONG_BULL
- families (all their trades in this regime): breakout +0.01R (23549); momentum -0.12R (3535); mtf_pullback -0.15R (22733); trend_following -0.34R (620); liquidity_reversal -0.63R (717)
- made money here: TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.54R over 105 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h (lab) +0.49R over 33 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.42R over 44 trades [APPROVED]; donchian_breakout-VEXIT-FDISP-S1 v1.0 4h (lab) +0.38R over 51 trades [BACKTESTING]; P01-BREAKOUT-V4-S1 v1.0 4h (lab) +0.36R over 69 trades [BACKTESTING]; donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 4h (lab) +0.35R over 39 trades [PAPER_TRADING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.85R over 417 trades; PB-B-SWEEP v1.0 5m -0.55R over 40 trades; donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 30m (lab) -0.52R over 37 trades; ema_9_21_cross v1.0 30m -0.50R over 52 trades; ema_9_21_cross v1.0 5m -0.46R over 279 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.41R over 115 trades
- no trade looks like: no long setup from a strategy that fits, or price far above its averages (chasing)

### WEAK_BULL
- families (all their trades in this regime): breakout -0.02R (49324); momentum -0.15R (9973); mtf_pullback -0.16R (51754); trend_following -0.25R (1670); smc -0.38R (149); liquidity_reversal -0.66R (1419)
- made money here: P01-BREAKOUT-V3 v1.0 4h (lab) +0.51R over 85 trades [BACKTESTING]; P01-BREAKOUT-V4 v1.0 4h (lab) +0.50R over 204 trades [BACKTESTING]; donchian_breakout-VEXIT-S4 v1.1 4h (lab) +0.44R over 128 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h (lab) +0.43R over 111 trades [PAPER_TRADING]; donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 4h (lab) +0.43R over 80 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 4h (lab) +0.42R over 146 trades [PAPER_TRADING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.86R over 701 trades; PB-B-SWEEP v1.0 5m -0.70R over 81 trades; liquidity_sweep_reversal v1.0 30m -0.60R over 68 trades; ema_9_21_cross v1.0 5m -0.59R over 398 trades; liquidity_sweep_reversal v1.0 15m -0.52R over 342 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.46R over 101 trades
- no trade looks like: no setup, or the higher timeframes disagree

### RANGE
- families (all their trades in this regime): trend_following +0.35R (41); mtf_pullback +0.05R (5014); breakout -0.01R (5265); momentum -0.11R (12007); mean_reversion -0.24R (42480); smc -0.35R (806); liquidity_reversal -0.44R (1545)
- made money here: TRD-H4-PULLBACK-S4 v1.0 30m (lab) +0.39R over 115 trades [BACKTESTING]; P12-LEADER-V2 v1.0 4h (lab) +0.39R over 96 trades [VALIDATION]; P13-TURTLE-C v1.0 4h (lab) +0.35R over 41 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-S2 v1.0 1h (lab) +0.32R over 111 trades [BACKTESTING]; TRD-H4-PULLBACK v1.0 30m +0.31R over 107 trades [FAILED]; TRD-H4-PULLBACK-S2 v1.0 30m (lab) +0.30R over 143 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.74R over 356 trades; PB-B-SWEEP v1.0 5m -0.58R over 232 trades; liquidity_sweep_reversal v1.0 15m -0.49R over 272 trades; PB-B-SWEEP-15M v1.0 15m -0.48R over 63 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.44R over 325 trades; liquidity_sweep_reversal v1.0 30m -0.42R over 122 trades
- no trade looks like: price in the middle of the range; breakouts without volume

### HIGH_VOL_RANGE
- families (all their trades in this regime): momentum -0.09R (427); mean_reversion -0.15R (2352)
- made money here: R4-CLUC v1.0 15m (lab) +0.17R over 40 trades [FAILED]; RANGE-CHANNEL-RECLAIM v1.0 4h (lab) +0.04R over 38 trades [FAILED]; P11-MOMENTUM-C v1.0 30m (lab) +0.02R over 163 trades [FAILED]; R4-CLUC v1.0 30m (lab) +0.02R over 40 trades [FAILED]
- lost money here: P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.32R over 59 trades; P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.31R over 213 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.27R over 39 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.22R over 448 trades; P11-MOMENTUM-V1-FRETEST-FDISP v1.0 30m (lab) -0.21R over 33 trades; P05-RANGE-REVERSAL-V2 v1.0 30m (lab) -0.20R over 193 trades
- no trade looks like: candles several ATRs wide: stops get hit by noise

### WEAK_BEAR
- families (all their trades in this regime): breakout -0.03R (52912); momentum -0.08R (11533); mtf_pullback -0.11R (56429); trend_following -0.21R (1800); smc -0.31R (177); liquidity_reversal -0.57R (1702)
- made money here: P01-BREAKOUT-V2-FDISP-FNOTEXT v1.0 30m (lab) +0.52R over 45 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FDISP v1.0 4h (lab) +0.47R over 109 trades [VALIDATION]; donchian_breakout-VEXIT-S4-FDISP-FNOTEXT v1.0 30m (lab) +0.44R over 68 trades [BACKTESTING]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.40R over 118 trades [APPROVED]; donchian_breakout-VEXIT-FDISP-S2 v1.0 4h (lab) +0.34R over 149 trades [BACKTESTING]; donchian_breakout-VEXIT-FDISP-S1 v1.0 4h (lab) +0.33R over 136 trades [BACKTESTING]
- lost money here: PB-B-SWEEP v1.0 5m -0.84R over 133 trades; PB-B-SWEEP-15M v1.0 15m -0.76R over 38 trades; liquidity_sweep_reversal v1.0 5m -0.71R over 786 trades; liquidity_sweep_reversal v1.0 15m -0.59R over 282 trades; P09-SWEEP-MSS-V5 v1.0 30m (lab) -0.47R over 36 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.41R over 125 trades
- no trade looks like: no setup, or the higher timeframes disagree

### STRONG_BEAR
- families (all their trades in this regime): breakout -0.03R (21317); momentum -0.04R (3151); mtf_pullback -0.11R (22516); trend_following -0.32R (653); liquidity_reversal -0.55R (687)
- made money here: TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.50R over 47 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP v1.0 30m (lab) +0.47R over 48 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; donchian_breakout-VEXIT-FRETEST v1.0 4h (lab) +0.37R over 37 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-FDISP-S2 v1.0 30m (lab) +0.33R over 63 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.65R over 411 trades; PB-B-SWEEP v1.0 5m -0.54R over 51 trades; liquidity_sweep_reversal v1.0 15m -0.48R over 137 trades; ema_9_21_cross v1.0 5m -0.47R over 319 trades; P07-SQUEEZE-RETEST-V5 v1.0 30m (lab) -0.28R over 128 trades; PB-B-GRADED v1.0 5m -0.27R over 58 trades
- no trade looks like: no short setup from a strategy that fits, or buying dips against the trend

### EXPANSION
- families (all their trades in this regime): trend_following +0.98R (579); breakout +0.09R (59189); mtf_pullback +0.03R (9585); momentum -0.08R (2248); liquidity_reversal -0.13R (84)
- made money here: P13-TURTLE-V2 v1.0 4h (lab) +2.65R over 57 trades [VALIDATION]; P13-TURTLE-V1 v1.0 4h (lab) +2.44R over 64 trades [VALIDATION]; P13-TURTLE-V3 v1.0 4h (lab) +2.36R over 59 trades [VALIDATION]; P13-TURTLE-V3-S2 v1.0 4h (lab) +2.35R over 61 trades [VALIDATION]; P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h (lab) +1.00R over 31 trades [BACKTESTING]; P02-EMA-PULLBACK-V4-S1-S5 v1.0 4h (lab) +0.62R over 50 trades [BACKTESTING]
- lost money here: P11-MOMENTUM-V1 v1.0 30m (lab) -0.52R over 45 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.43R over 37 trades; supertrend_flip v1.0 1h -0.40R over 37 trades; P02-EMA-PULLBACK-V5 v1.0 30m (lab) -0.38R over 43 trades; ema_9_21_cross v1.0 5m -0.34R over 124 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.34R over 96 trades
- no trade looks like: the move is already several ATRs old (late entry)

### COMPRESSION
- families (all their trades in this regime): mtf_pullback -0.02R (922); breakout -0.10R (1090); momentum -0.29R (2631); mean_reversion -0.47R (2711); liquidity_reversal -0.58R (66)
- made money here: donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 30m (lab) +0.38R over 64 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FRETEST v1.0 30m (lab) +0.26R over 44 trades [BACKTESTING]; P12-LEADER-C v1.0 4h (lab) +0.14R over 114 trades [FAILED]; TRD-H4-PULLBACK-S4-S2 v1.0 15m (lab) +0.13R over 63 trades [BACKTESTING]; TRD-H4-PULLBACK-noT4 v1.0 1h +0.11R over 88 trades [FAILED]; donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 30m (lab) +0.08R over 75 trades [BACKTESTING]
- lost money here: PB-B-SWEEP v1.0 5m -0.91R over 34 trades; bb_squeeze_breakout v1.0 15m -0.67R over 68 trades; P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.59R over 38 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.52R over 1740 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.47R over 180 trades; P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.42R over 443 trades
- no trade looks like: before the break: wait for a close outside the range

### TRANSITION
- families (all their trades in this regime): trend_following +0.20R (49); mtf_pullback +0.03R (5752); breakout -0.03R (5311); smc -0.09R (765); momentum -0.15R (8348); liquidity_reversal -0.34R (1616)
- made money here: TRD-H4-BREAKOUT-FDISP-S2 v1.0 1h (lab) +0.59R over 60 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 1h (lab) +0.52R over 70 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.47R over 30 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.47R over 63 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m (lab) +0.45R over 54 trades [BACKTESTING]; TRD-H4-BREAKOUT-S2 v1.0 1h (lab) +0.41R over 144 trades [BACKTESTING]
- lost money here: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 5m (lab) -0.72R over 36 trades; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 5m (lab) -0.69R over 33 trades; PB-B-SWEEP v1.0 5m -0.59R over 175 trades; PB-B-SWEEP-15M v1.0 15m -0.58R over 40 trades; TRD-H4-BREAKOUT-S3-FDISP v1.0 5m (lab) -0.54R over 104 trades; TRD-H4-BREAKOUT-FDISP v1.0 5m (lab) -0.53R over 103 trades
- no trade looks like: the trend is changing: most trend and range strategies are unreliable here

### UNCLEAR
- families (all their trades in this regime): trend_following -0.12R (49); momentum -0.19R (7050); liquidity_reversal -0.37R (436)
- made money here: P12-LEADER-V2 v1.0 4h (lab) +0.18R over 81 trades [VALIDATION]; P12-LEADER-V3 v1.0 1h (lab) +0.07R over 109 trades [FAILED]; P11-MOMENTUM-V3-FDISP-FRETEST v1.0 1h (lab) +0.07R over 242 trades [FAILED]; P12-LEADER-V1 v1.0 4h (lab) +0.05R over 99 trades [BACKTESTING]
- lost money here: PB-B-SWEEP-15M v1.0 15m -0.81R over 31 trades; PB-B-SWEEP v1.0 5m -0.51R over 139 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.40R over 427 trades; P11-MOMENTUM-V2 v1.0 30m (lab) -0.32R over 202 trades; P11-MOMENTUM-V1 v1.0 30m (lab) -0.30R over 740 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.28R over 635 trades
- no trade looks like: the data does not show a regime - stand aside

