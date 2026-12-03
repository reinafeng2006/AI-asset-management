# R4 and R5 check (Steven's AI), 2 Dec 2026

**Checked:** commit `923b517` ("R4 and R5 run"), outputs in `results/f1_shaped` (main result, D96 margin follows the day) and `results/f1` (single-margin check).
**Rule kept:** no energy, carbon, savings, spare-server or reliability value was opened or printed. Every check below prints counts and true/false only.

**Verdict: passes.** R4 and R5 may be used at the first look.

## 1. Reproduction

All seven runbook commands were re-run into scratch folders from the committed run files.

- `results/f1_shaped`: 24 of 24 CSVs are byte-identical (38 files in both).
- `results/f1`: 18 of 18 CSVs are byte-identical (27 files in both).

## 2. Counts

| Folder | Series | Scale | Runs used | Versions | Levels | Steps | Robustness | Dirtiest-share |
|---|---|---|---|---|---|---|---|---|
| f1_shaped | chat | 0.1 | 60 | lgbm, naive_yday, chronos2 | 60 | 48 | 27 | 96 |
| f1_shaped | chat | 1.0 | 60 | lgbm, naive_yday, chronos2 | 60 | 48 | 27 | 96 |
| f1_shaped | coding | 0.1 | 30 | lgbm, naive_yday | 30 | 24 | 18 | 48 |
| f1_shaped | burstgpt_conv | 4.561e-05 | 40 | lgbm, naive_yday | 40 | 32 | 18 | 64 |
| f1 | chat | 0.1 | 40 | lgbm, naive_yday | 40 | 32 | 18 | 64 |
| f1 | chat | 1.0 | 40 | lgbm, naive_yday | 40 | 32 | 18 | 64 |
| f1 | coding | 0.1 | 30 | lgbm, naive_yday | 30 | 24 | 18 | 48 |

- Single-margin chat c1.0 drops 32 of 72 rows. These are the old D77 non-level targets, which is expected (v0.6 §5.1.5).
- Margin forms in `runs_shaped.csv`:
  - chat: 120 pct
  - coding: 60 pct
  - burstgpt_conv: 40 hod (BurstGPT hour-of-day shape, D98)
- **Note, not a fault:** the 30 shaped coding runs at scale 1.0 exist but are not analysed. The runbook asks for coding at c0.1 only. If the talk wants coding at c1.0, it is one more command with `--scale 1`.

## 3. Carbon join (independent)

I wrote my own join, separate from `run_carbon`:

- each hour's idle kWh ÷ 1000 × `data/carbon/profiles.csv` intensity
- Azure: UTC converted to local hour (ERCOT UTC−5, PJM UTC−4); weekday vs non-weekday with 27 May (Memorial Day) as non-weekday
- BurstGPT: `dNNN-HH` hours with the day type from `data/burstgpt/conversation/day_types.csv`

Results, for both grids in all 7 jobs:

- **Per run:** my kg CO₂ equals the module's on every run (60, 60, 30, 40, 40, 40 and 30 of the same).
- **Per level row:** I fed runs carrying my kg columns through `levels()` (the v0.4 interpolation) and compared with the committed levels files. Every row matches on both grids, 300 of 300 rows in total.

## 4. 2.7 kW range

In each `levels_2.7kW_*` file, the rows have the same keys and order as the 1.86 kW file. idle_kwh, kg_co2_ERCOT and kg_co2_PJM are each ×2.7/1.86 on every row, all 7 files.

## 5. The two folders were kept apart

- 0 run_ids are shared between `runs_shaped.csv` and `runs.csv`.
- Every run behind `f1_shaped` comes from `runs_shaped.csv`; every run behind `f1` comes from `runs.csv`.
- `results/f1` has no chronos2 rows (0 files mention it). Chronos-2 appears only in `f1_shaped` chat, as D97 asks.
- `results/f1` was written fresh in `923b517` (27 files added, nothing overwritten), so the M4 risk (shaped runs landing in the default folder) did not happen.
