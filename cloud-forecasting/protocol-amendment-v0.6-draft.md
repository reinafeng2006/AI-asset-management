> **What this file is for:** the draft protocol amendment v0.6 that writes the team's new focus F1, "the carbon cost of reliability" (D90), into the protocol, with the choices the team must approve before any F1 run. **Revised 30 Nov:** two datasets, each used where it is reliable: Azure (realistic scale, few days) for 90–99% and the 3 Dec talk, and BurstGPT (many days, small and scaled up) for the whole curve, especially 99.9–100%, in the 10 Dec report; one typical-day carbon method for both; like-day test rule; larger fleet scale. **Status: DRAFT, not approved.** Nothing runs under it until the team approves it with a decision ID; then it is merged into `protocol.md` (§1, §2, §3, §5, §7, §10). Declared before any Phase B energy or savings value has been viewed.

# Protocol amendment v0.6 (draft, 30 Nov 2026): F1, the carbon cost of reliability

## 1. Why

The professor's check-in feedback (19 Nov: power grid, sustainability, simplify) and the meeting with Rajini Wijayawardana (20 Nov: reliability as SLO percentiles, one or two metrics, one simple forecaster, average carbon intensity, fairer split) led the team to a new main focus (D90, 25 Nov). A prior-work check (24 Nov, abstracts) found no study that treats the reliability level as a lever for electricity and hourly grid carbon. A data check (30 Nov) showed that no public LLM trace is both long and dated: Azure 2024 is real-scale but one week; BurstGPT is about 4 months but small, undated and of unknown region.

## 2. Research question

> How much electricity and grid carbon does each extra level of reliability cost an AI chatbot service, and how does that cost change with the grid and the hour of day?

**Intended conclusions:** the electricity (kWh) and carbon (kg CO2) cost of each step between reliability levels; how that cost differs between two US grids and by hour of day. **Prohibited interpretations:** carbon of a real Azure or BurstGPT datacenter (regions not published; both are "if it ran on grid X"); marginal grid emissions (we use average intensity); totals beyond the simulated fleet without stating the scaling; Azure claims at 99.9% or 100% (too few minutes, §6.3); any claim from fewer test days than declared.

## 3. What stays from v0.5

Weighted-token demand (D52); 5-minute decisions with a 10-minute lead; whole-server simulator; margin tuned on a separate day, never the test day; capacity 9,000 tokens/s and token weight 0.47; idle power 1.86 kW; the result-viewing rule (D70) and the no-look-ahead rules (§4).

## 4. Two datasets, each where it is reliable

| | Azure 2024 (main, 3 Dec) | BurstGPT (whole curve, 10 Dec) |
| --- | --- | --- |
| Why | Real large-scale production traffic; forecasts already saved | Many test days, enough short minutes for 99.9–100% |
| Weak point | About 3 like test days (4,320 minutes): at 99.9% only about 4 short minutes in total | About 170× smaller; scaling the rate keeps a small service's burstiness, likely overstating the cost of reliability |
| Levels claimed | **90, 95, 99%** (99.9 and 100% shown as "too few minutes to estimate") | **90, 95, 99, 99.9, 100%** |
| Cross-check | — | Where both exist (90–99%): do the two curves agree? A gap measures how much small-trace burstiness inflates the cost |

## 5. Procedure

### 5.1 Azure (for 3 Dec)

