> **What this file is for:** an independent walkthrough and challenge of the Step 2 protocol package (protocol v0.1, interfaces v0.2, Step 2–3 contract v0.1 and the Chronos-2 code) for the H1 meeting on 10 Nov 2026. **New:** it finds 8 blocking gaps. The biggest are that a new person could not run the energy and headroom steps, could not tune the hour-of-day control, would not know whether trained models may use tune- and test-day observations as inputs, and could not apply a decision rule for "which option wins". The contract also does not yet meet the Step 3 rules.

# H1 protocol walkthrough: independent verification and challenge

| Field | Value |
| --- | --- |
| Stage and contract version | Step 2 (protocol readiness); contract `project/stages/step-2-3-contract.yaml` v0.1 (draft, not frozen) |
| Artifacts and exact version | Branch `block1-reina`, commit `1501997`: `cloud-forecasting/protocol.md` v0.1, `cloud-forecasting/interfaces.md` v0.2, `project/stages/step-2-3-contract.yaml` v0.1, `cloud-forecasting/src/common.py`, `src/models/chronos.py`, `src/trials/chronos2_trial.py` |
| Producer | Reina (M3), with an AI assistant |
| Verifier / challenger / walkthrough | An AI subagent (Claude) that took no part in the design. It did not see earlier review findings beyond the repository files listed below |
| Independence and review limitations | The review is independent of the design but done by a single agent. It is a desktop walkthrough only: **no experiments were run, no model was downloaded and no data were fetched.** The only code run was tiny pure-Python/pandas checks of the fold calendar, `horizon_steps` and the timestamp continuity of the committed summary files. No demand values were printed. Library behaviour (Chronos-2 output shapes, the CodeCarbon fields) is inferred from the code and was not executed. Files that may live on other branches (`params.yaml`, `folds.csv`, `data/processed/`, the simulator, `notes/energy-accounting.md`, `requirements.txt`) were not in this commit and were not reviewed |
| Cycle number | 1 |

Line references are `file:line` at commit 1501997. Paths are relative to the checkout root, and `cf/` is short for `cloud-forecasting/`.

## Summary for the meeting

**Decision-readiness verdict: not ready (fail).** The protocol is clear and well structured. The horizon fix is correct. The code respects T1 for Chronos-2. But eight gaps block "protocol ready for implementation" under docs/step-2.md, which says material unresolved choices block readiness. Most of them are cheap to fix: one to three sentences or a formula each. Separately, the five items marked Material under "Outstanding choices" must be decided at H1. Until they are, they also block readiness by rule.

### Blocking for H1 (must fix before protocol-ready)

