> **What this file is for:** the exact commands for sprint tasks D5 and D7 (BurstGPT forecasts, re-simulations and hourly output), ready to run: the team's BurstGPT choice is D98, option (a) (board AI-72). Updated 2 Dec 17:15 CST by David's AI for D98 and D96 (step 3 now uses `src/shaped.py`). Written 2 Dec 2026 by David's AI so that the runs take minutes after the decision; nothing here has been run. It also lists what the superposition check still needs before it can run.

# BurstGPT runbook (D5, D7), option (a) chosen (D98)

**Do not run before:**
1. **Done (D98, 2 Dec):** option (a) on board AI-72. Still to write: Reina's v0.6 §5.2.1 amendment citing D98. Options (a) and (b) also amend protocol v0.6 §5.2.1, which says both log types.
2. The Azure work that relies on the re-simulation guard is finished. Step 1 changes `data/processed/`, after which Azure runs can no longer be re-simulated or re-hourlied from their saved forecasts. The 140 Azure runs (chat and coding) already have their hourly output, so this matters only if an Azure rerun is wanted.

The commands below are for **option (a): conversation traffic, cycle 1, like test days 32, 36, 41, 44** (folds 4, 8, 13, 16; stand-in dates 2001-02-04, 02-08, 02-13, 02-16). For option (b), add the cycle-2 folds after rebuilding `prepare_burstgpt.py` with a second cycle; that is not written yet. Run every command from `cloud-forecasting/` on a clean tree, committing after each step.

## Step 1: add the variant to data/processed (about 1 minute)

```bash
python data/prepare_demand.py --params params.yaml --burstgpt conversation
```

Then commit `data/processed/`. Check `python -m unittest src.tests.test_prepare_demand` (the rebuild must reproduce the files byte for byte) and `python ../project/automation/check_all.py`.

## Step 2 (D5): forecasts, frozen 28-day LightGBM (a few minutes, CPU)

```bash
for f in 4 8 13 16; do python -m src.runner --series burstgpt_conv --fold $f --lead 10 --versions naive_yday,lgbm --repeats 1 --approval D92; done
```

This writes one runs.csv row per version at the default target 1% and scale 1. Those rows are not used: the analysis keeps only scale 4.561e-05. `ml.py` trains on days 0–27 for every fold (FROZEN_TRAIN_DAYS), so all four LightGBM models are identical. Approval: D92, plus `D98` recorded in the commit message (`--approval` takes one ID).

## Step 3 (D7): shaped re-simulations at scale 1/k (minutes; D96 hour-of-day margin)

```bash
python -m src.shaped --series burstgpt_conv --folds 4,8,13,16 --scales 4.561e-05 --approval D98
```

That is 40 runs. `capacity_scale` 4.561e-05 = 1/k (k = 21,925, `conversation/manifest.json`).

## Step 4 (D7): hourly output, not needed for the shaped runs

`src/shaped.py` writes `results/runs_shaped_hourly.csv` itself and refuses to finish if the hourly sums do not match the daily rows. The command below is the old route for `resimulate.py` runs, kept for the record.

```bash
python -m src.hourly --run-ids $(python -c "from src import resimulate as r; print(','.join(r.run_id(v,'burstgpt_conv',f,10,4.561e-05,t) for v in ('lgbm','naive_yday') for f in (4,8,13,16) for t in (0.1,0.05,0.01,0.001,0.0005)))")
```

Hours are labelled `dNNN-HH`, with day 0 read from `data/processed/burstgpt_conv_5min.csv`.

## Step 5 (R5, Reina's AI): analysis, written but not opened before the second look

```bash
python -m src.f1_analysis --dataset burstgpt --series burstgpt_conv --scale 4.561e-05 --runs results/runs_shaped.csv --hourly results/runs_shaped_hourly.csv --out results/f1_shaped --day-types data/burstgpt/conversation/day_types.csv --like-days 2001-02-04,2001-02-08,2001-02-13,2001-02-16
```

`f1_analysis.py` maps the ISO `test_day` to trace days with day 0 (fix of 2 Dec).

## Superposition check (v0.6 §5.2.3): a next step (D98)

Decided 2 Dec (D98): reported as a next step on 3 Dec; the three choices below stay open.

The protocol asks to "sum several same-type days aligned by hour, then scale to the same mean fleet". Before code is written, three choices are open (level 2, for David, or level 3 if the team wants them):
- how many days are summed;
- which days, and whether they are training days only (no look-ahead);
- whether the superposed series gets its own forecasts or reuses copy-yesterday only.

AI proposal: sum the 20 training weekdays (days 0–27) aligned by time of day into one "typical weekday", then build a series by placing it on each test day. That is too large for the Wed 18:00 cut-off alongside steps 1–5. **AI recommendation: report the superposition check as a next step on 3 Dec, and the rate × k result as an upper bound, as v0.6 §2 already says.**
