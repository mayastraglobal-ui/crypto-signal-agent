# Execution notes

Append-only. Observed data problems, fees and slippage. The engine records data problems when they START and when they END (not every hour), and every change of the fee settings. Slippage: the agent never trades, so there are no real fills yet - backtests use the configured slippage.

Every entry is a record: a `###` title, one line `- timestamp: … · source: … · evidence: … · confidence: … · strategy: … · asset: … · timeframe: … · regime: … · review: YYYY-MM-DD` (section 22), then its details. `-` = not applicable.

### START PROVE 1d data: DEGRADED: volume 52x normal on candle 09-23 00:00 UTC (possible bad data)
- timestamp: 2026-09-24 23:16 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: PROVE · timeframe: - · regime: - · review: 2026-10-24
  - signals from this data are blocked while it lasts

### Fee settings in use
- timestamp: 2026-09-24 23:16 UTC · source: engine: hourly scan (data check) · evidence: FACT: config.yaml -> costs · confidence: configured, not observed · strategy: - · asset: all · timeframe: - · regime: - · review: 2026-10-24
  - costs: {"long": {"maker_fee_pct": 0.1, "slippage_pct": 0.05, "taker_fee_pct": 0.1}, "short": {"funding_pct_per_8h": 0.01, "maker_fee_pct": 0.02, "slippage_pct": 0.05, "taker_fee_pct": 0.05}}

### END PROVE 1d data: DEGRADED: volume 52x normal on candle 09-23 00:00 UTC (possible bad data); DEGRADED: volume 245x normal on candle 09-24 00:00 UTC (possible bad data)
- timestamp: 2026-09-25 09:18 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: PROVE · timeframe: - · regime: - · review: 2026-10-25
  - problem first seen 2026-09-24 23:16 UTC UTC

### START BABY 1d data: DEGRADED: volume 65x normal on candle 09-23 00:00 UTC (possible bad data)
- timestamp: 2026-09-25 11:18 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: BABY · timeframe: - · regime: - · review: 2026-10-25
  - signals from this data are blocked while it lasts

### Fee settings CHANGED
- timestamp: 2026-09-25 14:20 UTC · source: engine: hourly scan (data check) · evidence: FACT: config.yaml -> costs · confidence: configured, not observed · strategy: - · asset: all · timeframe: - · regime: - · review: 2026-10-25
  - costs: {"long": {"maker_fee_pct": 0.1, "slippage_pct": 0.05, "taker_fee_pct": 0.1}, "short": {"funding_pct_per_8h": 0.01, "funding_real_x": 1.0, "maker_fee_pct": 0.02, "slippage_pct": 0.05, "taker_fee_pct": 0.05}}
  - before: {"long": {"maker_fee_pct": 0.1, "slippage_pct": 0.05, "taker_fee_pct": 0.1}, "short": {"funding_pct_per_8h": 0.01, "maker_fee_pct": 0.02, "slippage_pct": 0.05, "taker_fee_pct": 0.05}}

### START VTHO 1d data: DEGRADED: volume 269x normal on candle 09-25 00:00 UTC (possible bad data)
- timestamp: 2026-09-26 00:24 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: VTHO · timeframe: - · regime: - · review: 2026-10-26
  - signals from this data are blocked while it lasts

### END VTHO 1d data: DEGRADED: volume 269x normal on candle 09-25 00:00 UTC (possible bad data)
- timestamp: 2026-09-26 13:17 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: VTHO · timeframe: - · regime: - · review: 2026-10-26
  - problem first seen 2026-09-26 00:24 UTC UTC

### END BABY 1d data: DEGRADED: volume 67x normal on candle 09-25 00:00 UTC (possible bad data); DEGRADED: volume 51x normal on candle 09-26 00:00 UTC (possible bad data)
- timestamp: 2026-09-27 06:23 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: BABY · timeframe: - · regime: - · review: 2026-10-27
  - problem first seen 2026-09-25 11:18 UTC UTC

### START VTHO 1d data: DEGRADED: volume 269x normal on candle 09-25 00:00 UTC (possible bad data)
- timestamp: 2026-09-27 11:17 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: VTHO · timeframe: - · regime: - · review: 2026-10-27
  - signals from this data are blocked while it lasts

