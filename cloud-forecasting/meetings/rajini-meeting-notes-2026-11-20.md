> **What this file is for:** Rajini Wijayawardana's feedback from the 20 Nov Zoom meeting (written up from Reina's notes, with what it means for #36, #40, #41 and new #42), followed by the question checklist used for the meeting: tick each question as it is covered and write her answer underneath, so the notes can go straight to the team for decisions #40 and #41. Background: `rajini-meeting-prep-2026-11-20.md` and the grid primer below.

# Meeting with Rajini: questions and notes

**Date / time:** 20 Nov 2026 (Zoom)  
**Present:**  

## What Rajini said (Reina's notes, 20 Nov, written up by Reina's AI)

Reina's raw notes, grouped. Interpretations marked *(reading)* are the AI's and should be checked with Reina.

1. **Test split is unfair: daytime vs night-time; weekdays.** *(reading)* Tuning on one day and testing on the next mixes different kinds of days. Our calendar (checked): chat tunes on Tue 14–Fri 17 and tests on Wed 15–Sat 18, so fold 4 tunes on a Friday and tests on a Saturday; coding fold 1 tunes on Sun 12 and tests on Mon 13. This may also explain the C3 pause (#36): test days harder than their tune days.
2. **Fix the metric name: "headroom".** *(reading)* In datacenters, "headroom" usually means spare capacity, so our "headroom" (saved ÷ forecaster's own energy) will confuse people; rename it (e.g. "payback ratio").
3. **Demand vs carbon intensity; carbon efficiency vs electricity efficiency.** Compare when demand is high with when the grid is dirty; the option that saves the most electricity may not save the most carbon.
4. **Carbon calculation** (her worked example): hourly power of the fleet (e.g. Chronos-2 at 100%: 100, 250, 115 MW → X; Chronos-2 at 99%: 99, 248, 110 MW → Y < X) × the grid's **average carbon intensity** that hour (e.g. 50, 200, 400 kg CO2/MWh) = kg CO2. Example numbers were illustrative, not ours.
5. **Carbon data:** Electricity Maps (`electricitymaps.com`) and CAISO's emissions page (`caiso.com/todays-outlook/emissions`). **Grids: ERCOT (Texas) and PJM (Mid-Atlantic).**
6. **Option B at several levels: 90%, 95%, 99%, 99.9%.** Reliability in the cloud is stated as an SLO (service level objective), e.g. a VM with 99.9% availability may be unavailable 0.1% of the time (Google Cloud SRE blog: `cloud.google.com/blog/products/devops-sre/sre-fundamentals-slis-slas-and-slos`). Express forecaster quality as **how many megawatts less** are needed for a given SLO.
7. **Option C (sharing servers): is it valuable?** Some papers give evidence against this method; it could be cut. (Which papers: not noted; ask her.)
8. **Azure 2023 trace notebook** (`github.com/Azure/AzurePublicDataset/blob/master/analysis/AzureLLMInferenceDataset2023.ipynb`): per-minute plots of coding (spiky) and conversation (smooth) over one hour. *(reading)* Shown as a reference for how the two services differ; whether she suggested using the 2023 trace is not noted.

## What this means for the open decisions (AI proposals, not decisions)

| Her point | Affects | Proposal for the next meeting |
| --- | --- | --- |
| 1. Test split | #36 (C3 pause), method | Re-check the split by day type and hour before any energy value is viewed; options: compare like days only, or tune on the same weekday type |
| 2. "Headroom" | Wording | Rename everywhere (e.g. "payback ratio"); no method change |
| 3–5. Carbon | #41 (leans to **Q1**: hourly carbon with average intensity), #40 | Hourly fleet power × hourly average carbon intensity for ERCOT and PJM; data source Electricity Maps vs EIA-930 to be settled (Electricity Maps' historical access for May 2024 not yet checked) |
| 6. B levels | Option B, simplification | B at 90/95/99/99.9%; may replace other variations |
| 7. Cut C | Scope, #40 | Ask her for the papers; decide whether to drop C |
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
