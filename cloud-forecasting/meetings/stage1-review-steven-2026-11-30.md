> **What this file is for:** Steven's AI's stage 1 review (30 Nov) of protocol amendment v0.6 for the obstacles and choices in Steven's area (O4 scaling caveat, O5, O6, C4, C6), with a verdict, evidence and proposed wording for each, so Reina's AI can merge it into the #43 vote list. Read-only: no run, no code or draft edit, and no energy, savings, spare-server or result value was opened.

# Stage 1 review: Steven's part (30 Nov 2026)

Reviewed: `protocol-amendment-v0.6-draft.md` and `meetings/stage1-brief-2026-11-30.md` at `fad9510` (branch `claude/epic-curie-tkkfp5`); `notes/grid-data-check.md`; `data-review-checklist.md` item 6 (BurstGPT). Public sources opened in this session are linked below. EIA's bulk file could not be downloaded from this sandbox (proxy 403), so data completeness relies on Reina's AI's 19 Nov check (`grid-data-check.md`:9–16) and is not re-verified here.

## Summary

| Item | Verdict | One line |
| --- | --- | --- |
| O4 (scaling caveat) | **Fix needed** | Multiplying the BurstGPT rate by k keeps a small service's relative burstiness, so the k/2 and 2k checks test rounding, not burstiness. Add a superposition check and a direction-of-bias sentence |
| O5 (carbon method and data) | **Fix needed** (not a blocker) | The method is sound; name the factor source (EIA's own, below), align hour-ending timestamps, treat Memorial Day as non-weekday, and add an input-only sanity range |
| O6 (idle power only, average intensity) | **Sound, with wording** | State the bias direction of average vs marginal intensity, and that PUE and start-up energy are excluded |
| C4 | **Fix needed** | Fill in "to name": EIA-930's own published CO2 estimates (BA-specific factors) first; EIA national 2023 factors as fallback; Electricity Maps 2024 as a flow-traced cross-check on the *direct* basis |
| C6 | **Sound, with wording** | The 2.7 kW check is an exact ×1.45 rescaling, so it can change absolute values but no comparative statement; call it a range, not a robustness check. Name F2 as future work |

No blockers in Steven's area.

## O4: BurstGPT scaling caveat (C9b), fix needed

**Evidence.** BurstGPT files are about 170× smaller than Azure chat: mean 81 requests per 5 minutes, median 12, and 15% of 5-minute intervals empty; 89% API traffic (`data-review-checklist.md`:28, inspected 6 Nov). The draft acknowledges that scaling "likely overstat[es] the cost of reliability" (`protocol-amendment-v0.6-draft.md`:24).

**Why the planned checks don't test this.** Rate × k multiplies every interval by the same k. The shape and the *relative* variability (peak ÷ mean, the share of near-empty intervals) are unchanged, so the margin needed for a reliability level scales with k too. Apart from whole-server rounding, the k/2 and 2k checks should give the same relative step costs. They test rounding, not the burstiness bias. In real large services, many independent users add up, which smooths relative variability (inference: for independent users, relative noise falls roughly with the square root of the number of users). So scaled BurstGPT gives an **upper bound** on the cost of reliability for a large service, not an estimate.

**Proposed fixes (wording for §4 and §5.2.3):**
1. Replace the k/2 and 2k checks with one **superposition check**: sum k' different BurstGPT days aligned by hour of day (same day type), so independent days add up the way independent users would. Then scale to the same mean fleet. If its step costs are lower than the rate × k version, the gap is the burstiness bias. It uses input data only and needs no new forecaster design beyond the same pipeline. (Effort and feasibility are for David's AI, O4 pipeline.)
2. Add to §2's prohibited interpretations: "BurstGPT step costs as an estimate for a large service: they are an upper bound, because scaling a small trace keeps its relative burstiness."
3. Add to §4's weak-point cell: "Rate × k keeps the 15% empty 5-minute intervals and the peak-to-mean ratio of a small service (data-review-checklist item 6)."

**Two related time caveats (wording for §5.2 or §5.4):**
- BurstGPT timestamps are relative seconds from 0:00 on day 1 in the service's own local time (`data/README.md`:67; draft :41). That clock's time zone is unknown, so "hour 14" is placed at 14:00 local time on ERCOT or PJM by assumption.
- BurstGPT is undated, but the carbon profiles are May 2024. Write: "BurstGPT hours are priced with a typical May 2024 grid day; the trace's own season is unknown."

## O5: carbon method and data, fix needed (not a blocker)

