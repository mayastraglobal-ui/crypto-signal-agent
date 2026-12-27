# ChatGPT research delivery

CHATGPT_REPORT_V1

ChatGPT scheduled tasks read public scan results and submit reports. The agent trains and tests its own experimental ranking models. ChatGPT does not train on the account, approve strategies or execute trades. The earlier task instructions in this folder describe the retired Claude service. Its branches are historical only.

| Beijing time | Submission branch | Public path under reports/claude/ | Summary keys |
| --- | --- | --- | --- |
| Daily 08:20 | chatgpt/brain-briefing | briefings/YYYY-MM-DD-0820.md | headline, sub, do, dont |
| Daily 23:30 | chatgpt/brain-daily | daily/YYYY-MM-DD.md | lesson, tomorrow, sub |
| Sunday 10:00 | chatgpt/brain-weekly | weekly/YYYY-MM-DD.md | headline, sub, next, improvement |

The guard accepts a report when it checks the submission from five minutes before the scheduled time through three hours after it. Both limits are inclusive. In Beijing time, the earliest checks are 08:15 for the briefing, 23:25 for the daily review and 09:55 on Sunday for weekly research. The scan must still be no more than two hours old at the actual check time. Future scan timestamps are invalid.

The old archive path preserves dashboard links and duplicate protection. The date is the scheduled Beijing date. The afternoon and evening engine briefings are unchanged.

1. Read the latest main scan, stage totals, training readiness and research monitor. If the monitor and track record disagree or the scan is over two hours old, send a private status only.
2. Submit one new Markdown file with the GitHub connector on the matching branch. Create the branch once at main. Wait for its last tip to be handled before adding another report. Never replace files, reset the branch or merge it. **The submission branch is public before validation.** Use only nonpersonal public scanner data. Omit private context, journal data, credentials, links and account details.
3. Start with `# ChatGPT daily` (or `briefing` or `weekly` in place of `daily`). The next line is `Scan UTC: YYYY-MM-DD HH:MM` matching the scanner. Keep the report under 400 words. The briefing needs a `## Bull vs bear` section with `- Bull case:`, `- Bear case:` and the exact placeholder `- Risk manager: [engine]`. The guard inserts the scanner's risk verdict on main. The last section is `## Email summary`, with one plain `- key: value` per key in the table.
4. The Brain workflow checks new reports from main on push and twice per hour. The workflow uses the report-only guard. It rejects mixed submissions, existing files, wrong slots, stale timestamps and invalid summaries. It cannot import a research proposal as a strategy, code, calendar entry or memory edit. Test ideas need separate review.
5. Check the branch SHA, status and applied path in `reports/claude/state.json`. A submission, an applied report and an email are separate events. Check the Brain run for publication and email errors. The scan sends the weekly email from noon on Sunday. Engine-only fallback and missed report warnings remain active. The monitor refreshes with the next scan.

To stop new reports, pause the three scheduled tasks in ChatGPT. No API key or model service is configured in the repository. If a run cannot access GitHub, inspect the private task result and connection. Never put credentials in a report.
