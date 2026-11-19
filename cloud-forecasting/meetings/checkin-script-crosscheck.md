> **What this file is for:** David's AI cross-check of the three spoken scripts for the 19 Nov check-in (Reina's, David's, Steven's): every number against its file, statements that are out of date, hand-offs and timing, with a suggested fix for each finding. **New (19 Nov 2026, David's AI):** findings only; no script, branch or Canva page was edited. Each owner decides and applies their own fixes.

# Check-in script cross-check (19 Nov)

**Scripts checked**

| Script | Branch, commit |
| --- | --- |
| `cloud-forecasting/meetings/checkin-script-reina.md` | `claude/epic-curie-tkkfp5`, `083a230` |
| `cloud-forecasting/meetings/checkin-script-david.md` | `david/meeting-prep` |
| `cloud-forecasting/meetings/checkin-script-steven.md` | `steven/meeting-prep`, `4199377` |

**Source of truth** for facts: `claude/epic-curie-tkkfp5` (D79 merged runs, D87, protocol v0.4 and later). No result value was opened for this check: only run IDs were listed, to confirm status claims.

## Overall

- **No result numbers** in any script (D80). Every factual number traces to a file.
- **Status claims match the repo:** all 24 Phase B runs are present (8 versions × chat folds 2–4, run IDs in `results/runs.csv`); the matched comparison is paused by contract C3 (relay leg 15); ETS and ARIMA are not written (register R43 part 2).
- **Hand-offs line up:** Reina p4 "David will now show how we test this." → David p5 "Thanks, Reina" … "Steven will now show…" → Steven p6 "Thanks, David" … "Reina will now show the plan." → Reina p7 "Where are we?".

## Timing (140 words per minute)

| Speaker | Words | Time |
| --- | --- | --- |
| Reina (all her pages) | 657 | 4:42 |
| David (p5 + p9 line) | 299 | 2:08 |
| Steven (p6 + p9 line) | 300 | 2:09 |
| Slide changes (11 pages) | — | ~0:30 |
| **Total** | | **~9:29** |

On the 9:30 target with almost no slack. Each person should use their listed cuts if a rehearsal runs long.

## Findings

### Steven

1. **Idle-power range is described as tested, but no plan re-runs it (material).** Script p6: "Another study assumes 2.7, so we test up to that." and "If a ranking flips inside these ranges, we report it."; Q&A: "We rerun the comparison across each range and report any ranking that flips." `params.yaml`:49 records the range [1.86, 2.7], but the protocol's planned variations (`protocol.md` §3 item 9) re-run only capacity (×2 … 1/10), lead time 5 and 15 min, fleet size, AI efficiency and company setups; idle power is not among them, and no protocol rule says rankings that flip are reported. **Suggested:** "Another study assumes 2.7, so we record that as the plausible range."; drop the "ranking flips" sentence; in the Q&A say capacity and start-up ranges are re-run as planned variations and idle power is recorded with its range. Adding an idle-power variation would need a team decision. *The same overstatement is in the Canva page 6 bullet "(up to 2.7 kW)" and in the earlier notes in `checkin-slides-steven.md`, both written by David's AI: that error is ours.*
2. **Canva page 6 still says "Counted in full: training and forecasting"**, which contradicts D87 and Steven's own script (training ÷ 28). **Suggested bullet:** "Training spread over a month (÷ 28), plus each forecast; 3 repeats, median." (Steven's page; he or someone he asks applies it.)
3. **Capacity source, minor:** "fitted to NVIDIA's benchmarks". The 9,000 is NVIDIA's fit (13,800) × a 0.65 response-time factor from ML.ENERGY data (`params.yaml`:31). Fine as spoken; know it if asked.
4. **Capacity range, minor:** "we test half and double" is true but undersells the plan: the capacity grid is ×2, ×1, ½, ¼, 1/10 (`protocol.md` §3 item 9).
5. **Line references:** checked against `claude/epic-curie-tkkfp5`; all correct there. `steven/meeting-prep` carries an older `notes/energy-accounting.md` (3 lines differ), so cite the merged branch.

### Reina

6. **Made-up example could sound like a result (Q&A).** "a saving of 60 against 540 kWh, and one of 57 against 3 kWh" is an invented illustration (alignment guide, Appendix C). **Suggested:** introduce it as "for example, with made-up numbers".
7. **Forecast wording, minor.** p4: "The forecaster … predicts the next ten minutes." The simulator makes one forecast for the interval ten minutes ahead, every five minutes (`params.yaml`:55; `src/simulator.py`). **Suggested:** "predicts demand ten minutes ahead", matching David's p5.
8. **Team introduced twice.** Cover: "I'm Reina, with David and Steven." p2: "We are three people, David, Steven and me…". **Suggested:** drop one (saves ~5 s).
9. **Page 9 speaking order is not set.** Reina's script says the p9 line is "only yours"; the Canva p9 notes give Reina a summary sentence too. **Suggested:** columns in order, David → Steven → Reina, Reina closes with the summary.

### David

10. **No script change needed.** Canva page 5's last bullet still says "ran end to end in Phase A" while the script says "all four chat test days"; both are true, the bullet is just older. Left as is (David chose not to edit Canva).

### Repetition (optional, if time is short)

11. 1.86 kW is said on Reina's p2 and Steven's p6. Steven could say "the 1.86 kilowatts Reina mentioned".
12. David's p5 middle paragraph partly repeats Reina's p4 pipeline (forecast → servers → count). If the talk runs long, cut from David's and Steven's middle paragraphs first.

## Not checked

- Delivery, slide layout and anything said off-script.
- Whether the speaker notes stored in Canva match each script file (only Canva text for pages 5 and 6 was compared).
