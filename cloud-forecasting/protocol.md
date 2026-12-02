> **What this file is for:** the executable research protocol (Step 2) for the cloud study. It fixes, before any test-day result is seen, what we run, in what order, under which time rules, and how results may be read. **New (13 Nov, relay leg 9):** net energy saving is the primary outcome, in the Decision summary and §5, with spare server-hours reported third (decided, D61; R71); the winner rule (rule 3) uses rule 5's pending/estimated labels (decided, D61; R73) and gross forecaster energy at `ai_efficiency_scale` 1, with net of idle and C3 as checks (decided, D66; R72). Also new in leg 9: §5 rule 4 gets the three reading layers (D63) and one calculation for the three options with five rules for option C, including coding re-run on the pool's calendar for 15–16 May (§3 item 2) (D64; R77); rule 5 gets a descriptive headroom-ranking check for option A, never a winner rule (D62; R76); rule 6 gets a day-of-week check and every result table labels weekdays (D65 item 4; R79); new secondary analyses: per-period results in four 6-hour UTC blocks (D65 item 1), an energy–reliability trade-off curve at 0.5% and 2% (D67; R84), and no hourly carbon weights (D65 item 3); a time-aware margin is a Block 3 proposal needing its own approval (§3 item 9; D65 item 2; R78). Relay leg 6 (12 Nov): §5 gets D56's reading order (net energy saving, then headroom and break-even, then spare server-hours), and the winner rule (rule 3) is applied to the net saving (R53). Relay leg 5 (12 Nov 2026): headroom > 1 uses the total rule, with total headroom defined as a ratio of totals (R39, D53); approval wording brought up to date with D52 and D53 (R51); the Alibaba token conversion is shown as a level-2 AI decision open for Reina's veto (R58). Draft v0.3 (12 Nov 2026): the team's H1 decisions (D52) are written into §3 (weighted demand, ETS/ARIMA season method, 99% twin forecasts, device per version, staged Phase A start, capacity grid, company-trace setups), §4 (fit once, then filter forward: decided), §5 (reliability band from a pre-test check, winner rule confirmed, whole-server headline, development-data rule, C1 and C3) and the Outstanding choices table, which now shows each choice as decided. The decisions in it were approved in D52; the document passes on a fresh verifier plus check_all (D53). Relay leg 5, batch 3: headroom > 1 is read only in band (R61), and approval wording follows D53 (R62); the result-viewing rule (D-AP6) and David's part of D-AP1 are marked open (R62 repair). v0.2 (10 Nov 2026, Reina, M3) fixed four blocking gaps found by the independent H1 walkthrough (`notes/h1-protocol-walkthrough.md`): a pre-set rule for deciding which option wins (§5), "fit once, then filter forward" for every model (T2, T4), a fully specified margin search (§3.5 → interfaces §6), and the split of the contract into a validation batch followed by formal runs. v0.1 (7 Nov) corrected the forecast horizon to 3 steps for a 10-minute lead. The new rules were proposals for team approval at H1 (v0.1 history; decided in D52). **New (13 Nov, relay leg 10):** the wording says the winner rule and headroom both use gross forecaster energy at scale 1 (D66 item 1; R88), and this line no longer calls the rules proposals (R65). **New (14 Nov, relay leg 13), v0.4:** a dated amendment (§5, §10 log) compares versions at equal achieved reliability: margins re-tuned on the tune day to 0.5%–5%, energy interpolated at s* = 1% achieved (0.5% secondary), never extrapolated, with net saving against one fixed copy-yesterday baseline at its 1% target, and the fixed-target results still reported (decided, D72, D74, D75; R108). **New (18 Nov, relay leg 15):** §3 item 7 and the §10 log (v0.5): each test day of a trained version is charged training kWh ÷ 28 + its forecasting kWh, replacing "in full" (decided, D87; R124).

# Research protocol — cloud forecasting (Step 2)

**Status:** v0.8 (2 Dec 2026, D98, D99): BurstGPT conversation traffic only, 4 like days; see "Amendment v0.8". v0.7 (2 Dec 2026, approved, D96): margins that follow the day; see "Amendment v0.7" below. v0.6 (30 Nov 2026, approved, D91): new focus F1, the carbon cost of reliability; see "Amendment v0.6" below, which governs from 30 Nov except for the margin rule changed by v0.7; earlier text kept as the record. Previously: draft v0.5 (18 Nov 2026): training energy ÷ 28 written into §3 item 7 and the §10 log (decided, D87; R124). Draft v0.4 (14 Nov 2026): matched-reliability amendment written into §3 item 5, §5, §9 and the §10 log (decided, D72, D74, D75; R108). Draft v0.3 (12 Nov 2026): D52 written in; decisions approved (D52); document passes on a fresh verifier plus check_all (D53) · **Version:** 0.5 · **Question:** proposal v1.3 (D41–D42), RQ1–RQ3 · **Interfaces:** `interfaces.md` v0.7 (draft) · **Contract:** `project/stages/step-2-3-contract.yaml` v0.3 (draft)

## Decision summary

**Approach.** We simulate a provider that, every 5 minutes, decides how many GPU servers to run 10 minutes later. It uses each forecasting version plus a tuned margin, on real Azure demand. Options are compared at comparable reliability: margins are tuned toward ≤1% short minutes on a separate day. The primary outcome is net energy saving under the switch-off assumption (D31): idle electricity saved against copy-yesterday minus the extra forecasting electricity (decided, D61). Headroom = extra idle electricity saved ÷ extra forecasting electricity, both measured against copy-yesterday, is read second. Spare server-hours, which need no switch-off assumption, are reported third.

**Alternatives set aside**, each with its reason:
- A reactive scaling baseline (A3): left out (decided, D52, minor items) and named as a limitation.
- Tuning hyperparameters: fixed defaults instead, to protect the test days.
- Refitting models between the tune day and the test day: rejected, because the margin would no longer match the model.
- BurstGPT as training data: rejected in D29.

**Key assumptions:**
- Spare servers can be switched off.
- Every server has the same capacity (one sourced tokens/s value).
- Demand is measured in tokens (A1).
- Redeploying a model takes 10 minutes [SageServe], and every model uses the same lead time.
- Energy is measured on one Colab GPU type (D49).

**Approval (D52, D53):** the H1 decisions were taken in D52 and are written into "Outstanding choices" below, §5, interfaces §6 and the contract. Under D53, documents that implement them pass on an independent verifier plus check_all; people approve decisions, not documents. The remaining people's step for these documents is the go/no-go for Phase A, with D-AP6 (result-viewing rule) and David's part of D-AP1 (test-day exposure) still open; the Phase B decision follows later.

