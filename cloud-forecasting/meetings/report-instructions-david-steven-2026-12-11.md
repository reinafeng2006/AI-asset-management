> **What this file is for:** David's and Steven's parts of the final report (due Sat 12 Dec 2026, 23:59), with times, hand-offs, fallbacks and a prompt each can paste into their own AI session. New (11 Dec 2026): Reina's AI drafts the text in the repo (`cloud-forecasting/report/`, built to `main.pdf`; Reina chose the repo over Overleaf, 11 Dec); David supplies two figures and checks data and methods; Steven reads the new sources in full and checks results and numbers; everyone writes their own contribution paragraph.

# Final report: David's and Steven's parts

Plan and outline: `cloud-forecasting/meetings/report-plan-2026-12-11.md`. Branch with everything: `claude/epic-curie-tkkfp5`.

## Report outline (ACM conference format, about 10 pages)

1a. Context (0.5 p) · 1b. Introduction (0.7) · 2. Related work (0.8) · 3. Data and setup (0.9) · 4. Methods (1.5) · 5. Results: the cost of reliability (1.8) · 6. Extension: moving demand to clean hours (1.2) · 7. Implications and business model: developers and consumers (1.0) · 8. Limitations, what we learned, what we would do better (0.9) · 9. Contributions (0.3) · References

## Who does what, by when (Chicago time, Sat 12 Dec)

| Task | Owner | Due | Hand-off to | Fallback if late |
| --- | --- | --- | --- | --- |
| D1. Figures 1 and 2 as vector PDF | David | 12:00 | Reina's AI puts them in the report | Reina's AI redraws from David's scripts; David checks them instead |
| D2. Contribution sentence (at most 35 words) | David | 15:00 | Reina | Reina's AI drafts from the records, marked "not confirmed"; David must confirm before 22:00 |
| D3. Check §3, §4, §6 method | David | 18:00 | Reina's AI fixes | The independent verifier agent checks; the gap is noted to Reina |
| S1. Source notes for new citations | Steven | 14:00 | Reina's AI cites only what Steven confirms | The citation is dropped, not cited from memory |
| S2. Contribution sentence (at most 35 words) | Steven | 15:00 | Reina | as D2 |
| S3. Check §1, §2, §5, §7 numbers and sources | Steven | 18:00 | Reina's AI fixes | as D3 |

The first full draft is pushed by 10:00: `cloud-forecasting/report/main.pdf` and the section files in `cloud-forecasting/report/sections/`. Reina tells you the commit to check.

## Rules for both

- Work on your own branch (`david/report`, `steven/report`) and edit only the files named in your prompt. Push when done and tell Reina.
- Check against the files, not against what the draft says. Every finding gives the place in the draft, the evidence (file and line, or page of a source), and a fix.
- Never edit `src/simulator.py` or any result file. Use "margin", never "buffer".
- Every new file starts with a line `> **What this file is for:** …`.
- A source counts only if you read its full text; say so in your notes. Do not cite from memory.

---

## Prompt for David (paste into your AI session)

```
You are helping David with his part of team THE CHILI's final report (ACM format, due Sat 12 Dec 23:59 Chicago time). Repository: reinafeng2006/ai-asset-management, branch claude/epic-curie-tkkfp5. Create and push your work to branch david/report. Read first: AGENTS.md, cloud-forecasting/meetings/report-plan-2026-12-11.md and cloud-forecasting/meetings/report-instructions-david-steven-2026-12-11.md.

Tasks, in order:

D1 (by 12:00). Make figures 1 and 2 for a two-column ACM paper as vector PDFs in cloud-forecasting/report/figures/: fig1_steady.pdf from cloud-forecasting/checks/deck_charts_3dec/s2.py and fig2_bursty.pdf from s10.py. Copy each script to cloud-forecasting/report/figures/ under a new name, change only the size (single column, 3.33 in wide), the font size (8-9 pt) and the output format; keep the data, the computation and the numbers identical. Run from cloud-forecasting/. Confirm the numbers the scripts print equal the ones in their docstrings. Add a "What this file is for" line to each new script.

D2 (by 15:00). Write cloud-forecasting/report/contrib-david.md: one sentence of at most 35 words, third person ("David Lee ..."), saying what David actually did. Base it only on the records: git log --author=David, project/board.md rows that name David, and his check files in cloud-forecasting/meetings/ (r1-check-david, r9-check-david, levels-check-david, explanations-check-david, talk-models-check-david). David edits and approves the final wording himself.

D3 (by 18:00, once Reina says the draft is ready). Check sections 3 (Data and setup), 4 (Methods) and the method part of 6 (Moving demand) in the draft cloud-forecasting/report/main.pdf (sections in cloud-forecasting/report/sections/) at the commit Reina names. Compare every statement and number with the repo: cloud-forecasting/sources.md, params.yaml, protocol.md, models.md, definitions.md, src/ (simulator, shaped, f1_analysis, shift), project/decisions.md (D111-D113 for section 6). Write findings to cloud-forecasting/meetings/report-check-david-2026-12-12.md as a table: place in the draft | what it says | what the repo says (file:line) | fix | severity (wrong / unclear / ok). Say at the top which commit you checked.

Rules: edit only the files named above; never edit src/simulator.py or results; say "margin", never "buffer"; do not invent numbers or citations; report anything you could not check. When done, push david/report and give David a short summary to send Reina.
```

