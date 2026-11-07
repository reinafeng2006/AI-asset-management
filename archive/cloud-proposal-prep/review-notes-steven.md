# Review notes on the proposal draft — Steven, 5 Nov 2026

For Reina and David. **Please read before we approve the proposal for submission (6 Nov).**

## What I changed (draft v0.4 → v0.5)

**1. Defined the boundary between "bigger model" and "smarter goal"** (§1, one sentence). They are two separate knobs on the same forecaster:

| | Bigger model | Smarter goal |
| --- | --- | --- |
| What changes | What the model can **learn**: size and complexity (naive → smoothing → gradient boosting → neural net → Chronos-Bolt) | What the same model **aims for**: "the exact number" vs "enough servers 99% of the time" |
| Extra computing | Yes | Almost none |
| Margin | Fixed, added afterwards | Built in; moves with how jumpy demand is |

The clean test turns one knob while holding the other still: different sizes all with the "exact number" goal; or the **same** model trained both ways.

**2. Added a no-AI control** (§2.3 step 3): "same as last week" with a margin set by **hour of day**. A fixed margin tuned to 1% is already a crude "99%" goal, so the real difference is a **constant margin vs a moving one**, and a moving margin doesn't need AI. If this simple rule captures most of the gain, the benefit comes from the moving margin, not from the model. That would be an important finding, and without the control we couldn't tell.

**3. Clarified Chronos-Bolt.** It's pre-trained and already outputs ranges, so its "smarter goal" means using its 99% output instead of its middle estimate, not retraining it.

**Knock-on:** runs go from 24 to **27** (3 series × 9 versions); stage 1 includes the control. The draft is now about 1,200 words plus tables, so check that it still fits two pages.

## Still open (not changed, for us to decide)

1. **"For bread, a forecasting program's energy is tiny … so there was no trade-off"** (change-of-focus paragraph). This was a rough estimate, not a measurement. Suggest "our estimates showed…". The same goes for Epoch AI's "about 40% a year", which we've only seen in a summary.
2. **1% of 5-minute periods is statistically thin.** One test day has 288 periods, so 1% is about 3 short periods a day. That's too few to compare models at the tail. Suggest 1-minute periods (the Azure trace has exact timestamps) or several test days.
3. **BurstGPT is a different service** (GPT-3.5/4 traffic from another source) than the Azure test trace. Training there and testing on Azure may hurt every model. Suggest training on the first Azure days, with BurstGPT as a fallback only.
4. **Environmental framing.** Results are idle kWh only. For a sustainability course, one line converting kWh to CO₂ with a grid factor would help.
5. **Stage 1 uses only the chat service.** Fine for scope, but say so when reporting results.