## Full executable protocol

### 1. Intended conclusions and prohibited interpretations

**We may conclude:**
- for traffic like the series we test, which option uses the fewest spare server-hours at comparable reliability, and whether the options add up;
- each model's headroom across fleet size and AI efficiency;
- as an extension, whether the winner changes across demand structures.

**We may not claim:**
- Microsoft's or Alibaba's actual waste or savings;
- that spare server-hours are saved electricity when servers would be lent to other work;
- any result that relies on placeholder parameters (`params_status = placeholder`);
- the energy of forecasters on hardware other than the one we measured.

### 2. Data and inputs

| Input | Version / evidence | Owner |
| --- | --- | --- |
| Azure LLM Inference Trace 2024, chat and coding | sha256 in `data/README.md`; checked twice (D27, checklist item 7) | David |
| Demand series, fold calendar | `data/processed/`, `folds.csv` (interfaces.md §1–2) | David |
| Capacity, w, idle power | `params.yaml` with source, range and status (interfaces.md §3) | Steven |
| Chronos-2 | `amazon/chronos-2`, revision `29ec3766d36d6f73f0696f85560a422f50e8498c` | Reina |
| Libraries | `requirements.txt`, exact versions | David |
| Alibaba ServeGen, BurstGPT (extensions only) | Commit and sha256 pinned in `data/README.md` | David (archive), Reina (use) |

### 3. Procedure

1. **Series:** chat, coding and pool (12–16 May). Demand is in **weighted tokens** (0.47 × input + output; decided, D52, A1). Input-only and output-only are checks. `data/processed` is rebuilt for the weighted measure before any forecast. Decisions are made on 5-minute intervals and shortage is checked on 1-minute intervals.
2. **Folds (D36):** train on days 1…k, tune on day k+1, test on day k+2. Test days are chat 15–18 May, coding 13–16 May and pool 15–16 May. The **main result uses all folds**. A **pre-declared check** drops fold 1 (2 training days); if the ranking changes, we report it. Every result table labels each test day with its weekday (12 May 2024 is a Sunday): chat Wed 15–Sat 18 May, coding Mon 13–Thu 16 May, pool Wed 15–Thu 16 May (decided, D65 item 4; R79).

   **Coding on the pool's calendar (decided, D64 rule 2; R77):** coding is also run for 15–16 May on the pool's calendar (training from 12 May), because its main folds 3–4 train from 10 May. These runs give the coding half of option C's separate arm (§5 rule 4).
3. **Versions (10), the same for every series:**
   - exact goal: `naive_yday`, `ets`, `arima`, `lgbm`, `nn`, `chronos2`;
   - 99% goal: `lgbm_q99`, `nn_q99`, `chronos2_q99`;
   - no-AI control: `control_hod`.

   Season method for `ets` and `arima` (decided, D52): subtract an hour-of-day profile computed from the training days, fit non-seasonal ETS/ARIMA to the rest, add the profile back; the same in every fold. A `*_q99` version takes its point forecast from its exact twin's saved file, so no model is fitted twice. LightGBM/NN design is David's `ml.py` (approved, D52). Device per version (decided, D52): `naive_yday`, `control_hod`, `ets`, `arima` and LightGBM on CPU; the NN and Chronos-2 on GPU; all on the same Colab T4 runtime.
