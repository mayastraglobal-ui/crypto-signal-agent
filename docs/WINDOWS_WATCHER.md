# Live watcher on your Windows PC (step-by-step)

Your Windows PC runs the live watcher day and night. Every 5 minutes, about 10–30 seconds after a candle closes, it
checks the market on **OKX perpetuals** and sends a **Telegram** alert when a strategy that passed GitHub's tests
has a setup: entry zone, stop-loss, TP1/TP2/TP3, position size for your account, max hold time and the trend.

- **GitHub stays the brain.** Research, backtests, coin selection, strategy statuses, emails and the official
  record don't change. The PC only reads GitHub's decisions (every hour, automatically) and watches the market fast.
- It never places trades and never needs your OKX password or API keys.
- Until a strategy reaches PAPER_TRADING or APPROVED, the watcher stays quiet. You'll still get a
  "still running" message every day.

You need about **20 minutes** once, and a Telegram account on your phone.

---

## Step 1: download the agent (2 minutes)

1. Open https://github.com/mayastraglobal-ui/crypto-signal-agent
2. Click the green **Code** button → **Download ZIP**.
3. Open your Downloads folder, right-click the ZIP → **Extract All…**, and extract it to an easy place, for
   example `C:\CryptoAgent`.
   You now have a folder like `C:\CryptoAgent\crypto-signal-agent-main` with a `windows` folder inside.

> Keep the folder somewhere simple, without brackets in the path (not inside "Program Files (x86)").

## Step 2: run the setup (10–15 minutes, mostly waiting)

1. Open the `windows` folder and **double-click `1_setup.bat`**.
   If Windows shows "Windows protected your PC", click **More info** → **Run anyway**. It's your own file from
   your GitHub.
2. The setup does 5 things and tells you what it's doing:

| Step | What happens | What you do |
|---|---|---|
| 1. Python | Looks for Python. If it's missing, it installs it with Windows' own installer (winget) | Say **Yes** if Windows asks. If it says "close this window", close it and double-click `1_setup.bat` again |
| 2. Packages | Installs what the agent needs (2–5 minutes) | Wait |
| 3. Telegram | Sets up your bot, see below | Follow the text in the window |
| 4. Sleep | Asks to keep the PC awake when plugged in | Press **Y** (needed for alerts at night) |
| 5. Auto-start | Asks to start the watcher every time you sign in to Windows | Press **Y** |

**Telegram part (step 3 of the setup):**
1. On your phone, open Telegram and search **@BotFather** (blue tick) → press Start → send `/newbot`.
2. Choose a name (for example `My Crypto Alerts`), then a username that ends in `bot` (for example
   `mycryptoalerts123_bot`).
3. BotFather sends a **token** like `123456789:AAH...`. Copy it.
   (Easiest: open Telegram on the PC at https://web.telegram.org, or send the token to yourself.)
4. Paste the token into the setup window and press Enter. *(Right-click pastes in the black window.)*
5. The window shows a link to your bot: open it in Telegram and press **START**.
6. Within a few seconds the setup finds your chat and sends **"✅ Telegram works"** to your phone.

At the end, press **Y** to start the watcher now. A minimized window **"Crypto Watcher"** appears on the taskbar,
and Telegram says **"▶️ Live watcher started"**.

## Step 3: done. What it looks like day to day

- **Keep the "Crypto Watcher" window open** (minimized is fine). Closing it stops the alerts.
- It starts by itself when you sign in to Windows (if you chose Y in step 5).
- It restarts by itself if it ever crashes, and warns you on Telegram if checks keep failing.
- Every hour it downloads GitHub's newest decisions (strategy statuses, coins, settings). Nothing to do.
- Once a day you get **"✅ Live watcher running"**. If that message stops coming, check the PC.

## Using the bot from your phone

Send these to your bot in Telegram (or type `/` and pick one). The bot only answers **your** chat.

| Command | What you get |
|---|---|
| `/status` | Is it running, the last market check, separate PAPER, LIVE and TEST counts (strategy × timeframe), PAPER and LIVE strategy names, pause status, a newer version waiting |
| `/trades` | The trades you took that it is following, and your results of the last 30 days |
| `/overlap` · `/overlap PAPER` | Check shared LIVE risk or review overlapping scanner results by stage. |
| `/memory` · `/memory breakout` · `/memory 1` | Find an experiment and read its results, next test and later scanner evidence. |
| `/evaluate` · `/evaluate TEST 1` | Check strategy evidence and weaknesses before reviewing a proposal. |
| `/lessons` · `/lessons PAPER` | Review overlapping losses and check whether patterns recur. Choose LIVE, PAPER, VALIDATION or TEST. |
| `/challengers` · `/challengers 1` | List competing strategies or inspect the numbered comparison. |
| `/adaptive` · `/adaptive BTC` | Check whether strategy results in current conditions have repeated on later scanner signals. |
| `/regime` · `/regime BTC` | Review 4H market changes across coins or inspect one coin's closed candles and historical LIVE strategy results. |
| `/autonomy` | Research and health summary. Add `health`, `research` or `history` for details. |
| `/forward` | Show locked strategies, verified dates and the next release. |
| `/profit` | Net USDT and R from manually entered closed LIVE fills. |
| `/reconcile` · `/reconcile ID` | Match LIVE Telegram alerts to scanner records and local fills. |
| `/profitability` | Compare the fill sample with separate simulated results for each scanner stage. |
| `/robustness` · `/robustness live` · `/robustness forward` | Check overfitting risk, LIVE evidence and the next locked review date. |
| `/intelligence` · `/intelligence check` · `/intelligence replay` | Review scanner forecasts, forward results and the separate historical comparison. |
| `/rank` · `/rank check` | Review recent alerts by experimental score, then check past errors and ordering. |
| `/execution` | Review manually recorded LIVE fills in your configured private chat. Add `7d`, `30d` or `90d` for a rolling window. |
| `/fill` · `/fills` | Record fills for a closed LIVE trade and compare them with the alert. Use `/fills` for IDs and `/fills ID` for details. |
| `/result 1.2` | Your real result of the last finished trade, in R after fees (-1 = the full stop lost, 2 = twice what you risked). `/result <id> 1.2` for an older one (ids in `/trades`) |
| `/weather` | **The candles right now**, read live from OKX when you ask (since 2026-11-03). BTC in full: a **one-line summary** on top (🔴 BEARISH / 🟢 BULLISH / ⚪ MIXED - how many of Daily / 4H / 1H agree), 📅 **DAILY** trend = the last 2 closed daily candles + today's live candle + **yesterday's high / low** (⬇️ below yesterday's low = weak, ⬆️ above yesterday's high = strong), ⏱ **4 HOUR** trend = the last 3 closed 4H candles + the live one, ⏰ **1 HOUR** the same with 1H candles - 🟢 BULL / 🔴 BEAR (the colour most of them have; a tie: the bigger move). Then one line per other coin: Day · 4H · 1H trend (live), ⬇️ / ⬆️ outside yesterday's range. A day starts 08:00 Beijing. At the bottom 2 short lines: what the strategy alerts do now (from GitHub's hourly scan) and the next big event. If OKX does not answer, GitHub's full market weather is shown instead. It never creates a signal or changes a rule |
| `/morning on\|off` | ☀️ The same candle report **every morning at about 08:05 Beijing**, after the daily close (on by default; sent between 08:05 and 10:00 Beijing, once a day) |
| `/trendalert on\|off` | 🔔 A short note when **BTC's Daily, 4H or 1H trend flips** between 🟢 BULL and 🔴 BEAR (checked once after each daily / 4H / 1H close; ⚪ MIXED keeps the last clear trend). How often (BTC, autumn 2026): Daily about 1 note in 3 days, 4H 1-2 a day, 1H about 6 a day. Information only, not a trade signal (on by default) |
| `/structure` · `/structure BTC` | 🧭 the 4H market structure of your coins: trend and last break, where price is in the 4H range, the nearest liquidity and supply / demand zones (information only, see "Structure card" below) |
| `/tests on` · `/tests off` | 🔵 TEST alerts on or off (see "TEST alerts" below). `/tests` alone shows which it is |
| `/portfolio` · `/portfolio off` · `/portfolio on` | 📊 The paper trend portfolio: each coin's target (how many of its 9 trends are up), today's changes and the paper account. It comes once a day after the daily close (from about 08:00 Beijing); `off` stops the daily message (`docs/TREND_PORTFOLIO.md`) |
| `/watch on` · `/watch off` | 👀 watch notes on or off: a TEST setup found, still waiting for its 5m candle (information only) |
| `/track` | 📈 the live track record: every TEST / PAPER / LIVE result after fees, live vs the 5-year backtest, and what the 🚨 drift monitor paused (`docs/TRACK_RECORD.md`) |
| `/momentum on` · `/momentum off` | 🌊 strategy 11 notes on or off: 👀 a market-wide breakout / breakdown forming, ⚠️ a move already late (no new trade that way), 🔄 a bounce after it (information only, see "Momentum notes" below) |
| `/shock on` · `/shock off` | ⚡ shock alarm on or off: a sudden fall / rally, a volume spike or yesterday's high / low broken, within about a minute (information only, see "Shock alarm" below) |
| `/pause` | No new trade alerts (and no 👀 / ⚡ notes) until `/resume`. `/pause 2h` or `/pause 30m` = for a while, then on again by itself |
| `/resume` | New trade alerts on again |
| `/help` | The list |