### START QNT 1d data: DEGRADED: volume 91x normal on candle 09-27 00:00 UTC (possible bad data)
- timestamp: 2026-09-28 00:28 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: QNT · timeframe: - · regime: - · review: 2026-10-28
  - signals from this data are blocked while it lasts

### END VTHO 1d data: DEGRADED: volume 269x normal on candle 09-25 00:00 UTC (possible bad data); DEGRADED: volume 149x normal on candle 09-27 00:00 UTC (possible bad data)
- timestamp: 2026-09-28 11:19 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: VTHO · timeframe: - · regime: - · review: 2026-10-28
  - problem first seen 2026-09-27 11:17 UTC UTC

### START BABY 1d data: DEGRADED: volume 51x normal on candle 09-26 00:00 UTC (possible bad data)
- timestamp: 2026-09-29 07:21 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: BABY · timeframe: - · regime: - · review: 2026-10-29
  - signals from this data are blocked while it lasts

### END BABY 1d data: DEGRADED: volume 106x normal on candle 09-29 00:00 UTC (possible bad data)
- timestamp: 2026-09-30 08:22 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: BABY · timeframe: - · regime: - · review: 2026-10-30
  - problem first seen 2026-09-29 07:21 UTC UTC

### START VTHO 1d data: DEGRADED: volume 81x normal on candle 10-01 00:00 UTC (possible bad data)
- timestamp: 2026-10-02 00:28 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: VTHO · timeframe: - · regime: - · review: 2026-11-01
  - signals from this data are blocked while it lasts

### END VTHO 1d data: DEGRADED: volume 81x normal on candle 10-01 00:00 UTC (possible bad data)
- timestamp: 2026-10-02 04:20 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: VTHO · timeframe: - · regime: - · review: 2026-11-01
  - problem first seen 2026-10-02 00:28 UTC UTC

### END QNT 1d data: DEGRADED: volume 60x normal on candle 09-30 00:00 UTC (possible bad data)
- timestamp: 2026-10-04 02:31 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: QNT · timeframe: - · regime: - · review: 2026-11-03
  - problem first seen 2026-09-28 00:28 UTC UTC

### START ETH 5m data: DEGRADED: volume 98x normal on candle 10-05 16:10 UTC (possible bad data)
- timestamp: 2026-10-05 16:22 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-11-04
  - signals from this data are blocked while it lasts

### END ETH 5m data: DEGRADED: volume 98x normal on candle 10-05 16:10 UTC (possible bad data)
- timestamp: 2026-10-05 17:18 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-11-04
  - problem first seen 2026-10-05 16:22 UTC UTC

### Fee settings CHANGED
- timestamp: 2026-10-05 21:32 UTC · source: engine: hourly scan (data check) · evidence: FACT: config.yaml -> costs · confidence: configured, not observed · strategy: - · asset: all · timeframe: - · regime: - · review: 2026-11-04
  - costs: {"long": {"funding_pct_per_8h": 0.01, "maker_fee_pct": 0.02, "market": "futures", "slippage_pct": 0.05, "taker_fee_pct": 0.05}, "short": {"funding_pct_per_8h": 0.01, "funding_real_x": 1.0, "maker_fee_pct": 0.02, "slippage_pct": 0.05, "taker_fee_pct": 0.05}}
  - before: {"long": {"maker_fee_pct": 0.1, "slippage_pct": 0.05, "taker_fee_pct": 0.1}, "short": {"funding_pct_per_8h": 0.01, "funding_real_x": 1.0, "maker_fee_pct": 0.02, "slippage_pct": 0.05, "taker_fee_pct": 0.05}}

### START RLC 1d data: DEGRADED: volume 85x normal on candle 10-05 00:00 UTC (possible bad data)
- timestamp: 2026-10-06 07:21 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: RLC · timeframe: - · regime: - · review: 2026-11-05
  - signals from this data are blocked while it lasts

