> **What this file is for:** protocol amendment v0.6, which writes the team's new focus F1, "the carbon cost of reliability" (D90), into the protocol. **APPROVED 30 Nov 2026 (D91: all stage 1 recommendations V1–V23, `meetings/stage1-vote-list-2026-11-30.md`).** Its text is merged into `protocol.md` (section "Amendment v0.6"); this file keeps the approved text and its history (it was `protocol-amendment-v0.6-draft.md` before approval). Declared before any Phase B or F1 energy or savings value has been viewed.

# Protocol amendment v0.6 (approved 30 Nov 2026, D91): F1, the carbon cost of reliability

## 1. Why

The professor's check-in feedback (19 Nov: power grid, sustainability, simplify) and the meeting with Rajini Wijayawardana (20 Nov: reliability as SLO percentiles, one or two metrics, one simple forecaster, average carbon intensity, fairer split) led to a new main focus (D90). Stage 1 reviews by David's, Steven's and Reina's AIs and a check against the two recordings (30 Nov) refined the method (D91). The original three-option comparison (A, B, C) is replaced; this is declared before any energy result was viewed.

## 2. Research question and claims

> How much electricity and grid carbon does each extra level of reliability cost an AI chatbot service, and how does that cost change with the grid and the hour of day?

**Position (V21).** Carbon–SLO trade-offs have been studied for request routing and autoscaling (Topcu et al. 2026, arXiv 2610.14571; Qi et al. 2024, CASA). We ask what each extra reliability level costs in electricity and grid carbon when servers are provisioned from a demand forecast, on real LLM traces. The prior-work check was at abstract level, except Topcu et al., which is read in full before 3 Dec.

**Prohibited interpretations:** carbon of a real Azure or BurstGPT datacenter (regions not published; both are "if it ran on grid X"); marginal grid emissions (we use average intensity, which likely understates the carbon of extra load in clean hours, V13); totals beyond the simulated fleet without stating the scaling; Azure claims at 99.9% or 100%; claims about days unlike their previous day, because Azure test days were selected using their own demand (V2); BurstGPT step costs as an estimate for a large service, since scaling keeps a small service's burstiness, so they are an **upper bound** (V20); any claim from fewer test days than declared.

**Retired (V9):** "headroom" (saved ÷ forecaster energy). It is not used in the talk or report; in datacenters the term means maximum safe capacity − current load. Forecaster energy is dropped from F1 (V6): with one forecaster it is the same at every level.

## 3. What stays from v0.5

Weighted-token demand (D52); 5-minute decisions with a 10-minute lead; whole-server simulator (`src/simulator.py`, **not edited**, V3); margin tuned on a separate day, never the test day; capacity 9,000 tokens/s and token weight 0.47; idle power 1.86 kW; the result-viewing rule (D70) and the no-look-ahead rules (§4).

## 4. Two datasets, each where it is reliable

| | Azure 2024 (main; 3 Dec) | BurstGPT (whole curve; 10 Dec; own go) |
| --- | --- | --- |
| Why | Real large-scale traffic; forecasts already saved | Many test days; enough short minutes for 99.9–100% |
| Weak point | **2 like test days** (2,880 minutes): at 99% about 29 short minutes in total, at 99.9% about 3 | About 170× smaller; rate × k keeps the 15% empty 5-minute intervals and the peak-to-mean ratio of a small service |
| Levels claimed | 90, 95, 99% (99.9 and 100% shown as "too few minutes to estimate") | 90–100%, as an upper bound |
| Cross-check | — | Overlap 90–99%: agreement or gap with Azure |

## 5. Procedure

### 5.1 Azure

1. **Series:** chat only (V7). Coding needs new forecasts (none saved) and its own go; not before 10 Dec.
2. **Like-day rule (V1, V2).** A fold counts if its tune and test day are the same day type (both Mon–Fri or both Sat–Sun, UTC calendar days), the Pearson correlation of their 24 hourly sums of weighted demand is at least 0.9, and the test day's daily total is within 15% of the tune day's. Checked on input demand only (30 Nov): **chat folds 1 and 2 pass; chat fold 3 (0.891), chat fold 4 and coding fold 1 fail.** Failing chat folds are reported as a separate weekday→weekend/unlike-day check.
3. **Forecasters (V6):** LightGBM (main) and copy yesterday (reference), from the 8 saved chat forecasts (approvals D70, D79). No forecaster is rerun.
4. **Fleet scale (V5):** main result at `capacity_scale` 0.1, equivalent to 10× Azure chat's demand on unchanged 8×H100 servers (20–76 servers, median 46, from demand alone); kWh at 0.1 refer to that 10× fleet. Check at scale 1 (2–8 servers, median 5) and with fractional spare server-hours (already in `runs.csv`).
5. **Targets:** at most 10%, 5%, 1%, 0.1% short minutes, and **100% run as target 0.0005** (V4): on the 1,440-minute tune day it allows floor(0.72) = 0 short minutes, the same margin as 0%; labelled 100% in every table. 99.9% allows 1 short minute on the tune day.
6. **Re-simulation** with `resimulate.py` under approval D91: 2 versions × 4 chat folds × 5 targets × 2 scales = 80 runs, of which 16 exist (scale 1, targets 1% and 5%, D79) and are reused; **64 new**. All 4 chat folds are run; only like-day folds enter the main result.

### 5.2 BurstGPT (own go needed, D88)

