> **What this file is for:** Rajini Wijayawardana's feedback from the 20 Nov Zoom meeting (written up from Reina's notes, with what it means for #36, #40, #41 and new #42), followed by the question checklist used for the meeting: tick each question as it is covered and write her answer underneath, so the notes can go straight to the team for decisions #40 and #41. Background: `rajini-meeting-prep-2026-11-20.md` and the grid primer below.

# Meeting with Rajini: questions and notes

**Date / time:** 20 Nov 2026 (Zoom)  
**Present:**  

## What Rajini said (Reina's notes, 20 Nov, written up by Reina's AI)

Reina's raw notes, grouped. Interpretations marked *(reading)* are the AI's and should be checked with Reina.

1. **Test split is unfair: daytime vs night-time; weekdays.** *(reading)* Tuning on one day and testing on the next mixes different kinds of days. Our calendar (checked): chat tunes on Tue 14–Fri 17 and tests on Wed 15–Sat 18, so fold 4 tunes on a Friday and tests on a Saturday; coding fold 1 tunes on Sun 12 and tests on Mon 13. This may also explain the C3 pause (#36): test days harder than their tune days.
2. **Fix the metric name: "headroom".** Confirmed by the Zoom summary: in datacenters, headroom = maximum safe capacity − current active load. Our "headroom" (saved ÷ forecaster's own energy) does not match; rename it or drop it.
3. **Demand vs carbon intensity; carbon efficiency vs electricity efficiency.** Compare when demand is high with when the grid is dirty; the option that saves the most electricity may not save the most carbon.
4. **Carbon calculation** (her worked example): hourly power of the fleet (e.g. Chronos-2 at 100%: 100, 250, 115 MW → X; Chronos-2 at 99%: 99, 248, 110 MW → Y < X) × the grid's **average carbon intensity** that hour (e.g. 50, 200, 400 kg CO2/MWh) = kg CO2. Example numbers were illustrative, not ours.
5. **Carbon data:** Electricity Maps (`electricitymaps.com`) and CAISO's emissions page (`caiso.com/todays-outlook/emissions`). **Grids: ERCOT (Texas) and PJM (Mid-Atlantic).**
6. **Option B at several levels: 90%, 95%, 99%, 99.9%.** Reliability in the cloud is stated as an SLO (service level objective), e.g. a VM with 99.9% availability may be unavailable 0.1% of the time (Google Cloud SRE blog: `cloud.google.com/blog/products/devops-sre/sre-fundamentals-slis-slas-and-slos`). Express forecaster quality as **how many megawatts less** are needed for a given SLO.
7. **Option C (sharing servers): is it valuable?** Corrected after the Zoom summary: she pointed to the **Splitwise** paper, which addresses *splitting* resources rather than sharing servers; Reina is to re-read it and decide whether C is central to our claim. (The earlier line "some papers give evidence against" overstated what was said.)
8. **Azure 2023 trace notebook** (`github.com/Azure/AzurePublicDataset/blob/master/analysis/AzureLLMInferenceDataset2023.ipynb`): per-minute plots of coding (spiky) and conversation (smooth) over one hour. *(reading)* Shown as a reference for how the two services differ; whether she suggested using the 2023 trace is not noted.

## Zoom meeting summary (auto-generated summary pasted by Reina, 20 Nov; condensed)

- **Too complex.** Comparing A, B and C is likely too much; focus on **one, at most two metrics**.
- **Headroom** as we define it does not match the standard datacenter meaning (maximum safe capacity − current active load).
- **Energy vs carbon efficiency.** Saving electricity does not automatically save carbon; overlay the electricity (MW load) with **average carbon intensity** (kg CO2/MWh) over the 7-day trace, since both differ between weekdays and weekends. Accurate forecasting matters most when the grid's carbon intensity is high. Sources: Electricity Maps or grid dashboards (California, Texas, PJM).
- **Reliability as percentiles (SLOs).** 90%, 99%, 99.9% levels; 100% needs over-provisioning to cover forecast errors. The question becomes how many megawatts are saved by moving from 100% to 99%.
- **One model first.** Start with a single, simpler forecaster and test it before comparing with bigger ones (e.g. Chronos-2).
- **Splitting vs sharing.** The Splitwise paper addresses splitting rather than server sharing; re-read it.
- **Train–test split** may be biased by weekday/weekend request volumes.
- Unclear in the summary: "loss of access to a previous data source due to server issues" (which source, whose).
- Rajini is available by email or Zoom for follow-up questions.

### Next steps for Reina (from the summary)

- [ ] Re-evaluate the train–test split for weekday/weekend and day/night variation (#42).
- [ ] Rename or redefine "headroom" (standard meaning: maximum safe capacity − current active load).
- [ ] Focus on one or at most two metrics; electricity and carbon over the current headroom.
- [ ] Overlay demand with average carbon intensity (Electricity Maps; grid dashboards for California, Texas, PJM).
- [ ] Re-read the Splitwise paper on splitting vs sharing; decide whether option C is central.
- [ ] Draft research questions on: (a) how accurately demand can be forecast; (b) how much electricity is saved by the reliability percentile (e.g. 99% vs 100%); (c) the resulting carbon impact.
- [ ] Check whether published work already forecasts on the Azure 2024 trace, so our contribution is distinct.
- [ ] Reframe with the team over the weekend; email Rajini with follow-up questions.

## What this means for the open decisions (AI proposals, not decisions)

| Her point | Affects | Proposal for the next meeting |
| --- | --- | --- |
| 1. Test split | #36 (C3 pause), method | Re-check the split by day type and hour before any energy value is viewed; options: compare like days only, or tune on the same weekday type |
| 2. "Headroom" | Wording | Rename everywhere (e.g. "payback ratio"); no method change |
| 3–5. Carbon | #41 (leans to **Q1**: hourly carbon with average intensity), #40 | Hourly fleet power × hourly average carbon intensity for ERCOT and PJM; data source Electricity Maps vs EIA-930 to be settled (Electricity Maps' historical access for May 2024 not yet checked) |
| 6. B levels | Option B, simplification | B at 90/95/99/99.9%, as the core of the study (MW saved per reliability level); may replace other variations |
| Zoom: one model first, 1–2 metrics | #39, #40, #41 | One simpler forecaster first; metrics electricity and carbon; the 2 × 2 × 2 table (#39) may no longer be needed |
| 7. Option C | Scope, #40 | Re-read Splitwise; decide whether to drop C |
| 8. 2023 notebook | Background | Clarify with her |

## 0. Her feedback first (let her lead)

- [ ] What feedback does she have from the check-in?
  - Notes:

## 1. Framing (#40, #41)

- [ ] Does "sustainability through the power grid" sound like the right direction for our project?
  - Notes:
- [ ] Q1 (carbon per hour) or Q3 (carbon plus load avoided at grid peak hours)? Which is more meaningful for idle AI servers?
  - Notes:
- [ ] For saved electricity, should we use **average** or **marginal** emissions?
  - Notes:
- [ ] **Location-based** (grid mix) or **market-based** (companies' renewable contracts) carbon accounting? Do we need to mention the second?
  - Notes:

## 2. Data

- [ ] Is EIA-930 hourly generation by fuel a good basis for hourly carbon intensity? Would she use something else (e.g. Electricity Maps, WattTime, EPA eGRID)?
  - Notes:
- [ ] Which emission factors per fuel (eGRID, EIA, IPCC life-cycle)?
  - Notes:
- [ ] Is ignoring imports between grids (generation-based intensity) acceptable for a course project?
  - Notes:
- [ ] The Azure region is unknown. Is comparing a few contrasting grids sound? Which grids would she pick?
  - Notes:
- [ ] For Q3: how to define the grid's "peak hours" (top hours of grid demand, or a fixed window)?
  - Notes:

## 3. Scale and simplification

- [ ] Our fleet is tiny (chat needs about 4–8 servers). Should results be scaled up to a realistic datacenter size to talk about grid impact?
  - Notes:
- [ ] Which of our parameters would she drop (capacity grid, start-up times, "AI more efficient" scaling, extra checks)?
  - Notes:
- [ ] Is anything missing that a grid researcher would expect (PUE, cooling, water)?
  - Notes:

## 4. Her work and next steps

- [ ] Does her work (AI-datacenter demand vs grid capacity; datacenters with variable capacity) suggest a framing, e.g. idle servers as flexible load?
  - Notes:
- [ ] Is our plan feasible by 3 Dec (talk) and 10 Dec (report)? What would she cut first?
  - Notes:
- [ ] Can we follow up by email or meet again before the final talk?
  - Notes:

## Action items

| What | Who | By |
| --- | --- | --- |
| | | |

## Afterwards

- [ ] Copy decisions-relevant points into `checkin-feedback-2026-11-19.md` (options for #40 and #41).
- [ ] Thank-you email.
