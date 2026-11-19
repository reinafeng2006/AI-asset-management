> **What this file is for:** the bounded data check Reina approved on 19 Nov ("go") for the reframed question (#41, Q1 or Q3): is public hourly US grid data available for 10–19 May 2024, and can our simulation give idle electricity hour by hour without rerunning forecasters? Finding: yes to both; three gaps remain before any carbon calculation. No result value was opened.

# Grid data check (19 Nov 2026)

**Scope (approved):** data availability and code reading only, about 1 hour. No energy, savings or spare-server value was opened. Done by Reina's AI, 16:48–16:55 UTC; coordinator tokens about 15,000 (estimated); no sub-agents.

## 1. Grid data: available and complete

**Source:** U.S. EIA Hourly Electric Grid Monitor (Form EIA-930), six-month bulk file `EIA930_BALANCE_2024_Jan_Jun.csv` from `https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/` (downloaded 19 Nov 2026; 41,742,812 bytes; 266,399 lines; SHA-256 `26768c495c3ba987e29d79df2e40d4e741f9dbcff086f53c12ff774465756a10`; not committed, too large; re-downloadable). The EIA API needs a key; the bulk file does not.

**What it has, per balancing authority (grid operator) and hour, with a UTC time column:**
- **Demand (MW)**: grid load, which Q3 needs.
- **Net generation by fuel (MW)**: coal, natural gas, nuclear, petroleum, hydro, solar, wind, other, unknown. A carbon intensity per hour can be computed from it, which Q1 and Q3 need.
- Raw, imputed and adjusted versions of each.

**Coverage, 10–20 May 2024 (UTC), adjusted columns:** 12 large grids checked: CISO (California), ERCO (Texas), PJM (Mid-Atlantic), MISO (Midwest), SWPP (Central), NYIS (New York), ISNE (New England), BPAT (Northwest), DUK (Carolinas), TVA (Tennessee), PACE (Northwest), AZPS (Arizona). **Each has all 264 hours, no missing demand, no hour without a fuel mix, and 0% "unknown fuel".**

## 2. Our simulation: hourly idle electricity is possible without rerunning forecasters

- `simulator.interval_metrics` already computes spare servers **per 5-minute interval**; only the storage is aggregated (daily in `runs.csv`, 6-hour blocks in `runs_blocks.csv` via `block_metrics`, `BLOCK_HOURS = 6`).
- An hourly split is the same calculation with 1-hour blocks. It needs a small code change (a new output file or a block-length parameter) and a re-simulation from the **saved forecasts** in `results/forecasts/` (28 forecast files: chat folds 1–4, 7 forecast versions). The forecasters are not rerun.
- The re-simulation needs its own recorded approval (`resimulate.py --approval <decision ID>`), and the code change needs the usual fixer–verifier check.

## 3. Gaps before any carbon number

1. **Emission factors per fuel** (kg CO2 per MWh for coal, gas, oil, …): not yet sourced. Candidates to check: EPA eGRID or EIA emission factors, or IPCC life-cycle medians. Which one is a method choice.
2. **Generation versus consumption:** the fuel mix is what a grid *generates*; imports from neighbours are not in it. Using it as the carbon intensity of *consumption* is a stated simplification (or interchange data could adjust it; a second EIA file exists, not checked).
3. **Region:** the Azure trace's datacenter region is not published. Comparing several grids (e.g. a clean and a coal-heavy one) handles this openly; which grids is a choice for #41.
4. **Forecaster energy timing:** the forecaster runs on Colab, not at the simulated hour. Its carbon would use the chosen grid's daily average, a stated assumption.

## 4. What this means for #41

- **Q1 (carbon):** feasible with EIA-930 plus emission factors (gap 1) and an hourly re-simulation.
- **Q3 (carbon + grid peak load):** also feasible: the same file has hourly grid demand, so "grid peak hours" can be defined per grid from it. No extra data source is needed.
- Neither needs new forecaster runs. The choice between them does not depend on data availability.