### Fee settings CHANGED
- timestamp: 2026-10-06 10:20 UTC · source: engine: hourly scan (data check) · evidence: FACT: config.yaml -> costs · confidence: configured, not observed · strategy: - · asset: all · timeframe: - · regime: - · review: 2026-11-05
  - costs: {"long": {"funding_pct_per_8h": 0.01, "funding_real_x": 1.0, "maker_fee_pct": 0.02, "market": "futures", "slippage_pct": 0.05, "taker_fee_pct": 0.05}, "short": {"funding_pct_per_8h": 0.01, "funding_real_x": 1.0, "maker_fee_pct": 0.02, "slippage_pct": 0.05, "taker_fee_pct": 0.05}}
  - before: {"long": {"funding_pct_per_8h": 0.01, "maker_fee_pct": 0.02, "market": "futures", "slippage_pct": 0.05, "taker_fee_pct": 0.05}, "short": {"funding_pct_per_8h": 0.01, "funding_real_x": 1.0, "maker_fee_pct": 0.02, "slippage_pct": 0.05, "taker_fee_pct": 0.05}}

### START ETH 5m data: DEGRADED: volume 136x normal on candle 10-07 02:00 UTC (possible bad data); DEGRADED: volume 62x normal on candle 10-07 02:05 UTC (possible bad data)
- timestamp: 2026-10-07 02:19 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-11-06
  - signals from this data are blocked while it lasts

### START SOL 5m data: DEGRADED: volume 81x normal on candle 10-07 02:00 UTC (possible bad data)
- timestamp: 2026-10-07 02:19 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: SOL · timeframe: - · regime: - · review: 2026-11-06
  - signals from this data are blocked while it lasts

### START XRP 5m data: DEGRADED: volume 106x normal on candle 10-07 02:00 UTC (possible bad data)
- timestamp: 2026-10-07 02:19 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: XRP · timeframe: - · regime: - · review: 2026-11-06
  - signals from this data are blocked while it lasts

### END ETH 5m data: DEGRADED: volume 136x normal on candle 10-07 02:00 UTC (possible bad data); DEGRADED: volume 62x normal on candle 10-07 02:05 UTC (possible bad data)
- timestamp: 2026-10-07 03:20 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-11-06
  - problem first seen 2026-10-07 02:19 UTC UTC

### END SOL 5m data: DEGRADED: volume 81x normal on candle 10-07 02:00 UTC (possible bad data)
- timestamp: 2026-10-07 03:20 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: SOL · timeframe: - · regime: - · review: 2026-11-06
  - problem first seen 2026-10-07 02:19 UTC UTC

### END XRP 5m data: DEGRADED: volume 106x normal on candle 10-07 02:00 UTC (possible bad data)
- timestamp: 2026-10-07 03:20 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: XRP · timeframe: - · regime: - · review: 2026-11-06
  - problem first seen 2026-10-07 02:19 UTC UTC

### END RLC 1d data: DEGRADED: volume 85x normal on candle 10-05 00:00 UTC (possible bad data); DEGRADED: volume 103x normal on candle 10-06 00:00 UTC (possible bad data)
- timestamp: 2026-10-07 05:20 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: RLC · timeframe: - · regime: - · review: 2026-11-06
  - problem first seen 2026-10-06 07:21 UTC UTC

### START OGN 1d data: DEGRADED: volume 83x normal on candle 10-08 00:00 UTC (possible bad data)
- timestamp: 2026-10-09 00:32 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: OGN · timeframe: - · regime: - · review: 2026-11-08
  - signals from this data are blocked while it lasts

### START RLC 1d data: DEGRADED: volume 103x normal on candle 10-06 00:00 UTC (possible bad data); DEGRADED: volume 50x normal on candle 10-08 00:00 UTC (possible bad data)
- timestamp: 2026-10-09 13:23 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: RLC · timeframe: - · regime: - · review: 2026-11-08
  - signals from this data are blocked while it lasts

### END OGN 1d data: DEGRADED: volume 83x normal on candle 10-08 00:00 UTC (possible bad data)
- timestamp: 2026-10-09 14:23 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: OGN · timeframe: - · regime: - · review: 2026-11-08
  - problem first seen 2026-10-09 00:32 UTC UTC

### END RLC 1d data: DEGRADED: volume 103x normal on candle 10-06 00:00 UTC (possible bad data); DEGRADED: volume 50x normal on candle 10-08 00:00 UTC (possible bad data)
- timestamp: 2026-10-09 18:22 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: RLC · timeframe: - · regime: - · review: 2026-11-08
  - problem first seen 2026-10-09 13:23 UTC UTC

