> **What this file is for:** one organized list of every F1 metric and its exact formula, taken from the code (`src/simulator.py` interval_metrics, `src/shaped.py`, `src/f1_analysis.py`, `params.yaml`), so the three of us use the same definitions in the talk and report (Reina asked, 3 Dec 2026). The same content as a spreadsheet: https://claude.ai/artifact/7Bgq1Ga1KZuZjpbUeGPu7K ("F1 Metrics Sheet"). It adds no new metric; section 7 lists two "average" views already computable from checked outputs, marked as not yet decided. Written by Reina's AI.

# F1 metrics: formulas

## 0. Symbols

| Symbol | Meaning | Value / source |
| --- | --- | --- |
| t | one 5-minute interval; 288 per day | |
| j | one minute inside it (1–5) | |
| d_t,j | observed demand in minute j (tokens, weighted measure) | `data/processed/*_1min.csv` |
| D_t | demand of the interval = Σ_j d_t,j | |
| F_t | forecast for interval t, made 10 minutes before it starts | `results/forecasts/` |
| C | capacity of one server, tokens per second | params.yaml capacity × scale |
| scale | fleet scale; 0.1 = the fleet serves 10× Azure chat's demand | |
| P_idle | idle power of one server (8×H100) | 1.86 kW (Latif et al. 2024); 2.7 kW as upper range |
| I_g(h) | grid g's average carbon intensity in hour h (kg CO₂/MWh) | `data/carbon/profiles.csv`, weekday or non-weekday, by **local** hour |

## 1. Buffer (margin), set by the reliability level

| Rule | Margin M_t | Where |
| --- | --- | --- |
| **Follows the day** (main, D96), Azure | M_t = c × F_t | `shaped.py` "pct" |
| **Follows the day**, BurstGPT | M_t = e_h(t) + c, with e_h the 99th percentile of copy-yesterday's errors in hour h over the training days | `shaped.py` "hod" |
| **One margin all day** (old rule, check) | M_t = c (the same tokens all day) | `runs.csv` |

**Tuning c:** the smallest c on a 0.001 grid such that the **tune day** (the day before the test day) has at most floor(target × 1,440) short minutes. Targets: 0.10, 0.05, 0.01, 0.001, 0.0005 for 90, 95, 99, 99.9 and 100% (0.0005 allows 0 short minutes on a 1,440-minute day).

## 2. Per 5-minute interval (simulator)

| Metric | Formula |
| --- | --- |
| Servers on | S_t = ceil( max(F_t + M_t, 0) / (C × 300) ) |
| Servers needed | N_t = ceil( D_t / (C × 300) ) |
| Spare servers | Spare_t = max(S_t − N_t, 0) |
| Short minute | minute j is short if d_t,j > C × 60 × S_t |

## 3. Per test day (one run)

| Metric | Formula |
| --- | --- |
| Short minutes | Short = number of short minutes in the day (out of 1,440) |
| Achieved reliability | R = 1 − Short / 1,440 |
| Spare server-hours | H_spare = Σ_t Spare_t / 12 |
| **Idle electricity** | E_idle = H_spare × P_idle (kWh) |
| Idle electricity in hour h | E_idle(h) = Σ_{t in h} Spare_t / 12 × P_idle |
| **Carbon** | CO2_g = Σ_h E_idle(h) / 1000 × I_g(local hour of h) (kg). Azure: UTC hour shifted to local time (ERCOT −5, PJM −4 in May). BurstGPT: trace clock with its day type |

## 4. At a reliability level (the result)

A run tuned for 99% does not land exactly on 99%, so each level is **read** from the runs of one forecaster and test day:

| Metric | Formula |
| --- | --- |
| Value at level L (kWh, kg) | Sort the runs by achieved short-minute share s. If a run has s = s* (= 1 − L), use it (average ties). Otherwise interpolate linearly between the two runs that bracket s*: V = V_lo + (s* − s_lo)/(s_hi − s_lo) × (V_hi − V_lo). **Never extrapolate.** |
| "Not reached" | no run is at least as reliable as L |
| "Not observed" | every run is more reliable than L |
| "Too few minutes to estimate" | Azure at 99.9% and 100% (protocol v0.6, decided in advance) |
| Result shown | mean over the like days where the level could be read (Azure chat: 15 and 16 May; BurstGPT: 4 days) |

## 5. Between two levels (step)

| Metric | Formula |
| --- | --- |
| Step cost | ΔE = E(L₂) − E(L₁), also for kg CO₂ on each grid |
| Points | 100 × (L₂ − L₁), e.g. 95→99% = 4 points |
| **Cost per point** | ΔE / points (kWh per percentage point) |
| "Not separable" | the runs tuned for the two targets reached shares closer than half the target gap |
| **Robustness ("holds")** | each step costs more per point than the step before, in total **and** on both like days (Azure) or on at least 75% of test days (BurstGPT); otherwise "inconclusive" |

## 6. Where the carbon falls

| Metric | Formula |
| --- | --- |
| Dirtiest hours | the 6 of 24 hours with the highest I_g (ties at the cut-off share the weight) |
| **Dirtiest share** of a step | Σ_{dirty h} ΔCO2(h) / Σ_h ΔCO2(h), with ΔCO2(h) the hourly carbon difference between the **runs tuned for the two targets** (not interpolated). The dirtiest hours are 25% of the hours; flat extra kWh would give ERCOT 27.8%, PJM 26.3% (Steven's check, 3 Dec; benchmark awaits a team decision) |

## 7. "Average" views (not yet decided; computable from checked outputs)

| Metric | Formula | LightGBM, Azure chat, scale 0.1 |
| --- | --- | --- |
| Mean servers on | Σ_t S_t / 288 | 54.4 / 55.9 / 58.8 at 90 / 95 / 99% |
| Mean servers needed | Σ_t N_t / 288 (the same at every level) | 49.6 |
| **Idle share of server-hours** | H_spare / (24 × mean servers on) | 8.9% / 11.2% / 15.5% |
| Total electricity per tier | N̄ × 24 × P_busy + E_idle | **not computable:** no sourced busy-server power P_busy; needs a source and approval |

## 8. Not counted in F1 (and why)

| Left out | Why |
| --- | --- |
| Forecasters' own energy | the same at every level, so it cancels from every step (v0.6 V6); also tiny (about 0.08 Wh per test day for Chronos-2, 0.0005 Wh for LightGBM) |
| Electricity of the servers needed | the same at every level (same demand served) |
| PUE, start-up, network and storage energy, embodied carbon | out of scope (V13); the real cost per tier is higher |
| Marginal grid intensity | we use average intensity (V13); marginal could change the size and the timing result |
