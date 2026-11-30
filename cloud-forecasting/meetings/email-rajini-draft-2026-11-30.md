> **What this file is for:** sprint task S1, the draft email to Rajini Wijayawardana: a short F1 summary, the outcome of the team's 30 Nov approval (D91), and a request for Electricity Maps hourly carbon intensity for ERCOT and PJM, May 2024 (protocol v0.6 §5.4). Drafted 30 Nov (evening) by David's AI because the sprint list was handed to it. **Not sent:** Reina reads it before Steven sends it. v0.6 §5.4 makes Electricity Maps the main source only if it arrives by 1 Dec; later data can only be a cross-check. The EIA-930 fallback (S2) is ready either way.

# Draft email to Rajini (S1)

**To:** Rajini Wijayawardana  
**From:** Steven, for the team (Reina, David, Steven)  
**Subject:** Thank you, and our new question after your feedback: the carbon price of reliability

---

Dear Rajini,

Thank you again for meeting us on 20 November. Your feedback changed our project, and we would like to tell you how.

**What we changed.** We dropped the comparison of three energy-saving options and the "headroom" metric. We now ask one question:

> How much electricity and grid carbon does each extra level of reliability cost an AI chatbot service, and how does that cost change with the grid and the hour of day?

We followed your suggestions:
- Reliability is an SLO percentile: 90, 95, 99, 99.9 and 100% of minutes with enough servers.
- We use one simple forecaster (LightGBM), with copy-yesterday as a reference.
- Electricity is turned into carbon with each hour's **average** carbon intensity.
- The two grids are ERCOT and PJM.
- The test split now only compares a test day with a tuning day of the same type and shape, which addresses the weekday/weekend concern you raised.

The team approved this design on 30 November, before anyone looked at an energy or carbon result. The demand is the Azure LLM inference trace 2024 (one week of chat). BurstGPT (four months) is a possible second dataset for the high-reliability end.

**One request.** Could your group share Electricity Maps hourly carbon intensity for **ERCOT and PJM for May 2024** (direct emissions, hourly; CSV is ideal)? If it reaches us by **Tuesday 1 December**, it becomes our main source. Anything up to Wednesday 2 December midday can still serve as a cross-check of our current fallback: EIA-930 hourly generation by fuel × EIA's 2023 emission factors. If it is easier, the 10–19 May 2024 hours alone would already help. We present on **Thursday 3 December**. If this is too short notice, no problem at all: we will name the cross-check as a next step.

If you have a moment, we would also be glad to hear whether this framing matches what you meant about SLO percentiles and average intensity.

Thank you very much,  
Steven (with Reina and David)

---

**Checks before sending (Reina):**
- [ ] The dates are still right. v0.6 §5.4: main source only if it arrives by 1 Dec; up to Wed 12:00 it is a cross-check (sprint S3). Send today (30 Nov) for the 1 Dec date to be realistic.
- [ ] Whether to mention BurstGPT, which depends on the D2 decision.
- [ ] Steven's name and signature.