### START RLC 1d data: DEGRADED: volume 103x normal on candle 10-06 00:00 UTC (possible bad data); DEGRADED: volume 50x normal on candle 10-08 00:00 UTC (possible bad data)
- timestamp: 2026-10-09 23:18 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: RLC · timeframe: - · regime: - · review: 2026-11-08
  - signals from this data are blocked while it lasts

### END RLC 1d data: DEGRADED: volume 103x normal on candle 10-06 00:00 UTC (possible bad data); DEGRADED: volume 50x normal on candle 10-08 00:00 UTC (possible bad data)
- timestamp: 2026-10-10 00:30 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: RLC · timeframe: - · regime: - · review: 2026-11-09
  - problem first seen 2026-10-09 23:18 UTC UTC

### START RLC 1d data: DEGRADED: volume 50x normal on candle 10-08 00:00 UTC (possible bad data); DEGRADED: volume 73x normal on candle 10-09 00:00 UTC (possible bad data)
- timestamp: 2026-10-10 01:48 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: RLC · timeframe: - · regime: - · review: 2026-11-09
  - signals from this data are blocked while it lasts

### END RLC 1d data: DEGRADED: volume 50x normal on candle 10-08 00:00 UTC (possible bad data); DEGRADED: volume 73x normal on candle 10-09 00:00 UTC (possible bad data)
- timestamp: 2026-10-10 06:24 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: RLC · timeframe: - · regime: - · review: 2026-11-09
  - problem first seen 2026-10-10 01:48 UTC UTC

### START MAGIC 1d data: DEGRADED: volume 56x normal on candle 10-10 00:00 UTC (possible bad data)
- timestamp: 2026-10-11 00:29 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: MAGIC · timeframe: - · regime: - · review: 2026-11-10
  - signals from this data are blocked while it lasts

### END MAGIC 1d data: DEGRADED: volume 56x normal on candle 10-10 00:00 UTC (possible bad data)
- timestamp: 2026-10-11 03:20 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: MAGIC · timeframe: - · regime: - · review: 2026-11-10
  - problem first seen 2026-10-11 00:29 UTC UTC

### START BNB 5m data: DEGRADED: volume 71x normal on candle 10-15 02:20 UTC (possible bad data); DEGRADED: volume 61x normal on candle 10-15 02:25 UTC (possible bad data)
- timestamp: 2026-10-15 02:30 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: BNB · timeframe: - · regime: - · review: 2026-11-14
  - signals from this data are blocked while it lasts

### START SUI 5m data: DEGRADED: volume 59x normal on candle 10-15 02:20 UTC (possible bad data)
- timestamp: 2026-10-15 02:30 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: SUI · timeframe: - · regime: - · review: 2026-11-14
  - signals from this data are blocked while it lasts

### START ZEC 5m data: DEGRADED: volume 61x normal on candle 10-15 02:15 UTC (possible bad data)
- timestamp: 2026-10-15 02:30 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ZEC · timeframe: - · regime: - · review: 2026-11-14
  - signals from this data are blocked while it lasts

### END BNB 5m data: DEGRADED: volume 71x normal on candle 10-15 02:20 UTC (possible bad data); DEGRADED: volume 61x normal on candle 10-15 02:25 UTC (possible bad data)
- timestamp: 2026-10-15 03:30 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: BNB · timeframe: - · regime: - · review: 2026-11-14
  - problem first seen 2026-10-15 02:30 UTC UTC

### END SUI 5m data: DEGRADED: volume 59x normal on candle 10-15 02:20 UTC (possible bad data)
- timestamp: 2026-10-15 03:30 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: SUI · timeframe: - · regime: - · review: 2026-11-14
  - problem first seen 2026-10-15 02:30 UTC UTC

### END ZEC 5m data: DEGRADED: volume 61x normal on candle 10-15 02:15 UTC (possible bad data)
- timestamp: 2026-10-15 03:30 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ZEC · timeframe: - · regime: - · review: 2026-11-14
  - problem first seen 2026-10-15 02:30 UTC UTC

### START BNB 5m data: DEGRADED: volume 87x normal on candle 10-29 21:05 UTC (possible bad data)
- timestamp: 2026-10-29 21:16 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: BNB · timeframe: - · regime: - · review: 2026-11-28
  - signals from this data are blocked while it lasts

