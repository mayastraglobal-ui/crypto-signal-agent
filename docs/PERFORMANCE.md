# Signal performance and drift monitoring

## Where to read results

The hourly scan writes one performance snapshot into `reports/track_record.json` and `latest.json`.
The Markdown reports, dashboard and Telegram `/track` use the same scanner figures.
The weekly review includes this all-history snapshot when its scan time matches. Its weekly TEST and PAPER
totals cover the Forward Test Program only.

| Source | What it measures | Where to check |
|---|---|---|
| Scanner | Modeled signal outcomes after costs at the recorded stage | `/track`, dashboard and `reports/track_record.md` |
| Watcher plans | Pre-fee results for alerts, including skips | `reports/journal_review.md` |
| Operator | Latest `/result` in R for each alert marked taken | Journal totals by LIVE, PAPER and TEST label |
| Private fills | Net USDT and R calculated from manually entered prices, quantity, fees and funding | `/fills` on the PC watcher, with `/fills ID` for one alert |

These sources can describe the same opportunity. Never add them together. A LIVE model alone provides no
evidence that an order was placed. Manual results and fills have no independent exchange verification.

## Reading the scanner table

- LIVE means `APPROVED` when the scanner recorded the signal. PAPER means `PAPER_TRADING`.
  TEST and VALIDATION have their own rows. Promotion leaves the historical stage intact.
- Each stage separates open, pending, blocked, expired or invalidated (unfilled), unresolved and closed records.
  A closed result needs a finite R value. A zero result counts as closed with no win. A win requires positive R.
- Repeated identical rows with an ID count once. Conflicting copies and unknown stages are excluded and counted
  separately. Legacy rows without IDs stay distinct. Older rows without lifecycle state need a recognized exit.
- Net R uses the recorded result directly. Slippage is in the prices. The optional `fees_r` total includes
  fees and funding only for rows with known costs (`fees_known`). Do not deduct them again.
- Maximum drawdown is the largest fall from a previous cumulative R peak, starting from zero within each stage.
  Results use close time, falling back to signal time when missing. Equal timestamps retain log order.
- The JSON `performance.by_stage` keys use the stored stage codes. The strategy scoreboard counts closed
  approved models by strategy, version and timeframe. A legacy snapshot without stage data shows unavailable.
  `latest.forward_test` remains the raw all-stage diagnostic for compatibility.

## Checking alert differences

The journal review compares approved scanner records with LIVE watcher alerts for the same coin, strategy,
version, timeframe and direction within five minutes after the scanner confirmation or signal minute.
Only unique matches link the scanner ID and the Telegram alert ID. Blocked matches show the scanner reason.
An ambiguous or one-sided record stays visible for review. The comparison does not change alert rules.

After merging, update the PC watcher with `windows/4_update.bat`. Once a new scan has synced, check `/track`.
Use `/fills` to see how many taken LIVE alerts have a manual entry. Resending `/fill` for an ID replaces its entry.
Net R divides net USDT by the planned stop distance times actual quantity. The SQLite file remains on the PC.
The watcher returns totals to the operator on Telegram. It does not include those private fill details in the GitHub journal.

## Drift coverage

The original monitor sample combines TEST, PAPER and LIVE. It excludes VALIDATION. Its `total`, `by_stage`,
`pairs` and curve remain available for compatibility. The **Your alerts** section estimates eligibility from
the current watcher list and merges versions on the same coin, direction and candle. Eligibility can change.
The journal shows which alerts the watcher recorded. Silent research pairs cannot trigger a pause.
