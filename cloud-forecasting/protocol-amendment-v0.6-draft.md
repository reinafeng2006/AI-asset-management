> **What this file is for:** the draft protocol amendment v0.6 that writes the team's new focus F1, "the carbon cost of reliability" (D90), into the protocol, with the choices the team must approve before any F1 run. **Status: DRAFT, not approved.** Nothing runs under it until the team approves it with a decision ID; after approval it is merged into `protocol.md` (§1, §3, §5, §7, §10). Declared before any Phase B energy or savings value has been viewed.

# Protocol amendment v0.6 (draft, 30 Nov 2026): F1, the carbon cost of reliability

## 1. Why

The professor's check-in feedback (19 Nov: power grid, sustainability, simplify) and the meeting with Rajini Wijayawardana (20 Nov: reliability as SLO percentiles, one or two metrics, one simple forecaster, average carbon intensity, fairer split) led the team to a new main focus (D90, 25 Nov). A prior-work check (24 Nov, abstracts) found no study that treats the reliability level as a lever for electricity and hourly grid carbon.

## 2. Research question

> How much electricity and grid carbon does each extra level of reliability cost an AI chatbot service, and how does that cost change with the grid and the hour of day?

**Intended conclusions:** the electricity (kWh) and carbon (kg CO2) cost of moving between reliability levels; how that cost differs between two US grids and by hour. **Prohibited interpretations:** carbon of a real Azure datacenter (its region and hardware are not published); marginal grid emissions (we use average intensity); totals beyond our fleet size without stating the scaling; any claim from fewer test days than declared below.

## 3. What stays from v0.5

Demand data (Azure chat, weighted tokens, D52); 5-minute decisions with a 10-minute lead; whole-server simulator; margin tuned on a separate day, never the test day; capacity 9,000 tokens/s and token weight 0.47; idle power 1.86 kW; the result-viewing rule (D70) and the no-look-ahead rules (§4).

## 4. Procedure (new)

1. **Series.** Chat (main). Coding: choice C3 below.
2. **Split.** Choice C1 below (#42).
3. **Forecaster.** One, chosen in C2, from **saved forecasts** only. No forecaster is rerun.
4. **Reliability targets.** At most 10%, 5%, 1%, 0.1% and 0% short minutes, i.e. **90%, 95%, 99%, 99.9% and 100%** reliability. The margin search already accepts 0% (`simulator.search_margin`, allowed short minutes = 0; the top of its range is always feasible).
5. **Re-simulation.** For each target: tune the margin on the tune day, simulate the test day, with `resimulate.py` under this amendment's approval ID. Expected size: 4 test days × 1–2 versions × 5 targets ≤ 40 re-simulations, CPU only, minutes.
6. **Hourly output (code change).** A new append-only file `results/runs_hourly.csv`, one row per run and UTC hour (24 per test day): `run_id`, `hour_start_utc`, `servers_on_hours`, `spare_server_hours`, `short_minutes`, `idle_kwh`; hourly sums must equal the daily totals in `runs.csv`. Same method as `block_metrics` with 1-hour blocks. Written by a fixer, checked by a separate verifier, before any F1 run.
7. **Grid carbon intensity.** Hourly average intensity (kg CO2/MWh) for two grids, 10–19 May 2024, UTC-aligned with the trace: source and grids in C4. Fixed and checksummed before any F1 result is viewed.
8. **Electricity and carbon.** Per run and hour: `idle_kwh` = spare server-hours × 1.86 kW; `kg_co2` = `idle_kwh` ÷ 1000 × intensity (kg CO2/MWh) of that hour, for each grid. Optional whole-fleet power needs a full-load power parameter (C6).

## 5. Reading results (new §5 block; replaces the option comparison for F1)

1. **Main result: the reliability price curve.** For each test day and in total: kWh and kg CO2 per grid at each reliability level, plotted against the **achieved** test-day reliability, not only the target, because tuned and achieved reliability differ (the C3 issue, #36).
2. **Main statistic: the step cost.** Extra kWh and extra kg CO2 from one level to the next (90→95→99→99.9→100), read at achieved reliability by the v0.4 interpolation (two nearest points, never extrapolated). A level that no test day reaches is reported as "not reached", not estimated.
3. **Robustness rule (descriptive, no significance tests).** A statement such as "each extra nine costs more than the last" is made only if it holds in total **and** on at least 3 of 4 test days; otherwise "inconclusive".
4. **Grid and hour.** The same electricity under both grids; the share of each step's extra carbon that falls in each grid's dirtiest 25% of hours. Secondary; descriptive.
5. **Forecaster energy.** Not part of F1: with one forecaster it is the same at every reliability level and cancels out of the step cost. Reported once for context.
6. **Units.** Report per test day and, for scale, per 1,000 servers or as shares; never as a real datacenter's total.

## 6. Choices the team must approve (AI recommendation first)

| # | Choice | Options | AI recommendation |
| --- | --- | --- | --- |
| C1 | **Test split (#42)** | (a) keep consecutive days, label day types, report fold 4 (tune Fri → test Sat) separately; (b) like days only: test only where tune and test are the same day type (chat folds 1–3, Wed–Fri); (c) tune on the same weekday type with a gap | **(b)**, and report fold 4 as a labelled weekend check. Day vs night is handled by hourly reporting |
| C2 | Forecaster | LightGBM (saved); copy yesterday (no forecasting); both, with copy yesterday as the reference line | **LightGBM as the main curve, copy yesterday as one reference curve** (shows what forecasting adds; no extra cost) |
| C3 | Coding series | chat only; chat + coding (coding needs its forecasts run first) | **Chat only** for 3 Dec; coding only if time allows |
| C4 | Carbon data and grids | EIA-930 generation mix × emission factors (data checked complete); Electricity Maps (May 2024 access not checked); grids ERCOT and PJM (Rajini) | **EIA-930 for ERCOT and PJM**, with emission factors from one stated source (to choose: EPA eGRID or EIA); Electricity Maps as a cross-check if access works |
| C5 | Dropped or suspended | option C (sharing servers), the 2 × 2 × 2 table (#39), capacity grid, 5/15-minute lead, "AI more efficient" scaling, input/output-only checks, 6-hour blocks, trade-off curve, headroom ranking, day-of-week check, Alibaba, BurstGPT (D88) | **Suspend all for 3 Dec**, kept in this log as "not run"; BurstGPT stays a planned next test after the report |
| C6 | Optional extras | F2 (margin that follows grid carbon) as the extension; F3 (bigger forecaster's carbon payback) as a slide; 2.7 kW idle check; full-load power for whole-fleet MW | **F2 only if F1 is complete by 1 Dec**; 2.7 kW check yes (no runs; scales kWh and CO2 by 1.45); the rest not now |
| C7 | The C3 pause (#36) | resolve by F1's design (results read against achieved reliability, item 5.1–5.2); keep the old matched comparison | **Resolve by F1's design**; the old A/B/C comparison is not run |

## 7. Budget and stop rules

- Re-simulation and post-processing only; no Colab GPU. Estimated: code change and verification about 2 hours of AI work; runs minutes; carbon data about 1 hour.
- Stop rule: if the hourly sums do not match the daily totals, or the carbon series has gaps, stop and report before any result is viewed.
- Fixed dates unchanged: 3 Dec talk, 10 Dec report.

## 8. Approval

To approve: the team answers C1–C7 (or accepts the recommendations) and the approval gets a decision ID. Then: merge into `protocol.md` as v0.6 with a §10 log entry; mark suspended items; the code change (item 4.6) goes to a fixer and a verifier; then the F1 runs under the approval ID.