### END BNB 5m data: DEGRADED: volume 87x normal on candle 10-29 21:05 UTC (possible bad data)
- timestamp: 2026-10-29 21:44 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: BNB · timeframe: - · regime: - · review: 2026-11-28
  - problem first seen 2026-10-29 21:16 UTC UTC

### START GOOGLB 1d data: DEGRADED: volume 50x normal on candle 10-29 00:00 UTC (possible bad data)
- timestamp: 2026-10-30 00:36 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: GOOGLB · timeframe: - · regime: - · review: 2026-11-29
  - signals from this data are blocked while it lasts

### END GOOGLB 1d data: DEGRADED: volume 50x normal on candle 10-29 00:00 UTC (possible bad data)
- timestamp: 2026-10-30 15:49 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: GOOGLB · timeframe: - · regime: - · review: 2026-11-29
  - problem first seen 2026-10-30 00:36 UTC UTC

### START TRX price differs between exchanges (DEGRADED, 1.68%)
- timestamp: 2026-10-31 07:19 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: TRX · timeframe: - · regime: - · review: 2026-11-30
  - signals from this data are blocked while it lasts

### END TRX price differs between exchanges (DEGRADED, 1.68%)
- timestamp: 2026-10-31 09:48 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: TRX · timeframe: - · regime: - · review: 2026-11-30
  - problem first seen 2026-10-31 07:19 UTC UTC

### START ETH 30m data: DEGRADED: volume 78x normal on candle 11-08 21:30 UTC (possible bad data)
- timestamp: 2026-11-08 23:12 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-12-08
  - signals from this data are blocked while it lasts

### END ETH 30m data: DEGRADED: volume 78x normal on candle 11-08 21:30 UTC (possible bad data)
- timestamp: 2026-11-09 00:44 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-12-09
  - problem first seen 2026-11-08 23:12 UTC UTC

### START MMT 1d data: DEGRADED: volume 56x normal on candle 11-18 00:00 UTC (possible bad data)
- timestamp: 2026-11-19 16:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: MMT · timeframe: - · regime: - · review: 2026-12-19
  - signals from this data are blocked while it lasts

### END MMT 1d data: DEGRADED: volume 56x normal on candle 11-18 00:00 UTC (possible bad data); DEGRADED: volume 66x normal on candle 11-19 00:00 UTC (possible bad data)
- timestamp: 2026-11-20 07:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: MMT · timeframe: - · regime: - · review: 2026-12-20
  - problem first seen 2026-11-19 16:11 UTC UTC

### START MMT 1d data: DEGRADED: volume 56x normal on candle 11-18 00:00 UTC (possible bad data); DEGRADED: volume 66x normal on candle 11-19 00:00 UTC (possible bad data)
- timestamp: 2026-11-20 11:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: MMT · timeframe: - · regime: - · review: 2026-12-20
  - signals from this data are blocked while it lasts

### END MMT 1d data: DEGRADED: volume 56x normal on candle 11-18 00:00 UTC (possible bad data); DEGRADED: volume 66x normal on candle 11-19 00:00 UTC (possible bad data)
- timestamp: 2026-11-20 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: MMT · timeframe: - · regime: - · review: 2026-12-20
  - problem first seen 2026-11-20 11:11 UTC UTC

### START BTC 5m data: DEGRADED: volume 56x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: BTC · timeframe: - · regime: - · review: 2026-12-23
  - signals from this data are blocked while it lasts

### START ETH 5m data: DEGRADED: volume 55x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-12-23
  - signals from this data are blocked while it lasts

### START SOL 5m data: DEGRADED: volume 51x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: SOL · timeframe: - · regime: - · review: 2026-12-23
  - signals from this data are blocked while it lasts

### START SUI 5m data: DEGRADED: volume 83x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: SUI · timeframe: - · regime: - · review: 2026-12-23
  - signals from this data are blocked while it lasts

### START XRP 5m data: DEGRADED: volume 59x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: XRP · timeframe: - · regime: - · review: 2026-12-23
  - signals from this data are blocked while it lasts

### START ZEC 5m data: DEGRADED: volume 51x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ZEC · timeframe: - · regime: - · review: 2026-12-23
  - signals from this data are blocked while it lasts