**Buttons under each alert:**
- **✅ Took it** → the watcher follows that trade on 5-minute candles, with the same rules as the backtests, and
  messages you:
  - 🎯 **TP1 hit** → close the share it says, and move the stop-loss to your entry (break-even).
  - 🎯 **TP2 hit** → close the share it says, and move the stop-loss to TP1.
  - 🏁 **last TP hit**, 🛑 **stop hit**, or ⏱ **time stop** (the strategy's max hold is over → close the rest).
  - Each of these also gives the result in R (1R = what you risked).
- **❌ Skip** → only recorded. You can change your mind with the other button.
- **ℹ️ Details** → what the strategy looks for, its exact rules, why it should work, when it fails, and its
  backtest on this coin.
- **🏁 I closed it** (appears after ✅) → you closed it yourself; it stops following.

`/pause` never stops the messages about trades you already took. Everything you press is saved on the PC in
`journal\my_trades.csv` (opens in Excel), so your real results are kept. Updates never touch that file.

The follow-up messages come about 10–30 seconds after each 5-minute candle closes. They remind you what to do; they
don't replace the stop-loss and TP orders on OKX, so always put those on OKX as soon as you enter.

## Champion and challenger tests

After merge, run `windows\4_update.bat` once. Allow an hourly scan and PC sync.
Send `/challengers` to see the list. Send `/challengers 1` with the current row number for details.
The watcher reads `reports/challengers.json` and rejects reports older than three hours or dated in the future.
The same analysis appears in `reports/challengers.md`. The order is LIVE first, then PAPER, by name.

A champion is an active LIVE or PAPER strategy. A challenger is a PAPER variant with an explicit
link to that version. Both must run on the same timeframe. A variant can have originated from
research on a different timeframe. A result reference without a variant link applies only to
its named timeframe. Control twins do not compete. The report lists LIVE strategies with no eligible variant.

### Reading the comparison

- **Historical results** come from the registry. Both cards need the same research run within
  48 hours, no bias flag, and complete figures. The challenger must beat zero and the champion
  on net, held-out and stressed averages, with no larger drawdown. Each backtest can cover
  different dates and trades. The scanner refreshes these checks with each new research run.
- **Parallel results** start with triggers strictly after registration. A stage change or missing
  registration starts a new comparison. PAPER uses the original scanner log. LIVE uses a separate
  simulation of plans before portfolio blocks, including rejected plans. This makes entry and exit
  rules comparable while preserving every actual risk decision. The separate ledger
  `reports/challenger_shadow.csv` cannot send alerts, reserve risk, or affect the track record.
- **Matches** need the same coin, direction and UTC signal minute. Unmatched signals are counted
  separately. A confirmed expiry or invalidation without entry earns zero. Open, ambiguous or
  uncosted results keep the entire matched minute unresolved. Simultaneous matches share one
  unit of planned risk equally. Separate minutes may still be correlated.
- **Drawdown** uses settled outcomes in signal order. R is the planned stop risk. The cost
  check subtracts another half of each positive recorded fee and funding cost from its net return.
  These hypothetical results do not establish account returns.

### What the labels mean

**Collecting** needs at least 20 distinct filled signal minutes over 10 UTC dates on each side.
**Evidence gap** identifies a failed comparison or missing evidence. The forward check requires
positive net and stressed averages above the champion, no worse drawdown, and a positive mean
daily advantage after removing the best day. At least one known market regime needs five minutes
of evidence. No such regime can have a negative average difference. Pending matches, a latest
settled trigger older than 30 days, or failing the existing numeric approval checks on all
costed challenger PAPER fills also prevent a positive review.

**Review only** invites inspection. It cannot change strategy status, promote a lab card,
disable a LIVE strategy, or place a trade. The existing approval process still applies.

## Adaptive market intelligence

After the upgrade merges, run `windows\4_update.bat` once. Allow an hourly scan and a PC refresh.
Use `/adaptive` for the LIVE overview or `/adaptive BTC` for details. Replace BTC with a watched coin.
Use `/adaptive BTC PAPER` or `/adaptive BTC TEST` to change stages. The hourly
`reports/track_record.md` and JSON also cover VALIDATION and strategies outside the watch list.

The coin selects the current market conditions. Each strategy's history pools coins and directions
within its stage, version and timeframe. Returns are scanner simulations after costs in units of
planned risk (R). Several coins at the same signal minute contribute their average once. Numbers in
parentheses count distinct signal minutes. Check `/fills` for personal execution results.

- **Conditions** come from the latest good closed 1D, 4H or 1H candle used by that strategy.
  Shorter strategies use 1H. Uptrends and downtrends each combine strong and weak readings.
  Other groups cover ranges, volatile ranges, compression, expansion and transition.
- **Additional conditions** include high, normal or low volatility, a failed breakout detected
  during the last three closes and a liquidity shock proxy. The proxy requires both candle range
  of at least twice the prior ATR and at least twice normal volume. It cannot measure order book
  depth. These groups overlap and are evaluated separately. Only newly logged signals with
  matching candle times and labels receive these fields. Later trade outcomes never supply them.
- **Collecting** means no stable baseline yet. The hourly scan freezes a baseline once at least
  10 distinct signal minutes span at least five UTC dates, the average is at least 0.10R from
  zero and its sign survives removing the most influential day in that direction.
- **Checking** compares the frozen average to closed signals triggered strictly after that scan.
  Only unique closed models with known costs and valid timestamps count. A missing baseline
  starts a new check from the current scan. Earlier history cannot confirm itself.
- **Positive repeated** or **negative repeated** requires the same evidence in the later sample,
  including the same sign over its last five signal minutes. **Weakened** or **loss pattern faded**
  means the overall or recent average no longer supports the baseline direction.
  **Mixed** means the later evidence misses the stability test. A later sample with enough data
  goes stale after 30 days without another qualifying signal. The PC rejects future reports and
  reports older than three hours and expires each candle independently.

These are exploratory observations. A repeated result can happen by chance. The report cannot
approve trades, promote strategies, override risk checks, change sizing or pause signals.

## Correlated signals

Run `windows\4_update.bat` once. After restart, `/overlap` shows the PC's open and pending LIVE
plans by direction and correlation group. It uses the same capped allocation, remaining size and current
stop as `/status`. Missing sizes stay unknown. Fees and gaps can change the loss.

The scanner groups coins using hourly returns. The configured threshold is 0.70 over up to 720 bars.
Links can be indirect. If the snapshot is missing, in the future or older than two hours, only same-coin
overlap is shown. A group can change as the market changes.

An alert may show the combined planned risk if all same-side candidates in its group and stage passed
and filled. LIVE candidates must each pass the existing checks alone. The preview compares them
before the watcher reserves slots for earlier alerts in that scan. Merged variants count as one setup.
It excludes existing positions. Alerts, risk limits and manual approval work as before.

After the next hourly scan and PC refresh, try `/overlap PAPER`, `/overlap TEST`, `/overlap VALIDATION`
or `/overlap LIVE`. The same replay appears in `reports/track_record.md`.

- Each batch contains two or more closed scanner models in the same stage, direction and UTC signal
  minute. Compare same-coin variants, an all-coins stress scenario and the groups actually recorded
  at the latest hourly close. Older and delayed signals have no saved group. The scenarios overlap,
  so never add their totals together.
- **All** assigns 1R to every model. **Split** divides one 1R budget equally across the batch.
  **Pick** assigns 1R to the highest prior mean net R. It requires five earlier closes for every
  candidate in the same stage, coin, direction, strategy version and timeframe. Ties and thin history
  use Split. The ranked count shows how often a single candidate was chosen.
- Results already include modeled costs. Realized drawdown groups simultaneous exits together.
  These are closed-model comparisons. They exclude unfilled, blocked, unresolved and uncosted rows.
  A batch can change as other models close. The replay cannot predict fills or reconstruct your account.
  Lower drawdown can simply reflect risking less. Compare Pick with Split at equal risk.

## Learning memory

Run `windows\4_update.bat` once and let it restart the watcher. The hourly PC refresh
downloads `reports/learning_memory.json`. No additional API key is needed.

- `/memory` shows the latest reviews, the total record count and any pending versions.
- `/memory breakout` searches version names. Substitute any part of a strategy ID.
- `/memory 1` shows the review at that row. Search results keep the original row numbers.
  Check the name and date, since new reviews can change the order.

After nightly research saves the registry, the engine appends measured feedback to
`memory/experiments.md` for a first lab test or a later status change. It leaves earlier records
intact. Untested cards and control twins do not require feedback. Missing, duplicate, nonfinite
or stale timeframe results stay pending. An offline simulation cannot publish reviews.
The report flags snapshots older than 48 hours and hides those over five minutes ahead.

Each automatic review includes the parent, hypothesis, backtest averages, held-out and higher-cost
results, observations and a proposed experiment or a suggestion to stop that research line.
Parent differences are child minus parent on the named timeframe in the same research run.
Trade sets can differ. A historical improvement does not establish future profitability.
Failed research lines appear in the daily and weekly fact sheets for future researchers.
These records never change strategy settings, lab quotas, risk limits or approvals.

The detail view also tracks closed scanner outcomes after the last review, separately by stage,
version and timeframe. It excludes incomplete cost records, unreliable dates, missing IDs and
conflicting copies. Multiple results in one signal minute share one vote. Results are in units
of planned risk after modeled costs. A status change saves the previous window in the new review
and starts a fresh window. Use `/execution` for private fill analysis.

## Independent strategy review

Use `/evaluate` after the hourly GitHub scan and the PC refresh. The same scan writes
`reports/weekly_review.md` and `reports/weekly_review.json`. The watcher hides verdicts older than
three hours or dated over five minutes ahead. Check the UTC scan time and strategy name before
matching a review to an older Telegram message. Row numbers can change.

- `/evaluate TEST` lists proposed TEST-to-PAPER pairs first in the same order as that scan's
  buttons, then research pairs with at least ten usable closes. Research includes silent signals.
- `/evaluate PAPER` and `/evaluate LIVE` show current registry entries across coins, including
  practice-only strategies and entries with zero closes. LIVE means monitoring only.
- `/evaluate TEST 1` shows the first row's evidence. Replace TEST with PAPER or LIVE as needed.

**Challenge** flags a nonpositive unseen backtest or registry cost stress result, or a forward
check at or below zero once enough outcomes exist. **Collecting** means evidence is missing or
too sparse and no check has yet raised a challenge. **Review only** means all available required
checks cleared zero. None of these changes eligibility, buttons, pauses, rankings, sizing or orders.

The evaluator uses closed scanner results in R after modeled costs. Manual fills stay separate.
It requires matching strategy, version, timeframe and stage at signal time, and the same coin for
TEST. It excludes missing IDs, conflicting copies, invalid timestamps and outcomes after the scan.
Exact duplicate IDs with identical rows count once. Missing fee records prevent a favorable review.
The display minimum is 10 closes over 5 distinct UTC signal days for TEST and 20 over 10 for PAPER
and LIVE. These are review settings only.

In addition to net R per close, the model averages simultaneous signals by minute and then weights
signal days equally. It checks the mean after dropping the best day, the latest third of days
(rounded up), and a separate hypothetical extra 0.05R cost per close. The recent period overlaps
the sample. A local Bayesian bootstrap adds one hypothetical −1R day and draws 2,048 reproducible
sets of day weights. The 10th percentile describes the lower end of those modeled means.
These assumptions are exploratory. Days can still be correlated and many strategies are tested.
The results cannot estimate your probability of profit. No external AI service or API key is used.

## Learning from losses

Use `/lessons` to see all four stages and `/lessons PAPER` to examine one stage in more detail.
Replace PAPER with LIVE, VALIDATION or TEST. The hourly GitHub scan writes the review to
`reports/track_record.json` and `reports/track_record.md`. After installing the update, allow one
scan and a PC refresh. The Telegram reply shows the scan time in UTC.

The review uses closed scanner outcomes after modeled costs. TEST includes silent research.
Use `/execution` for your actual fills. No exchange data, manual results or private fill records
enter this review. No lesson can change a signal, pause, sizing rule or approval.

### How to read the results

- **Current run** counts consecutive negative results in close order. A flat result ends this run.
  It shows how many distinct signal minutes produced the losses and highlights the largest overlap.
  Many strategies can react to one move. Different timestamps can also be related.
- **Known at entry** lists common conditions present when the losing signals fired.
  **Observed afterward** includes events such as a false breakout. These tags can overlap.
  Their counts do not prove causation. A tag observed afterward cannot become an entry filter here.
- **Checks** compare an entry condition against other tagged observations without that condition.
  Comparisons use the same stage, strategy, version, timeframe and direction. Each signal minute
  contributes one average across coins. Minutes with mixed flags are omitted for that comparison.
  Missing tags do not count as evidence that a condition was absent.

### How a pattern is checked

The scanner replays the closed log at each refresh. Records with invalid, missing or future times
are excluded. The initial period ends at the first close time with at least five distinct signal
minutes in each group. A condition goes on the review list if its average is negative and at least
0.20R below the comparison average. Only signals starting strictly after this cutoff count in
the later period. A trade spanning the cutoff cannot serve as a later example.

**Collecting** means fewer than five later times in either group. **Repeated** means both groups
have enough later observations and the same loss criteria hold. **Not repeated** means the
criteria no longer hold. A repeat suggests a paper experiment only. These are exploratory
thresholds, and checking many conditions can produce chance findings. Earlier results can change
if the underlying log is corrected or another trade from an earlier minute finishes.
Telegram shows up to four comparisons per stage. The JSON file retains all qualifying comparisons.

## Market regime changes

Send `/regime` for the coins the PC watcher monitors. Send `/regime BTC` or use another watched
symbol to see the daily, four-hour and hourly readings, their UTC close times and confidence,
four-hour volatility, and how the LIVE strategies performed historically in that condition.

For example, **4H range → uptrend (first close) · 1H opposes 4H** means the first four-hour
uptrend reading after a range coincides with a bearish hourly reading. One change can reverse.
**With 4H** and **against 4H** compare the direction of an alert to the latest four-hour
reading at delivery. The alert's original trend line describes the setup when it triggered,
which may be earlier if it waited for confirmation. The short note is omitted if there is
no fresh 4H reading or the message is already full.

- The watcher reuses the existing scanner labels. Strong and weak readings in one direction
  count as one continuous trend. Volatile ranges, compression, expansion and transition are
  separate conditions. An expansion's direction describes only its latest candle.
- **3 closes** means three consecutive 4H candles in that condition. **3+** means the beginning
  is unknown because the available history ends, has a gap or includes an unclear reading.
  **Unstable** means at least three changes across six consecutive known 4H closes.
  This is a display rule. It has no effect on strategy eligibility.
- Alignment requires all three directions to agree. High volatility uses the scanner's configured
  ATR threshold. The watcher accepts only good-quality data at the most recent expected close,
  and expires each timeframe separately. After a restart, wait for the next market scan.
- Historical strategy rows use the existing after-fee backtest table across coins, matched by
  strategy version and timeframe. A 4H strategy uses the current 4H label, a daily strategy
  uses the daily label, and hourly or faster strategies use the hourly label. Small samples
  and missing data are marked. A filter warning describes the existing rule for that regime.
  These figures do not establish the performance of a single coin or your actual account.

This view runs on the PC without extra API calls or scheduled messages. It leaves signal
selection, risk limits, ranking, the approval buttons and manual trade control unchanged.

## Overfitting review

After merge, run `windows\4_update.bat` once. Wait for **daily research** and a PC sync.
The watcher reads `reports/robustness.json`. A missing, future-dated or over-48-hour-old
report needs a refresh. This review cannot change alerts, approvals, strategy stages,
position sizes, risk limits or orders.

- `/robustness` shows the top historical result per timeframe and how often the training
  winner ranked at or below the median on the other half of the data (PBO). A value of
  50% or more is flagged as unstable. This is a comparison of the whole candidate set.
- `/robustness 1h` shows up to eight distinct results. Other available timeframes work too.
  **Selected** shows how often that strategy won the training half. A low number means
  the choice changed across splits. Identical paths share a ranking.
- `/robustness live` shows the strategies marked LIVE at selection, including reasons
  for missing estimates. These are historical simulations. Use `/execution` for real fills.
- `/robustness forward` shows the locked names, dates and latest completed check.
  The selection date stays fixed even when the daily research heartbeat updates.

### Reading the evidence

Each timeframe uses the previous 120 full UTC days on the same set of coins with continuous
candles and 250 prior bars. The diagnostic uses net simulated R on the exit day, sums trades
per coin and averages across coins, including zero days. R measures planned trade risk.
These series are research comparisons with equal units of risk. Account returns depend on
actual sizing and execution. A trade must start and finish in the same 15-day block.
Missing coin histories, incomplete 5m confirmation coverage and known bias exclude a candidate.

The audit requires variation, 20 nonzero days across at least five blocks and at least
three distinct eligible paths. It checks all 70 ways to choose four of eight blocks for
training, then ranks the winner on the remaining four. Tied training winners and undefined
ratios invalidate a split. Test ties use the average rank. At least 35 usable splits are
needed for PBO and selection frequency. The splits overlap and are not independent trials.

**Deflated Sharpe (DSR)** accounts for the daily Sharpe spread, skewness, kurtosis and sample
length. The estimate treats the lifetime trial count as independent and uses the current
timeframe's spread, so related variants can make the benchmark too strict. DSR is not a win
probability. The separate **adjusted p** uses a one-sided normal approximation for the daily
mean with five lags of Bartlett-weighted autocovariances and a Bonferroni correction over the
trial count. The configured research alpha sets the warnings. Both checks are approximate.

### Forward check

For each timeframe with enough usable splits, a unique positive top Sharpe locks the exact
strategy, version, timeframe and coins. A weak candidate can still be tracked for research.
The audit freezes its comparison and starts a 30-day window at the next UTC midnight. It
waits seven more days for closes before reading outcomes. The regular scanner and existing
research continue independently. The lock applies to this review only.

The daily research run also replays the locked rules in **shadow** mode, even when a
strategy cannot send alerts. This simulation uses research candles, modeled execution costs
and the original coin panel. It never places orders, sends signals or approves a strategy.
Each day the report stores a checksum for the preceding UTC day's closed trades, including
empty days. It compares earlier checksums with the latest replay. The first complete run
pins the strategy fingerprint, feed selection, cost settings, confirmation and trade plan.
A missing daily check, incomplete coin history or a changed replay can leave the result
inconclusive. Missed days cannot be filled in retrospectively. The existing lock dates remain
in force after upgrading. Use `/forward` to check coverage. Scores stay hidden until release.

The regular scanner has a separate result. Only unique, costed scanner results triggered
in the window and closed before the release
deadline count. Unfilled, unresolved and late outcomes are excluded, which can bias results.
The review separates stages at trigger time. Simultaneous results share one minute's weight.
Fewer than ten trigger minutes or five UTC dates gives insufficient evidence. A strategy that
never triggered has no result. The next audit retains the last completed summary.

Method references include [The Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)
and [The Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf).

## Scanner intelligence

After the update is merged, run `windows\4_update.bat` once. Allow an hourly scan and a PC sync.
The watcher reads `reports/intelligence.json`. All model training runs on the scanner.
Use `/rank` for the existing PC alert journal. The scanner can record several strategy models
for one move, including setups that never become alerts. These scores never filter signals,
change risk or position size, promote strategies, place orders or bypass your approval.

- `/intelligence` shows recent models from the last seven days, newest trigger minute first.
  Within each minute and stage, the larger estimated net R appears first. The percentage estimates
  the chance of a positive result **if filled**. One R is the model's planned risk. Check the status
  because some setups have already expired or closed. Estimates can be poorly calibrated.
- `/intelligence check` compares saved forecasts with subsequently closed scanner outcomes after
  simulated costs. A forecast must have been saved before the closing minute. The scanner scores
  only newly logged open setups with no recorded result or partial target. No scores are backfilled.
  The first report can have no forward results.
- `/intelligence replay` shows a separate diagnostic frozen on the first run. The final fifth of
  distinct trigger minutes in each stage is held out together. Training uses only earlier closes.
  Old rows lack the new candle snapshots. This replay cannot validate those new features.
- Append `LIVE`, `PAPER`, `VALIDATION` or `TEST` to any command, for example
  `/intelligence check PAPER`. A missing, future-dated or over-three-hour-old report needs a sync.

Each stage trains separately on up to 180 days. A trigger minute has one unit of weight shared
across its models. Training needs 20 distinct minutes on 10 UTC dates, with at least five minutes
containing a gain and five containing a nonpositive result. Until then the report shows *learning*.
Features use strategy and version, timeframe, direction, coin, time, market structure and available
trigger context. New snapshots add momentum, volatility, volume, BTC movement, derivatives and a
planned cost estimate. Only eligible filled outcomes with recorded costs enter the comparison.

Ridge regression estimates net R with training targets capped at ±3R. Logistic regression estimates
the positive-result probability. The reference is the historical average and positive share.
At 100 trigger minutes across 25 days the Linux scanner also tests LightGBM and a 50/50 blend
against the linear models on matching rows. Neither can take over the ranking. If the tree model
is unavailable the linear estimates still work.

Lower mean absolute error (MAE) and Brier score mean smaller return and probability errors.
MAE uses actual uncapped outcomes. Calibration groups show predicted and observed positive shares
with model counts. Ordering measures how often two comparable models from the same minute were
ranked correctly. Tied outcomes or scores equal at two decimals are excluded. Minutes count equally.
Few comparisons can give misleading percentages. LIVE here means a LIVE-stage scanner model.
Use `/execution` for your actual fills.

## Experimental signal ranking

After an alert passes the usual checks, the watcher adds a short ranking note when space allows.
**Learning · 3/5 distinct alert times** means only three eligible alert minutes have finished plans.
A score such as **+0.18R** estimates the plan result before fees in units of the original risk.
It gives no win probability or profit guarantee. The score never changes the send order, risk checks,
buttons, sizing or approvals. A low score cannot suppress a signal. The original alert still goes
through if scoring fails.

- `/rank` replays the five most recent journal alerts per stage from the last seven days, ordered by
  score within LIVE, PAPER and TEST. Times are UTC. These entries may already have expired or closed.
- `/rank check` replays the last 180 days. For each stage, it shows how many finished plans had
  enough history, the average absolute error in R against the same plans for a simple historical
  average, and how often the higher score identified the better outcome for two signals in the same
  minute. Tied displayed scores and tied outcomes are excluded from the ordering check. Small samples
  and pairs sharing an alert can be misleading. Check both the errors and the number of comparisons.
- `/execution` remains separate. It reviews your manual fills and costs.

### How the model learns

The watcher fits a small ridge regression locally on demand using `journal/my_trades.csv`.
Each model uses the same stage, strategy, version and timeframe over the preceding 180 days.
Only a completed plan known before the alert minute counts. Replay also checks journal order to
exclude results added later. Plans for skipped alerts count because the watcher follows them too.
Unfilled plans, silent twins, manual results and the SQLite fill database are excluded.

The model learns from the coin and LONG or SHORT direction. Five distinct alert minutes are required.
This is a minimum for displaying a score, not evidence of accuracy. Plans starting in one minute
share one unit of weight. Training outcomes are capped at ±3R and the ridge penalty is 10, including
the intercept, to limit extreme estimates. These are fixed experimental settings. The comparison
average uses the same weights and caps. Errors use the original uncapped outcomes.
No exchange access, AI subscription, additional packages or uploaded model files are required.

## Compare exchange fills with a LIVE alert

After you mark a LIVE alert **Took it** and fully close the exchange position, send
`/fill ID YYYY-MM-DD HH:MM ENTRY EXIT QTY FEES FUNDING`. Use the ID from `/fills`.
For example, `/fill abc123 2026-12-09 14:03 100 103 2 0.40 -0.10` records 2 base coins,
0.40 USDT in fees paid, and 0.10 USDT in funding received. Use the UTC time of the first entry.
For partial fills, use the quantity-weighted average price of all entries and of all exits.
Use the base-coin quantity from one side of the round trip. Convert contract counts to coins first.
Enter total fees and net funding in USDT, positive for costs and negative for credits. Enter zero when applicable.

The reply shows the delay in whole minutes, the entry difference in basis points (positive means a worse fill),
and the net result. One R here equals the original alert's stop distance multiplied by your actual quantity.
For the example above with a long alert at 100 and a stop at 99, net profit is 5.70 USDT or +2.85R.
Once the watcher records the plan outcome, `/fills ID` also shows the gap to the pre-fee plan.
Use the same ID to correct a record. These manual figures travel through your Telegram chat and are stored in
`journal/actual_fills.sqlite3` on the PC, outside the GitHub journal sync. Back up that file with
`journal/my_trades.csv`. The `/result` command records a separate manual estimate locally.

### Review your execution

Send `/execution` in the watcher's configured **private Telegram chat** for all recorded trades.
Use `/execution 30d` for the last 30 days by first entry time in UTC. The 7d and 90d windows work the same way.
You can use existing fills immediately. If the report is empty, check `/fills` and record only fully closed
LIVE trades you marked **Took it**. A missing record may also mean the position is still open.
The watcher reads the local database and replies through Telegram. It never requests exchange credentials,
retrieves your balance, sends fills to GitHub, or places orders.

- **Net** includes entry and exit prices, fees and funding. A win has positive net USDT.
  Total R adds each trade's R. It does not represent an account return percentage.
- **Entry** compares your average entry with the alert price. Positive basis points mean a worse price
  for either direction. A 1% difference is 100 basis points. Delay runs from alert to first entry.
  These measurements include any waiting time for a limit order.
- **Matched averages** use only fills with a finished pre-fee plan for the same alert.
  The gap is average net R minus average plan R. A positive contribution helps your result.
  Entry, fees and funding are already included in net. The remaining difference can include partial
  exits, timing and rounding. The report cannot prove what caused it.
- **Strategy and coin** show up to five groups each by fill count. The overall figures include every
  valid fill in the window. Small samples can be misleading. Corrections replace the original entry.

The report excludes PAPER, TEST, skipped alerts and standalone `/result` estimates.
Review it alongside your exchange records. The numbers depend on what you entered.

## Priority 16 maintenance and research

After merge, run `windows\4_update.bat` on each watcher PC. Let it restart. Allow an hourly
heartbeat, a scan and a PC refresh. In the configured private Telegram chat, use
`/autonomy health` to verify the PC version and each Claude delivery. The watcher sends
one brief note on health changes. A stale monitor does not provide an all-clear.

### Operating unattended

The hourly scan publishes [the monitor](../reports/autonomy.md) and its JSON snapshot.
It checks scanner, risk and forecast freshness, PC heartbeat and command failures, daily
research and memory, and the locked forward check. The health view shows persistent cases
after two hours. The history view shows the last 25 transitions. JSON retains up to 500
changes over 90 days and carries daily research counts forward as the source rotates.
Run supervised for 14 days first. Verify the PC starts after a restart and the credentials
will remain valid through the absence. Check changes manually when returning.

The separate Scheduled recovery job checks GitHub at minute 34 every hour, even when the
PC is off. It can dispatch only the existing research, scan and Brain workflows on main.
Manual runs preview only. Research can start from 02:00 UTC, at most twice per UTC day,
with 45 minutes after a failed attempt. Scan and Brain need a two-hour gap in successful
runs. Each has a maximum of two fallback dispatches per rolling day, counting recent PC
and operator dispatches too. Existing schedules and PC kicks operate independently.
The job checks the queue again before sending one request. Simultaneous starts remain
possible. Disable Scheduled recovery under Actions to stop the cloud fallback.
It has no write access to repository contents. No new PC token or AI API key is required.

GitHub cannot recover its own platform outage, expired credentials or a powered-off PC.
The PC watcher still handles Telegram, private fills and five-minute monitoring.
`/pause` controls watcher alerts only. No change to LIVE approvals, sizing or trading.

### Claude delivery and optional code review

Compare each branch tip with `reports/claude/state.json`. A pending submission needs a Brain
run. A refusal needs the check failures resolved. If the last accepted commit is still the
branch tip and the current report is missing, inspect [Claude Scheduled tasks](https://claude.ai/code/routines).
Check each task's enabled state, run history, connected repository and environment. Use the
project's existing task files. Expected times are 08:20 and 23:30 Beijing daily and 10:00
on Sundays. The monitor allows one hour after each deadline. After a new run, verify its
report path and accepted commit. Restarting Brain alone cannot generate a Claude submission.

[Optional AI maintenance review](../tasks/maintenance.md) needs a separately authorized AI
runner. The repository does not start a paid model. The runner can diagnose a monitor defect,
test a small patch in isolation and request a draft PR. Run `proposal_guard.py` from trusted
main with current remote refs. It checks one commit, file paths, size, syntax and a new test.
It cannot prove correctness, restrict other clients or replace human review. Keep branch
protections and independent CI. No automatic merge, installation or deployment.

### Prospective experiments

`/autonomy research` screens the latest 90 days of completed TEST and PAPER scanner models
separately. It compares skipping or keeping expansion, trend, weekend, high volatility and
below-baseline forecasts. Forecasts must match the original model and predate its close.
An ineligible or missing feature stays out of both arms. The baseline uses the same rows.
Each UTC signal minute has equal weight and skipped risk earns zero. Historical screening
needs five minutes and three dates in both groups, positive filtered mean and an improvement
of at least 0.10R per minute that remains positive after removing the best improvement day.

At most one question per seven days is frozen. The same condition and stage cannot re-enter
the search. Each question uses 30 new UTC signal dates plus seven days for exits. Only
closed, costed outcomes count. Missing or late closes can bias comparisons. No interim
verdict. Both groups need ten trigger minutes on five dates at release. Only a positive
filtered mean and positive improvement surviving removal of the best day earn review.
This is exploratory. Pooled strategies can change over time and repeated searches can find
chance patterns. A review never promotes a strategy or changes the original forward lock.

## Private profit and reconciliation

After merging, run `windows\4_update.bat` on each watcher PC and restart the watcher.
Check `/status` for personal trade sync being off. Use the configured private Telegram chat.
Telegram receives commands and responses. The watcher keeps its CSV and fill database on the PC.

- `/profit` counts unique LIVE alerts marked **Took it** with usable `/fill` records.
  Prices already reflect slippage. Fees and funding are deducted once. A missing fill leaves
  a gap in coverage. The sample cannot establish total account profit.
- `/profitability` adds scanner simulations for each stage. For both sources, outcomes
  in one UTC minute share one observation in the minute mean. The best day is the day with
  the highest sum of R. The report also shows the sum left after dropping that day.
  Dates use alert time for fills and signal time for models. Different minutes can still be correlated.
- `/reconcile` lists recent LIVE alert IDs. Send `/reconcile ID` to see a scanner block,
  modeled net R, the watcher's pre-fee plan, any `/result` estimate and the manual fill separately.
  A match requires the same coin, strategy version, timeframe and direction and a send within
  five minutes after the confirmation or signal minute. Ambiguous matches stay unresolved.
  Merged alerts and differences between feeds can leave records unmatched. The scanner
  comparison needs an hourly log consistent with a track record at most three hours old.

## Journal sync (optional)

The current watcher uploads only weekly review decisions and shock logs to the public
`journal` branch. Heartbeats and late-run recovery use the same token. No new token is
required if these already work. The hourly scan no longer reads the trade CSV for personal
reports. To produce a local review, use `python journal_review.py --file journal/my_trades.csv`.
The resulting JSON and Markdown stay under the ignored `journal` directory.

**Existing copies** of trade records on public branches and in Git history remain accessible.
Updating code does not erase them. Older watcher installations can continue uploading until updated.

**Set it up (once):**
1. On GitHub (signed in), open https://github.com/settings/personal-access-tokens/new
2. **Token name**: `crypto journal` · **Expiration**: 1 year · **Repository access**: *Only select repositories* →
   `mayastraglobal-ui/crypto-signal-agent`
3. **Permissions** → Repository permissions → **Contents: Read and write** and **Actions: Read and write**
   (since 2026-10-26: the watcher starts a late GitHub scan - see "Late-scan kick" below). Nothing else.
4. **Generate token** and copy it (it starts with `github_pat_`).
5. On the PC, double-click **`windows\6_journal_sync.bat`**, paste the token, press Enter. It checks repository
   access without sending a file, saves the token in `telegram.env` and restarts the watcher.
6. Check the heartbeat and recovery status. Setup checks access only. Write permissions still need to work at runtime.

**Late-scan kick (since 2026-10-26).** GitHub sometimes starts the "hourly" scan only every 3-5 hours (24-26 Oct:
every run that started worked - the schedule itself was late). With the token above the watcher checks every **5
minutes** (since 2026-10-31; was 20): when no scan waits or runs and none started since this hour's minute 7, it starts
one (the same as pressing "Run workflow" on GitHub) - so the scan runs at about :07-:12 **every hour** while the PC is
on. The Brain's hourly check runs at minute 47 for late briefings and reviews.

**Daily research recovery.** GitHub schedules research at 00:40 UTC. Starting at **01:15 UTC (09:15 Beijing)**,
the watcher checks for today's run every five minutes. It waits for a busy scan and queued or running research.
Yesterday's late start cannot move today's deadline. After a failed, timed-out or cancelled run, the watcher waits
45 minutes before trying again. It stops dispatching after two runs are visible for the UTC day or one succeeds.
A delayed scheduled job skips the backtests when today's published report is available. Manual runs remain possible.
After merging this change, run `windows\4_update.bat` once and restart the watcher. No new token permissions are needed.

`/status` shows **Late-scan kick: …**. **When the PC is off** GitHub's own schedule is all there
is: since 2026-10-31 it has four chances an hour (minutes 7, 22, 37, 52), and a scheduled run scans only when the last
scan saved 45+ minutes ago (otherwise it cancels itself). **A token made before 26 Oct has no Actions permission:** open
https://github.com/settings/personal-access-tokens, click the token → **Edit** → Repository permissions →
**Actions: Read and write** → **Update** (the token itself stays the same; nothing to paste again). Without it the
watcher says "the token needs Actions: Read and write" and everything else works as before.

Keep `telegram.env` private. If the token expires, repeat setup with a new token.

**The "PC is off" alarm (2026-10-10, uses the same token):** every hour the watcher also tells GitHub it is
running (a small `heartbeat.json` on its own branch `watcher-heartbeat`, one commit replaced each time). When the
hourly scan hears nothing for **2 hours** (the PC is off, asleep or offline, or the watcher window was closed),
you get **one ALERT email**: "Live watcher silent". When the watcher runs again, a **FIXED** email follows within
an hour. `/status` shows **Heartbeat to GitHub: sent …**, and the Sunday weekly review's system check says whether
it ran all week. Without the token there is no heartbeat (and no alarm).

## The buttons (all in the `windows` folder)

| File | What it does |
|---|---|
| `1_setup.bat` | First setup; run it again to change the Telegram bot or repair the install |
| `2_start_watcher.bat` | Start the watcher (if you closed it) |
| `3_stop_watcher.bat` | Stop the watcher |
| `4_update.bat` | Download the newest version from GitHub (keeps your Telegram settings). Telegram tells you when an update is available |
| `5_remove_autostart.bat` | Stop it from starting with Windows |
| `6_journal_sync.bat` | Optional GitHub access for weekly decisions, shock logs, heartbeat and recovery |
| `7_replay_test_alerts.bat` | Safety check of the 🔵 TEST alerts: the last 14 days replayed with their rules on real candles - every alert it would have sent and how it ended. Sends nothing |
| `8_replay_shocks.bat` | Check of the ⚡ shock alarm: the last 14 days replayed minute by minute - every note it would have sent and what price did 1 and 4 hours later. Sends nothing |
| `run_watcher.bat` | The watcher itself (the start button and auto-start use it) |

## Reading an alert

```
🔵 TEST · SHORT BTC · 1H ⭐ · BTC-USDT-SWAP
Breakout (Donchian + volume + ADX) · V2 (P01-BREAKOUT-V2)
⭐ Same direction on: 4h P01
━━━━━━━━━━━━━━
Entry: 81,950.00 (zone 81,790.00 – 82,110.00)
Stop: 82,750.00 (0.98% away) · −$5.00
TP1: 80,350.00 (2.0R) · +$5.00 on the 50% closed
TP2: 79,550.00 (3.0R) · +$7.50 on the 50% closed
━━━━━━━━━━━━━━
Size: 0.0062 BTC ≈ $510 · margin $170 at 3x
Risk: $5.00 (0.5% of $1,000)
Past: BTC won 46% of 128 backtest trades · +0.38R a trade after fees
Market: 🌧 Trend down day · BTC: down
Trend: 1W WEAK_BULL · 1D WEAK_BULL · 4H WEAK_BEAR · 1H STRONG_BEAR
⚠️ Against the daily trend (1D WEAK_BULL) - context only, it does not block
5m check: ✓ CONFIRMED on the 10:35 UTC 5m bar close
Max hold: 60 candles (~60h00m)
━━━━━━━━━━━━━━
🔵 TEST = a setup of a strategy that was positive on this coin in the 5-year backtest ...
Valid for 2 1h candles. Skip it if price reaches the stop or TP1 first.
Candle closed 10:30 UTC (18:30 Beijing) · sent 10:35 UTC
```

- Under each alert: **✅ Took it** / **❌ Skip** / **ℹ️ Details** (see "Using the bot from your phone" above).
- 🟢 **LIVE** = an approved strategy. 🟡 **PAPER** = practice only (the strategy is still being proven).
  🔵 **TEST** = see below.
- **Stop / TP in $** = what you lose or make at that price with the size shown (the TP amount is for the share
  closed there). **Margin at 3x** = what OKX holds if you use 3x leverage.
- Enter only inside the **entry zone**; if price already ran past it, skip.
- Put the **stop-loss and TPs** on OKX as soon as you enter. "Close 50%" = take half of the position there.
- **⚠️** lines (for example a CPI or FOMC event within 60 minutes) mean the risk rules say: no live entry now.

## TEST alerts (the Signal Center, 2026-10-09)

- A 🔵 **TEST** alert comes from a Forward Test Program strategy (`docs/PROGRAM.md`) on a coin where that strategy
  was **positive after fees in the 5-year backtest** (at least 20 trades, the unseen last part not negative). It is
  not paper trading and not proven live: it shows the setup as it forms on the real chart, long or short.
- 1W / 1D never block a TEST alert. When the trade goes against the daily trend you see **⚠️ Against the daily trend**.
- **4H and 1H alerts come at the candle close** (since 15 Oct 2026, your decision): no 5m check, the same entry as in
  their 5-year backtest. Why: over the 90 days to 15 Oct the 5m check threw away 5 of every 6 setups, and the ones it
  threw away did as well (4H: +0.65R a trade vs +0.52R for the ones it kept).
- **Only 4H and 1H TEST alerts reach Telegram** (since 28 Oct 2026, your decision: "build 1+2+3"). 35 of the 38
  30m / 15m strategy tests FAILED and their October records lost about −13R. GitHub still records the 30m / 15m
  setups silently, for the weekly review. PAPER / LIVE alerts are not affected. `config.yaml` →
  `signal_center.alert_tfs` (`[]` = every timeframe again).
- **30m and faster** (only if you turn them on again) wait for a **5m candle** to confirm the entry (body in the
  trade's direction, normal volume, close near the entry, within 30 minutes) - otherwise no alert.
  `config.yaml` → `signal_center.confirm_5m_tfs`.
- **🌊 At most 2 alerts per wave** (since 15 Oct 2026): a wave = TEST alerts in the same direction (all buys or all
  sells) within 8 hours of the first. In a market-wide move 8-11 coins/strategies can signal at once; you get the first
  2 (the strongest backtest first), tagged "🌊 Wave alert 1 of 2", and **one** short note naming the others
  (information only). GitHub still records every setup. Over the 90 days to 15 Oct: +29R instead of +43R for "send
  everything", but the worst drop was 6.8R instead of 17.5R. `config.yaml` → `signal_center.wave_max` (0 = off),
  `wave_hours`.
- **🎯 Pullback entry** (since 25 Oct 2026): a 4H / 1H TEST alert is a **limit order** 0.25 ATR better than the
  candle close (a buy below it, a sell above it) - "Entry: SELL LIMIT ..." with the time to cancel it. Place it and
  wait: not filled within 6 candles (24 hours on 4H) = skip the trade, the watcher tells you. The stop and the TPs
  move with the better price. Over 5+ years on the 12 alert strategies x their coins: +0.30R a trade instead of
  +0.25R, 44.7% won instead of 42.7%, 7% fewer trades (the ones that never came back); a 1 ATR pullback was worse
  (+0.21R). GitHub records the TEST setups the same way. `config.yaml` → `signal_center.pullback` (false = the old
  market entry), `pullback_offset_atr`, `pullback_bars`, `pullback_tfs`.
- **👀 Watch notes** (2026-10-10): as soon as a TEST setup is found you get a short note - coin, side, timeframe,
  strategy, price, where its stop would be, the trend - while it waits for that 5m candle. **Information only**: no
  buttons, never a trade signal. If the 5m candle confirms, the normal 🔵 TEST alert follows. At most 12 a day;
  `/watch off` stops them (and `/tests off` or `/pause` holds them too). Why: in the 14 days before 10 Oct the 5m check
  held back 15 of 18 setups, among them the two best shorts of the 6-9 Oct fall - you now see every setup.
- **"4H trend + 1H entry" TEST alerts** (2026-10-13): your 6 Oct strategy TRD-H4-BREAKOUT-S3 on 1H now sends 🔵 TEST
  alerts too. It trades a 1H breakout only while the 4H trend window points the same way. 5 years: +0.15R a trade over
  939 trades, +0.27R on the unseen last part. It alerts on BTC (+0.34R), XRP (+0.28R) and SOL (+0.17R), about 1-2 a
  week in trending markets and none in sideways ones. It is blocked from 🟡 PAPER only by its deep losing streaks
  (worst about 32R), so it stays in the **demo book**. Like every TEST alert it waits for the 5m candle and is merged
  with the same coin's other alerts (⭐ when two strategies agree - one trade, not two). `config.yaml` →
  `signal_center.library_tests`.
- **4H with vs without the 5m check** (2026-10-13; since 15 Oct for 4H and 1H, which no longer wait): every 4H / 1H
  setup still runs the 5m check silently, and a twin entered at the candle close records whether the check would
  have passed or rejected it. Nothing extra is sent and the alerts do not change. Your journal
  records the twin's plan result and whether the 5m check passed or rejected that setup. The local review
  compares the same setups across three groups.
  - the ones the check passed;
  - the ones it rejected;
  - the alerts actually sent.

  Once both groups have 10+ results it says whether the check helps or hurts on 4H. Switching it off stays your
  decision. See `config.yaml` → `confirm_5m.compare_tfs`.
- **⭐** = another timeframe or strategy gave the same coin and direction in the last 4 hours. Versions and
  timeframes of one strategy are merged into one alert.
- At most **10 TEST alerts a day** (Beijing day), the strongest backtest first; one per coin + direction + strategy
  in 4 hours.
- **✅ Took it** on a TEST alert puts the trade in the **demo book**: followed like any trade, shown separately in
  `/trades`, and it **never counts in your loss limits**.
- GitHub records every TEST setup too (even when your PC is off). The weekly review uses those results to promote
  the best to 🟡 PAPER - only with your tap.
- Safety check before trusting it: double-click `windows\7_replay_test_alerts.bat`. It replays the last 14 days
  with these rules on real candles and shows every alert it would have sent and how each one ended.

## Several versions of one setup (2026-10-11)

- Since 11 Oct three versions of the Donchian 4H breakout are in 🟡 PAPER (`donchian_breakout`, `…-VEXIT`,
  `…-VEXIT-S4` v1.1). They usually fire together: that is **one trade**. You get **one message**: the version with
  TP1 at 2R or more and the best backtest gives the plan, and the line **🧩 Same setup, 3 versions agree** names the
  others. Open it once.
- A 🔵 TEST setup in the same direction on the same coin (now, or within 4 hours after a PAPER / LIVE alert) is not
  sent again; the PAPER message says **🔵 TEST agrees**. GitHub still records every version and every TEST setup.

## Shock alarm ⚡ (2026-10-10)

- The strategies only look at the market when a candle closes. The shock alarm checks **every minute** whether
  something unusual is happening on your coins and sends a short ⚡ note within about a minute:
  - **fast move:** 15 minutes moved 1.8x the coin's normal 1-hour range;
  - **volume spike:** 5x the normal volume with a real move;
  - **sweep:** yesterday's high or low broken during a real move (once per side a day).
- **Information only:** no buttons, never a trade signal. If you have a trade open on that coin, the note says
  "check its stop on OKX". Otherwise watch, don't chase - in the 14-day replay only 35 of 75 shocks kept going 4 hours
  later. If a strategy sees a setup, a 👀 or 🔵 message follows at the candle close.
- Quiet by design: one note for all coins in the same minute, one per coin in 30 minutes ("getting bigger" when the
  move doubles), a market-wide move is one wave (a second note only when 2+ more coins join), at most 8 a day.
  The replay of 27 Sep - 10 Oct: about 3 notes a day; the 7 Oct crash came as a note at 09:58 Beijing as it started.
- `/shock off` stops them, `/pause` holds them; held shocks are still logged.
- Each shock is saved 4 hours later in `journal\shocks.csv` (with what price did after 1h and 4h). With journal sync
  it reaches GitHub and the Sunday review shows "⚡ Shock alarm". Details: `docs/SHOCK_ALARM.md`.

## Structure card 🧭 (2026-10-11)

- Under every alert, 3 lines show the **4H market structure** at the entry: the direction of the last break of
  structure (and whether it agrees with the alert), the nearest liquidity above and below (in R, with a ⚠️ when a
  pool sits before TP1), and the **location**: ✅ at a fitting 4H zone or range edge, ⚠️ middle of the range or
  against the direction, ℹ️ a breakout outside the range. The 👀 watch note shows the location line.
- It answers the playbook's checklist box "price at a marked 4H zone, not in the middle of nowhere". **Information
  only:** the strategies make the alerts exactly as before.
- `/structure` (all coins) or `/structure SOL` (one coin's levels) any time.
- GitHub records each setup's location; the Sunday review compares the results by location. Details:
  `docs/STRUCTURE_CARD.md`.

## Momentum notes 🌊 (strategy 11, 2026-10-13)

**Off by default since the evening of 13 Oct.** `/momentum on` switches them on. The 5-year check found that trading
these market-wide 30m breaks lost about −0.1R a trade after fees (`docs/STRATEGY_11.md`, "What 5 years say"). When on,
each check sends one message for all coins.

- 👀 **forming** (checked every 15 minutes): a coin presses on its 30m low / high with rising volume, the 1H already
  moves that way, and at least 2 coins do the same - a market-wide break may come at the next 30m close.
- ⚠️ **late**: a 30m break that is already stretched (3rd step, RSI below 30 / above 70, or far from the 30m
  average) - **no new trade that way**; if you are in, take profit or tighten your stop.
- 🔄 **bounce**: after a ⚠️ note, the 30m close is back over its average - the move may be over.
- **Information only.** The 🔵 strategy 11 trade alerts come only after its 5-year backtest (results Friday 16 Oct).
  At most 12 notes a day; `/momentum off` stops them, `/pause` holds them. Details: `docs/STRATEGY_11.md`.

## Good to know

- **Windows Update restarts:** after a restart the PC waits at the sign-in screen. The watcher starts when you
  sign in. If the PC must recover with nobody there, you can turn on automatic sign-in (search "netplwiz"), but
  only on a PC nobody else can use.
- **Internet drops:** the watcher retries by itself. After 3 failed checks in a row you get a ⚠️ on Telegram, and
  a "recovered" message when it works again.
- **Power:** keep a laptop plugged in. The screen may turn off, which is fine. Since 2026-10-06 the watcher also
  tells Windows not to sleep while it runs. A shared or work PC can still be forced to sleep, restart or sign out
  by its administrator's rules; signing out stops the watcher (locking the screen does not).
- **Checking from far away:** with a remote-desktop app (for example Chrome Remote Desktop) on the PC and your
  phone, you can look at the watcher window and restart it without going there.
- **Log file:** `logs\live_watcher.log` in the agent folder shows everything it did.
- **Only one copy runs.** Starting it twice is harmless: the second copy closes itself.
- **Your Telegram token** is stored only in `telegram.env` in the agent folder. Don't share that file.

## Problems

| Problem | Fix |
|---|---|
| "Python is not installed" again after installing | Close the window and double-click `1_setup.bat` again (Windows needs a new window to see Python) |
| winget not found / install failed | Install Python from https://www.python.org/downloads/ and tick **"Add python.exe to PATH"** on the first screen, then run `1_setup.bat` again |
| "That token does not work" | Copy the token again from BotFather (the whole line with the colon), run `1_setup.bat` again |
| "No message arrived" | Open your bot in Telegram, press **START**, then run `1_setup.bat` again |
| The bot doesn't answer `/status` | Check, in this order: 1) is the **Crypto Watcher** window on the taskbar? If not, double-click `2_start_watcher.bat`. 2) Is its title starting with **"Select"**? A mouse click froze it (QuickEdit): press **Esc** (the watcher turns QuickEdit off itself since 2026-10-06). 3) Did the PC sleep, restart or sign out? Sign in; the watcher starts with Windows. 4) Look at the end of `logs\live_watcher.log`: "Telegram commands: ..." = the network blocks Telegram. |
| No answer for a few minutes right after a start or an update | Normal: the first market check downloads ~250 batches of candles; through a slow VPN this takes minutes and the bot answers afterwards. Wait ~10 minutes before `/status` |
| `/status` or the window shows "problems: config.yaml: ChunkedEncodingError" / "ConnectionError" | The connection to GitHub broke during the hourly download (often a slow VPN server). Each file is tried 3 times; a file is only replaced by a complete download, so the watcher keeps working with the last good copy and tries again next hour. If it shows every hour: pick a faster VPN server (around 100 ms) |
| No "✅ Live watcher running" message in the morning | It sends one every day at 00:05 UTC. None = it was not running at that time: check the PC |
| After `4_update.bat` the bot is silent | Older versions asked "Start the watcher again now?" and waited; answer **Y** (since 2026-10-06 it starts by itself after 20 seconds) |
| No "started" message | Run `2_start_watcher.bat`; look at `logs\live_watcher.log` |
| Telegram says a newer version is on GitHub | Double-click `4_update.bat` |

Running it on the Mac or a Linux server instead is described in `docs/LIVE_WATCHER.md`.