| # | Finding | Where |
| --- | --- | --- |
| B1 | **Energy accounting cannot be executed.** §3.7 and interfaces §5 defer to `notes/energy-accounting.md`, which is not in this commit. What `kwh` means is undefined. The trial writes **GPU-only NVML** kWh as `measured`. CPU-only models (LightGBM, ETS and others) would get a **CodeCarbon total** (an estimate for CPU and RAM, which also includes GPU draw when a GPU is present; this is an inference from CodeCarbon's design, not tested). Headroom would then divide unlike quantities. The protocol also never says how training energy (one fit per fold) and forecast energy (which covers *two* days, tune and test) are divided into a "per test day" denominator (B4/B5 are still open in workflow.md). Model-load energy is timed but never logged | cf/protocol.md:63, cf/interfaces.md:120, :178; cf/src/trials/chronos2_trial.py:67, :104 |
| B2 | **Margin tuning is under-specified, and for `control_hod` it is ill-defined.** "Smallest margin with ≤1% short minutes" works for a scalar. For 24 hourly margins there is no single "smallest" vector. The literal per-hour reading (≤1% of 60 minutes) forces **zero** short minutes per hour. For all modes the search domain is not stated (may exact-goal margins be negative? only q99 says so), nor the resolution or tie rule. The integer cut-off (≤14 of 1,440 tune-day minutes) and the search algorithm are also unstated | cf/protocol.md:61; cf/interfaces.md:125–129, :138 |
| B3 | **There is no rule for deciding "which option wins".** The protocol does not say how the 4 folds combine into the main result (sum of spare server-hours? mean? per-fold ranks?). It gives no rule for ties or noise with n = 4 test days (2 for the pool), and no rule for how runs outside the reliability band enter the ranking. Positive, negative and inconclusive readings are not set in advance, which docs/step-2.md requires. Results will be readable as they arrive after H1 (§5), so this must be fixed first | cf/protocol.md:28–34, :55, :90 |
| B4 | **It is unclear whether trained models may use new observations.** T1 lets every model use all data with `interval_start < decision_time`. T2 forbids *refitting*. It does not say whether ETS, ARIMA, LightGBM and the NN may **update their state or lag inputs** with tune- and test-day observations without refitting, as Chronos-2 does through its growing context (chronos.py:42). One reading gives 3-step-ahead forecasts. The other gives forecasts up to 2 days ahead from the end of training. The ranking would differ hugely. T4 ("any scaling fitted on training days only") also conflicts literally with Chronos-2's per-window normalisation of its context, which uses tune- and test-day history. That is not a leak, but the wording must allow it | cf/protocol.md:78–81; cf/interfaces.md:97–100; cf/src/models/chronos.py:42 |
| B5 | **Two "frozen" interface specs disagree.** schedule.md §Interfaces is "frozen at H1". It has different forecast columns (no `horizon_steps`), different energy columns (no `repeat`, `tool` or `timestamp_utc`) and different `runs.csv` columns (`fleet_scale`, `train_kwh`, `forecast_kwh`, `energy_method`). interfaces.md says energy is *not* in `runs.csv`. block1/README.md:27 still names schedule.md as the fallback. One sentence must say that interfaces.md v0.2 supersedes it | cf/schedule.md:57–62; cf/interfaces.md:168; cf/block1/README.md:27 |
| B6 | **The contract mixes Step 3 validation with formal execution.** It authorises all 40 core runs directly (objective, C1). docs/step-3.md and shared-controls §2 require a representative-first batch, then a separate human formal-execution decision after Step 3 results. The contract also has no batch plan, per-person sub-budgets, progress windows, checkpoints, or save/recovery and retry rules (Colab timeouts are a known risk, D49) | project/stages/step-2-3-contract.yaml:8–12, :39–83, :84–101 |
| B7 | **Contract acceptance checks are not all measurable or reachable.** C1 needs `params_status = verified`, but `params.yaml` allows `estimate`, and `runs.csv` only defines `verified`/`placeholder`, so a sourced estimate can never pass. C3 says "most runs" without a number. C2 checks only T1, not T2–T9. There are no checks for the simulator (worked hand example), headroom, file schemas or reproducibility tolerance (NN/GPU non-determinism). The thresholds do not change under the pre-approved cuts (dropping the NN leaves 32 rows, not 40). `check_ids` are empty and there is no check registry | contract:44–83; cf/interfaces.md:62, :164 |
| B8 | **H1 inputs are missing from the reviewed commit.** `params.yaml` (capacity, w, idle power), `folds.csv`, `data/processed/`, the simulator, `requirements.txt` and `notes/energy-accounting.md` are not in commit 1501997. The code falls back to Block 1 stand-ins (common.py:11–33). Capacity is still a Material open choice. They may exist on other branches, which were not reviewed. The team must confirm the exact versions at H1 before freezing | cf/protocol.md:47, :144; contract:23–28, :113–115 |

### Material, but approvable at H1 with an owner and deadline (details in §3)

M1 the pool's training window is confounded with the separate-server arm · M2 the weighted-token capacity has the wrong unit · M3 a fleet-scale and rounding check for the capacity value · M4 test-day exposure before H1 (Chronos-2 CPU run on folds 1 and 4; copy-yesterday fold 1) · M5 no development-data rule while Block 2 code is written · M6 `runs.csv` keys cannot hold variations or the A1 output check · M7 B1 (whole-server counting) and B2's idle power are decided without being listed for approval · M8 the "separate" arm's reliability is not defined for the sharing comparison · M9 verifier pairings per artifact are not assigned · M10 the amendment rule says "redo" rather than "preserve originals".

## 1. Executability walkthrough (protocol §3, step by step)

What a new implementer would have to guess. **G** = must guess; **OK** = executable as written.

| §3 step | Status | Guesses required |
| --- | --- | --- |
| 1 Series | G | `demand_measure` (A1) is undecided. `data/processed/` does not exist. The committed summaries use `conv`/`code` names, have no `demand_tokens` column, and use timestamps without `Z` (e.g. `2024-05-12 00:00:00`), against interfaces §0. The pool is said to be the row sum of chat and coding, but its 1-min shortage check and capacity scale are not stated. **How a 5-min decision maps to 1-min checks** is only implied (servers fixed for the five minutes `[T, T+5)`; cf/workflow.md:35 says so, interfaces §6 does not) |
| 2 Folds | OK (fallback) | Checked by running `common.fold_days`: chat tests 15–18 May, coding 13–16 May, pool 15–16 May, each fold 576 targets (tune + test day). This matches interfaces §2 and D46. The pool's "drop fold 1" check is not stated in the protocol (workflow.md:47 says "keeps only the second") |
| 3 Versions | G | The `naive_yday` formula is never written down (the value at `T − 24 h`? at 5-min resolution?). There is no rule for the `point_tokens` of `lgbm_q99`/`nn_q99` if they are trained only on the quantile loss, which WAPE needs (interfaces:163). How the runner finds each version's module (merged `VERSIONS` dicts?) is not stated. The NN architecture and the LightGBM features (lags, calendar) are not specified, so T3 "fixed in the code" points to code that does not exist yet |
| 4 Forecast | OK | `horizon_steps = lead//5 + 1` is correct. I checked it by walking the time: decision `t = T − lead`, last known interval starts at `t − 5`, so the target is 2/3/4 steps ahead for leads 5/10/15. Whether non-Chronos models may use new observations is unclear (B4) |
| 5 Margin | G | B2: domain, sign, resolution, algorithm, the hour-of-day definition, and whether the tune-day forecasts come from the same fit as the test day (implied by T2) |
| 6 Test | G | How runs are aggregated across folds (B3). `short_minute_pct` is a share or a percent? (the name says pct, the table says "share") |
| 7 Energy | G | B1: the accounting file is missing; NVML gross vs net of idle draw; whether CPU models are also measured on the Colab GPU machine and how; what counts as "train" for zero-shot Chronos-2; how the GPU type is handled if Colab assigns a different one between sessions (contract:92 lists this as uncertain but gives no rule) |
| 8 Headroom | G | `src/headroom.py` does not exist (expected at Block 2). The denominator's time window is unclear (B1). How headroom "across fleet size and AI efficiency" is computed is not given: the formula for re-scaling, and whether fleet size is subsampling (§3.9) or the proposal's "1 to 1,000 servers" (proposal.md:63). Subsampling can only make the fleet *smaller* |
| 9 Variations | G | The C3 rescaling rule is pending. The subsampling unit (requests) and the fractions and seeds are not listed. The weighted capacity unit is wrong (M2) |
| 10 Extensions | G (allowed) | The protocol says to write adjustments here before running. Note that `common.horizon_steps` hard-codes 5-min steps (common.py:63), so Alibaba's 10-min data would give 3 steps, not the 2 that §3.10 states |
| Formulas (interfaces §6) | Mostly OK | `servers_on`, short minute, `spare` and `idle_kwh` are well defined. **Inconsistency:** shortage uses 1-min peaks, but `spare` uses the 5-min average, so an interval can be both short and "spare". This is acceptable if stated. workflow.md:17 and :57 write `⌈forecast ÷ capacity + margin⌉` (margin in servers), which conflicts with interfaces (margin in tokens) |

## 2. Consistency across documents

| Item | Finding | Severity |
| --- | --- | --- |
| Horizon | protocol §3.4, interfaces:92, workflow:56 and common.py:63 all use `lead//5 + 1`. Consistent | — |
| Test days and fold calendar | protocol:55, interfaces:50, D46 and the common.py fallback agree (checked by code) | — |
| 10 versions / 30 configurations / 100 fits | proposal:61 (30 = 3 × 10), schedule H4, D34, D36 (100 fits) and workflow:79 agree. Consistent | — |
| Interface columns | schedule.md:57–62 vs interfaces.md (B5) | Blocking |
| Interfaces version | protocol:1 and contract:23 cite interfaces **v0.1**, but the reviewed file is v0.2 | Minor |
| `params_status` values | interfaces:62 has 3 statuses, interfaces:164 has 2, contract C1 needs `verified` (B7) | Blocking (contract) |
| Reliability claim | workflow:58 says "every version reaches exactly the same reliability". The protocol uses a band and reports the rate reached | Minor (fix workflow wording) |
| 1% budget | workflow:1 and :45 treat 1% as pooled across 4 test days (≈58 min). The protocol tunes per fold on one day (≈14 min) and checks per run. Which is the reported reliability? (feeds B3) | Material, part of B3 |
| A1 default | definitions.md:51 still says "Main analysis: output tokens only". The protocol proposes input; interfaces defaults to input | Minor until A1 is decided; update definitions after H1 |
| Margin formula | workflow:17, :57 vs interfaces:137–142 | Minor |
| Open decisions list | workflow:83–89 lists B1, B4 and B5 as open. They are missing from the protocol's Outstanding choices but implicitly decided (spare formula; per-test-day headroom) | Material (M7) / part of B1 |
| Amendments | protocol:127 "affected runs are redone", vs AGENTS/Step 4: preserve originals; minimal, approved reruns | Minor (M10) |
| Contract scope vs protocol | The contract covers chat only. The protocol's A1 "output as a check" has no slot in either the Block 2 or the Block 3 scope | Material (M6) |
| Recipient requirements | contract:132 points to the archived bread project (`archive/bread-albert-heijn/sources.json`); README:20 says archive files are not used unless a live file says so | Minor |
| Data timestamp format | summaries use `YYYY-MM-DD HH:MM:SS`; interfaces:11 asks for ISO with `Z` | Minor (parsing with `utc=True` works) |

## 3. Time-leakage and validity (T1–T9) and the code

**Static checks of the code** (inferences, not executions of the model):

- **T1 respected in chronos.py.** The context is `y[y.index < decision]` (chronos.py:42), with `decision = T − lead`. The code raises an error if the last context interval is not `[t−5, t)`. The horizon index `q[0, h−1, ·]` (chronos.py:56) picks the target step, *assuming* `predict_quantiles` returns `(n_variates, h, n_quantiles)` per series. I did not execute this; it should be confirmed once on Colab by checking `q.shape`.
- **The context grows into the tune and test days.** When forecasting the test day, Chronos-2 uses tune-day and earlier test-day actuals. This is allowed by T1 and is not a leak, but it makes B4 decisive for fairness.
- **`target_intervals` assumes the test day directly follows the tune day** (common.py:56). It would silently include extra days if `folds.csv` ever had a gap. Minor.
- **Fallback ignores `demand_measure`.** `chronos.forecast` calls `load_demand(series)` with the default `input` (chronos.py:31). If A1 chooses output and the fallback is still active, Chronos-2 silently uses input. Minor (fallback only).
- **Pilot forecasts are written to the formal paths.** The trial writes to `results/forecasts/chronos2_*` (trial:95–96). Block 2 output could overwrite them or be confused with them, even though protocol §6 says these are not results. Minor: write to `results/trials/`.
- **Energy logging.** NVML integrates whole-board power, idle draw included (trial NvmlEnergy). `kwh` falls back to the CodeCarbon total only when NVML is absent (trial:104), so the meaning of the column depends on hardware (B1). The model load (trial:67) is timed but not logged.
- **CodeCarbon country is USA** (trial:79). Fine for kWh, irrelevant unless C4's CO₂ line uses it.

| Rule | Assessment |
| --- | --- |
| T1 | Correct and implemented for Chronos-2. Other models: not yet written |
| T2 | Needs the clarification in B4 |
| T3 | No development-data rule (M5). Block 2 developers will debug LightGBM and the NN on fold data that includes test days |
| T4 | The wording conflicts with per-window normalisation (B4) |
| T5 | Fine as stated, given B2 is fixed |
| T6 | Fine |
| T7 | **Confounded** (M1). For test day 15 May, the pool (fold 1) trains on 12–13 May, but coding (fold 3) trains on 10–13 May. The separate-server arm gets 2 more training days, which biases the sharing comparison against the pool. Confirmed with `fold_days` |
| T8 | Fine. List the fractions and seeds |
| T9 | Fine |

**Test-day exposure before H1 (M4).** notes/block1-reina.md:18 reports CPU runs of the full fold 1 and fold 4, which forecast test days 15 and 18 May. Kickoff approval of the two Block 1 runs is still listed as a missing prerequisite (contract:115) and is not in decisions.md. Protocol §5 permits only "the two approved Block 1 checks". Impact is probably low, since only wall time was reported. Record in decisions.md whether any forecast values or errors were viewed. Do the same for David's copy-yesterday fold-1 run, which produces a real test-day 15 May result before the band and margins are frozen.

## 4. Contract versus template and Step 2/3 rules

Fields present: every field in templates/stage-contract.yaml exists. What is missing or weak before freezing:

1. **Stage structure (B6).** Split it into (a) Step 3: one representative batch, e.g. chat fold 1, every module end to end, with pass criteria; then (b) a formal-execution decision, which could be taken at the H2 meeting, for the remaining folds. The current objective approves execution on results that do not yet exist (shared-controls §2).
2. **Acceptance checks (B7).** Make C3 numeric. Add checks for T2–T9, the simulator on a worked example, the headroom formula, file schemas, and reproducibility tolerance. Make C1 depend on the cut order. Define `params_status` for `estimate`. Fill `check_ids` and a check registry.
3. **Budget.** `expected_tokens` and `hard_tokens` are null with no estimate. Shared-controls §5 requires a conservative estimate and per-call limits when telemetry is missing. The derivation of 600/1,500 min is not shown, and NN time is unknown. People-hours, called "the main cost" at contract:88–90, have no budget. `review_reserve` "20% of team time" has no base figure. There are no per-person sub-budgets.
4. **Stop and progress rules.** The protocol's stop and pause rules (§7, §9) are not referenced. There is no definition of "effective progress", no rate windows, no retry rule for a single transient fault (Colab disconnects), and no save points.
5. **Roles (M9).** "Cross-review per schedule.md" names no pairs. Use the role-assignments template: who verifies `stat.py`, `ml.py`, `chronos.py`, the simulator, and `headroom.py`. The challenger "Team at H3" is not independent of authorship.
6. **Authorisation.** `freeze_record` and `human_authorization` are empty (expected before H1). The H1 approval needs an authorisation record that covers exact versions, scope, budget and expected outcomes, not only the boolean.
7. **Input versions.** Give commit hashes for the protocol, interfaces, `params.yaml` and `requirements.txt` at freeze. Fix "interfaces v0.1". `entry_route: C`: I could not confirm what route C means from templates/project-brief.md (no match found), so this is unverified.

## 5. Challenge: Outstanding choices marked Material

These are options and evidence for the team to weigh. They are not decisions.

| Choice (proposed) | Strongest objection or rival option | Evidence that would settle it |
| --- | --- | --- |
| **A1: input tokens main, output as a check** | For chat, decode (output) and KV memory may be the binding constraint even though input volume is 15× larger. Input-only could misstate the bottleneck there, just as output-only does for coding. *Rival:* the weighted measure as main (needs w), or the binding constraint per service. A per-service choice complicates pooling | With the sourced prefill and decode throughput on the same hardware (checklist items 8–9): compute input_tokens/prefill_tps vs output_tokens/decode_tps per interval and see which needs more servers for each service. This needs only parameters and weekly descriptive statistics, not test-day results |
| **C1: interaction = saving(A+B) − saving(A) − saving(B)** | The baseline is unspecified (separate `naive_yday`?). Savings are measured at different reached shortage rates. There are 3 levers but the pairs are not named. The sign convention is not given. The sharing arm has only 2 test days and the M1 training-window confound. *Rival:* a pre-registered 2×2 table per pair, without one summary number, or a ratio form | A definitional decision, plus the M1 and M8 fixes. No data are needed |
| **C3: report both forecaster-only and forecaster + idle ÷2/÷10** | If idle power and forecaster energy are both divided by k, **headroom = saved ÷ extra does not change**, so the "both" variant adds nothing unless capacity (tokens/s per server) also changes with efficiency. Scaling only the forecaster favours bigger models (definitions.md:306) | Steven's C3 evidence: does an efficiency gain (e.g. Epoch's FLOP/s per W) raise serving throughput per server, idle power, or both? Then a stated rescaling formula |
| **Comparable-reliability band 0.5%–2%** | A 4× range in shortage is wide. Spare server-hours fall steeply as allowed shortage rises, so a run at 2% can beat one at 0.5% only because of reliability. *Rivals:* a narrower band; report each version's spare-vs-shortage curve on the test day as a **diagnostic only**; or rank by fold-wise wins | Estimate how far shortage moves from tune day to test day using **only pre-test days** (e.g. chat: tune on 13 May, evaluate on 14 May with copy-yesterday) before H1, without touching test days. Set the band from that spread |
| **Capacity value (pending source)** | Weekly means from definitions.md imply about 74k input tokens/s for chat and 70k for coding. Peaks are ×1.74 and ×3.42. If one server handles tens of thousands of input tokens/s, the chat fleet is only a few servers, and rounding by `ceil` would dominate spare server-hours, washing out forecaster differences (M3). This is an inference: the capacity value is unsourced. Subsampling cannot reach "1,000 servers" (proposal:63) | Once a value is sourced: compute the implied servers at mean and at peak before the freeze. If fewer than about 10, decide whether to report proportional waste (B1 option) as well |

