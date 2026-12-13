# Regime playbook (generated - do not edit)

Written by the Sunday research run 2026-12-13 05:51 UTC (updated weekly) from backtest trades only (all coins, all history, fees included), split by the market regime at entry. A cell or family needs 30+ trades in a regime to be listed. [status] = its lifecycle status now.

**A map, not a signal.** "Made money here" is measured history, not a forecast, and is not significance-tested per regime; only APPROVED strategies send emails. Nothing here is advice.

## Which families work where (family x timeframe x regime group)

| Family | TF | BULL | BEAR | RANGE | TRANSITION |
|---|---|---|---|---|---|
| breakout | 15m | -0.11R (19201) ✗ | -0.04R (20586) | -0.07R (2320) | -0.04R (7239) |
| breakout | 1h | +0.02R (21629) ✓ | -0.08R (18971) | +0.10R (1084) ✓ | +0.14R (28569) ✓ |
| breakout | 30m | -0.02R (18878) | +0.04R (18796) ✓ | +0.04R (1712) ✓ | -0.01R (12151) |
| breakout | 4h | +0.27R (6287) ✓ | +0.14R (5596) ✓ | -0.34R (69) ✗ | +0.20R (9314) ✓ |
| breakout | 5m | -0.03R (5150) | -0.10R (7846) | -0.10R (2117) | -0.19R (3813) ✗ |
| liquidity_reversal | 15m | -0.42R (791) ✗ | -0.41R (769) ✗ | -0.35R (567) ✗ | -0.29R (767) ✗ |
| liquidity_reversal | 1h | -0.01R (24) | +0.17R (34) ✓ | -0.23R (96) ✗ | -0.18R (149) ✗ |
| liquidity_reversal | 30m | -0.30R (155) ✗ | -0.42R (134) ✗ | -0.40R (129) ✗ | -0.30R (120) ✗ |
| liquidity_reversal | 4h | +0.41R (6) | +0.02R (6) | - | -0.31R (6) |
| liquidity_reversal | 5m | -0.76R (1412) ✗ | -0.62R (1636) ✗ | -0.50R (988) ✗ | -0.38R (1260) ✗ |
| mean_reversion | 15m | - | - | -0.33R (22315) ✗ | - |
| mean_reversion | 1h | - | - | -0.16R (7939) ✗ | - |
| mean_reversion | 30m | - | - | -0.23R (12881) ✗ | - |
| mean_reversion | 4h | - | - | -0.06R (4638) | - |
| momentum | 15m | -0.20R (3433) ✗ | -0.04R (3724) | - | +0.05R (415) ✓ |
| momentum | 1h | -0.11R (2866) ✗ | -0.05R (2791) | -0.02R (3465) | -0.14R (3484) ✗ |
| momentum | 30m | -0.19R (6176) ✗ | -0.09R (7317) | -0.20R (10823) ✗ | -0.20R (12056) ✗ |
| momentum | 4h | +0.09R (1154) ✓ | -0.04R (889) | +0.09R (965) ✓ | +0.06R (1900) ✓ |
| mtf_pullback | 15m | -0.24R (30273) ✗ | -0.17R (31894) ✗ | +0.07R (2143) ✓ | -0.05R (5701) |
| mtf_pullback | 1h | -0.10R (16782) ✗ | -0.06R (16328) | +0.09R (912) ✓ | +0.23R (1930) ✓ |
| mtf_pullback | 30m | -0.18R (17680) ✗ | -0.10R (18662) | +0.10R (1206) ✓ | +0.04R (2839) ✓ |
| mtf_pullback | 4h | +0.08R (5064) ✓ | +0.02R (4858) ✓ | - | +0.30R (1194) ✓ |
| mtf_pullback | 5m | -0.09R (4622) | -0.04R (6456) | -0.07R (1802) | -0.05R (3762) |
| smc | 15m | +0.06R (94) ✓ | -0.31R (69) ✗ | - | -1.36R (4) |
| smc | 1h | -0.30R (29) | -0.01R (57) | -0.31R (384) ✗ | +0.10R (404) ✓ |
| smc | 30m | -0.51R (141) ✗ | -0.45R (171) ✗ | -0.38R (447) ✗ | -0.23R (343) ✗ |
| trend_following | 15m | -0.25R (704) ✗ | -0.18R (827) ✗ | - | -0.31R (23) |
| trend_following | 1h | -0.12R (335) ✗ | +0.00R (339) | - | -0.29R (84) ✗ |
| trend_following | 30m | -0.26R (326) ✗ | -0.12R (443) ✗ | - | -0.20R (44) ✗ |
| trend_following | 4h | +0.33R (419) ✓ | -0.15R (44) ✗ | +1.14R (90) ✓ | +1.60R (569) ✓ |
| trend_following | 5m | -0.54R (682) ✗ | -0.43R (848) ✗ | - | -0.34R (121) ✗ |

