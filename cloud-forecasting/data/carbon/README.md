> **What this file is for:** the F1 grid-carbon inputs (protocol v0.6 §5.4, D91): the fallback carbon profiles for ERCOT and PJM built from EIA-930 × EIA 2023 national factors, the exact 10–19 May 2024 hours for the Azure check, the eGRID2022 sanity check (passed), the sources and checksums. Built 30 Nov 2026 by Steven's AI from grid input data only; no simulation result was opened. **Status: not yet verified** (needs a separate verifier before any F1 result is viewed).

# Grid carbon inputs (F1)

## Files

| File | What it holds |
| --- | --- |
| `carbon_profiles_may2024.csv` | **Main (fallback source):** average carbon intensity (kg CO2/MWh) per grid × day type (`weekday`, `non_weekday`) × local hour 0–23 (hour start), with `n_days` (22 or 9) and the min and max over those days |
| `carbon_exact_hours_2024-05-10_19_utc.csv` | **Check (Azure):** intensity for each UTC hour starting 2024-05-10 00:00 to 2024-05-19 23:00, 240 hours per grid, with generation (MWh) and CO2 (kg) |
| `profiles.csv`, `exact_hours.csv` | The same values in the input format of `src/f1_analysis.py` (task R2): `grid, day_type (weekday/nonweekday), local_hour, kg_per_mwh` and `grid, hour_start_utc, kg_per_mwh`; checked against its `hour_intensity` on two sample hours |
| `egrid_sanity_check.csv` | Stop-rule check: May mean vs eGRID2022 ±30% |
| `build_carbon_profiles.py` | Rebuilds all three from the EIA file; refuses a file with a different sha256 and stops on any gap |
| `SHA256SUMS` | Checksums of the files above |

## Method (exactly v0.6 §5.4)

1. **Input:** EIA-930 bulk file `EIA930_BALANCE_2024_Jan_Jun.csv` (Hourly Electric Grid Monitor; 41,742,812 bytes; sha256 `26768c495c3ba987e29d79df2e40d4e741f9dbcff086f53c12ff774465756a10`, the same as Reina's AI's 19 Nov download, `notes/grid-data-check.md`). Downloaded by Steven on 30 Nov 2026 from `https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/`. Not committed (size); the build script checks its sha256. Balancing authorities `ERCO` (ERCOT) and `PJM`; **adjusted** net generation by fuel.
2. **Factors (kg CO2/MWh, direct emissions), as written in v0.6 §5.4,** from [EIA FAQ 74](https://www.eia.gov/tools/faqs/faq.php?id=74&t=3) (2023, utility-scale plants, lb/kWh × 453.59): coal 1,048; natural gas 435; all petroleum products 1,116; other and unknown fuel sources 367 (EIA all-sources rate); nuclear, hydropower and pumped storage, solar and wind 0.
3. **Intensity per hour** = Σ (fuel MW × factor) ÷ Σ fuel MW (generation-based; imports not included, a stated simplification).
4. **Time:** EIA timestamps are hour-ending ([About the EIA-930 data](https://www.eia.gov/electricity/930-content/about.html)). The hour ending at H (UTC column) is assigned to the hour starting at H − 1. It is then converted to local time: ERCOT CDT (UTC−5), PJM EDT (UTC−4). These offsets match EIA's own local-time column for every May 2024 row (768 of 768 per grid); since 30 Nov (evening) the build script checks this for every hour it uses and stops otherwise (S2 follow-up 1).
5. **Day types (local dates, May 2024):** weekday = 22 days (Mon–Fri except Memorial Day); non-weekday = 9 days (8 Saturdays and Sundays + Memorial Day, Mon 27 May).
6. **Profile value** = the mean of the hourly intensities over that day type's days (each day weighted equally).

## Data quality (May 2024 and 10–19 May, both grids)

- All 744 local May hours present for each grid; no duplicate hours; no missing intensity; no negative fuel values.
- Empty fuel cells are read as 0: ERCOT reports no petroleum column values and both grids no "unknown fuel" values in this period. An hour with **every** fuel cell empty stops the build (since 30 Nov evening, S2 follow-up 4); a partly empty hour is still read as 0 for the missing fuels (stated limit).
- No daylight-saving change in May.

## Sanity check (stop rule, v0.6 §5.4): passed

| Grid | May 2024 mean (kg CO2/MWh) | eGRID2022 rate | Allowed (±30%) | Result |
| --- | --- | --- | --- | --- |
| ERCOT | 316.2 | 349.8 (ERCT) | 244.9–454.7 | pass |
| PJM | 340.4 | 298.2–453.6 (RFCE–RFCW) | 208.7–589.7 | pass; also within ±30% of each subregion on its own (RFCE 208.7–387.7, RFCW 317.5–589.7) |

eGRID2022 values from the [eGRID2022 summary tables](https://www.epa.gov/system/files/documents/2024-01/egrid2022_summary_tables.pdf), table 1, converted from lb/MWh. eGRID covers all of 2022; a lower May value is plausible (spring wind and solar).

## Limits (stated, not fixed)

- These are national fuel factors applied to each grid's fuel mix, not EIA's BA-specific factors.
- Average, not marginal, intensity (v0.6 §2, V13).
- Generation-based (imports excluded).
- A typical May 2024 day is used, not the trace's own dates (BurstGPT).
- Electricity Maps (direct emissions, via Rajini Wijayawardana) becomes the main source if it arrives by 1 Dec; this table then becomes the cross-check.

## Verification

Verified with one caveat by a fresh verifier on 30 Nov (`meetings/s2-verification-2026-11-30.md`): every check except the rebuild from the raw EIA file passed. Follow-ups 1–4 were done on 30 Nov (evening) by David's AI; they change no output file and were tested on a synthetic EIA-format file. The script's own line in `SHA256SUMS` was updated for the edited script (the 30 Nov script is in git at `3cd675d`). **Still pending:** someone holding the raw file runs the build once and confirms `sha256sum -c SHA256SUMS` (www.eia.gov is blocked in the cloud sandbox), and David signs off. Original plan: A separate verifier (another person's AI) should re-run `build_carbon_profiles.py` on the same file, compare `SHA256SUMS`, and spot-check a few hours by hand against the EIA file.
