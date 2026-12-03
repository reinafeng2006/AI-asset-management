> **What this file is for:** sprint task S3 (1 Dec 2026, Steven's AI): the Electricity Maps cross-check of the S2 carbon profiles (EIA-930 × EIA 2023 factors). Verdict: **the EIA profiles hold** (within 9% everywhere; same dirtiest hours on ERCOT, 5 of 6 on PJM). One open point: a likely one-hour timestamp offset in the PJM comparison. Grid input data only; no simulation result opened. Checker: Reina's AI.

# Electricity Maps cross-check of the carbon profiles (S3)

## Data

- **Source:** Electricity Maps, hourly 2024 datasets, version 9 Feb 2026, zones `US-MIDA-PJM` (data source pjm.com) and `US-TEX-ERCO` (data source ercot.com). Downloaded 1 Dec 2026 through Steven's academic licence (`stevenz66@uchicago.edu`). Column used: *Carbon intensity gCO₂eq/kWh (direct)* (= kg/MWh), to match EIA's direct-emission factors. Life-cycle values were not used.
- **Licence:** academic, non-commercial. The raw files are **not committed** (no redistribution); only the aggregate tables here are. Cite as: Electricity Maps (2026). *PJM Interconnection / Electric Reliability Council of Texas 2024 Hourly Carbon Intensity Data* (Version February 9, 2026). Electricity Maps. https://www.electricitymaps.com
- **Snapshots:** `snapshots_2026-02-10_US-MIDA-PJM-2024-hourly.csv` (sha256 starts `79b932595ccc6afc`) and `snapshots_2026-02-10_US-TEX-ERCO-2024-hourly.csv` (`096aa395d57fdc45`); 8,784 hours each. No May 2024 hour is marked "estimated".
- **Method:** exactly the S2 rules (v0.6 §5.4): UTC hour start → local time (ERCOT −5, PJM −4); weekday 22 days, non-weekday 9 (8 weekend days + Memorial Day); profile = the mean over that day type's days. `build_em_crosscheck.py` rebuilds both tables from the two snapshots and checks their hashes.

## Result (`summary.csv`, `profile_comparison.csv`)

| | ERCOT | PJM |
| --- | --- | --- |
| Mean of the 48 profile values, EIA (kg/MWh) | 317.3 | 336.2 |
| Same, Electricity Maps direct | 298.7 | 316.6 |
| Difference, Electricity Maps − EIA, per profile hour | −5.2% to −6.1% | −2.6% to −8.5% |
| Shape correlation, weekday / non-weekday profiles | 1.000 / 1.000 | 0.888 / 0.929 |
| Dirtiest 6 hours shared (of 6), weekday / non-weekday | 6 / 6 | 5 / 5 |
| Exact hours 10–19 May: correlation at lag 0; mean difference | 1.000; −5.8% | 0.945; −6.1% |
| Lag with the best correlation (Electricity Maps shifted by +k h) | 0 h | **+1 h** (0.976 vs 0.945 at 0 h) |

## Reading

1. **Level:** Electricity Maps' direct intensity is about 6% lower than ours on both grids. This is a factor difference, not a data difference: on ERCOT the two hourly series are almost perfectly proportional (r = 1.000). The likely cause (inference, not checked) is different per-fuel emission factors: EIA's 2023 national averages vs Electricity Maps' own. A constant 6% scales all carbon values and changes no comparison between reliability steps, grids or hours. It is well inside the ±30% stop rule.
2. **Shape and the dirtiest hours:** identical on ERCOT. On PJM, 5 of the 6 dirtiest hours agree on both day types, so the dirtiest-25% share (§6.5) should be similar with either source. The size of the difference is open until R4 is checked.
3. **PJM timing (open point):** PJM's correlation is best when Electricity Maps is shifted one hour later. ERCOT, processed by the same S2 code, matches at 0 h, so our hour-ending → hour-start conversion is most likely right. Either Electricity Maps' PJM series (from pjm.com) is stamped one hour differently, or EIA's PJM submission is. This is an inference; we can't tell which from these files. It affects only the PJM comparison, and S2 (EIA) stays the main source.

## What this means for the talk and report

- EIA-930 × EIA factors is the main source: #48 closed 2 Dec (D98, D99), a recorded departure from v0.6 §5.4's "Electricity Maps if it arrives by 1 Dec" (the data came through Steven's own licence, which forbids sharing the raw files).
- One line on the carbon slide or under limits: "Cross-checked against Electricity Maps (direct): about 6% lower on both grids, same dirtiest hours on ERCOT, 5 of 6 on PJM."
- For the report: note the PJM one-hour offset as unresolved, and cite Electricity Maps.
