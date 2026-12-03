> **What this file is for:** the exact order, owners and commands for tonight's F1 experiment meeting (Wed 2 Dec 2026), so the three of us can run the remaining work in parallel and reach the first look with every output checked by someone other than its author. All approvals already exist (D96, D97, D98, D99); nothing here is a new decision. No result value has been viewed.

# F1 experiment runbook, Wed 2 Dec (meeting)

All commands run from `cloud-forecasting/` on branch `claude/epic-curie-tkkfp5`, after `git pull`. Every script refuses a dirty tree (outside `results/`), an unrecorded approval and an output that already exists. **Viewing rule:** nobody opens a results value (energy, carbon, spare servers, short minutes) before step 5. The scripts print counts only.

## Order and owners

| Step | Who | What | Checked by | Gate |
| --- | --- | --- | --- | --- |
| 0 | Reina's AI | Re-check of the last `test_f1_analysis` correction | fresh verifier: **verified 2 Dec ~23:45 UTC** (mutations caught, 86 tests OK) | before step 3 includes Chronos-2 |
| 1 | David | R9 integrity check: 140 shaped runs | (David checks Reina's AI's runs) | before step 3 |
| 2 | David | BurstGPT D5 + D7 (`data/burstgpt/RUNBOOK.md` steps 1–3) | Reina's AI: integrity | **run and checked by 18:00 CST**, else BurstGPT is a next step (D92) |
| 3 | Reina's AI | R4: Azure analysis on the shaped runs + the one-margin check | Steven | after 0 and 1 |
| 4 | Reina's AI | R5: BurstGPT analysis (runbook step 5) | Steven | after 2 |
| 5 | All three | **First look** | — | after 3 (and 4 if done) |
| 6 | Reina's AI | Levels page with real data | David or Steven | after 5 |

Steps 1–2 (David) and step 0 run at the same time. Step 2 changes `data/processed/`; that is safe now, because all Azure re-simulations are done and step 3 reads only the results files.

## Step 1: R9 integrity check (David), counts only

```bash
python3 -c "
import pandas as pd
r=pd.read_csv('results/runs_shaped.csv'); h=pd.read_csv('results/runs_shaped_hourly.csv')
r=r[r.version!='chronos2']
print(len(r), r.run_id.nunique(), r.groupby('series').size().to_dict(), r.approval.unique())
print(h[h.run_id.isin(r.run_id)].groupby('run_id').size().unique())
"
```

Expected: 140 runs, 140 unique ids, chat 80 + coding 60, approval D96, 24 hourly rows each. The script already stopped if any hourly sum differed; re-check the sums the way Steven did for R10 (`meetings/r10-check-steven-2026-12-02.md`).

## Step 3: R4, Azure analysis (outputs written, not opened)

Main runs (margin that follows the day), into `results/f1_shaped`:

```bash
python -m src.f1_analysis --series chat --scale 0.1 --runs results/runs_shaped.csv --hourly results/runs_shaped_hourly.csv --out results/f1_shaped --versions lgbm,naive_yday,chronos2
```

```bash
python -m src.f1_analysis --series chat --scale 1 --runs results/runs_shaped.csv --hourly results/runs_shaped_hourly.csv --out results/f1_shaped --versions lgbm,naive_yday,chronos2
```

```bash
python -m src.f1_analysis --series coding --scale 0.1 --runs results/runs_shaped.csv --hourly results/runs_shaped_hourly.csv --out results/f1_shaped --like-days 2024-05-14,2024-05-15,2024-05-16
```

One-margin check (the old rule, D96), into the default `results/f1`:

```bash
python -m src.f1_analysis --series chat --scale 0.1
```

```bash
python -m src.f1_analysis --series chat --scale 1
```

```bash
python -m src.f1_analysis --series coding --scale 0.1 --like-days 2024-05-14,2024-05-15,2024-05-16
```

Then commit `results/f1_shaped/` and `results/f1/` without opening them. Steven checks: the run counts in the printed lines (shaped chat: 60 runs per scale, 20 per version; shaped coding: 30; one-margin chat: 40 per scale), the carbon join against `data/carbon/profiles.csv`, the 2.7 kW range files, and that `--out` kept the two rules apart.

## Step 4: R5, BurstGPT analysis

`data/burstgpt/RUNBOOK.md` step 5, after David's D7 rows are checked.

## Step 5: first look (all three together)

Open, in this order: the level costs (`levels_*`), the step costs (`steps_*`), the robustness rows (`robustness_*`, protocol v0.6 §6.4: "holds" only if each step costs more per percentage point than the one before, in total and on both like days), then the dirtiest-hour shares. Read the one-margin check and Chronos-2 last, as checks. Write the first impressions into the board before discussing explanations.

## If time allows (Reina, 2 Dec: "we might also include this if time allows")

Planned for the 10 Dec report; run tonight only after steps 0–5 are done. Results from these go to the report unless they are run and checked before the talk.
- **BurstGPT Chronos-2 (D97, D99).** Needs BurstGPT step 1 (data) done first and a GPU (Colab T4; this cloud container has none). Reina runs `src/models/chronos.py` through the runner for folds 4, 8, 13, 16, then `python -m src.shaped --series burstgpt_conv --folds 4,8,13,16 --versions chronos2 --scales 4.561e-05 --approval D97` (D97 covers BurstGPT). Checker: David or Steven.
- **Superposition check (v0.6 §5.2.3, D98: next step).** Three design choices are still open (how many days are summed, which days with training days only, own forecasts or copy-yesterday only; `data/burstgpt/RUNBOOK.md`). They must be decided before any code is written, and the code needs a non-author check.

## Progress (Wed 2 Dec)

- Step 1 R9: **passes** (David's AI, `meetings/r9-check-david-2026-12-02.md`).
- Step 2 D5/D7: run by David's AI 17:13–17:31 CST; **integrity check passes** (Reina's AI, 17:58 CST, `meetings/d7-check-reina-2026-12-02.md`; line-ending hashes accepted with proof, proposed).
- Step 3 R4 and step 4 R5: **run by Reina's AI ~18:05 CST**, outputs in `results/f1_shaped/` (shaped runs, Chronos-2 included for chat) and `results/f1/` (one-margin check), committed unopened. Printed counts: shaped chat 60 runs per scale, coding 30, BurstGPT 40; one-margin chat 40 per scale (32 D77-target rows skipped at scale 1), coding 30. **Waiting for Steven's check**, then the first look.
- Step 3–4 check: **Steven's AI: passes** (`meetings/r4-check-steven-2026-12-02.md`). Ready for the first look (step 5).
- Step 6 levels page: **built and published by Reina's AI ~18:50 CST** (`meetings/levels-real-2026-12-03.html`, data from `checks/export_levels_page.py`; 50 runs equal to the committed rows). Waiting for David's or Steven's check.
- Step 6 check: **passes** (David: runs and grid, `meetings/levels-check-david-2026-12-03.md`; Steven: carbon, `meetings/levels-page-check-steven-2026-12-02.md`); their wording fixes applied (page v6).