1. **Data (V20):** `BurstGPT_1.csv` + `BurstGPT_2.csv` (with failures; 121 days, 5.29 M requests; failed requests count with zero response tokens). Timestamps are seconds from 0:00 on day 1, "calibrated to the local time zone" (README), zone not named, so hour of day is the trace's own clock. Check whether file 2's timestamps continue from file 1.
2. **Weekday rule (V18):** for each of the 7 phase offsets, average daily `Conversation log` counts by position in the 7-day cycle over training days only; the two consecutive positions with the lowest mean are the weekend; if their mean is not at least 10% below the other five, day type is not used. Holidays cannot be identified.
3. **Scale (V17):** k from training days only, so that the mean demand-only server need matches Azure chat at scale 0.1 (about 44); applied as `capacity_scale` = 1/k. Check: **superposition** (sum several same-type days aligned by hour, then scale to the same mean fleet); a lower step cost than rate × k measures the burstiness bias. Scaling is allowed by the README ("you may scale"), not prescribed.
4. **Model (V19):** LightGBM trained on the first 28 days and frozen for 28 days (needs a runner change); copy yesterday as reference.
5. **Scope (V16):** first scope one 28-day training cycle, 5 targets, superposition check on a fixed subset of about 8 days. Effort 2–3 AI days plus verification.

### 5.3 Hourly output (V3)

A new module `src/hourly.py` writes append-only `results/runs_hourly.csv`: for each listed `runs.csv` row, it reloads the saved forecast and test-day demand, applies the row's recorded margin, and calls the unchanged `simulator.interval_metrics`. Columns: `run_id`, `hour_start`, `clock` (`utc` for Azure, `trace` for BurstGPT), `servers_on_hours`, `spare_server_hours`, `short_minutes`, `idle_kwh`. Integer counts must equal the daily row exactly and kWh within 1e-9, or it stops. Written by a fixer, checked by a separate verifier, before any F1 result is viewed.

### 5.4 Grid carbon (V10–V12)

- **Source:** hourly average carbon intensity (direct emissions) for ERCOT and PJM from Electricity Maps via Rajini Wijayawardana's group if it arrives by 1 Dec; otherwise EIA-930 generation by fuel × EIA 2023 national factors (FAQ 74: coal 1,048, natural gas 435, petroleum 1,116, other/unknown 367 kg CO2/MWh; nuclear, hydro, wind, solar 0). The other source is a cross-check when available. eGRID2022 subregion rates are a sanity check only.
- **Profiles (main):** May 2024, built in UTC, converted to local time (ERCOT CDT, UTC−5; PJM EDT, UTC−4); EIA hour-ending H assigned to the hour starting H−1; weekday profile (22 days) and non-weekday profile (8 weekend days + Memorial Day, 27 May); each simulated hour priced by its hour of day and day type. BurstGPT hours are priced with this typical May 2024 day; the trace's own season is unknown. **Check (Azure):** exact intensity for the same UTC hours, 10–19 May 2024.
- **Stop rule (input only):** if a grid's May mean differs by more than 30% from its eGRID2022 rate (ERCOT about 350; PJM about 300–455 kg CO2/MWh), check before use.
- Data fixed and checksummed before any F1 result is viewed. Optional third grid CAISO only if it adds no delay (V15).

### 5.5 Electricity and carbon

Per run and hour: `idle_kwh` = spare server-hours × 1.86 kW; `kg_co2` = `idle_kwh` ÷ 1000 × intensity. Not counted: PUE (×1.0), start-up, network and storage energy (V13). 2.7 kW is shown as the upper end of an absolute range (×1.45), not a robustness check (V14).

## 6. Reading results

1. **Main result:** the reliability price curve, kWh and kg CO2 per grid at each level against **achieved** test-day reliability (resolves the C3 pause, V8).
2. **Main statistic:** the step cost between levels, read at achieved reliability by the v0.4 interpolation (two nearest points, never extrapolated). Not reached → "not reached". **Not separable (V22):** if two targets' achieved levels are closer than half their target gap, the step is reported as not separable.
3. **Where each dataset may speak:** Azure at 90–99% only; BurstGPT all levels, as an upper bound; overlap reported.
4. **Robustness (descriptive):** Azure: in total **and on both like test days**; BurstGPT: in total and on at least 75% of test days; otherwise "inconclusive".
5. **Grid and hour (main slide, V14):** the same electricity under both grids; the share of each step's extra carbon in each grid's dirtiest 25% of hours, as the bridge to F2 (future work).
6. **Units:** per test day, per 1,000 servers or shares; never a real datacenter's total.
7. **Openness (V22):** the talk and report say the original comparison was replaced after the check-in feedback, before any energy result was viewed.

## 7. Suspended or retired

Suspended (kept in the log as "not run"): option C (sharing servers), the 2 × 2 × 2 table (#39), capacity grid, 5/15-minute lead, "AI more efficient" scaling, input/output-only checks, 6-hour blocks, trade-off curve, headroom ranking, day-of-week check, Alibaba, F3. Future work: F2, Chutes, FineServe, coding beyond 10 Dec. Retired: "headroom"; contract clause C3 and checks CHK-04, CHK-12–14 for F1 (contract amendment, D91).

## 8. Budget, stop rules, timeline

- By 3 Dec (Azure): `src/hourly.py` with tests and verification about 2 hours of AI work; carbon profiles about 1 hour; 64 re-simulations, CPU, minutes; analysis and figures about 2 hours. No Colab GPU.
- By 10 Dec (BurstGPT): 2–3 AI days plus verification, after its own go.
- Stop rules: hourly ≠ daily; gaps in carbon profiles; carbon sanity range failed; fewer than 2 like test days. Stop and report before any result is viewed.
- Fixed dates: 3 Dec talk, 10 Dec report.

## 9. Approval record

Approved 30 Nov 2026 by Reina for the team ("approve all recommendations"), D91; David and Steven took part through their stage 1 reviews and may object. Earlier drafts of this file are in Git history (commits 83a298a, f92cfc9, 54643e0).
