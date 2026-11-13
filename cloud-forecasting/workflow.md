> **What this file is for:** the end-to-end workflow of the formal model, the starting point for the Step 2 protocol, so everyone can see what runs in what order and which settings are still open. **New:** after the v0.13 fixes the baseline is "copy yesterday", because one week of data has no "last week". Reliability is checked minute by minute while servers are decided every 5 minutes. Each 7-day series is tested on 4 rotating days, so 1% means about 58 short minutes instead of about 6. The main result uses all folds; the check drops the fold with only 2 training days (D36). **New (13 Nov, relay leg 10):** the outcome list now names net energy saving as primary (D61; R87).

# Formal model workflow (draft for the Step 2 protocol)

Drafted 6 Nov 2026 with Reina, matching proposal v0.13. This is a design, not an approved protocol: no model runs are authorised by it.

```mermaid
flowchart TD
    subgraph IN["① Inputs"]
      D1["Demand series<br/>Azure chat · Azure coding · chat+coding pool<br/>(stage 3: Alibaba · BurstGPT · sampled-down Azure)"]
      P1["Outside parameters (3)<br/>capacity tokens/s · idle power 1.86 kW · lead time 10 min<br/>same hardware for capacity and idle power"]
    end
    D1 --> PREP["② Prepare<br/>5-min series → for forecasting<br/>1-min series → for checking 'short'"]
    PREP --> SPLIT["③ Rolling split (per fold)<br/>train: days 1…k → tune: day k+1 → test: day k+2<br/>4 folds per 7-day series (2 for the pool)<br/>main: all folds · check: drop fold 1"]
    SPLIT --> V["④ For each of 10 versions<br/>exact number: copy yesterday · ETS · ARIMA · LightGBM · NN · Chronos-2<br/>99% goal: LightGBM · NN · Chronos-2<br/>no-AI control: copy yesterday + hour-of-day margin"]
    V --> FC["⑤ Forecast every 5-min interval, 10 min ahead"]
    FC --> SV["⑥ Servers on = ⌈forecast ÷ capacity + margin⌉"]
    P1 --> SV
    SV --> TUNE["⑦ Tune margin on the tune day<br/>smallest margin with ≤1% of minutes short"]
    TUNE --> TEST["⑧ Apply to the test day<br/>count short minutes · spare server-hours"]
    TEST --> OUT1["⑨ Outcomes per run<br/>spare server-hours (main) · electricity if switched off<br/>forecast error · achieved reliability"]
    V -.-> EN["Forecaster's own electricity<br/>(training + forecasting, measured or labelled estimate)"]
    OUT1 --> HR["⑩ Headroom = electricity saved vs baseline ÷ forecaster's electricity<br/>same baseline, same time window"]
    EN --> HR
    HR --> VAR["⑪ Variations<br/>capacity ½ / 2× and weighted tokens: re-simulate only<br/>lead time 5 / 15 min: re-forecast<br/>fleet size: subsample requests, rerun<br/>AI 2× / 10× more efficient: rescale"]
    VAR --> RES["⑫ Results<br/>Fig 1–5 · Table 1 · which option wins, by demand structure"]
```

## Steps

1. **Inputs.**
   - **Core demand series:** Azure chat, Azure coding, and the chat + coding pool (12–16 May only).
   - **Stage 3 series:** Alibaba ServeGen, BurstGPT, and sampled-down Azure.
   - **Outside parameters (three):** capacity (tokens/s per server), idle power (1.86 kW) and lead time (10 min). Capacity and idle power must come from the same hardware.
2. **Prepare.** 5-minute series feed forecasting and decisions. 1-minute series are used only to check whether servers fall short: the server count is fixed for 5 minutes, and a minute is "short" if its demand exceeds what those servers can handle in that minute.
3. **Rolling split.** For a 7-day series there are four folds (decided 6 Nov, D36):

   | Fold | Train | Tune | Test |
   | --- | --- | --- | --- |
   | 1 | days 1–2 | day 3 | day 4 |
   | 2 | days 1–3 | day 4 | day 5 |
   | 3 | days 1–4 | day 5 | day 6 |
   | 4 | days 1–5 | day 6 | day 7 |

   - **Main result:** all four folds, 4 test days = 5,760 test minutes, so 1% ≈ 58 short minutes.
   - **Pre-declared check:** drop fold 1, which has only 2 training days: 3 test days, 1% ≈ 43 minutes. If the ranking of options changes, report it as a finding: with very little data, the answer differs (models that need training are disadvantaged; Chronos-2 and copy-yesterday are not).
   - **Shared pool** (5 days): 2 folds (test days 4 and 5); the check keeps only the second.
   - Both summaries come from the same runs; there is no extra cost beyond fold 1. Report results per fold as well.
   - **Alibaba** (14 days) can use a longer minimum training period, fixed in the protocol.
4. **Ten versions**, the same for every demand series:
   - **Exact number + fixed margin:** copy yesterday (baseline), exponential smoothing, ARIMA (industry reference), LightGBM, a small neural network, Chronos-2.
   - **99% goal:** LightGBM, the neural network, Chronos-2.
   - **No-AI control:** copy yesterday + an hour-of-day margin.

   Tools are listed in [forecasting-tools.md](background/forecasting-tools.md).
5. **Forecast** each 5-minute interval, with the decision made 10 minutes before it starts. The last known interval is the one ending at decision time, so the target is 3 steps ahead (lead/5 + 1; corrected 7 Nov, protocol.md §3.4).
6. **Servers on** = ⌈forecast ÷ capacity + margin⌉.
7. **Tune** on the tune day: the smallest margin with at most 1% of minutes short. This is a constant for fixed-margin versions, one value per hour for the control, and a small correction for 99%-goal versions so that every version reaches exactly the same reliability.
8. **Test** on the test day with the tuned margin, and record achieved reliability and spare server-hours.
9. **Outcomes per run:**
   - net energy saving under the switch-off assumption (primary, D61); spare server-hours (reported third);
   - electricity under the switch-off assumption = server-hours × idle power;
   - forecast error;
   - achieved reliability.

   **Side branch:** each forecaster's own electricity, for training and forecasting. It is measured where hardware allows, otherwise labelled as an estimate.
10. **Headroom** = electricity saved compared with the baseline ÷ forecaster electricity, using the same baseline and time window.
11. **Variations:**

    | Variation | What reruns | Cost |
    | --- | --- | --- |
    | Capacity ½ / 2×, weighted tokens | Steps 6–9 only (forecasts reused) | Low |
    | Lead time 5 / 15 min | Forecasts redone (step 5 on) | Medium |
    | Fleet size (subsample requests) | New series, from step 3 | Medium |
    | AI 2× / 10× more efficient | Rescale | Low |

12. **Results:** Figs. 1–5, Table 1, and which option wins for each demand structure.

**Workload:** (2 series × 4 folds + pool × 2 folds) × 10 versions = **100** model fits and forecast runs in the core. The neural network and Chronos-2 dominate the compute.

## Still open (settled in the protocol, not here)

| Decision | Step | Note |
| --- | --- | --- |
| A1 which tokens | 1 | Recommendation: input tokens in the main analysis, output tokens as a check |
| A3 reactive baseline | 4 | Left out; named as a simplification in the proposal |
| B1 counting spare servers | 8 | Whole servers or proportional |
| B4 what forecaster electricity includes | Side branch | Tuning? How training energy is spread over time? |
| C3 what "more efficient AI" rescales | 11 | Forecaster energy only, or idle power too |
| Token conversion for Alibaba | 1 | Rate × the token distribution (other-traces.md) |