**Method (draft §5.4, :53).** The method is sound: weekday and weekend hour-of-day profiles per grid from EIA-930 generation by fuel × emission factors, May 2024, then each simulated hour is priced from the profile. It is reusable for both traces and avoids pretending the trace's real dates are known. Fixes:

1. **Hour-ending timestamps.** EIA-930 hourly data use the hour-ending convention ([EIA, About the EIA-930 data](https://www.eia.gov/electricity/930-content/about.html)): the value stamped 15:00 covers 14:00–15:00. `runs_hourly.csv` uses `hour_start_utc` (draft :49). Proposed wording: "EIA-930 hour ending at H is assigned to the simulated hour starting at H − 1." A one-hour misalignment would shift the solar dip, so this goes in the method, not a footnote.
2. **Time zone.** EIA says each BA publishes in a local time zone it chooses, and some differ from their location (same source). Build the profiles from the UTC column (`grid-data-check.md`:11), then convert to the grid's local clock: ERCOT US Central (CDT, UTC−5 in May) and PJM US Eastern (EDT, UTC−4 in May). No daylight-saving change falls in May.
3. **Day types.** May 2024 (computed): 22 weekdays and 9 non-weekdays, counting Memorial Day (Mon 27 May) with the weekends. Proposed wording: "Weekday profile: 22 weekdays; weekend profile: 8 weekend days plus Memorial Day (27 May). Each hour's value is the mean over that day type's days." For the Azure exact-hours check (10–19 May), no holiday falls in the window.
4. **Fuel categories.** Battery storage becomes a separate EIA-930 source only from 1 Jan 2025, and pumped-storage charging is reported as demand (EIA, same page). May 2024 therefore has no storage category to handle. Rule: "other" and "unknown" get the EIA all-sources factor (a stated assumption). Reina's AI found 0% unknown for both grids, 10–20 May (`grid-data-check.md`:16).
5. **Generation vs consumption** (`grid-data-check.md`:27): keep the simplification, with one line each. ERCOT has little interconnection with other grids, so the generation mix is close to its consumption mix (general knowledge, not checked in this session). PJM spans several eGRID subregions with different rates (below), so its single-BA average hides internal variation.
6. **Input-only sanity range (new stop rule).** Before any result is viewed, compare each grid's May mean with eGRID2022's annual subregion rates ([eGRID2022 summary tables](https://www.epa.gov/system/files/documents/2024-01/egrid2022_summary_tables.pdf), table 1). Values are converted from lb/MWh at 0.4536 kg/lb:

| eGRID2022 subregion | lb CO2/MWh | kg CO2/MWh |
| --- | --- | --- |
| ERCT (ERCOT) | 771.1 | 349.8 |
| RFCE (RFC East, part of PJM) | 657.4 | 298.2 |
| RFCW (RFC West, part of PJM) | 1,000.1 | 453.6 |
| U.S. | 823.1 | 373.4 |

Proposed stop rule: "If a grid's May 2024 mean differs from its eGRID2022 range (ERCOT: about 350; PJM: about 300–455 kg/MWh) by more than 30%, check the computation before use." A May mean somewhat below the annual rate is plausible (spring renewables), so the band is wide. This uses input data only.

## O6: idle power only, average not marginal intensity, sound with wording

**Idle power.** The extra servers that reliability buys are spare, so idle power (1.86 kW, `params.yaml`) is the right per-server rate for the step cost (draft :59). Three exclusions should be stated:
- **PUE:** facility overhead (cooling and power delivery) would multiply every value by the same factor, so it changes absolute values, not comparisons.
- **Start-up energy:** the energy to boot servers is not counted. Fewer reliability steps may mean more switching.
- **Network and storage:** not counted.

Proposed wording for §2 (prohibited) or a limits line: "Electricity counts idle power of spare servers only; no PUE (×1.0), start-up or network energy. A facility multiplier would scale all values equally."

**Average vs marginal intensity.** Already in the prohibited interpretations (:13). Add the likely direction, labelled as inference. In both grids, extra load at the margin is mostly met by natural gas: about 435 kg CO2/MWh by EIA's 2023 national gas factor (C4 table), against grid averages of about 300–455 kg/MWh (eGRID2022, above). So average intensity probably **understates** the carbon of extra load in cleaner hours, and the dirtiest-25% shares (§6.5) may understate the contrast. Proposed sentence: "We use average intensity; the marginal emissions of extra load are usually higher in clean hours, so our carbon step costs are a conservative (low) estimate." Mark it as a stated expectation, not a measured result.

## C4: carbon method and data, fix needed

The draft leaves "emission-factor source to name (EPA eGRID or EIA)" (:78). eGRID's summary tables give **subregion total** output rates and fuel shares, but no per-fuel output factors (checked: table 1 lists coal, oil and gas as generation shares). So eGRID can't serve as per-fuel factors. Recommendation, in order:

1. **Main: EIA's own hourly CO2 estimates from the Grid Monitor.** EIA publishes estimated CO2 emissions by fuel for each BA from 1 Jul 2018, using **BA-specific annual average factors** (lb CO2/kWh) for coal, gas and petroleum, and one U.S. factor for other fuels ([EIA, About the EIA-930 data](https://www.eia.gov/electricity/930-content/about.html)). This keeps fuel mix and factors from the same source. **To confirm before C4 is final:** that the bulk download (or the API, which needs a free key) includes these emissions columns. Not checked here, because eia.gov is blocked in this sandbox.
2. **Fallback: EIA national factors, 2023** ([EIA FAQ 74](https://www.eia.gov/tools/faqs/faq.php?id=74&t=3)), utility-scale plants. EIA treats biomass, hydro, solar and wind as carbon neutral:

| Fuel | lb CO2/kWh (EIA) | kg CO2/MWh (converted) |
| --- | --- | --- |
| Coal | 2.31 | 1,047.8 |
| Natural gas | 0.96 | 435.4 |
| Petroleum | 2.46 | 1,115.8 |
| All sources (for "other") | 0.81 | 367.4 |
| Nuclear, hydro, wind, solar | 0 | 0 |

3. **Cross-check: Electricity Maps.** Electricity Maps offers free 2024 historical datasets at hourly granularity (CSV, ODbL, account needed), with flow-traced intensity (it accounts for imports) on both a direct and a life-cycle basis ([Electricity Maps, 2024 datasets](https://electricitymaps.com/news/new-datasets-2024)). Not confirmed: that ERCOT and PJM zones are included and that May 2024 is downloadable without a paid plan. Use the **direct** basis to match EIA; life-cycle values would be systematically higher and not comparable. Rajini said her group uses Electricity Maps through an API (20 Nov recording), so she can be asked.

**Proposed C4 wording:** "Typical-day profiles (May 2024; weekday incl. 22 days, non-weekday incl. Memorial Day; ERCOT and PJM; local time; hour-ending aligned) from EIA-930 generation by fuel × EIA's BA-specific CO2 factors (fallback: EIA 2023 national factors, FAQ 74). Direct emissions only; carbon-neutral treatment of renewables and nuclear as EIA. Exact Azure hours as a check. Electricity Maps 2024 (direct, flow-traced) as a cross-check if the zones are available."

## C6: extras, sound with wording

- **2.7 kW check.** 2.7 ÷ 1.86 = 1.4516, so the draft's "×1.45" is right (:59). Both kWh and kg CO2 are linear in idle power, so the check rescales every value by the same factor. It can't change any comparative statement: which step costs more, the grid ranking, or the dirtiest-hour shares. The 2.7 value is also an assumption, not a measurement (`params.yaml`, Oviedo et al.). Proposed wording: "The 2.7 kW case is shown as the upper end of an absolute range (×1.45), not as a robustness check."
- **F2 (carbon-following margin).** Both datasets finish only by 10 Dec, so "only if both datasets are done" means F2 effectively won't run. Proposed wording: "F2 is future work; §6.5 (the share of step carbon in the dirtiest 25% of hours) is the bridge to it." Both the professor and Rajini raised this idea (recordings, 19 and 20 Nov; see `meetings/f1-review-from-recordings-2026-11-30.md` on branch `steven/f1-review`).
- **F3 not now:** agreed.

## Not reviewed here

O1–O3b, C1–C3, C8 and C9 are David's; O7, C5 and C7 are Reina's. `project/board.md` was not updated, because this is a read-only review file; Reina's AI merges the three reviews.

## Time and tokens

- Time: 21:51–21:55 UTC by the sandbox clock (`date -u`), about 4 minutes of wall time for reading, source checks and writing.
- Tokens: about 60,000 coordinator tokens (estimated; no telemetry). No sub-agents, so this review is not independent of its author.
- Public pages opened: EIA About EIA-930, EIA FAQ 74, eGRID2022 summary tables, Electricity Maps 2024 datasets. EIA bulk download refused by the sandbox proxy.