Items marked Minor where I disagree: **B2 idle power** (1.86 kW from a *training* node). `idle_kwh` and so **headroom scale linearly with `idle_kw`**. Whether headroom is above 1, which is RQ2's headline, therefore depends on this value. That makes it Material for RQ2, though not for the RQ1 ranking (M7). **Point forecast = median** for Chronos-2, while other models fit the mean: this is minor because margins are tuned anyway, but state it as a difference in the "exact" goal.

## 6. All findings, classified

| ID | Severity | Finding | Location | Observable repair condition | Suggested owner |
| --- | --- | --- | --- | --- | --- |
| B1 | Blocking | Energy accounting undefined; `kwh` semantics; per-test-day apportioning | protocol:63; interfaces:111–120, :178; trial:67, :104 | `notes/energy-accounting.md` committed and referenced by version; `kwh` defined (components, gross/net); headroom window formula written | Steven + Reina |
| B2 | Blocking | Margin search and the hour-of-day definition | protocol:61; interfaces:125–139 | Algorithm, domain, sign, resolution and tie rule written; `control_hod` objective defined | David |
| B3 | Blocking | Aggregation across folds and decision rule | protocol:28–34, :90 | Main statistic, tie/noise rule and band handling written before any post-H1 viewing | Team |
| B4 | Blocking | State updating vs refitting; T4 wording | protocol:79–81; interfaces:97–100 | One rule for all models; T4 reworded | Reina; Steven and David confirm |
| B5 | Blocking | schedule.md interfaces vs interfaces.md | schedule:57–62; block1/README:27 | Precedence sentence, or schedule section replaced by a link | Reina |
| B6 | Blocking | Contract bundles formal execution; no batch/save/recovery plan | contract:8–12, :84–101 | Step 3 batch plus formal-execution decision point; checkpoints, sub-budgets, retry and save rules | Reina |
| B7 | Blocking | Unmeasurable or unreachable acceptance checks | contract:44–83 | Numeric thresholds; `params_status` mapping; added checks; conditional counts | Reina |
| B8 | Blocking | H1 inputs absent from the reviewed commit | protocol:47; contract:23–28 | Exact versions of `params.yaml`, `folds.csv`, `processed/`, simulator, `requirements.txt` recorded | David, Steven |
| M1 | Material | Pool vs separate training-window confound | protocol:84 (T7); common.py fallback | Same `train_start` (12 May) for coding in the sharing comparison, or the confound stated | David; before H3 |
| M2 | Material | Weighted tokens are in output-equivalents (w = c_in/c_out, definitions.md) but use `capacity_tps_input` | interfaces:33, :71 | Use `capacity_tps_output`, or redefine w | Steven; before Block 3 |
| M3 | Material | Fleet-scale/rounding check for capacity | protocol:144 | Implied server counts reported at freeze | Steven; H1 |
| M4 | Material | Test-day exposure before H1; kickoff approval of runs not recorded | notes/block1-reina:18; contract:115 | decisions.md entry: what was run and seen | Reina; H1 |
| M5 | Material | No development-data rule while Block 2 code is written | protocol:80, :92 | Rule: development uses training and tune days only; no test-day metrics before hyperparameters are committed | Reina; 11 Nov |
| M6 | Material | `run_id` and keys lack `demand_measure`, fleet and efficiency variation; A1 output check unscheduled | interfaces:150–157 | Variation key added; output-check runs placed in scope | Reina, David; before Block 3 |
| M7 | Material | B1 (whole servers) and idle power not listed for approval; B2 idle power affects RQ2 | protocol:131–145; interfaces:144 | Added to Outstanding choices and decided | Team; H1 |
| M8 | Material | Sharing reliability definition (per service vs pooled minutes) | protocol:84; interfaces §6 | Definition written | David; before H3 |
| M9 | Material | Verifier pairings not assigned | contract:105–106 | Role-assignment record | Reina; H1 |
| M10 | Minor | "All affected runs are redone" vs preserving originals | protocol:92, :127 | Wording aligned with Step 4 | Reina |
| m1 | Minor | `horizon_steps` hard-codes 5-min steps | common.py:63 | Step length as a parameter | Reina |
| m2 | Minor | Fallback ignores `demand_measure` | chronos.py:31 | Pass it from `params.yaml` | Reina |
| m3 | Minor | Pilot forecasts written to formal paths | trial:95–96 | Write to `results/trials/` | Reina |
| m4 | Minor | Assumes tune and test days are consecutive | common.py:56 | Build from the two days explicitly | Reina |
| m5 | Minor | `naive_yday` formula, WAPE for q99-only models, version→module registry not written | interfaces:102, :163 | One line each | Steven, David |
| m6 | Minor | v0.1 vs v0.2 references; workflow "exactly the same reliability"; workflow margin formula; definitions A1 text; timestamp format; archived recipient reference | see §2 | Text fixes | Reina |
| m7 | Minor | Chronos-2 output shape assumed, not confirmed | chronos.py:53–56 | One shape assertion on the Colab run | Reina |