### END BTC 5m data: DEGRADED: volume 56x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 15:00 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: BTC · timeframe: - · regime: - · review: 2026-12-23
  - problem first seen 2026-11-23 14:11 UTC UTC

### END ETH 5m data: DEGRADED: volume 55x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 15:00 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-12-23
  - problem first seen 2026-11-23 14:11 UTC UTC

### END SOL 5m data: DEGRADED: volume 51x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 15:00 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: SOL · timeframe: - · regime: - · review: 2026-12-23
  - problem first seen 2026-11-23 14:11 UTC UTC

### END SUI 5m data: DEGRADED: volume 83x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 15:00 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: SUI · timeframe: - · regime: - · review: 2026-12-23
  - problem first seen 2026-11-23 14:11 UTC UTC

### END XRP 5m data: DEGRADED: volume 59x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 15:00 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: XRP · timeframe: - · regime: - · review: 2026-12-23
  - problem first seen 2026-11-23 14:11 UTC UTC

### END ZEC 5m data: DEGRADED: volume 51x normal on candle 11-23 13:55 UTC (possible bad data)
- timestamp: 2026-11-23 15:00 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ZEC · timeframe: - · regime: - · review: 2026-12-23
  - problem first seen 2026-11-23 14:11 UTC UTC

### START PORTAL 1d data: DEGRADED: volume 115x normal on candle 11-27 00:00 UTC (possible bad data)
- timestamp: 2026-11-28 00:12 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: PORTAL · timeframe: - · regime: - · review: 2026-12-28
  - signals from this data are blocked while it lasts

### END PORTAL 1d data: DEGRADED: volume 115x normal on candle 11-27 00:00 UTC (possible bad data)
- timestamp: 2026-11-28 23:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: PORTAL · timeframe: - · regime: - · review: 2026-12-28
  - problem first seen 2026-11-28 00:12 UTC UTC

### START BTC 5m data: DEGRADED: volume 82x normal on candle 11-29 08:20 UTC (possible bad data)
- timestamp: 2026-11-29 08:38 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: BTC · timeframe: - · regime: - · review: 2026-12-29
  - signals from this data are blocked while it lasts

### START ETH 5m data: DEGRADED: volume 75x normal on candle 11-29 08:20 UTC (possible bad data)
- timestamp: 2026-11-29 08:38 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-12-29
  - signals from this data are blocked while it lasts

### START SUI 5m data: DEGRADED: volume 52x normal on candle 11-29 08:20 UTC (possible bad data)
- timestamp: 2026-11-29 08:38 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: SUI · timeframe: - · regime: - · review: 2026-12-29
  - signals from this data are blocked while it lasts

### START ZEC 5m data: DEGRADED: volume 62x normal on candle 11-29 08:20 UTC (possible bad data)
- timestamp: 2026-11-29 08:38 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ZEC · timeframe: - · regime: - · review: 2026-12-29
  - signals from this data are blocked while it lasts

### END BTC 5m data: DEGRADED: volume 82x normal on candle 11-29 08:20 UTC (possible bad data)
- timestamp: 2026-11-29 09:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: BTC · timeframe: - · regime: - · review: 2026-12-29
  - problem first seen 2026-11-29 08:38 UTC UTC

### END ETH 5m data: DEGRADED: volume 75x normal on candle 11-29 08:20 UTC (possible bad data)
- timestamp: 2026-11-29 09:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ETH · timeframe: - · regime: - · review: 2026-12-29
  - problem first seen 2026-11-29 08:38 UTC UTC

### END SUI 5m data: DEGRADED: volume 52x normal on candle 11-29 08:20 UTC (possible bad data)
- timestamp: 2026-11-29 09:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: SUI · timeframe: - · regime: - · review: 2026-12-29
  - problem first seen 2026-11-29 08:38 UTC UTC

### END ZEC 5m data: DEGRADED: volume 62x normal on candle 11-29 08:20 UTC (possible bad data)
- timestamp: 2026-11-29 09:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ZEC · timeframe: - · regime: - · review: 2026-12-29
  - problem first seen 2026-11-29 08:38 UTC UTC

### START EDEN 1d data: DEGRADED: volume 78x normal on candle 12-08 00:00 UTC (possible bad data)
- timestamp: 2026-12-09 12:41 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: EDEN · timeframe: - · regime: - · review: 2027-01-08
  - signals from this data are blocked while it lasts