4. **Forecast:** for every 5-minute interval of the tune day and the test day, the decision time is `t = target_start − lead`. The last known interval is `[t−5, t)`, so the target is **lead/5 + 1 steps** ahead: 3 steps at 10 min, 2 at 5 min and 4 at 15 min. *(Correction: workflow.md and earlier notes said 2 steps for 10 min.)*
5. **Margin:** tuned on the tune day to the smallest value with at most 14 of 1,440 short minutes (1%), by bisection on one scalar. It may be negative. The full algorithm is in interfaces.md §6, "Margin search". The modes are: constant for exact versions; hour-of-day for `control_hod`, where the shape comes from the training days' copy-yesterday errors and only the level is tuned; and an additive correction for `*_q99`. For the energy–reliability trade-off curve (§5, secondary analyses), every version's margin is also re-tuned on the tune day to 0.5% and to 2% short minutes (the same search, `shortage_target` changed), and the test day is re-simulated at each target with the forecasts reused (decided, D67; R84). For the matched-reliability comparison (§5) the re-tunes cover 0.5%, 1%, 1.5%, 2%, 3% and 5%, re-simulated the same way with no refit and no new forecasts (decided, D72 item 1; R108); 0.5%, 1% and 2% remain the trade-off curve (D67). The margin search and runner accepting a shortage target is R85 (David's files).
6. **Test:** apply the tuned margin on the test day and write one `runs.csv` row per run.
7. **Energy:** log train and forecast energy on each version's device (item 3) with 3 repeats and use the median. GPU energy is measured with NVML; CPU and RAM are estimated by CodeCarbon. What counts follows `notes/energy-accounting.md`. Each test day of a trained version (`nn`, `nn_q99`, `lgbm`, `lgbm_q99`, `ets`, `arima`) is charged its training kWh ÷ 28 (a 28-day retraining interval) + that day's forecasting kWh; training is logged once per fold, in full, and Chronos-2 pre-training is not counted (decided, D87; it replaces D52's "counted in full"). This forecaster energy enters the net saving, headroom and the matched comparison (§5).
8. **Headroom:** run `src/headroom.py` (interfaces.md §8).
9. **Variations (Block 3):**
   - re-simulate only: capacity on a 5-point grid ×2, ×1, ½, ¼, 1/10, with the margin re-tuned at each point (decided, D52); input-only and output-only tokens as checks;
   - re-forecast: lead time 5 and 15 min;
   - fleet size: requests subsampled at fixed seeds before any split;
   - AI efficiency ×2 and ×10: rescale.
   - company traces: the same three setups for every trace, H100 TP2 (w 0.37), H100 TP8 (w 0.47) and H200 TP4 (w 0.61) (decided, D52).
   - time-aware margin for every version (proposal, D65 item 2; R78): an hour-of-day shape learned from the training days plus one level tuned on the tune day, as `control_hod` does, treated as a fourth switch in layer 3 of §5 rule 4 (D63). It needs its own recorded approval before it runs.
10. **Extensions (only if H4 is met):** Alibaba m-large (10-minute steps, so a 10-min lead time is 2 steps by the same rule) and BurstGPT, using the same pipeline with only training and tuning redone. Any adjustment the data force is written here before the first extension run.

11. **Phase A staged start (decided, D52):** Steven writes `naive_yday` (copy-yesterday) first; the chat fold-1 test batch then runs with copy-yesterday, `lgbm`, `nn` and `chronos2`. Including the `lgbm_q99`, `nn_q99` and `chronos2_q99` versions in the first batch is an interpretation of D52, proposed. `ets` and `arima` join once written in `stat.py`; `control_hod` runs together with copy-yesterday because it needs only `naive_yday` forecasts (interpretation of D52, proposed). The reliability-band check (§5) runs before any test-day result is read.

**Reproducibility:** every `runs.csv` row records `code_commit` and `params_status`. Forecast and energy files follow interfaces.md. Results can be rebuilt from a clean checkout with `requirements.txt`.

### 4. Time rules (no look-ahead)

| # | Rule |
| --- | --- |
| T1 | A forecast for a target interval uses only intervals with `interval_start < decision_time`, where `decision_time = target_start − lead` |
| T2 | **Fit once, then filter forward** (decided, D52). Model parameters are estimated on training days only and never re-estimated. At each decision time any model may take in observations before that time as inputs (ETS/ARIMA state, lag features, Chronos-2 context) without changing parameters (interfaces §4) |
| T3 | Hyperparameters are fixed in the code before any run; they are never chosen using the tune day or the test day |
| T4 | Scaling constants that are part of a fitted model are fitted on training days only. Normalisation computed only from the input window before the decision time (Chronos-2) is allowed |
| T5 | Margins are tuned on the tune day only. The test day never influences any choice |
| T6 | The shortage target and its checks on the test day use only that day's minutes |
| T7 | Shared and separate servers are compared on the same test days (15–16 May), each using only earlier data |
| T8 | Subsampling uses fixed seeds and is applied once to the whole series before splitting |
| T9 | Days are UTC calendar days |

### 5. Evaluation and reading results

- **Primary outcome** (decided, D61; R71): net energy saving under the switch-off assumption (`net_saved_kwh`), at the shortage rate actually reached; it is item 1 of the reading order below.
- **Secondary outcomes:** headroom and break-even (item 2), spare server-hours (item 3, reported third; they need no switch-off assumption), forecast WAPE and model energy.
- **Reading order** (decided, D56; R53). Every comparison is read in this order, and all three are computed (interfaces §8):
  1. net energy saving under the switch-off assumption = idle kWh saved against copy-yesterday − extra forecaster kWh (`net_saved_kwh`);
  2. headroom = saved ÷ extra, with the break-even point across the capacity grid (headroom = 1, i.e. net saving = 0);
  3. spare server-hours, which do not depend on the switch-off assumption.

  The winner rule (rule 3) is applied to the net saving, on the main figure. The winner rule (rule 3) and headroom (rule 5) use gross forecaster energy (including the GPU's idle floor) at `ai_efficiency_scale` 1. Net of idle and the C3 efficiency scales are reported as checks; if the gross and net conclusions differ, both are reported and the main result stays the gross one (decided, D66; R72).

**Decision rule (fixed before any post-H1 viewing; approved in D52, D-M5).** With 4 test days per series (2 for the pool) we make no significance claims. All statements are descriptive, and each is read from a rule set in advance:

1. **Main statistic** per version and series: the *total* net energy saving (read first, D56) and the *total* spare server-hours over all of that series' test days (folds), together with the *pooled* short-minute share over all test-day minutes. Per-fold values are always reported alongside. The headline counts whole spare servers; fractional unused capacity is reported as a check (decided, D52).
2. **Comparable reliability.** A version enters a ranking claim only if its pooled short-minute share lies in the reliability band. The band is set by a pre-test check, before any test-day result is read: tune on 13 May, measure on 14 May, using copy-yesterday. If the check cannot be run, the fallback is 0.75%–1.5% (decided, D52, D-M4). Versions outside the band are reported in every table with a flag and are excluded from "wins" claims.
3. **A beats B** (*positive*, confirmed in D52 (D-M5)) if, with both in the band, A has higher total net energy saving **and** higher net energy saving in at least 3 of 4 folds (2 of 2 for the pool) (the measure is the net saving: decided, D56). Energy labels as in rule 5 (decided, D61; R73): if energy is pending for either version, no winner claim is made; with estimated energy the claim is labelled "estimated". Spare server-hours are reported third, as in the reading order above. **B beats A** (*negative*) by the same rule reversed. Anything else is *inconclusive* and is reported as such, with the size of the difference.
4. **The three options** are each measured as a saving against `naive_yday` on separate servers. Bigger forecaster = `chronos2` (the largest model, declared now so the choice does not depend on test results) versus `naive_yday`; every other exact-goal model is also reported against `naive_yday`. Smarter goal = `*_q99` versus its exact twin. Sharing = pooled versus separate servers on 15–16 May only, both with the same version. "Add up" (C1, decided, D52) is the interaction number, saving(A+B) − saving(A) − saving(B) against copy-yesterday on separate servers, shown with its 2×2 table. The "most savings" option is the one that beats the other two under rule 3 on the series where all three are measured (chat + coding, 15–16 May; D64 rule 1 below). If no option beats both, the answer is "no single winner" (inconclusive).
   - **One calculation (decided, D64; R77).** Every run is a cell (forecaster, goal, fleet). The common baseline is copy-yesterday, exact goal, separate fleets. N(cell) = [I(baseline) − I(cell)] − [E(cell) − E(baseline)], with I = idle kWh and E = forecaster kWh. Option A = N(Chronos-2, exact, separate); B = N(m, 99%, separate) − N(m, exact, separate); C = N(m, exact, pooled) − N(m, exact, separate). Interactions come from the 2×2×2 table (layer 2 below).
   - **Five rules for option C (decided, D64; R77):**
     1. options are compared with each other on chat + coding, 15–16 May, the only days with a pooled run;
     2. coding is re-run for 15–16 May on the pool's calendar (training from 12 May), because its main folds 3–4 train from 10 May (§3 item 2);
     3. separate arm = chat + coding spare server-hours and idle kWh, added day by day;
     4. the separate arm pays for two forecasters, the pool for one;
     5. separate-arm reliability = total short minutes ÷ total minutes of both fleets; each fleet's own share is also reported.
   - **Three reading layers (decided, D63; R77):**
     1. **Main result (rules frozen):** each option is one switch, changed alone against the common baseline (copy-yesterday, exact goal, separate fleets); the winner rule (rule 3, net saving) says which single switch saves most. A winner does not mean "use only that option".
     2. **Combination table:** switches turned on together (2×2×2: forecaster × goal × fleet), with the interaction, saving(both) − saving(each alone), to show whether options add up or cut the same waste. Descriptive.
     3. **Dials (Block 3 proposal):** how far to turn each switch, e.g. the quantile level (90%, 95%), the share of capacity pooled, or a blend of forecasters. Each setting is chosen on the tune day, never the test day. A new analysis, so it needs its own recorded approval before it runs. The time-aware margin (§3 item 9; D65 item 2) is a fourth switch in this layer.
5. **Headroom > 1** (*positive*), read only for a version inside the reliability band (rule 2; interfaces §8), if total headroom is above 1 **and** headroom is above 1 in at least 3 of 4 folds (2 of 2 for the pool). Total headroom = Σ idle kWh saved ÷ Σ extra forecaster kWh, each summed over the test days: a ratio of totals, not a mean or median of daily ratios. Below 1 by the same rule is *negative*; anything else is *inconclusive*. This is how D52's "the same rule applies to headroom > 1" is read: the total rule of rule 3 (decided, D52; level 1, D53). "AI more efficient" (C3, decided, D52): only forecaster energy is divided by 2 and 10; scaling idle power too cancels out of the ratio, and this is noted wherever C3 is reported. A claim needs measured energy for both versions; with estimated energy it is labelled "estimated".

   **Headroom-ranking check (descriptive, decided, D62; R76).** For option A only (each exact-goal model against copy-yesterday, where the forecaster's extra energy is clearly positive), we report whether ranking the in-band versions by total headroom (this rule's ratio of totals) instead of total net saving would change any winner under rule 3's structure. The check is reported whatever it shows. It is not a winner rule: winners are decided only by net saving (rule 3; D56, D61), and the check is never used to pick, drop or relabel a winner. It is not applied to option B (extra energy about zero), option C (negative) or the no-AI control (zero), where headroom is undefined or misleading.
6. **Robustness:** the pre-declared drop-fold-1 check (§3.2) applies rules 1–5 to folds 2–4 (requiring 2 of 3 folds). If a conclusion changes, both are reported, and the main result stays the all-fold one.
   - **Day-of-week check (pre-declared, decided, D65 item 4; R79).** Copy-yesterday is weakest where its reference day crosses a weekday/weekend boundary: chat 18 May (Saturday, copies Friday) and coding 13 May (Monday, copies Sunday); the pool's 15–16 May (Wed–Thu) are unaffected. The check re-applies rules 1–5 without those two days (at least 2 of 3 remaining days for a win). If a conclusion changes, both are reported and the main result stays the all-day one.

**Matched-reliability comparison (amendment of 14 Nov 2026; decided, D72, D74, D75; R108).** Declared before anyone viewed energy, spare server-hours or savings; only the test-day short-minute shares had been seen, to apply the pause rule (D72). Why: on 15 May only 1 of 8 versions reached the band and most were more reliable than targeted, so comparing energy across versions at different reliability would be unfair, and widening the band would leave copy-yesterday (0%) unequal to everyone (D72).
1. **Points.** For every version the margin is re-tuned on the **tune day** to each of the targets **0.5%, 1%, 1.5%, 2%, 3% and 5%** short minutes (the D67 curve, extended so the achieved test-day levels can bracket 1%), and the test day is re-simulated with the saved forecasts. No refit, no new forecasts, no new Colab runs (D72 item 1).
2. **Reading at s*.** Each version's points (achieved test-day short-minute share; spare server-hours, idle kWh, net saving) are sorted by achieved share. Energy at a common achieved level s* is read by **linear interpolation between the two bracketing points** (D72 item 2).
3. **Levels.** The main comparison level is **s* = 1% achieved** short minutes (the original target); **0.5% is a secondary level**. A version whose points do not bracket s* is "not comparable at s*": it is reported, never extrapolated. If energy is not monotone in achieved shortage between the two bracketing points, the comparison is flagged (D72 item 3).
4. **Net saving at s*** (decided, D74, D75): copy-yesterday's idle kWh at **one fixed reference point, copy-yesterday at its own 1% target**, − the version's idle kWh interpolated at s* − the version's extra model energy over copy-yesterday's (D56; divided by the efficiency scale for scales 2 and 10). Reading of D74's "the version's own model energy" as D56's extra model energy: for Reina to confirm before any matched value is viewed (decisions-waiting #32); the other reading would lower every version's net saving by the same amount (copy-yesterday's own model energy, divided by the scale), so rankings and rule-3 wins would not change, but each version's net-saving level and sign, and the break-even, would. The same baseline is used for every version, so net-saving rankings are on one yardstick; copy-yesterday stays near 0% achieved, so its own curve cannot be matched at s* (D74). The code change is R114.
5. **Rules applied.** The winner rule (rule 3: total over the test days and at least 3 of 4 days, 2 of 2 for the pool; gross forecaster energy at `ai_efficiency_scale` 1, D66) and the headroom rule (rule 5) are applied to the matched values. Phase A has one test day, so it shows the pipeline, not a winner claim (D72 item 4).
6. **Fixed-target view kept.** The fixed-target results (1% target with the reliability band, rules 1–6 above) are still reported unchanged, as the pre-registered view (D72 item 5).
7. **Contract C3** becomes: at least 80% of versions bracket s* = 1% achieved short minutes; otherwise pause (D72 item 6).
8. **When the specifics may change.** The target grid, the s* levels and the interpolation are the AI's proposal under the team's choice; Reina may change them, but only before any energy or savings figure is viewed (D72). The baseline point in item 4 may be changed only before any matched value is viewed (D74, D75). After that, a change to the baseline point is a method change based on results: it needs its own decision by the people, is labelled a post-hoc sensitivity check, not a replacement, and the original rule and its results are kept (D75; this boundary was recorded by the AI and is to be confirmed by Reina).
- **Development data (decided, D52, D-M9):** no test-day metric is computed for a model before its settings are committed.
- **Result-viewing rule (D-AP6, proposed; to be decided by the people, decisions-waiting #13):** before the go decision for a phase (Phase A: go/no-go; Phase B: its own decision), nobody looks at that phase's test-day results except the two approved Block 1 checks. After the go decision for that phase, its results may be read as they arrive, but methods, margins, criteria and stop rules do not change because of them. Any change is a versioned amendment (§10), and all affected runs are redone.

**Secondary analyses** (the by-period result is secondary, D65 item 1; the trade-off curve is descriptive, D67; declared before any test-day result is seen; they never pick or override a main, whole-day winner; D65, D67):
- **By period (decided, D65 item 1; R78).** Each test day is split into four fixed 6-hour blocks in UTC (00–06, 06–12, 12–18, 18–24; the trace's local time zone is not known here). For each block: net saving, spare server-hours and short-minute share per version. A block-level "A beats B" claim uses rule 3's structure inside the block (higher total over the test days and on at least 3 of 4 days, 2 of 2 for the pool) and is made only if both versions' short-minute share **within that block** is inside the reliability band. Block results never override the main (whole-day) winners. Needs the simulator to report per-block results (R80).
- **Energy–reliability trade-off curve (decided, D67; R84).** Besides the main 1% target, each version is also run at 0.5% and 2% short minutes (§3 item 5). For each version this gives three points of energy saved (net saving, spare server-hours) against test-day short-minute share. Winners are still decided only at the 1% target with the reliability band (rule 3). The curves report, per series, whether one version is better at every target or whether rankings cross (e.g. "A wins if 2% is acceptable, B if 0.5% is required"); a crossing is reported, never used to pick a winner. The matched-reliability comparison above extends these targets to 0.5%, 1%, 1.5%, 2%, 3% and 5% (D72 item 1).
- **Hourly carbon-intensity or price weights: not used (decided, D65 item 3; R78).** There is no sourced hourly series for the datacenter's region; the constant grid factor (C4) stays, stated as a limitation.

### 6. Pilot evidence

The A1 token check (`checks/token_check.py`) is reused, as are Steven's data checks (checklist items 1, 3, 6, 7, 15) and the Block 1 Chronos-2 trial (`src/trials/chronos2_trial.py`). The trial is a feasibility check of time, memory and energy method. **Its forecasts are not results** and are regenerated in Block 2.

### 7. Stop rules, budget and checkpoints

Hard deadlines and gates are in `schedule.md`:
- H1 10 Nov: decisions taken (recorded 12 Nov, D52); documents pass per D53;
- H2 14 Nov: long jobs started;
- H3 18 Nov: Stages 1–2 done;
- H4 23 Nov: 30 configurations done;
- H5 30 Nov: results frozen.

**Stop rules:** Stage 3 runs only if Stage 2 is done by 18 Nov; extensions run only if Stage 3 is done by 23 Nov; anything unfinished on 30 Nov is dropped and reported. The compute budget is in the contract.

### 8. Pre-approved fallbacks

**Cut order when time is short:** extensions → variations → the neural network → fold 1. Each cut is logged in `project/decisions.md` at the next gate meeting.

**Other fallbacks:**
- If Chronos-2 cannot be run or measured, use Chronos-Bolt (0.9 output plus margin).
- If `params.yaml` still has placeholders at H1, Block 2 may run, but those rows are marked placeholder and must be re-simulated once values are sourced. Forecasts do not change, so only the simulator reruns.

### 9. Pause rules

Pause and ask the team before continuing if:
- a time rule (§4) was broken;
- an interface (interfaces.md) has to change after H1;
- a source used for a parameter turns out wrong;
- fewer than 80% of versions bracket s* = 1% achieved short minutes in the matched-reliability comparison (§5), so comparisons would not be at comparable reliability (contract C3; decided, D72 item 6; R108; the wording before D72 is kept in the §10 log).

### 10. Amendments

Each change gets a new protocol version, an entry in `project/decisions.md`, and a list of affected runs, which are then redone.

**Log:**
- **2 Dec 2026 — BurstGPT scope, v0.8 (D98, D99).** Why: on all traffic no BurstGPT test day passes the like-day rule; David (delegated to his AI) chose conversation traffic, cycle 1, 4 like days; Steven agreed. Decided before any result was viewed.
- **2 Dec 2026 — margins that follow the day, v0.7 (D96).** Why: Reina asked whether the buffer should differ within the day; one margin all day makes quiet hours pay for the busiest hour's risk. Decided before any F1 result was viewed. Azure: percent of forecast; BurstGPT: hour-of-day error shape; one-margin runs kept as a check.
- **30 Nov 2026 — new focus F1, v0.6 (D90, D91).** Why: the professor's check-in feedback (grid, sustainability, simplify) and the meeting with Rajini Wijayawardana; stage 1 reviews (`meetings/stage1-vote-list-2026-11-30.md`). Declared before any Phase B or F1 energy or savings value was viewed. Changed: question, design, outputs and reading rules (section "Amendment v0.6"); the three-option comparison, headroom and contract C3 (CHK-04, CHK-12–14) retired for new work; suspended items listed in v0.6 §7. Affected runs: none rerun; 16 existing Phase B runs reused; saved forecasts reused.
- **18 Nov 2026 — training energy spread over 28 days, v0.5 (D87; R124).** Why: retraining a forecaster every day is not done in practice, and charging training in full against each test day overcharged trained models against Chronos-2 (D87). Declared before any Phase B result is viewed (D70). Changed: §3 item 7 (each test day is charged training kWh ÷ 28 + forecasting kWh), with `notes/energy-accounting.md` §1, `definitions.md` B4, `models.md`, `interfaces.md` §8 and `src/headroom.py`. Affected runs: none is redone; headroom, net saving and the matched values are to be recomputed by `src/headroom.py` and `src/matched.py` from the logged `train` and `forecast` rows (not yet run). Chat fold 1 (Phase A) values viewed under D52 are marked as computed under D52 (D87).
- **14 Nov 2026 — matched-reliability comparison, v0.4 (D72, D74, D75; R108).** Why: on 15 May only 1 of 8 Phase A versions reached the band (0.75%–1.5%) and most were more reliable than targeted (0%–0.69%); comparing energy across versions at different reliability is unfair, and widening the band would leave copy-yesterday (0%) unequal to everyone (D72). Declared before anyone viewed any energy, spare server-hours, idle kWh or savings value; only the test-day short-minute shares had been seen (D72), and D74 was decided before any matched value was viewed (D74). Changed: §5 (new "Matched-reliability comparison" block; the trade-off curve's targets extended) and contract C3 with check registry CHK-04 and CHK-12 to CHK-14. Also changed: §3 item 5 (re-tune targets) and §9 (the pause rule follows the new C3; before D72 it read "the reached shortage rate is far from 1% for most runs, so comparisons would not be at comparable reliability"). Affected runs: chat fold 1 for all 8 Phase A versions, re-simulated at 0.5%, 1.5%, 2%, 3% and 5% from the saved forecasts (R110); no Phase A run is redone. The fixed-target results stay as they are.

## Amendment v0.6 (F1, approved 30 Nov 2026, D91)

**This section governs the study from 30 Nov 2026.** It replaces the three-option comparison (options A, B, C; §5 rules 3–5 on winners and headroom; the matched comparison across versions) for all new work. Earlier sections stay as the record of v0.1–v0.5 and of the Phase A/B runs. Full text and history: `protocol-amendment-v0.6.md`.

### v0.6 §2. Research question and claims

> How much electricity and grid carbon does each extra level of reliability cost an AI chatbot service, and how does that cost change with the grid and the hour of day?

**Position (V21).** Carbon–SLO trade-offs have been studied for request routing and autoscaling (Topcu et al. 2026, arXiv 2610.14571; Qi et al. 2024, CASA). We ask what each extra reliability level costs in electricity and grid carbon when servers are provisioned from a demand forecast, on real LLM traces. The prior-work check was at abstract level, except Topcu et al., which is read in full before 3 Dec.

**Prohibited interpretations:** carbon of a real Azure or BurstGPT datacenter (regions not published; both are "if it ran on grid X"); marginal grid emissions (we use average intensity, which likely understates the carbon of extra load in clean hours, V13); totals beyond the simulated fleet without stating the scaling; Azure claims at 99.9% or 100%; claims about days unlike their previous day, because Azure test days were selected using their own demand (V2); BurstGPT step costs as an estimate for a large service, since scaling keeps a small service's burstiness, so they are an **upper bound** (V20); any claim from fewer test days than declared.

**Retired (V9):** "headroom" (saved ÷ forecaster energy). It is not used in the talk or report; in datacenters the term means maximum safe capacity − current load. Forecaster energy is dropped from F1 (V6): with one forecaster it is the same at every level.

### v0.6 §3. What stays from v0.5

Weighted-token demand (D52); 5-minute decisions with a 10-minute lead; whole-server simulator (`src/simulator.py`, **not edited**, V3); margin tuned on a separate day, never the test day; capacity 9,000 tokens/s and token weight 0.47; idle power 1.86 kW; the result-viewing rule (D70) and the no-look-ahead rules (§4).

### v0.6 §4. Two datasets, each where it is reliable

| | Azure 2024 (main; 3 Dec) | BurstGPT (whole curve; 10 Dec; own go) |
| --- | --- | --- |
| Why | Real large-scale traffic; forecasts already saved | Many test days; enough short minutes for 99.9–100% |
| Weak point | **2 like test days** (2,880 minutes): at 99% about 29 short minutes in total, at 99.9% about 3 | About 170× smaller; rate × k keeps the 15% empty 5-minute intervals and the peak-to-mean ratio of a small service |
| Levels claimed | 90, 95, 99% (99.9 and 100% shown as "too few minutes to estimate") | 90–100%, as an upper bound |
| Cross-check | — | Overlap 90–99%: agreement or gap with Azure |

### v0.6 §5. Procedure

#### 5.1 Azure

1. **Series:** chat only (V7). Coding needs new forecasts (none saved) and its own go; not before 10 Dec.
2. **Like-day rule (V1, V2).** A fold counts if its tune and test day are the same day type (both Mon–Fri or both Sat–Sun, UTC calendar days), the Pearson correlation of their 24 hourly sums of weighted demand is at least 0.9, and the test day's daily total is within 15% of the tune day's. Checked on input demand only (30 Nov): **chat folds 1 and 2 pass; chat fold 3 (0.891), chat fold 4 and coding fold 1 fail.** Failing chat folds are reported as a separate weekday→weekend/unlike-day check.
3. **Forecasters (V6):** LightGBM (main) and copy yesterday (reference), from the 8 saved chat forecasts (approvals D70, D79). No forecaster is rerun.
4. **Fleet scale (V5):** main result at `capacity_scale` 0.1, equivalent to 10× Azure chat's demand on unchanged 8×H100 servers (20–76 servers, median 46, from demand alone); kWh at 0.1 refer to that 10× fleet. Check at scale 1 (2–8 servers, median 5) and with fractional spare server-hours (already in `runs.csv`).
5. **Targets:** at most 10%, 5%, 1%, 0.1% short minutes, and **100% run as target 0.0005** (V4): on the 1,440-minute tune day it allows floor(0.72) = 0 short minutes, the same margin as 0%; labelled 100% in every table. 99.9% allows 1 short minute on the tune day.
6. **Re-simulation** with `resimulate.py` under approval D91: 2 versions × 4 chat folds × 5 targets × 2 scales = 80 runs, of which 16 exist (scale 1, targets 1% and 5%, D79) and are reused; **64 new**. All 4 chat folds are run; only like-day folds enter the main result.

#### 5.2 BurstGPT (own go needed, D88)

1. **Data (V20):** `BurstGPT_1.csv` + `BurstGPT_2.csv` (with failures; 121 days, 5.29 M requests; failed requests count with zero response tokens). Timestamps are seconds from 0:00 on day 1, "calibrated to the local time zone" (README), zone not named, so hour of day is the trace's own clock. Check whether file 2's timestamps continue from file 1.
2. **Weekday rule (V18):** for each of the 7 phase offsets, average daily `Conversation log` counts by position in the 7-day cycle over training days only; the two consecutive positions with the lowest mean are the weekend; if their mean is not at least 10% below the other five, day type is not used. Holidays cannot be identified.
3. **Scale (V17):** k from training days only, so that the mean demand-only server need matches Azure chat at scale 0.1 (about 44); applied as `capacity_scale` = 1/k. Check: **superposition** (sum several same-type days aligned by hour, then scale to the same mean fleet); a lower step cost than rate × k measures the burstiness bias. Scaling is allowed by the README ("you may scale"), not prescribed.
4. **Model (V19):** LightGBM trained on the first 28 days and frozen for 28 days (needs a runner change); copy yesterday as reference.
5. **Scope (V16):** first scope one 28-day training cycle, 5 targets, superposition check on a fixed subset of about 8 days. Effort 2–3 AI days plus verification.

#### 5.3 Hourly output (V3)

A new module `src/hourly.py` writes append-only `results/runs_hourly.csv`: for each listed `runs.csv` row, it reloads the saved forecast and test-day demand, applies the row's recorded margin, and calls the unchanged `simulator.interval_metrics`. Columns: `run_id`, `hour_start`, `clock` (`utc` for Azure, `trace` for BurstGPT), `servers_on_hours`, `spare_server_hours`, `short_minutes`, `idle_kwh`. Integer counts must equal the daily row exactly and kWh within 1e-9, or it stops. Written by a fixer, checked by a separate verifier, before any F1 result is viewed.

#### 5.4 Grid carbon (V10–V12)

- **Source:** hourly average carbon intensity (direct emissions) for ERCOT and PJM from Electricity Maps via Rajini Wijayawardana's group if it arrives by 1 Dec; otherwise EIA-930 generation by fuel × EIA 2023 national factors (FAQ 74: coal 1,048, natural gas 435, petroleum 1,116, other/unknown 367 kg CO2/MWh; nuclear, hydro, wind, solar 0). The other source is a cross-check when available. eGRID2022 subregion rates are a sanity check only.
- **Profiles (main):** May 2024, built in UTC, converted to local time (ERCOT CDT, UTC−5; PJM EDT, UTC−4); EIA hour-ending H assigned to the hour starting H−1; weekday profile (22 days) and non-weekday profile (8 weekend days + Memorial Day, 27 May); each simulated hour priced by its hour of day and day type. BurstGPT hours are priced with this typical May 2024 day; the trace's own season is unknown. **Check (Azure):** exact intensity for the same UTC hours, 10–19 May 2024.
- **Stop rule (input only):** if a grid's May mean differs by more than 30% from its eGRID2022 rate (ERCOT about 350; PJM about 300–455 kg CO2/MWh), check before use.
- Data fixed and checksummed before any F1 result is viewed. Optional third grid CAISO only if it adds no delay (V15).

#### 5.5 Electricity and carbon

Per run and hour: `idle_kwh` = spare server-hours × 1.86 kW; `kg_co2` = `idle_kwh` ÷ 1000 × intensity. Not counted: PUE (×1.0), start-up, network and storage energy (V13). 2.7 kW is shown as the upper end of an absolute range (×1.45), not a robustness check (V14).

### v0.6 §6. Reading results

1. **Main result:** the reliability price curve, kWh and kg CO2 per grid at each level against **achieved** test-day reliability (resolves the C3 pause, V8).
2. **Main statistic:** the step cost between levels, read at achieved reliability by the v0.4 interpolation (two nearest points, never extrapolated). Not reached → "not reached". **Not separable (V22):** if two targets' achieved levels are closer than half their target gap, the step is reported as not separable.
3. **Where each dataset may speak:** Azure at 90–99% only; BurstGPT all levels, as an upper bound; overlap reported.
4. **Robustness (descriptive):** Azure: in total **and on both like test days**; BurstGPT: in total and on at least 75% of test days; otherwise "inconclusive".
5. **Grid and hour (main slide, V14):** the same electricity under both grids; the share of each step's extra carbon in each grid's dirtiest 25% of hours, as the bridge to F2 (future work).
6. **Units:** per test day, per 1,000 servers or shares; never a real datacenter's total.
7. **Openness (V22):** the talk and report say the original comparison was replaced after the check-in feedback, before any energy result was viewed.

### v0.6 §7. Suspended or retired

Suspended (kept in the log as "not run"): option C (sharing servers), the 2 × 2 × 2 table (#39), capacity grid, 5/15-minute lead, "AI more efficient" scaling, input/output-only checks, 6-hour blocks, trade-off curve, headroom ranking, day-of-week check, Alibaba, F3. Future work: F2, Chutes, FineServe, coding beyond 10 Dec. Retired: "headroom"; contract clause C3 and checks CHK-04, CHK-12–14 for F1 (contract amendment, D91).

### v0.6 §8. Budget, stop rules, timeline

- By 3 Dec (Azure): `src/hourly.py` with tests and verification about 2 hours of AI work; carbon profiles about 1 hour; 64 re-simulations, CPU, minutes; analysis and figures about 2 hours. No Colab GPU.
- By 10 Dec (BurstGPT): 2–3 AI days plus verification, after its own go.
- Stop rules: hourly ≠ daily; gaps in carbon profiles; carbon sanity range failed; fewer than 2 like test days. Stop and report before any result is viewed.
- Fixed dates: 3 Dec talk, 10 Dec report.


## Amendment v0.7 (margins that follow the day, approved 2 Dec 2026, D96)

Decided before any F1 result was viewed (the Tue 1 Dec first look did not take place). It replaces only the margin rule of v0.6 §5 for the **main** F1 runs; everything else in v0.6 stands.

1. **Main runs: a margin that varies within the day.** v0.6 kept one margin per run, the same all day (§5 item 5 above, interfaces §6). From D96:
   - **Azure (chat, coding): percent of forecast.** Planned demand per 5-minute interval = (1 + c) × forecast; servers on = ceil(planned ÷ server capacity). One c per reliability level, tuned on the tune day by bisection on a 0.001 grid. Every forecast must be positive, or the run stops. Reason: Azure has too few training days to learn an hourly error shape.
   - **BurstGPT: hour-of-day error shape.** margin[h] = c + e_h, with e_h the 99th percentile of copy-yesterday errors in hour h (trace clock) over the training days (`simulator.hour_of_day_shape`, the `control_hod` method), the same shape for both forecasters; one c per level tuned on the tune day (`simulator.search_margin`).
2. **Check:** the 80 Azure chat runs with one margin per day (D91) are kept and reported as a check: does the cost curve change when the buffer follows the day?
3. **Code and files:** `src/shaped.py` re-simulates from the saved forecasts (no new forecast; `src/simulator.py` not edited, V3) and writes `results/runs_shaped.csv` and `results/runs_shaped_hourly.csv`; `src/f1_analysis.py` reads them with `--runs` and `--hourly`. Hourly sums must equal the daily rows (§8 stop rule).
4. **Scope and approval (D96):** Azure chat 80 runs and Azure coding 60 runs (same grid as D91/D92); BurstGPT runs under D7 use the hour-of-day form. Budget 3 h and 300,000 tokens across all agents.
5. **Talk and report:** say plainly that the buffer follows the day (share of the forecast on Azure, hour-of-day error shape on BurstGPT), that this was decided before any result was seen, and that one-margin runs are the check.

## Amendment v0.8 (BurstGPT scope, 2 Dec 2026, D98 and D99)

Decided before any F1 result was viewed. It changes only the BurstGPT design (v0.6 §5.2); everything else in v0.6 and v0.7 stands.
- **Traffic:** conversation log only (not both log types of v0.6 §5.2.1), because on all traffic no test day passes the like-day rule (D2; board AI-72). This also matches the question (a chatbot service).
- **Days:** training cycle 1 (days 0–27, model frozen); like test days 32, 36, 41, 44 (stand-in dates 2001-02-04, 02-08, 02-13, 02-16), below D92's 8–10 and above the stop rule's 2. R5 passes these with `--like-days`.
- **Margin:** hour-of-day error shape (v0.7), run with `src/shaped.py --approval D98`.
- **Superposition check (§5.2.3): a next step.** The rate × k result is reported as an upper bound.
- **Chronos-2 on BurstGPT (D97):** for the 10 Dec report only, not the talk (Steven, D99).
- **Cut-off (D92):** if D5 and D7 are not run and checked by Wed 2 Dec 18:00 CST, BurstGPT is a next step in the talk and runs for the report.

## Outstanding choices (decided in D52, 12 Nov 2026; David and Steven may object, and an objection becomes a recorded amendment)

| Issue | Material? | Proposed answer | Owner |
| --- | --- | --- | --- |
| A1 which tokens | Material | Decided (D52): `weighted` (0.47 × input + output) in the main analysis; input-only and output-only as checks (evidence: `definitions.md` A1, coding output median 8 tokens) | Team |
| A3 reactive baseline | Minor | Decided (D52, minor items pass): leave out; named as a limitation in the proposal and report | Team |
| A4 second no-AI control (percentage of recent load) | Minor | Decided (D52, minor items pass): leave out unless time allows; `control_hod` is the control | Team |
| B2 server defaults | Minor | Decided (D52, minor items pass): off = 0 W; switching costs excluded; 1.86 kW from a training node (Steven to confirm); sharing assumes the same model on both services | Steven → Team |
| B3 PUE | Minor | Decided (D52, minor items pass): exclude and state it (Steven's evidence) | Steven → Team |
| C1 "add up / overlap" | Material | Decided (D52): the interaction number, saving(A+B) − saving(A) − saving(B), plus its 2×2 table, against copy-yesterday on separate servers, on the same test days | Team |
| C3 "AI more efficient" | Material | Decided (D52): forecaster energy only ÷2/÷10, with a note that scaling idle power too cancels out | Steven → Team |
| C4 CO₂ line | Minor | Decided (D52, minor items pass): one line with a stated grid factor, report only | Team |
| Comparable-reliability band | Material | Decided (D52, D-M4): band set by a pre-test check (tune 13 May, measure 14 May, copy-yesterday) before any test-day result is read; fallback 0.75%–1.5%; report all runs either way | Team |
| Decision rule for "which option wins" (§5) | Material | Decided (D52, D-M5): totals over folds, in-band only, win = lower total and lower in ≥3 of 4 folds (2 of 2 for the pool), otherwise inconclusive; same rule for headroom > 1 | Team |
| Using new observations (T2, T4) | Material | Decided (D52, D-M6): "fit once, then filter forward" for every model; same 3-step horizon for all | Team; Steven and David confirm feasibility for ETS/ARIMA and LightGBM/NN |
| Margin search and `control_hod` shape (interfaces §6) | Material | Decided (D52, D-M7): bisection on one scalar, negative allowed, 1/100 server resolution, David's always-feasible search; `control_hod` = training-day 99th-percentile hourly error shape + tuned level | Team; David implements |
| Validation batch before formal runs (contract v0.3) | Material | Decided (D52, R20): staged start. Chat fold 1 with copy-yesterday, LightGBM, NN and Chronos-2 first; their 99% versions in the first batch and `control_hod` together with copy-yesterday (needs only `naive_yday` forecasts) are an interpretation of D52, proposed; `ets` and `arima` join once written in `stat.py`; go/no-go and the Phase B decision not yet taken (D52) | Team |
| Point forecast for Chronos-2 | Minor | Decided (D52, minor items pass): median (0.5 quantile) | Reina |
| Alibaba token conversion | Minor (extension) | Decided by the AI (level 2, D53): the weighted form, rate × (w × mean input + mean output) per 6-hour window; open for Reina's veto until 2026-11-14T08:09Z or the H2 meeting, whichever comes first (decisions-waiting #8, R50) | Reina |
| Capacity value | Material | Decided (D52, D-IN1–D-IN4): Steven's parameters accepted; capacity and w stay labelled "estimate" with their ranges | Steven |
| ETS/ARIMA season (R21) | Material | Decided (D52): subtract a training-day hour-of-day profile, fit non-seasonal, add back; same in every fold | Steven |
| LightGBM/NN design and 99% versions (R23) | Material | Decided (D52): David's `ml.py` design approved; a 99% version takes its point forecast from its exact twin's saved file | David |
| Device per version (R06, T34) | Material | Decided (D52): copy-yesterday, control, ETS, ARIMA, LightGBM on CPU; NN and Chronos-2 on GPU; same Colab T4 runtime | Team |
| Counting waste (D-M10) | Material | Decided (D52): whole spare servers are the headline; fractional unused capacity is a check | Team |
| Development data (D-M9) | Material | Decided (D52): no test-day metric before a model's settings are committed | Team |
| Capacity variations (Block 3, T40) | Material | Decided (D52): 5-point grid ×2, ×1, ½, ¼, 1/10, margin re-tuned at each | Team |
| Company traces (Block 3, R35) | Material | Decided (D52): the same three setups for every trace, H100 TP2 w 0.37 / H100 TP8 w 0.47 / H200 TP4 w 0.61 | Reina |

## Independent review

**Reviewers:** David and Steven read this protocol by 10 Nov. Both took part in parts of the design, so this is not a fully independent walkthrough; we state that, and the H1 meeting acts as the challenge step.

**Findings:** *(to fill)*

## Final human decision

**Protocol decisions:** approved in D52 (12 Nov 2026). The document passes on a fresh verifier plus check_all (D53); that result is recorded by the coordinator, not here.

**Implementation scope and budget:** the people's remaining steps are the go/no-go for Phase A, with D-AP6 (result-viewing rule) and David's part of D-AP1 (test-day exposure) still open, and, later, the Phase B decision (contract).
