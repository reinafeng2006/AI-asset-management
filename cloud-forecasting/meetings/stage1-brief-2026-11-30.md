> **What this file is for:** the one-page brief that David's and Steven's AI sessions read at the start of the 30 Nov meeting (stage 1: check that the new question and its solution are reliable, then approve the method). It says where the method decision stands, which obstacles are open, and which review each person's AI does in parallel. Read-only review: no runs, no code changes, no result values.

# Stage 1 brief (30 Nov 2026)

## Where we are

- **Decided (D90, 25 Nov):** new main focus F1, "the carbon cost of reliability": how much electricity and grid carbon each extra reliability level (90/95/99/99.9/100%) costs an AI chatbot service, by grid and hour.
- **Why:** professor's check-in feedback (grid, sustainability, simplify): `meetings/checkin-feedback-2026-11-19.md`; Rajini's meeting: `meetings/rajini-meeting-notes-2026-11-20.md`; prior work and options: `meetings/new-focus-options-2026-11-24.md`.
- **Method draft, not approved:** `protocol-amendment-v0.6-draft.md` (choices C1–C9, decision #43). Azure for 90–99% (3 Dec talk); BurstGPT for the whole curve (10 Dec report); one typical-day carbon method (ERCOT, PJM, May 2024); like-day test rule; Azure fleet × 10 via `capacity_scale`.
- **Rules in force:** no Phase B or F1 energy/savings value has been viewed and none may be (D70); nothing runs before #43 is approved; people decide, AIs propose.

## Obstacles to clear in stage 1

| # | Obstacle | Draft's answer | Owner of the check |
| --- | --- | --- | --- |
| O1 | Too few comparable test days in Azure (#42) | Like-day rule; Azure claims only at 90–99% | David |
| O2 | 4–8 servers make whole-server rounding dominate | `capacity_scale` 1/10 main, 1 as check (C8) | David |
| O3 | Hourly output does not exist yet | New `runs_hourly.csv` from 1-hour blocks | David |
| O3b | `resimulate.py`:133 refuses a 0% target (100% reliability) | Small change, verified together with O3 | David |
| O4 | BurstGPT: small, undated, unknown region | Scale k (C9b), weekdays inferred (C9a), typical-day carbon | David (pipeline), Steven (scaling caveat) |
| O5 | Carbon method and data | Typical-day profiles from EIA-930; emission-factor source to name (C4) | Steven |
| O6 | Idle power only, average not marginal intensity | Stated limits; 2.7 kW check (C6) | Steven |
| O7 | Is the question still new and is the conclusion honest? | Prior-work gap (abstracts only); prohibited interpretations in draft §2 | Reina |

## What each AI does now (in parallel, read-only)

Write findings to your own file `meetings/stage1-review-<name>-2026-11-30.md` (new file, starts with the "What this file is for" line). For each assigned obstacle and choice: **sound / fix needed / blocker**, with evidence (file and line, or a source you opened). Propose wording changes; do not edit the draft. End with time and token use (measured or estimated).

- **David's AI:** O1–O4 and choices C1, C2, C3, C8, C9. Check: the like-day numbers (recompute from `data/summaries/*_5min.csv`, input data only); that `capacity_scale` works in `resimulate.py`/`simulator.py` and how to allow a 0% target (`resimulate.py`:133 refuses it today); the size of the hourly-output change; a realistic effort for the BurstGPT pipeline.
- **Steven's AI:** O4 (scaling caveat), O5, O6 and choices C4, C6. Check: EIA-930 May 2024 for ERCOT (`ERCO`) and PJM; which emission factors to cite (EPA eGRID or EIA) and their values per fuel; how to build weekday/weekend hour-of-day profiles; whether Electricity Maps gives May 2024 history; the 2.7 kW check.
- **Reina's AI:** O7 and choices C5, C7; merges all three reviews into a list for the team vote on #43.

## After stage 1

The team votes on C1–C9; the approval gets a decision ID; then the code change (fixer + verifier) and the Azure runs.
