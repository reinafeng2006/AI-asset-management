> **What this file is for:** the start-up instructions for the Block 1 role M1 (data and simulator), to hand to your AI along with block1/README.md. **Goal:** by 10 Nov, frozen demand data, the fold calendar and a working simulator that runs copy-yesterday end to end on chat fold 1.

# M1 — Data and simulator

**You own:** `cloud-forecasting/data/` (except files Steven already wrote, which you may extend), `cloud-forecasting/src/simulator.py`, `cloud-forecasting/src/tests/`, `cloud-forecasting/notes/block1-m1.md`.
**You do not decide:** parameter values (M2 provides `params.yaml`) or definitions (M3). Until `params.yaml` exists, use placeholder values marked `# PLACEHOLDER`.
**Also read:** `data/README.md` (summaries already exist), `definitions.md` (A1 token choice), `cloud-forecasting/interfaces.md` (written by M3 on 7 Nov).

## Tasks, in order

1. **Freeze data.**
   - Run `data/fetch_data.sh` (Azure, sha256 check).
   - Add BurstGPT v2.0 files with their sha256.
   - Pin Alibaba ServeGen: record the commit hash and copy `data/language/m-large/*-trace.csv`.
   - List everything in `data/README.md`.
2. **Demand series.**
   - Build `data/processed/<series>_<1min|5min>.csv` for `chat`, `coding` and `pool` (pool = chat + coding, 12–16 May only), with columns `interval_start_utc, requests, input_tokens, output_tokens, demand_tokens`.
   - Make `demand_tokens` selectable (input, output or weighted) until A1 is decided. The default is input.
3. **Fold calendar** `data/processed/folds.csv`, with columns `series, fold, train_start, train_end, tune_day, test_day`. Check:
   - chat: test days 15, 16, 17, 18 May;
   - coding: test days 13, 14, 15, 16 May;
   - pool: test days 15, 16 May.
4. **Simulator** `src/simulator.py`:
   - `servers_on = ceil((forecast + margin) / (capacity_tps * 300))`, with the margin added to demand, in tokens.
   - A minute is short if its demand exceeds `60 * capacity_tps * servers_on`.
   - `spare = servers_on - ceil(actual_5min / (capacity_tps * 300))`.
   - `tune_margin()`: the smallest margin with ≤ 1% short minutes on the tune day. Three variants: one constant, one value per hour of day, and an additive correction for 99%-goal forecasts.
   - Write one row per run to `results/runs.csv` in the interface format.
5. **Tests** on a tiny hand-made series, with results you can check by hand.
6. **Small run** (after kickoff approval): copy yesterday on chat fold 1 → one row in `runs.csv`.

## Deliverables (by 10 Nov)

- Processed CSVs and `folds.csv`.
- `simulator.py` and its tests.
- One `runs.csv` row from the small run.
- `notes/block1-m1.md`: a half page on what was built, how to run it, and open questions/proposed decisions.

## Done when

Someone else clones the branch, runs one command and gets the same fold-1 row.
