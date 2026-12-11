> **What this file is for:** David's and Steven's parts of the final report (due Fri 11 Dec 2026, 23:59), with times, hand-offs, fallbacks and a prompt each can paste into their own AI session. New (11 Dec 2026): Reina's AI drafts the text in the repo (`cloud-forecasting/report/`, built to `main.pdf`; Reina chose the repo over Overleaf, 11 Dec); David supplies two figures and checks data and methods; Steven reads the new sources in full and checks results and numbers; everyone writes their own contribution paragraph.

# Final report: David's and Steven's parts

Plan and outline: `cloud-forecasting/meetings/report-plan-2026-12-11.md`. Branch with everything: `claude/epic-curie-tkkfp5`.

## Report outline (ACM conference format, about 10 pages)

1a. Context (0.5 p) · 1b. Introduction (0.7) · 2. Related work (0.8) · 3. Data and setup (0.9) · 4. Methods (1.5) · 5. Results: the cost of reliability (1.8) · 6. Extension: moving demand to clean hours (1.2) · 7. Implications and business model: developers and consumers (1.0) · 8. Limitations, what we learned, what we would do better (0.9) · 9. Contributions (0.3) · References

## Who does what, by when (any time before Fri 11 Dec, 5 pm Chicago time; Reina, 11 Dec)

| Task | Owner | Due | Hand-off to | Fallback if late |
| --- | --- | --- | --- | --- |
| D1. Figures 1 and 2 as vector PDF | David | Fri 5 pm | Reina's AI puts them in the report | Reina's AI redraws from David's scripts; David checks them instead |
| D2. Contribution sentence (at most 35 words) | David | Fri 5 pm | Reina | Reina's AI drafts from the records, marked "not confirmed"; David must confirm before 22:00 |
| D3. Check Data, Methods, shift design | David | Fri 5 pm | Reina's AI fixes | The independent verifier agent checks; the gap is noted to Reina |
| S1. Full-text notes on three related-work papers | Steven | Fri 5 pm | Reina's AI cites only what Steven confirms | The citation is dropped, not cited from memory |
| S2. Contribution sentence (at most 35 words) | Steven | Fri 5 pm | Reina | as D2 |
| S3. Check Context, Introduction, Results, Implications, tables | Steven | Fri 5 pm | Reina's AI fixes | as D3 |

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
Help David with his part of team THE CHILI's final report (ACM format, due Fri 11 Dec 23:59 Chicago time). Finish all three tasks any time before Fri 11 Dec, 5 pm Chicago time. Repo reinafeng2006/ai-asset-management, branch claude/epic-curie-tkkfp5; push your work to a new branch david/report. Read first: AGENTS.md and cloud-forecasting/meetings/report-instructions-david-steven-2026-12-11.md. The draft is cloud-forecasting/report/main.pdf (sources in cloud-forecasting/report/sections/).

D1. Make two single-column vector figures (3.33 in wide, 8-9 pt font) in cloud-forecasting/report/figures/: fig1_steady.pdf from cloud-forecasting/checks/deck_charts_3dec/s2.py and fig2_bursty.pdf from s10.py. Copy each script under a new name into that folder and change only size, font and output format; data, computation and printed numbers must stay identical (check them against the docstrings). Start each new script with a "What this file is for" line.

D2. Write cloud-forecasting/report/contrib-david.md: ONE sentence, at most 35 words, third person ("David Lee ..."), based only on the records (git log, project/board.md rows naming David, his check files in cloud-forecasting/meetings/: r1-check-david, r9-check-david, levels-check-david, explanations-check-david, talk-models-check-david). David approves the wording.

D3. Check the sections "Data and setup" (sections/04-data.tex), "Methods" (05-methods.tex, including the workflow figure) and the design paragraphs of "Extension: moving demand to clean hours" (07-shift.tex) against the repo: sources.md, params.yaml, protocol.md, models.md, definitions.md, src/ (simulator, shaped, f1_analysis, shift), project/decisions.md (D111-D114). Write findings to cloud-forecasting/meetings/report-check-david-2026-12-11.md as a table: place | what it says | what the repo says (file:line) | fix | severity (wrong / unclear / ok); name the commit you checked at the top.

Rules: edit only these files; never edit src/simulator.py or results; say "margin", never "buffer"; no invented numbers or citations; list anything you could not check. Push david/report and give David a 3-line summary to send Reina.
```

## Prompt for Steven (paste into your AI session)

```
Help Steven with his part of team THE CHILI's final report (ACM format, due Fri 11 Dec 23:59 Chicago time). Finish all three tasks any time before Fri 11 Dec, 5 pm Chicago time. Repo reinafeng2006/ai-asset-management, branch claude/epic-curie-tkkfp5; push your work to a new branch steven/report. Read first: AGENTS.md and cloud-forecasting/meetings/report-instructions-david-steven-2026-12-11.md. The draft is cloud-forecasting/report/main.pdf (sources in cloud-forecasting/report/sections/).

S1. Read in full three papers cited in "Related work" (sections/03-related.tex; BibTeX keys zheng2020joule, radovanovic2023, wiesner2021 in cloud-forecasting/report/references.bib). For each, write in cloud-forecasting/report/source-notes-steven.md: the link, whether you read the full text, and whether the sentence that cites it in 03-related.tex is accurate (quote the supporting page or section; propose a corrected sentence if not). The one-line description of radovanovic2023 was written from memory and must be confirmed or replaced. If you cannot read a paper, say so; it will be dropped.

S2. Write cloud-forecasting/report/contrib-steven.md: ONE sentence, at most 35 words, third person ("Steven Zhang ..."), based only on the records (git log, project/board.md rows naming Steven, his files in cloud-forecasting/meetings/: r2-steven-check, r4-check-steven, r10-check-steven, d4-recheck-steven, levels-page-check-steven, explanations-check-steven, burstgpt-chronos2-colab-steps; data/carbon/README.md). Steven approves the wording.

S3. Check the sections "Context", "Introduction", "Results" and "Implications and business model" (01, 02, 06, 08 in sections/) and the two tables in cloud-forecasting/report/tables/. Trace every number to its checked source: cloud-forecasting/submission/f1-final-metrics.tex, cloud-forecasting/results/f1_shaped/ (levels, steps, robustness, dirtiest_share), cloud-forecasting/results/exploration/shift_v2/analysis_summary.csv and analysis_params.csv, cloud-forecasting/sources.md, data/carbon/. Check that claims do not go beyond the evidence (the demand shift assumes how much demand moves; it does not model prices or behaviour). Write findings to cloud-forecasting/meetings/report-check-steven-2026-12-11.md as a table: place | what it says | source (file:line or page) | fix | severity (wrong / unclear / ok); name the commit you checked at the top.

Rules: edit only these files; never edit code or results; say "margin", never "buffer"; no invented numbers or citations; list anything you could not check. Push steven/report and give Steven a 3-line summary to send Reina.
```