## Prompt for Steven (paste into your AI session)

```
You are helping Steven with his part of team THE CHILI's final report (ACM format, due Sat 12 Dec 23:59 Chicago time). Repository: reinafeng2006/ai-asset-management, branch claude/epic-curie-tkkfp5. Create and push your work to branch steven/report. Read first: AGENTS.md, cloud-forecasting/meetings/report-plan-2026-12-11.md and cloud-forecasting/meetings/report-instructions-david-steven-2026-12-11.md.

Tasks, in order:

S1 (by 14:00). Read in full, and write notes on, the candidate sources below. They were suggested from memory and are UNVERIFIED: first confirm each exists with the stated authors, title and venue. For each source write in cloud-forecasting/report/source-notes-steven.md: full citation (BibTeX), link, whether you read the full text, and 1-3 sentences that the report may cite, each with a page or section number. Drop any source you cannot find or read; never fill gaps from memory.
  Related work (section 2):
  1. Zheng, Chien and Suh, "Mitigating curtailment and carbon emissions through load migration between data centers", Joule, 2020 (Prof. Chien's work on moving computing load to where power is clean).
  2. Radovanovic et al., "Carbon-aware computing for datacenters" (Google's carbon-intelligent computing platform), IEEE Transactions on Power Systems, about 2022-2023.
  3. Wiesner et al., "Let's wait awhile: how temporal workload shifting can reduce carbon emissions in the cloud", Middleware 2021.
  Business mechanisms (section 7): the current official pricing pages for batch or flexible processing of at least two AI API providers (for example OpenAI Batch API, Anthropic Message Batches): the discount and the turnaround time promised, with the date you read the page.
  Optional, only if found and read in full within the time: one study of time-of-use electricity pricing that reports load shifting or new peaks.

S2 (by 15:00). Write cloud-forecasting/report/contrib-steven.md: one sentence of at most 35 words, third person ("Steven Zhang ..."), saying what Steven actually did. Base it only on the records: git log, project/board.md rows that name Steven, and his files in cloud-forecasting/meetings/ (r2-steven-check, r4-check-steven, r10-check-steven, d4-recheck-steven, levels-page-check-steven, explanations-check-steven, burstgpt-chronos2-colab-steps). Steven edits and approves the final wording himself.

S3 (by 18:00, once Reina says the draft is ready). Check sections 1, 2, 5 and 7 of the draft cloud-forecasting/report/main.pdf (sections in cloud-forecasting/report/sections/) at the commit Reina names. Trace every number to its checked source: cloud-forecasting/submission/f1-final-metrics.tex, cloud-forecasting/results/ (main results), cloud-forecasting/results/exploration/shift_v2/analysis_summary.csv and analysis_params.csv (section 6-7 numbers), cloud-forecasting/sources.md and your S1 notes (outside numbers and citations). Check that claims do not go beyond the evidence (the demand shift assumes how much demand moves; it does not model prices or behaviour). Write findings to cloud-forecasting/meetings/report-check-steven-2026-12-12.md as a table: place in the draft | what it says | source (file:line or page) | fix | severity (wrong / unclear / ok). Say at the top which commit you checked.

Rules: edit only the files named above; never edit code or results; say "margin", never "buffer"; do not invent numbers or citations; report anything you could not check. When done, push steven/report and give Steven a short summary to send Reina.
```