✓ = made money with 30+ trades · ✗ = lost -0.10R or worse · fewer than 30 trades = no mark (too few to say).

## Each regime

### STRONG_BULL
- families (all their trades in this regime): breakout +0.01R (23022); momentum -0.13R (3543); mtf_pullback -0.15R (22730); trend_following -0.34R (621); liquidity_reversal -0.63R (722)
- made money here: TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.54R over 105 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h (lab) +0.49R over 33 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.42R over 44 trades [APPROVED]; donchian_breakout-VEXIT-FDISP-S1 v1.0 4h (lab) +0.38R over 51 trades [PAPER_TRADING]; P01-BREAKOUT-V4-S1 v1.0 4h (lab) +0.36R over 69 trades [BACKTESTING]; donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 4h (lab) +0.35R over 39 trades [PAPER_TRADING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.85R over 421 trades; PB-B-SWEEP v1.0 5m -0.55R over 40 trades; donchian_breakout-VEXIT-FDISP-S1-FNOTEXT v1.0 30m (lab) -0.52R over 37 trades; ema_9_21_cross v1.0 30m -0.50R over 52 trades; ema_9_21_cross v1.0 5m -0.46R over 280 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.41R over 115 trades
- no trade looks like: no long setup from a strategy that fits, or price far above its averages (chasing)

### WEAK_BULL
- families (all their trades in this regime): breakout -0.02R (47817); momentum -0.16R (9983); mtf_pullback -0.17R (51463); trend_following -0.25R (1673); smc -0.38R (149); liquidity_reversal -0.66R (1440)
- made money here: P01-BREAKOUT-V3 v1.0 4h (lab) +0.51R over 85 trades [VALIDATION]; P01-BREAKOUT-V4 v1.0 4h (lab) +0.50R over 204 trades [BACKTESTING]; donchian_breakout-VEXIT-S4 v1.1 4h (lab) +0.44R over 128 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-FRETEST v1.0 4h (lab) +0.43R over 111 trades [PAPER_TRADING]; donchian_breakout-VEXIT-S4-FDISP-FRETEST v1.0 4h (lab) +0.43R over 80 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-S1-FRETEST v1.0 4h (lab) +0.42R over 146 trades [PAPER_TRADING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.85R over 721 trades; PB-B-SWEEP v1.0 5m -0.70R over 81 trades; liquidity_sweep_reversal v1.0 30m -0.60R over 68 trades; ema_9_21_cross v1.0 5m -0.59R over 402 trades; liquidity_sweep_reversal v1.0 15m -0.52R over 342 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.46R over 101 trades
- no trade looks like: no setup, or the higher timeframes disagree

### RANGE
- families (all their trades in this regime): trend_following +0.35R (41); mtf_pullback +0.04R (5025); breakout -0.01R (5273); momentum -0.11R (12024); mean_reversion -0.24R (42567); smc -0.36R (803); liquidity_reversal -0.44R (1552)
- made money here: TRD-H4-PULLBACK-S4 v1.0 30m (lab) +0.39R over 115 trades [BACKTESTING]; P12-LEADER-V2 v1.0 4h (lab) +0.39R over 96 trades [VALIDATION]; P13-TURTLE-C v1.0 4h (lab) +0.35R over 41 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-S2 v1.0 1h (lab) +0.32R over 111 trades [BACKTESTING]; TRD-H4-PULLBACK v1.0 30m +0.31R over 107 trades [FAILED]; TRD-H4-PULLBACK-S2 v1.0 30m (lab) +0.30R over 143 trades [BACKTESTING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.74R over 362 trades; PB-B-SWEEP v1.0 5m -0.58R over 233 trades; liquidity_sweep_reversal v1.0 15m -0.49R over 272 trades; PB-B-SWEEP-15M v1.0 15m -0.48R over 63 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.45R over 324 trades; liquidity_sweep_reversal v1.0 30m -0.42R over 122 trades
- no trade looks like: price in the middle of the range; breakouts without volume

### HIGH_VOL_RANGE
- families (all their trades in this regime): momentum -0.08R (438); mean_reversion -0.14R (2353)
- made money here: R4-CLUC v1.0 15m (lab) +0.17R over 40 trades [FAILED]; RANGE-CHANNEL-RECLAIM v1.0 4h (lab) +0.04R over 38 trades [FAILED]; P11-MOMENTUM-V4 v1.0 30m (lab) +0.03R over 46 trades [FAILED]; P11-MOMENTUM-C v1.0 30m (lab) +0.02R over 169 trades [FAILED]; R4-CLUC v1.0 30m (lab) +0.02R over 40 trades [FAILED]
- lost money here: P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.28R over 218 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.27R over 39 trades; P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.23R over 60 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.22R over 445 trades; P11-MOMENTUM-V1-FRETEST-FDISP v1.0 30m (lab) -0.21R over 33 trades; P05-RANGE-REVERSAL-V2 v1.0 30m (lab) -0.20R over 191 trades
- no trade looks like: candles several ATRs wide: stops get hit by noise

### WEAK_BEAR
- families (all their trades in this regime): breakout -0.02R (50866); momentum -0.08R (11490); mtf_pullback -0.11R (55795); trend_following -0.21R (1782); smc -0.30R (175); liquidity_reversal -0.58R (1657)
- made money here: P01-BREAKOUT-V2-FDISP-FNOTEXT v1.0 30m (lab) +0.55R over 44 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FDISP-FNOTEXT v1.0 30m (lab) +0.48R over 66 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FDISP v1.0 4h (lab) +0.47R over 109 trades [VALIDATION]; donchian_breakout-VEXIT-FDISP v1.0 4h +0.42R over 116 trades [APPROVED]; donchian_breakout-VEXIT-FDISP-S2 v1.0 4h (lab) +0.35R over 147 trades [PAPER_TRADING]; donchian_breakout-VEXIT-FDISP-S1 v1.0 4h (lab) +0.34R over 134 trades [PAPER_TRADING]
- lost money here: PB-B-SWEEP v1.0 5m -0.84R over 134 trades; PB-B-SWEEP-15M v1.0 15m -0.74R over 39 trades; liquidity_sweep_reversal v1.0 5m -0.72R over 777 trades; liquidity_sweep_reversal v1.0 15m -0.58R over 279 trades; P09-SWEEP-MSS-V5 v1.0 30m (lab) -0.47R over 36 trades; S8-PDH-PDL-SWEEP-noSMC v1.0 30m -0.40R over 124 trades
- no trade looks like: no setup, or the higher timeframes disagree

### STRONG_BEAR
- families (all their trades in this regime): breakout -0.03R (20597); momentum -0.03R (3140); mtf_pullback -0.10R (22230); trend_following -0.32R (637); liquidity_reversal -0.54R (675)
- made money here: TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.50R over 47 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP v1.0 30m (lab) +0.47R over 48 trades [BACKTESTING]; donchian_breakout-VEXIT-FRETEST v1.0 4h (lab) +0.41R over 36 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 15m (lab) +0.40R over 34 trades [FAILED]; donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 4h (lab) +0.35R over 36 trades [PAPER_TRADING]
- lost money here: liquidity_sweep_reversal v1.0 5m -0.62R over 407 trades; PB-B-SWEEP v1.0 5m -0.57R over 47 trades; ema_9_21_cross v1.0 5m -0.48R over 311 trades; liquidity_sweep_reversal v1.0 15m -0.47R over 136 trades; PB-B-GRADED v1.0 5m -0.29R over 54 trades; P07-SQUEEZE-RETEST-V5 v1.0 30m (lab) -0.29R over 129 trades
- no trade looks like: no short setup from a strategy that fits, or buying dips against the trend

### EXPANSION
- families (all their trades in this regime): trend_following +0.98R (576); breakout +0.09R (55550); mtf_pullback +0.02R (9486); momentum -0.08R (2255); liquidity_reversal -0.13R (89)
- made money here: P13-TURTLE-V2 v1.0 4h (lab) +2.65R over 57 trades [VALIDATION]; P13-TURTLE-V1 v1.0 4h (lab) +2.44R over 64 trades [VALIDATION]; P13-TURTLE-V3 v1.0 4h (lab) +2.36R over 59 trades [VALIDATION]; P13-TURTLE-V3-S2 v1.0 4h (lab) +2.35R over 61 trades [VALIDATION]; P02-EMA-PULLBACK-V4-S6-FHTF-S4-S6 v1.0 4h (lab) +1.00R over 31 trades [BACKTESTING]; TRD-H4-PULLBACK-S4-S2 v1.0 1h (lab) +0.40R over 422 trades [BACKTESTING]
- lost money here: P11-MOMENTUM-V1 v1.0 30m (lab) -0.52R over 45 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.47R over 36 trades; supertrend_flip v1.0 1h -0.40R over 37 trades; P02-EMA-PULLBACK-V5 v1.0 30m (lab) -0.38R over 43 trades; P02-EMA-PULLBACK-V5 v1.0 1h (lab) -0.37R over 50 trades; ema_9_21_cross v1.0 5m -0.34R over 121 trades
- no trade looks like: the move is already several ATRs old (late entry)

### COMPRESSION
- families (all their trades in this regime): mtf_pullback -0.02R (955); breakout -0.10R (1094); momentum -0.30R (2639); mean_reversion -0.49R (2731); liquidity_reversal -0.55R (67)
- made money here: donchian_breakout-VEXIT-S4-FRETEST-S3 v1.0 30m (lab) +0.38R over 64 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FRETEST v1.0 30m (lab) +0.26R over 44 trades [BACKTESTING]; TRD-H4-PULLBACK-noT4 v1.0 1h +0.14R over 86 trades [FAILED]; P12-LEADER-C v1.0 4h (lab) +0.14R over 114 trades [FAILED]; TRD-H4-PULLBACK-S4-S2 v1.0 15m (lab) +0.13R over 63 trades [BACKTESTING]; donchian_breakout-VEXIT-S4-FRETEST-S4 v1.0 30m (lab) +0.08R over 75 trades [BACKTESTING]
- lost money here: PB-B-SWEEP v1.0 5m -0.84R over 35 trades; P06-VWAP-REVERSION-V2 v1.0 30m (lab) -0.71R over 43 trades; bb_squeeze_breakout v1.0 15m -0.67R over 68 trades; P06-VWAP-REVERSION-V2 v1.0 15m (lab) -0.54R over 461 trades; P05-RANGE-REVERSAL-V2 v1.0 15m (lab) -0.52R over 1737 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.47R over 180 trades
- no trade looks like: before the break: wait for a close outside the range

### TRANSITION
- families (all their trades in this regime): trend_following +0.20R (49); mtf_pullback +0.02R (5725); breakout -0.03R (5319); smc -0.05R (742); momentum -0.15R (8404); liquidity_reversal -0.34R (1607)
- made money here: TRD-H4-BREAKOUT-FDISP-S2 v1.0 1h (lab) +0.59R over 60 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 1h (lab) +0.52R over 70 trades [BACKTESTING]; TRD-H4-BREAKOUT-FDISP v1.0 30m (lab) +0.47R over 30 trades [BACKTESTING]; TRD-H4-BREAKOUT-S3 v1.0 1h (lab) +0.47R over 63 trades [PAPER_TRADING]; TRD-H4-BREAKOUT-S3-FDISP-S2 v1.0 30m (lab) +0.45R over 54 trades [BACKTESTING]; TRD-H4-BREAKOUT-S2 v1.0 1h (lab) +0.41R over 144 trades [BACKTESTING]
- lost money here: TRD-H4-BREAKOUT-S3-FDISP-FNOTEXT v1.0 5m (lab) -0.72R over 36 trades; TRD-H4-BREAKOUT-FDISP-FNOTEXT v1.0 5m (lab) -0.69R over 33 trades; PB-B-SWEEP-15M v1.0 15m -0.61R over 40 trades; PB-B-SWEEP v1.0 5m -0.61R over 175 trades; TRD-H4-BREAKOUT-S3-FDISP v1.0 5m (lab) -0.54R over 105 trades; TRD-H4-BREAKOUT-FDISP v1.0 5m (lab) -0.53R over 104 trades
- no trade looks like: the trend is changing: most trend and range strategies are unreliable here

### UNCLEAR
- families (all their trades in this regime): trend_following -0.12R (49); momentum -0.20R (7090); liquidity_reversal -0.37R (432)
- made money here: P12-LEADER-V2 v1.0 4h (lab) +0.18R over 81 trades [VALIDATION]; P12-LEADER-V3 v1.0 1h (lab) +0.07R over 109 trades [FAILED]; P11-MOMENTUM-V3-FDISP-FRETEST v1.0 1h (lab) +0.07R over 242 trades [FAILED]; P12-LEADER-V1 v1.0 4h (lab) +0.05R over 99 trades [BACKTESTING]
- lost money here: PB-B-SWEEP-15M v1.0 15m -0.79R over 30 trades; PB-B-SWEEP v1.0 5m -0.53R over 135 trades; P11-MOMENTUM-V1-FDISP v1.0 30m (lab) -0.40R over 427 trades; P11-MOMENTUM-V2 v1.0 30m (lab) -0.32R over 204 trades; P11-MOMENTUM-V1 v1.0 30m (lab) -0.30R over 742 trades; P11-MOMENTUM-V4 v1.0 30m (lab) -0.28R over 637 trades
- no trade looks like: the data does not show a regime - stand aside

