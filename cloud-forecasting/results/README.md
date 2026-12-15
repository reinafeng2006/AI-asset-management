> **What this file is for:** a guide to the run outputs for outside readers: which files hold the numbers in the final report and which are earlier or exploratory runs. **New (15 Dec 2026):** written after the report was graded; the mapping to the report comes from the paths cited in `report/walkthrough/evidence.py` and the figure scripts.

# Results

Every file here was written by the code in [`../src/`](../src/).

## Behind the final report

| File or folder | What it holds | Written by |
| --- | --- | --- |
| [`runs_shaped.csv`](runs_shaped.csv) | One row per simulated test day: forecaster, service, reliability target, margin, reliability reached, spare server-hours, idle kWh | `src/shaped.py` |
| [`runs_shaped_hourly.csv`](runs_shaped_hourly.csv) | The same runs split into 24 hours (used for hourly carbon) | `src/shaped.py` |
| [`f1_shaped/`](f1_shaped/) | The reliability cost curve: `levels_*` (electricity and carbon at each level), `steps_*` (cost per point between levels), `robustness_*` (whether each rise survives the robustness test), `dirtiest_share_*` (share of extra carbon in each grid's dirtiest hours) | `src/f1_analysis.py` |
| [`exploration/shift_v2/`](exploration/shift_v2/) | The demand-shift extension (§6 of the report): runs, hourly values, requests moved, and summary tables | `src/shift.py`, `src/shift_analysis.py` |
| [`forecasts/`](forecasts/) | Saved forecasts of every forecaster on every test day, with metadata, so the simulation can be rerun without refitting | `src/runner.py` |
| [`energy/`](energy/) | Electricity of each forecaster's own training and forecasting (GPU measured with NVML, CPU and RAM estimated with CodeCarbon) | `src/runner.py` |

In the file names, `c` is the capacity scale: `c0.1` models a fleet serving 10× Azure chat's demand, and `c4.561e-05` scales BurstGPT to the same mean fleet size; `c1.0` is the unscaled check. `fold` numbers the tune-day/test-day pairs.

## Earlier and side runs

| File or folder | What it holds |
| --- | --- |
| `runs.csv`, `runs_hourly.csv`, `runs_blocks.csv`, `f1/` | First-round runs with one margin for the whole day, before the team switched to margins that follow the hour of day |
| `headroom.csv`, `matched.csv`, `resimulations.csv` | The original design's comparison of forecasters' savings against their own electricity, read at equal reliability |
| `exploration/` (other than `shift_v2/`) | Side analyses: a first version of the shift extension, a BurstGPT check with a different margin rule (`f1_pct_burstgpt/`, also drawn in the report's BurstGPT figure), extra carbon-intensity checks |
| `trials/`, `checks/`, `phase-a-note.md` | The first Chronos-2 trial, a pre-test check, and the record of the first run |