### END EDEN 1d data: DEGRADED: volume 78x normal on candle 12-08 00:00 UTC (possible bad data)
- timestamp: 2026-12-09 22:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: EDEN · timeframe: - · regime: - · review: 2027-01-08
  - problem first seen 2026-12-09 12:41 UTC UTC

### START EDEN 1d data: DEGRADED: volume 78x normal on candle 12-08 00:00 UTC (possible bad data); DEGRADED: volume 70x normal on candle 12-09 00:00 UTC (possible bad data)
- timestamp: 2026-12-10 05:16 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: EDEN · timeframe: - · regime: - · review: 2027-01-09
  - signals from this data are blocked while it lasts

### END EDEN 1d data: DEGRADED: volume 78x normal on candle 12-08 00:00 UTC (possible bad data); DEGRADED: volume 70x normal on candle 12-09 00:00 UTC (possible bad data)
- timestamp: 2026-12-10 20:12 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: EDEN · timeframe: - · regime: - · review: 2027-01-09
  - problem first seen 2026-12-10 05:16 UTC UTC

### START PREDICT 1d data: UNSAFE: no closed candles
- timestamp: 2026-12-11 21:12 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: PREDICT · timeframe: - · regime: - · review: 2027-01-10
  - signals from this data are blocked while it lasts

### END PREDICT 1d data: UNSAFE: no closed candles
- timestamp: 2026-12-12 00:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: PREDICT · timeframe: - · regime: - · review: 2027-01-11
  - problem first seen 2026-12-11 21:12 UTC UTC

### START EDEN 1d data: DEGRADED: volume 58x normal on candle 12-13 00:00 UTC (possible bad data)
- timestamp: 2026-12-14 23:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: EDEN · timeframe: - · regime: - · review: 2027-01-13
  - signals from this data are blocked while it lasts

### END EDEN 1d data: DEGRADED: volume 58x normal on candle 12-13 00:00 UTC (possible bad data); DEGRADED: volume 55x normal on candle 12-14 00:00 UTC (possible bad data); DEGRADED: volume 82x normal on candle 12-15 00:00 UTC (possible bad data)
- timestamp: 2026-12-16 07:58 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: EDEN · timeframe: - · regime: - · review: 2027-01-15
  - problem first seen 2026-12-14 23:11 UTC UTC

### START XRP 5m data: DEGRADED: volume 78x normal on candle 12-20 14:00 UTC (possible bad data)
- timestamp: 2026-12-20 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: XRP · timeframe: - · regime: - · review: 2027-01-19
  - signals from this data are blocked while it lasts

### START ZEC 5m data: DEGRADED: volume 85x normal on candle 12-20 14:00 UTC (possible bad data)
- timestamp: 2026-12-20 14:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: ZEC · timeframe: - · regime: - · review: 2027-01-19
  - signals from this data are blocked while it lasts

### END XRP 5m data: DEGRADED: volume 78x normal on candle 12-20 14:00 UTC (possible bad data)
- timestamp: 2026-12-20 15:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: XRP · timeframe: - · regime: - · review: 2027-01-19
  - problem first seen 2026-12-20 14:11 UTC UTC

### END ZEC 5m data: DEGRADED: volume 85x normal on candle 12-20 14:00 UTC (possible bad data)
- timestamp: 2026-12-20 15:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: ZEC · timeframe: - · regime: - · review: 2027-01-19
  - problem first seen 2026-12-20 14:11 UTC UTC

### START HOME 1d data: DEGRADED: volume 89x normal on candle 12-21 00:00 UTC (possible bad data)
- timestamp: 2026-12-22 00:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: measured by engine/data_quality.py · confidence: measured · strategy: - · asset: HOME · timeframe: - · regime: - · review: 2027-01-21
  - signals from this data are blocked while it lasts

### END HOME 1d data: DEGRADED: volume 89x normal on candle 12-21 00:00 UTC (possible bad data)
- timestamp: 2026-12-22 13:11 UTC · source: engine: hourly scan (data check) · evidence: FACT: the data passes the checks again · confidence: measured · strategy: - · asset: HOME · timeframe: - · regime: - · review: 2027-01-21
  - problem first seen 2026-12-22 00:11 UTC UTC
