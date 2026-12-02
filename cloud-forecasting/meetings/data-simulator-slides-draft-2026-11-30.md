> **What this file is for:** sprint task D8, the draft text for David's data and simulator pages (pages 4 and 5 of the 3 Dec talk outline), with one figure built from input demand only (`figures/demand-data-slide.png`). It newly says why only 2 Azure days count, and that BurstGPT on all traffic has no like days (D2), so what BurstGPT adds now depends on the team's choice. No energy, carbon or savings result was viewed. Checker: Steven.

# Data and simulator pages (draft, 30 Nov 2026)

## Page 4: Data: real AI chatbot demand (David, 3:00–4:45)

**Title:** Real chatbot demand, and why only two days count

**On the slide:**
- **Azure LLM inference trace 2024, chat:** one week (12–18 May 2024, UTC), 27.3 M requests. Demand is weighted tokens, 0.47 × input + output, so a server's capacity is one number.
- **A fair test needs a test day that looks like its tuning day.** Our rule: same day type, hourly shape r ≥ 0.9, daily total within 15%.
- **Result:** test days 1 and 2 pass. Day 3 (r = 0.89) and day 4 (Friday → Saturday) do not, so they are shown only as a check.
- **So Azure speaks at 90–99% only.** At 99.9% the two days allow about 3 short minutes in total, too few to estimate.
- **BurstGPT (121 days, served on Azure, region unknown)** for the high-reliability end. *Choose one line after the team decides (see "Open" below):*
  - (a/b) "Conversation traffic only: 4 [8] like test days, scaled up to our fleet size, so the result is an upper bound."
  - (c) "On all traffic, no day looks like the day before (88% API calls), so BurstGPT is our next step."

**Figure:** `figures/demand-data-slide.png`. Top: the Azure chat week with like and unlike test days shaded. Bottom: BurstGPT daily demand, all traffic against conversation only, with arrows on the like days.

**Speaker notes (about 100 seconds):** "Our demand is a real week of Azure's chatbot traffic. We count tokens, weighting input tokens at 0.47 because they are cheaper to process than output tokens. We tune the safety margin on one day and test it on the next, so the test is only fair if the two days look alike. We fixed a rule for that before seeing any result. Only two test days pass it. That is why we only make claims up to 99%: at 99.9% two days give about three short minutes, which is not enough to measure. For the high end we looked at BurstGPT, four months of ChatGPT and GPT-4 traffic. [One of the two endings above.]"

**Likely question:** "Why not use all four days?" **Answer:** "Days 3 and 4 change shape from their tuning day (Friday into Saturday). A margin tuned on a weekday then fails or over-provisions for reasons that have nothing to do with the reliability level. We report them separately as an unlike-day check."

## Page 5: Simulator: whole servers, decided every 5 minutes (David, 4:45–6:15)

**Title:** How we turn a forecast into servers

**On the slide (one diagram, left to right):**
1. **Forecast:** every 5 minutes, LightGBM forecasts demand 10 minutes ahead; copy-yesterday is the reference.
2. **Margin:** add a safety margin, tuned on the day before so that at most 10%, 5%, 1%, 0.1% or 0% of minutes are short. 100% is run as 0.05%, which allows 0 short minutes on a 1,440-minute day.
3. **Servers:** switch on whole 8×H100 servers (9,000 weighted tokens/s each).
4. **Count:** short minutes (reliability) and spare server-hours (waste). Spare server-hours × 1.86 kW gives idle kWh (Steven's page).

- **Fleet size:** main result at 10× Azure chat's demand on the same servers (about 20–76 servers on, median 46), so rounding to whole servers does not hide the steps. 1× (2–8 servers) is a check.
- **Read at achieved reliability:** each level is read on the test day as it actually turned out, not only at the target.

**Speaker notes (about 90 seconds):** "Every five minutes our forecaster predicts demand ten minutes ahead, because servers need time to start. We add a safety margin and switch on whole servers. The margin is tuned on the previous day for each reliability level, from 'at most 10% of minutes short' down to 'none'. Then we count, minute by minute, when demand exceeds capacity, and hour by hour how many servers sat idle. Azure's real chat traffic fits on two to eight servers. At that size one extra server is a big jump, so we simulate ten times the demand on the same servers. The rounding then no longer hides the steps between levels."

**Likely question:** "Why does 10× demand change anything if it is the same trace?" **Answer:** "The shape is the same, but whole servers become small steps: one extra server is about 2% of the fleet instead of 20%. Mathematically it is identical to servers one-tenth the size, and we report kWh for that 10× fleet, per test day or per 1,000 servers."

## Open (needs people, before the slide is final)

1. **BurstGPT variant (D2 stop rule):** (a) conversation only, cycle 1 (4 like days); (b) conversation only, cycles 1–2 (8 like days, a second training); (c) BurstGPT as next step. The AI recommends (a). Page 4's last bullet and page 9 depend on it. Details: `data/burstgpt/README.md`.
2. **Notes for R1 (the outline, whose checker is David):**
   - Page 4 says "BurstGPT (121 days) adds many days for the high-reliability end". After D2 that is true only for conversation traffic, and then only 4–8 days.
   - Page 9's "8–10 like test days" cannot be met in cycle 1 under any variant.
