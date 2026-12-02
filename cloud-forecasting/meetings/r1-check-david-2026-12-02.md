> **What this file is for:** David's AI's check of sprint task R1, the 3 Dec talk outline (`meetings/talk-outline-2026-12-03.md`, Reina's file, version on `claude/epic-curie-tkkfp5` at `704d2f1`). It newly finds that the outline passes on method and numbers but has three stale points after D2 and D93, and that its timeline still shows the first look on Tuesday, which did not happen. Wording is proposed for Reina; the file is not edited here. **David confirmed this check on Wed 2 Dec 2026 (06:38 UTC).**

# R1 check (Wed 2 Dec 2026, David's AI)

**Verdict: passes, with 3 fixes needed and 3 minor points.** Under D95 #22 this check is "another person's AI" (David's), so it counts for Reina's file once David confirms it. No result value was viewed; only protocol, decisions and input data were used.

## Checked and correct

| Point | Evidence |
| --- | --- |
| Timing adds up: 11 pages, 0:00–14:00, within 15 minutes, target 14:00 | page table |
| Page 3 says openly that the plan changed before any energy result was seen (v0.6 §6.7) | protocol v0.6 §6.7; D90, D91 |
| Page 4: only like folds 1–2 count; at 99% about 29 short minutes in total (2 × 1,440 × 1% = 28.8) | v0.6 §4, §5.1.2 |
| Page 5: 10× demand on the same servers, about 20–76 servers; 100% run as target 0.05% (= 0.0005, 0 short minutes allowed on the tune day) | v0.6 §5.1.4–5 |
| Page 7: robustness "in total and on both like test days", matching D93 #44; figure name `price_curve_chat_lgbm_c0.1.png` matches `f1_analysis.py`:417 | D93; `src/f1_analysis.py`:417 |
| Page 8: figure `dirtiest_share_*.png` matches `f1_analysis.py`:442 | `src/f1_analysis.py`:442 |
| Rules box: Azure claims only at 90–99%; BurstGPT only as an upper bound; average intensity; per test day or per 1,000 servers; no "headroom" | v0.6 §2, §6 |
| Backup "Azure coding folds 2–4": now ready (D6, 60 runs with hourly output, on `david/sprint`), like days per D93 #45 | sprint D6 |

## Fixes needed

1. **Page 4, BurstGPT sentence (stale after D2).** "BurstGPT (121 days) adds many days for the high-reliability end" is no longer true. On all traffic no test day passes the like-day rule; conversation traffic gives 4 (cycle 1) or 8 (cycles 1–2). Proposed: "BurstGPT (121 days) is used for the high-reliability end only if the team approves conversation traffic (board AI-72); otherwise it is a next step." Final wording comes after the team's choice, matching D8's page-4 draft.
2. **Page 9, "8–10 like test days".** This cannot be met under any option (at most 4 in cycle 1, 8 over two cycles). Proposed: "on the like test days that the team's BurstGPT choice allows (4 for conversation traffic in cycle 1)".
3. **Timeline and "What goes where".** These still put the first look on Tue 1 Dec 20:00. It did not take place: gate 2 stayed closed, so R4 has not run. Proposed: "first look: [new time set by the team; could be combined with Wed 20:00]". This is a people's decision; the outline should not set the time.

## Minor

4. **Open point 1 (#44)** was decided in D93. Mark it "decided (D93)" or drop it.
5. **Page 10**, "likely understates the carbon of extra load in clean hours", is an inference. Label it as in Steven's S4 draft ("inference, not measured here").
6. **Page 6** says "after S2 is verified". S2 is verified and rebuilt byte-identical (`f6dc588`); only David's sign-off is open. It can read "after David's sign-off of S2".

Tokens: about 15,000 (estimated). Time: about 10 minutes.