## Checks performed

- Read in full: protocol.md, interfaces.md, the contract, common.py, chronos.py, chronos2_trial.py, README, proposal, schedule, workflow, definitions, block1/README and M3, notes/block1-reina, data/README, the data-review checklist, decisions.md D34–D49, AGENTS.md, docs/step-2.md, step-3.md, shared-controls.md, and the two templates.
- Ran (pure Python/pandas, local files only): the `fold_days` and `target_intervals` fallback for all series and folds (dates and 576 targets each); `horizon_steps` for leads 5/10/15, plus an independent time walk; timestamp-only continuity of the four committed summary files (regular 5-min and 1-min steps, the expected date spans, 2,016 and 10,080 rows). **No demand values, forecasts or results were computed or viewed.**
- Not done: running any model, the simulator, NVML or CodeCarbon; reviewing other branches.

## Unresolved challenger objections

These are §5 items for the team to decide. None is a verified pass.

## Resources used (estimated, not metered)

About 25–30 minutes wall time for this subagent. About 110k tokens (input + output), an **estimate**: no telemetry was available.

## Next action

At H1: fix B1–B8, which are mostly short text additions plus the contract restructure. Decide the five Material Outstanding choices plus M7. Assign owners and deadlines for M1–M9. Then a reviewer who did not write the fixes should re-check only the changed sections, not repeat this whole walkthrough.

## Coordinator note (added when committing)

- **Resource use, measured by the harness:** 182,428 subagent tokens, 17 tool calls, 6.1 minutes. This supersedes the reviewer's own estimate of ~110k tokens and 25–30 minutes.
- **Spot-checked by the coordinator session against commit 1501997:** B1 (`notes/energy-accounting.md` is absent), B5 (`schedule.md` "Interfaces (frozen at H1)" lists its own columns separately from `interfaces.md`) and B6 (the contract objective covers all 10 versions × 4 folds, with no first batch). All three are confirmed. The other findings have not been re-verified.
- **Independence:** the reviewer had no role in the design. It is an AI review, not a human one. The team's H1 discussion remains the challenge step.
