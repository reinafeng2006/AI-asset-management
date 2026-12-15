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
4. **Time:** EIA timestamps are hour-ending ([About the EIA-930 data](https://www.eia.gov/electricity/930-content/about.html)). The hour ending at H (UTC column) is assigned to the hour starting at H − 1. It is then converted to local time: ERCOT CDT (UTC−5), PJM EDT (UTC−4). The script checks these offsets against EIA's own local-time column for every hour it uses (1,488 hours, all agree) and stops on any disagreement.
5. **Day types (local dates, May 2024):** weekday = 22 days (Mon–Fri except Memorial Day); non-weekday = 9 days (8 Saturdays and Sundays + Memorial Day, Mon 27 May).
6. **Profile value** = the mean of the hourly intensities over that day type's days (each day weighted equally).

## Data quality (May 2024 and 10–19 May, both grids)

- All 744 local May hours present for each grid; no duplicate hours; no missing intensity; no negative fuel values. The script stops if an hour has every fuel cell empty (it would otherwise read as zero generation), and runs the eGRID stop rule before writing any output.
- Empty fuel cells are read as 0: ERCOT reports no petroleum column values and both grids no "unknown fuel" values in this period.
- No daylight-saving change in May.

## Sanity check (stop rule, v0.6 §5.4): passed

| Grid | May 2024 mean (kg CO2/MWh) | eGRID2022 rate | Allowed (±30%) | Result |
| --- | --- | --- | --- | --- |
| ERCOT | 316.2 | 349.8 (ERCT) | 244.9–454.7 | pass |
| PJM | 340.4 | 298.2–453.6 (RFCE–RFCW) | 208.7–589.7 | pass |

eGRID2022 values from the [eGRID2022 summary tables](https://www.epa.gov/system/files/documents/2024-01/egrid2022_summary_tables.pdf), table 1, converted from lb/MWh. eGRID covers all of 2022; a lower May value is plausible (spring wind and solar). PJM spans several eGRID subregions, so the table uses the RFCE–RFCW range; PJM's May mean also passes against each subregion on its own (+14.2% vs RFCE 298.2, −25.0% vs RFCW 453.6), and ERCOT is −9.6% vs ERCT.

## Limits (stated, not fixed)

- These are national fuel factors applied to each grid's fuel mix, not EIA's BA-specific factors.
- Average, not marginal, intensity (v0.6 §2, V13).
- Generation-based (imports excluded).
- A typical May 2024 day is used, not the trace's own dates (BurstGPT).
- **Electricity Maps cross-check done (S3, 1 Dec):** `em_crosscheck/README.md`. Electricity Maps direct is about 6% lower on both grids, with the same dirtiest hours on ERCOT and 5 of 6 on PJM; PJM has an unresolved 1-hour timestamp offset. The data arrived on 1 Dec through Steven's academic licence, so v0.6 §5.4's "Electricity Maps if it arrives by 1 Dec" needed a team decision: **#48 closed 2 Dec (D98, D99): these EIA profiles are the main source, and Electricity Maps is the cross-check.**

## Verification

Verified with one caveat by a fresh verifier, 30 Nov (`meetings/s2-verification-2026-11-30.md`): the recompute from the raw EIA file could not be run in its sandbox. **Raw-file rebuild done 30 Nov by Steven's AI** with the file Steven downloaded (sha256 `26768c49…`, matches): all five data outputs byte-identical to the verified versions (`sha256sum -c SHA256SUMS`). The verifier's follow-ups 1–4 and 6 were then applied (offset check, stop before writing, empty-hour stop, PJM subregion note, slide label); the data outputs did not change, only the script's checksum. **Signed off by David on 2 Dec** (sprint S2; `project/board.md` line 104). Files re-hashed unchanged on 11 Dec (`meetings/signoff-prep-david-2026-12-11.md`).