1. **Series:** chat (coding: choice C3).
2. **Like-day test rule (C1, #42):** a fold counts if its tune day and test day are the same day type (both weekdays or both weekend days), their 24-hour demand shapes correlate at 0.9 or more, and their daily totals differ by 15% or less. Checked on input demand only (30 Nov): chat folds 1–2 pass, fold 3 (Thu → Fri) is borderline at 0.89 and kept with a flag, fold 4 (Fri → Sat) fails; coding fold 1 (Sun → Mon) fails, folds 2–4 pass. Failing folds are reported separately as a weekday → weekend check.
3. **Forecaster (C2):** LightGBM from saved forecasts; copy yesterday as a reference line. No forecaster is rerun.
4. **Fleet scale (C8):** main result at capacity × 1/10 per server (about 10× more servers, so 40–80 for chat) to avoid whole-server rounding dominating the steps; capacity × 1 as a check. Uses the existing `capacity_scale` argument.
5. **Reliability targets:** at most 10, 5, 1, 0.1 and 0% short minutes (90, 95, 99, 99.9, 100%). The margin search accepts 0% (`simulator.search_margin`), but the re-simulation command refuses it (`resimulate.py`:133 requires `0 < shortage_target < 1`), so 100% needs a small change, verified with the hourly-output change (5.3).
6. **Re-simulation** with `resimulate.py` under this amendment's approval ID: 4 folds × 2 versions × 5 targets × 2 scales = 80 runs at most, CPU only.

### 5.2 BurstGPT (for 10 Dec; after its own go, building on D88)

1. **Data:** files 1+2 (121 days, 5.29 M requests); timestamps are local seconds from 0:00 on day 1 (README), so hour of day is known.
2. **Weekday inference (C9a):** label weekends from the weekly cycle of conversation volume (the paper reports weekday peaks and weekend dips); the rule is fixed before any result is viewed.
3. **Scaling (C9b):** request rate × k so that the mean fleet matches Azure chat at the main scale; also k/2 and 2k as checks. Scaling is how the BurstGPT README says the trace should be used.
4. **Forecaster and split (C9c):** LightGBM trained on the first 28 days, retrained every 28 days (D87); tune on day d, test on day d+1, like-day rule as in 5.1.
5. Same reliability targets and outputs as Azure.

### 5.3 Shared outputs (code change, before any F1 run)

- New append-only `results/runs_hourly.csv`, one row per run and hour (24 per test day): `run_id`, `hour_start_utc` (Azure) or local hour (BurstGPT), `servers_on_hours`, `spare_server_hours`, `short_minutes`, `idle_kwh`. Hourly sums must equal the daily totals in `runs.csv`. Same method as `block_metrics` with 1-hour blocks. Written by a fixer, checked by a separate verifier.

### 5.4 Grid carbon (one method for both datasets, C4)

- **Main: typical-day profiles.** For ERCOT and PJM, from EIA-930 (generation by fuel × one stated set of emission factors), the average carbon intensity per hour of day, separately for weekdays and weekends, over **May 2024**. Each simulated hour gets the profile value for its hour of day and day type in the grid's local time. Reusable: any load curve can be priced with the same table.
- **Check (Azure only):** exact intensity for the same UTC hours, 10–19 May 2024.
- Data fixed and checksummed before any F1 result is viewed. Time alignment stated plainly: placing either service on either grid is a "what if it ran there" assumption.

### 5.5 Electricity and carbon

Per run and hour: `idle_kwh` = spare server-hours × 1.86 kW; `kg_co2` = `idle_kwh` ÷ 1000 × intensity (kg CO2/MWh). The 2.7 kW check (C6) scales both by 1.45.

## 6. Reading results

1. **Main result: the reliability price curve.** kWh and kg CO2 per grid at each level, plotted against **achieved** test-day reliability, not only the target (this resolves the C3 pause, #36).
2. **Main statistic: the step cost.** Extra kWh and kg CO2 from one level to the next, read at achieved reliability by the v0.4 interpolation (two nearest points, never extrapolated). A level that is not reached is reported as "not reached".
3. **Where each dataset may speak.** Azure: claims at 90–99% only. BurstGPT: all levels. Overlap (90–99%): report agreement or the gap.
4. **Robustness rule (descriptive, no significance tests).** Azure: a statement holds if it holds in total **and** on at least 2 of 3 like test days. BurstGPT: in total **and** on at least 75% of test days. Otherwise "inconclusive".
5. **Grid and hour (secondary).** The same electricity under both grids; the share of each step's extra carbon in each grid's dirtiest 25% of hours.
6. **Forecaster energy:** with one forecaster it is the same at every level and cancels out of the step cost; reported once for context.
7. **Units:** per test day and per 1,000 servers or as shares; never as a real datacenter's total.

## 7. Choices the team must approve (AI recommendation first)

| # | Choice | AI recommendation |
| --- | --- | --- |
| C1 | Test split (#42) | Like-day rule in 5.1.2; failing folds as a separate weekday → weekend check |
| C2 | Forecaster | LightGBM main; copy yesterday as a reference line |
| C3 | Coding series (Azure) | Chat only for 3 Dec; coding (folds 2–4) if time allows |
| C4 | Carbon method and data | Typical-day profiles (May 2024, weekday/weekend, ERCOT and PJM) from EIA-930 as main; exact Azure hours as a check; emission-factor source to name (EPA eGRID or EIA); Electricity Maps as a cross-check if access works |
| C5 | Suspended | Option C, the 2 × 2 × 2 table (#39), capacity grid, 5/15-minute lead, "AI more efficient" scaling, input/output-only checks, 6-hour blocks, trade-off curve, headroom ranking, day-of-week check, Alibaba; Chutes and FineServe named as future work |
| C6 | Extras | 2.7 kW check yes; F2 (carbon-following margin) only if both datasets are done; F3 not now |
| C7 | C3 pause (#36) | Resolved by reading at achieved reliability (6.1–6.2); the old A/B/C comparison is not run |
| C8 | Azure fleet scale | Capacity × 1/10 main, × 1 check |
| C9 | BurstGPT design | (a) weekday rule from the weekly cycle; (b) scale k matched to Azure chat, k/2 and 2k checks; (c) LightGBM, 28-day training, retrain every 28 days; needs its own go (scope, Colab budget) per D88 |

## 8. Budget, stop rules, timeline

- **By 3 Dec (Azure):** code change and verification about 2 hours of AI work; carbon profiles about 1 hour; re-simulations minutes; analysis and figures about 2 hours. No Colab GPU.
- **By 10 Dec (BurstGPT):** pipeline changes about 1 day; LightGBM training on CPU; Colab only if needed, within a budget set at its go.
- **Stop rules:** hourly sums ≠ daily totals; gaps in the carbon profiles; a dataset's like-day rule leaves fewer than 2 test days. Stop and report before any result is viewed.
- Fixed dates unchanged: 3 Dec talk, 10 Dec report.

## 9. Approval

The team answers C1–C9 (or accepts the recommendations); the approval gets a decision ID. Then: merge into `protocol.md` as v0.6 with a §10 log entry; mark suspended items "not run"; code change to a fixer and a verifier; Azure F1 runs under the approval ID; BurstGPT after its own go.
