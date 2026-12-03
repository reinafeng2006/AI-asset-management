> **What this file is for:** Steven's task S4 (sprint 30 Nov): draft text for the carbon and grid slides of the 3 Dec talk (how electricity becomes carbon; ERCOT vs PJM; the dirtiest-hours share; limits), with one figure built from grid input data only (`figures/carbon-profiles-may2024.png`). Result numbers are left as `[after first look]` placeholders until the Tue 1 Dec 20:00 first look (D92). Checker: Reina.

# Carbon and grid slides (draft for 3 Dec)

## Slide A: From spare servers to grid carbon

**Title:** Electricity becomes carbon hour by hour

- Each simulated hour: spare server-hours × 1.86 kW = idle kWh
- × that hour's grid carbon intensity (kg CO₂ per MWh) = kg CO₂
- Two US grids: **ERCOT** (Texas) and **PJM** (Mid-Atlantic), as "what if this service ran there"
- Intensity: average, direct emissions; May 2024 weekday and weekend profiles

**Formula on the slide:** kg CO₂ = idle kWh ÷ 1000 × intensity (kg CO₂/MWh)

**Speaker note (about 30 s):** "Chien told us energy is not the same as sustainability impact, so we turn every hour's idle electricity into carbon using that hour's grid. We don't know where Azure's servers are, so we ask: what if they ran on Texas's grid, or on PJM's? The intensity comes from EIA's hourly generation mix and EIA's emission factors for each fuel."

## Slide B: The two grids are dirty at different hours

**Figure:** `figures/carbon-profiles-may2024.png` (input data only; allowed before the first look)

- **ERCOT** is cleanest from 9:00 to 14:00 (midday solar, about 270 kg/MWh on weekdays) and dirtiest 19:00–22:00 (about 365), roughly 1.35× apart.
- **PJM** is flatter (about 330–370 on weekdays, 1.11× apart), dirtiest 17:00–22:00.
- Monthly means: ERCOT 316, PJM 340 kg CO₂/MWh. Both are within 30% of EPA's eGRID2022 values (ERCOT 350; PJM's subregions 298–454).
- **Cross-checked against Electricity Maps (direct):** about 6% lower on both grids, same dirtiest hours on ERCOT, 5 of 6 on PJM (`data/carbon/em_crosscheck/`). Slide footnote: "Data: EIA-930; cross-check: Electricity Maps (2026), 2024 hourly carbon intensity, version 9 Feb 2026."

**Speaker note (about 30 s):** "The two grids differ less in their average than in their timing. Texas gets much cleaner at midday because of solar, then dirtier after sunset. PJM barely changes during the day. So the same extra servers cost more carbon in the evening in Texas, and about the same at any hour in PJM."

## Slide C: When does reliability cost the most carbon?

- **Which runs (updated 2 Dec, D96–D99):** the main runs use the margin that follows the day (a share of the forecast, D96), LightGBM main, with copy-yesterday and Chronos-2 as checks (D97). The old single-margin runs are a check. Carbon source: EIA-930 (main; #48 closed), Electricity Maps cross-check. Read figures from `results/f1_shaped/`, not `results/f1/` (that folder holds the single-margin check).
- Share of each reliability step's extra carbon that falls in the grid's dirtiest 25% of hours: **[after first look]**
- ERCOT vs PJM for the same electricity: **[after first look]**
- The bridge to future work: a margin that follows the grid's carbon (F2)

**Speaker note:** written after the first look. Say only what the robustness rule allows (both like test days).

## Slide D (or bullets on C): Limits

- **Margin form:** Azure's buffer is a share of the forecast (D96); BurstGPT's follows an hour-of-day error shape, so their costs aren't compared head to head (D98).
- **Average, not marginal, intensity.** *Inference, not measured:* extra load is usually met by gas, so we likely **understate** carbon in clean hours (v0.6 §2, V13).
- **Idle power only:** no cooling overhead (PUE ×1.0), start-up, network or storage energy. 2.7 kW is shown as an upper range (×1.45).
- **Grid placement is hypothetical:** the trace's region is unknown. The intensity is generation-based (imports excluded), uses national fuel factors, and is a typical May day. An independent source (Electricity Maps) is about 6% lower; the comparisons don't change.
- **No embodied carbon:** we look at electricity only, as Chien asked.

## Numbers used here (all grid input data)

| Number | Source |
| --- | --- |
| ERCOT 270 / 365 weekday min/max, 316 mean; PJM 330 / 368, 340 mean (kg CO₂/MWh) | `data/carbon/profiles.csv`, `egrid_sanity_check.csv` (EIA-930 × EIA FAQ 74) |
| eGRID2022: ERCT 349.8; RFCE 298.2; RFCW 453.6 | eGRID2022 summary tables, table 1 |
| Cleanest and dirtiest hours | Top and bottom 6 hours per profile in `profiles.csv` |

## Page 6 script (talk outline page 6, 6:15–7:45, 1:30 at 140 words per minute; 205 words)

*(After David's simulator page.)*

"Thanks, David. Professor Chien told us that energy is not the same as sustainability impact. So my part turns the simulator's idle electricity into grid carbon.

Every hour of the test day, the simulator tells us how many server-hours were spare. Each spare server draws about 1.86 kilowatts doing nothing, so spare server-hours times 1.86 gives idle kilowatt-hours. Then we multiply by that hour's carbon intensity, the kilograms of CO₂ per megawatt-hour on the grid, to get kilograms of CO₂.

We don't know where Azure's servers are, so we ask: what if this service ran on Texas's grid, ERCOT, or on PJM, the Mid-Atlantic grid? For each grid we built a typical May 2024 day from EIA's hourly generation mix and EIA's emission factors per fuel, one profile for weekdays and one for weekends, in local time.

The two grids have similar averages, about 316 and 340 kilograms per megawatt-hour, which match EPA's yearly figures within our 30% check. Their timing is very different. Texas gets much cleaner at midday thanks to solar and dirtier after sunset. PJM is nearly flat. So the same extra server can cost different carbon depending on the hour. Reina will now show what reliability costs."
