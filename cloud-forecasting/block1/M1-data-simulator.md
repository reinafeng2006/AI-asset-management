> **What this file is for:** start-up instructions for Block 1 role M1 (David: data, simulator and Python environment), to give to your AI along with block1/README.md. **Goal:** by 10 Nov, frozen demand data, the fold calendar, a pinned Python environment and a simulator that runs copy-yesterday end to end on chat fold 1.

# M1 (David) — Data, simulator and environment

**You own:**
- `cloud-forecasting/data/` (you may extend Steven's existing scripts);
- `cloud-forecasting/src/simulator.py` and `src/runner.py` (runner from Block 2);
- `src/tests/`;
- `requirements.txt`;
- `notes/block1-david.md`.

**You don't decide** parameter values (Steven) or definitions (Reina). Until they arrive, use the fallbacks in the README.

## You need

| What | From | When |
| --- | --- | --- |
| `interfaces.md` | Reina | 7 Nov |
| `params.yaml` | Steven | 9 Nov |
| `notes/energy-accounting.md` | Steven | 8 Nov |
| A1 decision | team | 9 Nov |

## Others need from you

| What | Who | When |
| --- | --- | --- |
| `chat_5min.csv` and `folds.csv` | Reina, for the Chronos-2 trial | 8 Nov |
| `requirements.txt` | everyone | 8 Nov |
| Working simulator | everyone, in Block 2 | 10 Nov |

## Tasks, in order

1. **Freeze data.**
   - Run `data/fetch_data.sh` (checks sha256).
   - Add the BurstGPT v2.0 files with their sha256.
   - Pin Alibaba ServeGen: record the commit hash and copy `data/language/m-large/*-trace.csv`.
   - List everything in `data/README.md`.
2. **Demand series.**
   - Build `data/processed/<series>_<1min|5min>.csv` for chat, coding and pool. Pool = chat + coding, 12–16 May only.
   - Columns: `interval_start_utc, requests, input_tokens, output_tokens, demand_tokens`.
   - `demand_tokens` is selectable; the default is input.
3. **`folds.csv`** with columns `series, fold, train_start, train_end, tune_day, test_day`. Test days:
   - chat: 15–18 May;
   - coding: 13–16 May;
   - pool: 15–16 May.
4. **`requirements.txt`.** Pin pandas, numpy, statsforecast, lightgbm, torch, chronos-forecasting and codecarbon. Add versions others send you.
5. **Simulator (`src/simulator.py`).**
   - Servers on: `ceil((forecast + margin) / (capacity_tps * 300))`; the margin is added to demand, in tokens.
   - Short minute: a minute counts as short if demand > `60 * capacity_tps * servers_on`.
   - Spare servers: `servers_on - ceil(actual_5min / (capacity_tps * 300))`.
   - `tune_margin()`: the smallest margin with ≤ 1% short minutes on the tune day, in three variants: constant, hour-of-day, and an additive correction for 99% forecasts.
   - Output: write rows to `results/runs.csv`.
6. **Tests.** Use a tiny hand-made series whose results can be checked by hand.
7. **Small run** (after kickoff approval): copy yesterday on chat fold 1, which gives one row in `runs.csv`.

## Done when

Steven or Reina clones your branch, runs one command, and gets the same fold-1 row.
