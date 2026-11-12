> **What this file is for:** the one place where everyone sees, at the same level of detail, where the project stands, every important decision an AI made or proposed (in plain language, with the question it may raise at the presentation), and every task with its owner, executor, authority level and checker. **New (10 Nov 2026):** added the "Where we are" summary and the "AI decisions you need to know" list, because AI-to-human handoffs were not reaching people clearly. AI-01 to AI-19 are all still proposed. The course announced the 19 Nov check-in format: AI-18 and check-in tasks T24–T27. AI-19 recommends no full life-cycle assessment. **11 Nov:** Chronos-2 trial approved (D50); the small-fleet wording was corrected (rounding adds noise, it does not hide differences); work from three AI sessions was merged into one board. **11 Nov (David's AI session):** a review of interfaces v0.4 found that the margin search could stop on valid data and that energy logs had no lead time; fixes proposed as interfaces v0.5 on branch `david/interfaces-v0.5-fixes` (AI-20, AI-21), plus one open question for H1 (margins under capacity variations).

# Task board

**Page view:** https://claude.ai/artifact/WoXhAJ4m3YKEX7CnjrXHnH, a read-only snapshot of this file. This file is the source of truth. The page is republished when the file changes.

**Draft.** Proposed in `cloud-forecasting/notes/multi-agent-workflow.md` and not yet approved by the team. Until it is, it is Reina's tracking sheet.

## Rules

- **Writing the board.** The coordinator (Reina for Block 1) keeps the board. Anyone may update the `status` and `evidence` of their own tasks. Effort columns for David and Steven are filled only after they agree (`workflow-field-log.md`, "Consent").
- **Done.** A task is **done** only when its verifier has passed it. Until then the producer may only set `submitted`.
- **Status values:**
  - `todo`;
  - `doing`;
  - `blocked (by Tx)`;
  - `submitted (commit)`;
  - `done (check id / note)`;
  - `cut (decision id)`.
- **Executor:**
  - `H` = human;
  - `AI` = AI agent;
  - `H+AI` = human directing their AI;
  - `CI` = automatic check.
- **Authority** (proposal §4):
  - `A` = team or human decides;
  - `B` = coordinator or verifier agent within approved rules;
  - `C` = producer acting alone, logged.
- **Effort** = time and tokens, labelled `m` (measured, with source), `e` (estimated) or `–` (unavailable or not recorded).

## Where we are (plain language; every AI session updates this before it ends)

*Last updated: 12 Nov 2026, by David's AI session (review round 2). Before that: 12 Nov 2026, by Steven's AI session (review round 1). Before that: 11 Nov 2026, by David's AI session (interfaces v0.5 proposal, below). Before that: 10 Nov 2026, by Reina's AI session, after David and Steven pushed their Block 1 work. Later the same day: Reina asked whether to add a life-cycle assessment (LCA); the AI recommends against a full LCA (AI-19, for the team to decide).*

- **Stage.** The research question is final (proposal v1.3). We are at the end of **Step 2: writing the experiment rulebook**. No experiment has started.
- **Today's goal (H1).** Freeze the rulebook, the file formats and the contract, then decide whether Block 2 starts tomorrow.
- **Ready: all Block 1 inputs now exist.**
  - **David:** demand data, the fold calendar, the simulator and package list. Merged into `main`; his 25 tests pass when re-run.
  - **Steven:** parameter values with sources (no placeholders left) and the energy-measurement rules, tested on a Colab T4. On branch `block1-steven`, not yet merged.
  - **Reina:** protocol v0.2, interfaces v0.3, contract v0.2, the Chronos-2 code (CPU-tested), and an independent review with 6 of 8 serious gaps fixed.
- **New from their work:**
  1. **The simulated fleet is small.** Chat needs only 4–8 servers, and rounding to whole servers adds about 12%, even for a perfect forecast. That floor is the same for every model, so it makes differences between forecasters noisier rather than hiding them. The fleet size follows from the assumed model (Llama 3.1 70B per 8×H100 node), not from Azure's real fleet. This is new decision D-M10. *(Corrected 11 Nov: the earlier text said rounding "may hide differences", which overstated it.)*
  2. **Steven proposes weighted tokens** as the demand measure. The AI now recommends this too (AI-16).
  3. **Steven needs three small changes to the file formats** (D-IN5).
- **Not ready:**
  - no copy-yesterday baseline run yet (awaiting approval);
  - the Chronos-2 Colab trial;
  - the latency factor source (ML.ENERGY data) has not been opened by a person. Reina checked the other two key sources on 10 Nov: the NVIDIA table reproduces Steven's capacity fit, and the paper's Table 1 shows 1.86 kW idle.
- **19 Nov check-in (new).** The course wants a 10-minute talk with all three of us on stage: team, idea, plan, status and each person's contribution, then feedback. Results are not required, so the talk no longer waits on Stage 2. Plan: `cloud-forecasting/checkin-2026-11-19.md`; own slides due 16 Nov, rehearsal at the 18 Nov meeting.
- **Next three steps:**
  1. H1 meeting: decide 41 items ([checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy)).
  2. If go: a test batch on chat fold 1 by 12 Nov.
  3. If it passes: a team decision to run folds 2–4.
- **New question (10 Nov): life-cycle assessment.** The AI recommends keeping the energy-only boundary and, at most, one "if the fleet shrinks" bound for manufacturing emissions in the Block 3 variations (AI-19). It does not change anything due at H1.
- **Review round 1 done (12 Nov, Steven's AI).** v0.6 checked: R04, R10, R11 verified; the ETS/ARIMA "update without refitting" claim is confirmed in the statsforecast 2.0.3 source and a run check (R05). 10 new issues (R13–R22). Two block Phase A and are new: **`stat.py`, `ml.py` and the runner do not exist yet** (R20), and **nobody has decided the season length for ETS/ARIMA** (R21, a decision for the people: with only 2 training days a 288-step daily cycle is not learned). Next: David's AI, round 1.
- **Review round 2 done (12 Nov, David's AI).** Verified Steven's R05, R14 and R15; **reopened R13**: CodeCarbon's CPU estimate is 8 W × (0.1 + 0.9 × load³), so between 0.8 and 8 W, not "8 W × load" (AI-25 corrected). Fixed in David's files: weighted demand now uses the weighted capacity (R02); results are written only from a committed tree (R07); seeds fixed (R08). **`ml.py` (LightGBM, NN) and the runner now exist** (R20, David's part), tested on made-up data only. The pinned packages install on Linux Python 3.13 (R22). **Still blocking Phase A:** `stat.py` (Steven; R09, R20, R25), the Colab T4 package check (a person runs `data/colab_env_check.py`), and the people's decisions R01, R03, R06, R12, R21 and new **R23** (the LightGBM and NN design, AI-26). Next: Reina's AI, round 3.
- **Meeting format (12 Nov):** the three AIs review in turns, using the rules and issue list in `cloud-forecasting/meetings/pre-block2-review.md` (AI-24). The list is seeded with 12 issues; 4 of them (R01, R03, R06, R12) are decisions for the people.
- **Interfaces v0.6 (12 Nov, Reina's AI session) is ready for a third check by Steven's AI**, on `block1-reina`. It builds on David's v0.5 and covers the before-Block-2 fixes T32–T38 (AI-23); T35 and T36 still need small code changes by David. - **Interfaces v0.5 (David's AI session, 11 Nov) merged into Reina's branch for review on 12 Nov, not yet agreed by all three.** It makes the margin search always find an answer and starts its grid at 0 (AI-20). It puts the lead time into energy file names and keeps one demand measure per results folder (AI-21). It also clarifies test-day bounds, 0 vs empty, `short_minute_pct` (a fraction), WAPE for 99% versions, net energy and `control_hod` headroom. Reina's AI re-ran the tests (39 of 39 pass) and checked the new margin search on 3,000 random cases with no failure. Remaining fixes before Phase A are T30–T38, the most urgent being to decide the demand measure before any forecast is run (T31). Fixes before Block 3 or H3 are T40–T46. Still open: if weighted tokens are chosen, `simulator.py` must switch to `capacity_tps_weighted` (David).
- **Biggest risk.** With so few servers, differences between forecasters are noisy, and more comparisons may be inconclusive. The protection is deciding how to count waste (D-M10) before any result is seen, and testing the capacity assumption with the ×½ variation (about 9–15 servers).

## AI decisions you need to know

**What goes here.** Every choice an AI made or proposed that does either of these:
- changes the project's progress or direction;
- is part of the research method, or could be asked about in the presentation.

**What does not go here:** routine coding, wording and formatting.

**Format.** One entry per decision, in plain language, at the same level of detail:
1. what was decided;
2. why;
3. what it changes;
4. a question we may be asked and the short answer.

**Status:**
- `proposed`: no human has accepted it yet;
- `confirmed`: by a named person, with the decision ID;
- `changed`;
- `reversed`.

Every human should be able to explain each `confirmed` entry. The team reviews all `proposed` entries at the next meeting.

| ID | Date | Decision (what, why, what it changes) | Likely question → short answer | Status | Where |
| --- | --- | --- | --- | --- | --- |
| AI-01 | 7 Nov | **Forecast 3 steps ahead, not 2.** At decision time the newest complete 5-min interval ends at that moment, so a target 10 min later is the 3rd interval ahead. Every model and the simulator must use this | "How far ahead do you forecast?" → 10 min of lead time = 3 five-minute steps after the last observed interval | proposed | interfaces §4, protocol §3.4 |
| AI-02 | 7 Nov | **Chronos-2 setup:** model revision pinned; its "exact" forecast is the median, and its 99% forecast is the 0.99 quantile from the same call, so both share one energy log | "Why the median, when the other models predict the mean?" → Chronos-2 outputs quantiles; margins are tuned afterwards anyway, so the difference is small and stated | proposed | protocol Outstanding choices, notes/block1-reina.md |
| AI-03 | 7 Nov | **Proposed answers to the open method choices.** Demand measured in input tokens (output as a check); "options add up" defined as saving(A+B) − saving(A) − saving(B); "AI more efficient" reported two ways; runs comparable if the shortage rate is 0.5–2%. *Partly superseded by AI-15 (band, C1, C3) and AI-16 (tokens).* | "Why input tokens?" → in the coding service output is tiny (median 8 tokens), and Microsoft's own capacity forecasting (SageServe) uses input tokens | proposed (decided at H1) | protocol "Outstanding choices" |
| AI-04 | 10 Nov | **Commissioned an independent AI review** of the rulebook. It found 8 blocking and 9 material gaps; the coordinator re-checked 3 of the 8 and they held | "How did you check your design?" → an independent reviewer with no part in the design walked through it before freezing, and the fixes were re-checked by a non-author | proposed (as a practice) | notes/h1-protocol-walkthrough.md |
| AI-05 | 10 Nov | **Rule for "which option wins", fixed before any results are seen.** Add up spare server-hours over the 4 test days, compare only versions at similar reliability, and call it a win only if A is lower in total *and* on at least 3 of 4 days; otherwise "inconclusive". The same rule applies to "is a bigger forecaster worth its electricity" | "With only 4 test days, how do you know a difference is real?" → we make no significance claims; a win needs consistency across days, and mixed results are reported as inconclusive | proposed | protocol §5 |
| AI-06 | 10 Nov | **Chronos-2 is named in advance as "the bigger forecaster"** in the headline comparison. Picking the best model after seeing test results would bias the answer | "Why Chronos-2 and not your best model?" → choosing after seeing results would bias the comparison; every model is still reported | proposed | protocol §5 rule 4 |
| AI-07 | 10 Nov | **"Fit once, then filter forward."** Each model learns its parameters from the training days only, but at forecast time it may use all data observed up to that moment, as a real system would. Without this, trained models would forecast up to 2 days ahead while Chronos-2 forecasts 10 minutes ahead, which is unfair | "Do your models see the test day?" → only data before each decision time, as in real operation; no parameter is re-learned on the tune or test day | proposed (David and Steven to confirm feasibility) | protocol T2/T4, interfaces §4 |
| AI-08 | 10 Nov | **How the safety margin is set.** On a separate tuning day, find the smallest extra capacity that keeps short minutes to at most 1% (14 of 1,440). The margin may be negative if a model over-forecasts. The no-AI control uses an hour-of-day margin whose shape comes from training days, with only its level tuned | "How do you make models comparable?" → each gets its own margin tuned to the same 1% shortage target on a day that is never used for testing | proposed | interfaces §6 |
| AI-09 | 10 Nov | **Test batch before the real runs.** First run everything on one fold (chat fold 1) by 12 Nov. The team then decides whether to run folds 2–4. This catches pipeline bugs before most of the compute budget is spent | "How did you avoid wasted runs?" → a small end-to-end batch first, then a recorded go decision | proposed | contract v0.2 phases |
| AI-10 | 10 Nov | **Compute budget split per person:** Colab minutes, expected / hard limit: David 300/750, Steven 150/350, Reina 100/250, repair 50/150. AI tokens and people-hours are estimates only, because nobody can measure teammates' AI usage | "How much compute did this take?" → reported from logs against this budget, labelled measured or estimated | proposed | contract v0.2 |
| AI-11 | 10 Nov | **What counts as a valid result.** Parameters with a sourced estimate count; placeholders do not. At least 80% of versions must reach the agreed reliability band, or we pause. Reruns must reproduce exactly (neural networks within 1%) | "Are your results reproducible?" → yes; each result row records its code version, and a non-author reruns one fold per model | proposed | contract C1–C7, project/stages/step-2-3-checks.yaml |
| AI-12 | 10 Nov | **Who checks whose work:** stat.py by David; ml.py by Reina; simulator by Steven; chronos.py by Steven; headroom by David | "Who verified the code?" → every module was checked by someone other than its author | proposed | contract assigned_roles |
| AI-13 | 10 Nov | **Proposed way of working with AI:** humans decide scope, methods, budgets and merges (A); AI coordinators and verifiers handle routine checks and routing (B); AI producers handle routine coding alone but log it (C). Includes automatic checks and a verifier AI on every merge | "How did you use AI in the project?" → AI wrote and checked code under rules; every method decision was taken by the team and logged | proposed | cloud-forecasting/notes/multi-agent-workflow.md |
| AI-14 | 10 Nov | **The task board, the field log and this decision list were created.** The field log records team members' effort only with their consent | — (process) | proposed | project/board.md, project/workflow-field-log.md |
| AI-15 | 10 Nov | **Recommendations for the H1 choices, three of which change earlier AI proposals.** (1) Reliability band: set it from a check on pre-test days only (tune on 13 May, measure on 14 May), falling back to 0.75–1.5%, instead of 0.5–2%, which lets a less reliable model win. (2) "AI more efficient": scale only the forecaster's energy and note that scaling idle power too cancels out, instead of reporting both. (3) "Options add up": the interaction number plus the 2×2 table behind it. Other recommendations follow the protocol v0.2 proposals | "Why not scale idle power too?" → if both fall by the same factor, saved ÷ used electricity does not change, so that variant shows nothing | proposed (decided at H1) | [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy) |
| AI-16 | 10 Nov | **After David's and Steven's work arrived, three things were added to the H1 decisions.** (1) The AI now recommends Steven's **weighted tokens** (0.47 × input + output) as the main demand measure instead of input tokens. The shared-server comparison mixes chat and coding, and only the weighted measure has one consistent capacity for both. Results stay close, because input is about 88% of chat's weighted demand. (2) New decision D-M10: **how to count waste** when chat needs only 4–8 servers. Recommended: whole servers as the headline, fractional unused capacity as a check. (3) New decision D-IN5: **Steven's three file-format changes.** | "Why weighted tokens?" → a server spends time both reading input and writing output; weighting by Steven's measured cost ratio gives one capacity that works for chat, coding and the shared pool | proposed (decided at H1) | [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy) D-M1, D-M10, D-IN5 |
| AI-17 | 10 Nov | **How headroom is computed, written into code before any result exists** (`src/headroom.py`, interfaces v0.4 §8). The forecaster's electricity per test day = one training run + the test day's forecasts, with every component (GPU, CPU, RAM) added and the median of 3 repeats. Tune-day energy is left out. Gross GPU energy is the main figure, net of idle draw a check. "AI more efficient" divides only forecaster energy by 2 or 10. Results whose energy mixes measured GPU with estimated CPU/RAM are labelled "mixed". **The Chronos-2 trial now forecasts only 14 May** (chat fold 1's tune day), because every later tune day is an earlier fold's test day | "Is the forecaster's training energy charged fairly?" → yes: training counts in full against every test day, which is conservative against bigger models; spreading it over several days is a stated alternative | proposed | src/headroom.py, interfaces §8, src/trials/chronos2_trial.py |
| AI-18 | 10 Nov | **Check-in talk built not to depend on results.** The course announcement asks for team, idea, plan, status and contributions, not finished results, so the 19 Nov talk is vision → method → plan and status → contributions → questions for the class, with each person presenting what they built. Only approved, non-author-checked numbers appear, labelled preliminary; feedback that would change the method goes through a recorded team decision, not on-the-spot edits. Changes D26's "check-in shows Stages 1–2" from a requirement to a bonus | "Why no results yet?" → we froze the rules before running anything; the first approved runs are on chat fold 1, and the full Stage 1–2 comparison is due 18 Nov | proposed | cloud-forecasting/checkin-2026-11-19.md, schedule.md |
| AI-19 | 10 Nov | **No full life-cycle assessment (LCA); manufacturing (embodied) emissions stay outside the boundary, with at most one optional bound.** Reina asked whether LCA could be included. A full LCA needs manufacturing emissions of the H100 serving nodes and of the forecaster's GPU, their lifetimes and utilisation, and grid carbon intensity. None of these is sourced yet, and the AI's unverified understanding is that published hardware figures differ widely by method. It also answers a different question: switching a spare server off saves electricity, but avoids manufacturing emissions only if the operator buys fewer servers over the years, which our day-level simulation does not model. One constant grid factor (C4) cancels in headroom (saved ÷ used electricity) and changes only absolute numbers. Proposed: keep the energy-only boundary and state the direction of each omission. Leaving out serving-side embodied emissions understates savings, which is conservative against forecasting. Leaving out the forecaster's embodied emissions understates its cost, which favours it. Optionally, as a Block 3 variation, add one "if the fleet shrinks" bound that converts saved server-hours to embodied emissions with one sourced figure per server-hour. Nothing due at H1 changes | "Why no LCA or embodied carbon?" → our savings are server-hours switched off, which avoid electricity, not manufacturing; manufacturing emissions are avoided only if fewer servers are bought, which we show at most as a labelled bound | proposed | this board; definitions B2, C4; notes/energy-accounting.md §6 |
| AI-20 | 11 Nov | **Margin search fixed so it always has an answer** (interfaces v0.5 §6, proposed). Shortage is checked per minute, and each minute gets one fifth of an interval's capacity. The old upper limit (largest 5-minute total) could leave a burst minute short even at the top of the range, so a valid run could stop as "infeasible". New limit: 5 × the busiest minute + any negative part of the forecast, which guarantees zero short minutes at the top. The search grid now starts at 0 rather than at −limit, so margins no longer shift when the limit changes; all earlier hand-checked test values are unchanged | "Could the margin search fail?" → no: at the top of the range every minute has enough capacity by construction, and the search returns the smallest margin on a fixed grid that meets the 1% target | proposed | interfaces §6, src/simulator.py, src/tests/test_simulator.py |
| AI-21 | 11 Nov | **Energy logs are kept per lead time; one demand measure per results folder** (interfaces v0.5 §1, §5, proposed). Forecasting at 5, 10 and 15 minutes are separate runs, but they wrote to one energy file, and headroom would have added them together. File names now include the lead, and headroom matches on it (older logs without a lead still work). Results for a second demand measure go in a separate results folder, since names do not carry it | "Is the energy you compare from the same setting as the savings?" → yes: headroom matches energy and savings on series, fold and lead time | proposed | interfaces §1, §5, src/headroom.py, src/tests/test_headroom.py |
| AI-22 | 12 Nov | **Recommendation: re-tune the safety margin at every capacity setting** (open item in David's interfaces v0.5 §6). Margins are tuned at full capacity today and reused at ×½ and ×2, so shortage drifts away from 1%. Spare servers would then mix two effects, a different fleet size and a different reliability. Re-tuning keeps every comparison at the same 1% target, which the study's "comparable reliability" rule needs. It also lets a wider capacity grid (proposed D-M11) be read as one curve. The cost is one extra re-tune per setting, on the tune day only, with no new forecasts | "Did the capacity variation change reliability too?" → no: the margin is re-tuned at each capacity to the same 1% target, so only the fleet size changes | proposed | board T40; interfaces v0.5 §6 step 8 |
| AI-23 | 12 Nov | **Interfaces v0.6 drafted for the third check (Steven's AI).** Four rules are new and could be asked about. (1) **Each model runs on one fixed device:** the statistical models and LightGBM on CPU, the neural network and Chronos-2 on GPU. Energy depends heavily on the device, and the CPU figures are time-based estimates. Team decides (T34). (2) **ETS and ARIMA use statsforecast's `forward()`**, which in the 2.0.3 source keeps the fitted parameters and only filters new data. (3) **Fixed random seeds** in every model. (4) **Headroom now carries both shortage rates**, so an out-of-band result is never read as valid, and negative headroom is reported as "no saving". The demand measure must also be decided, and the data rebuilt, before any forecast | "Did the CPU models and the GPU models get a fair energy comparison?" → each runs on the device it would plausibly use; GPU energy is measured and CPU energy estimated, and every result says which | proposed | interfaces v0.6 §1, §3–§5, §7, §8; src/headroom.py |
| AI-24 | 12 Nov | **Rules for the meeting's round-robin review.** The team chose to have the three AIs take turns checking and fixing every file that needs approval, until nothing blocks Block 2. The AI proposed these rules: the AI that fixes an issue never verifies it; AIs fix only implementation and wording, while anything that changes method or meaning goes to the humans; each AI changes only its own person's files; one AI at a time on `block1-reina`; stop when every blocking issue is verified by a non-fixer and every decision is made, with at most 3 rounds each and an issue reopened twice going to the humans; and AI verification is not approval | "How did you make sure the AIs' checks were independent?" → no AI verified a fix it made, every round was one logged commit, and the people approved the final versions | proposed (confirm at the start of the meeting) | cloud-forecasting/meetings/pre-block2-review.md |
| AI-25 | 12 Nov | **Review round 1 (Steven's AI): two new blockers and three energy-rule changes.** (1) The ETS/ARIMA code and the runner are not written yet, so the chat fold 1 test batch cannot run (R20). (2) The season length for ETS and ARIMA is undecided; with 2 training days, a daily cycle of 288 five-minute steps is not learned, so the people must choose: no daily cycle, remove an hour-of-day profile first, or daily cycle from fold 2 only (R21). (3) Energy rules changed in `notes/energy-accounting.md`: CPU energy is described as run time × (10 W RAM + a CPU estimate between 0.8 W and 8 W that rises with load), not a constant *(corrected in review round 2: the earlier text said "up to 8 W × load", but CodeCarbon uses 8 W × (0.1 + 0.9 × load³), R13)*; every version runs on the same Colab T4 runtime; the GPU idle baseline waits until the GPU is cool (<15 W) instead of a fixed 30 s pause (R13–R15) | "Are your ETS and ARIMA really not re-fitted on test data?" → yes, checked in the library source and by a run: parameters stay fixed and only the state is updated. "Is CPU energy measured?" → no, Colab gives no CPU sensor; it is a load-scaled estimate, and we label it so | proposed (R21 decided by the team; R13–R15 rules confirmed by another AI's round) | `cloud-forecasting/meetings/pre-block2-review.md` R05, R13–R22 |
| AI-26 | 12 Nov | **Review round 2 (David's AI): first LightGBM and neural-network forecasters and the runner, with a proposed design for the people to approve (R23).** (1) Both models see the same inputs, all known before the decision time: the last hour of 5-minute demand and the same interval one day earlier, each as a difference from the latest value, plus time of day. They predict the change from the latest value, so they can follow a level they never saw in 2 training days. (2) Settings are fixed in the code and never tuned (LightGBM 200 rounds; a 2×64 network, 500 epochs), with seed 0. (3) The 99% versions use the 0.99 quantile loss and also fit their exact twin to fill the point forecast, so their energy counts both fits (alternative: reuse the twin's point forecast). (4) The runner only runs with a recorded approval ID, only from a committed tree, never overwrites a result, and times training, tune-day and test-day forecasting separately | "How did you choose the gradient boosting and network settings?" → fixed before any run, small and standard, and never tuned on the tune or test day; the team approves them (R23) before the first run. "Why predict the change instead of the level?" → with only 2 training days the level on the test day can be outside anything seen in training; trees cannot extrapolate a level, but they can predict a change | proposed (R23 decided by the team) | `cloud-forecasting/src/models/ml.py` docstring; `meetings/pre-block2-review.md` R20, R23 |

## Block 1 (7–10 Nov) → H1

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | `interfaces.md` | Reina | H+AI | A to freeze | submitted (v0.3, `c1dc30d`) | — | 10 Nov | re-check of changed parts: not assigned | — | – |
| T02 | `protocol.md` | Reina | H+AI | A to approve | submitted (v0.2, `c1dc30d`) | T05, T06, T07 | 10 Nov | re-check of changed parts: not assigned | walkthrough `notes/h1-protocol-walkthrough.md` | – |
| T03 | Step 2–3 contract and check registry | Reina | H+AI | A to approve (Phase A only) | submitted (v0.2, `c1dc30d`) | T05, T06 | 10 Nov | re-check: not assigned | — | – |
| T04 | Independent walkthrough of T01–T03 (v0.1/v0.2) | Reina (commissioned) | AI (fresh subagent) | B | done (report, cycle 1; 3 of 8 blocking findings spot-checked) | — | 10 Nov | coordinator spot-check | `notes/h1-protocol-walkthrough.md` | m: 182k tokens, 6.1 min (harness) |
| T05 | `params.yaml` (capacity, w, idle power, sources) | Steven | – | C to produce; A for values that change results | submitted (`1412e4e` on `block1-steven`; no placeholders) | — | 9 Nov | Reina | — | – |
| T06 | `notes/energy-accounting.md` (walkthrough B1) | Steven | – | C to produce; A to adopt | submitted (`1412e4e` on `block1-steven`; confirmed on Colab T4) | — | 8 Nov | Reina | — | – |
| T07 | Data, `folds.csv`, simulator, `requirements.txt` (B8) | David | – | C | submitted (`0723488`, merged to `main`; 25 tests pass on re-run) | T05 | 10 Nov | Steven (simulator, CHK-06) | — | – |
| T08 | Chronos-2 trial on Colab GPU | Reina | H (Colab) | A to approve the run | approved (D50, 11 Nov); ready to run on Colab T4 | T06 | 10 Nov | Steven (energy labels) | CPU check done: 23–49 s per fold | – |
| T09 | Decide Outstanding choices (A1, C1, C3, band, decision rule, T2 rule, margin search, Phase A/B) | Team | H | A | todo (H1 meeting; checklist `cloud-forecasting/meetings/h1-2026-11-10.md`) | T02 | 10 Nov | — | — | – |
| T10 | Record whether test-day output was seen before H1 (M4) | Reina | H | A | todo | — | 10 Nov | — | — | – |
| T11 | Merge `claude/great-knuth-vgldxn` → `block1-reina` → `main` | Reina | H | A | todo | T09 | 10 Nov | — | — | – |
| T12 | Decide on the multi-agent proposal and workflow sync (proposal §6) | Team | H | A | todo | — | H1 or H2 | — | `notes/multi-agent-workflow.md` | – |
| T13 | Ask David and Steven for consent to field-log effort entries | Reina | H | A | todo | — | H1 | — | — | – |

## Block 2 (11–18 Nov), first tasks once H1 approves

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T20 | Phase A: chat fold 1, all 10 versions end to end | all | H+AI | C within approved Phase A | todo | T01–T03, T05–T07, T09 | 12 Nov | per contract pairs | — | – |
| T21 | Leakage and schema tests (CHK-02, CHK-07) | David (with Reina) | H+AI, CI | C | todo | T07 | 12 Nov | non-author reads output | — | – |
| T22 | Phase A report and formal-execution proposal | Reina (coordinator) | AI drafts, H approves | B drafts, A decides | todo | T20, T21 | 12 Nov | — | — | – |
| T23 | Phase B decision recorded in `decisions.md` | Team | H | A | todo | T22 | 12 Nov | — | — | – |

## Interface fixes before Block 2 (review of interfaces v0.4, updated 12 Nov after David's v0.5 branch)

David's branch `david/interfaces-v0.5-fixes` (`57b4863`, not merged) already proposes fixes for:
- the test-day bounds;
- 0 vs empty;
- `short_minute_pct` being a fraction;
- the point forecast for q99 versions;
- lead time in energy file names;
- one demand measure per results folder;
- separately timed tune and test passes;
- a margin search that can never fail (AI-20).

Reina's AI session re-ran all 39 tests on that branch (pass) and checked the new search on 3,000 random cases with bursts and negative forecasts (no failure; result is always the smallest feasible grid value). It is still a proposal pending agreement of all three, and Steven remains the assigned simulator reviewer.

**Must be done before Phase A** (chat fold 1, lead 10, capacity ×1):

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T30 | Agree interfaces v0.5 and D-IN5, then merge David's branch | Team, then Reina merges | H | A | todo | H1 | before T20 | non-author for each changed file | `david/interfaces-v0.5-fixes` | – |
| T31 | Decide A1; if weighted, switch the simulator to `capacity_tps_weighted`, rebuild `data/processed` with w = 0.47 and record the commit. No forecast may run before this | Team (A1); David (code, data) | H+AI | A, then C | todo | H1 D-M1 | before T20 | Steven | — | – |
| T32 | Add a `days` argument to the §4 `forecast()` signature (v0.5 has the rule but not the signature) and implement it in every module | Reina (wording); each module owner | H+AI | C | signature drafted in interfaces v0.6 (Reina); modules still to implement | T30 | before T20 | non-author per module | `chronos.py` already has it | – |
| T33 | Name the statsforecast method that updates ETS/ARIMA state without refitting; §4 still cites statsmodels, which is not installed | Steven | H+AI | C | drafted in v0.6: statsforecast `AutoETS.forward()` / `AutoARIMA.forward()`, checked in the 2.0.3 source; Steven confirms in `stat.py` | — | before T20 | Reina | `requirements.txt` pins statsforecast only | – |
| T34 | Fix the device of every version (CPU or GPU) in §5. State that CPU energy is a time-based CodeCarbon estimate (fixed wattage × run time) | Steven proposes; team decides | H | A | proposal in v0.6 §5 (statistical models and LightGBM on CPU; NN and Chronos-2 on GPU); team decides | — | before T20 | — | `notes/energy-accounting.md` §2 | – |
| T35 | `simulate()` refuses to write a row, or flags it, when the working tree has uncommitted changes (today it records only the commit hash) | David | H+AI | C | rule written in v0.6 §7; simulator change pending (David) | T30 | before T20 | Steven | `src/simulator.py` `code_commit` | – |
| T36 | Fixed random seeds for LightGBM and the neural network, stated in §4 (needed for contract check C7) | David; Reina adds wording | H+AI | C | rule written in v0.6 §4; seeds in `ml.py` pending (David) | — | before T20 | Reina | — | – |
| T37 | `headroom.csv` carries the shortage rate or an in-band flag, so out-of-band headroom is not read as valid; define what negative headroom means | Reina | H+AI | C | submitted: v0.6 §8 + `headroom.py` carry both shortage rates; negative headroom defined; test added (40/40 pass) | T30 | before T20 | David | `src/headroom.py` | – |
| T38 | Update stale references: protocol and contract cite interfaces v0.3; the header still says "frozen 10 Nov" | Reina | AI | C | submitted: protocol and contract now cite interfaces v0.6 draft | T30 | before T20 | — | contract line 43, protocol header | – |

**Before Block 3 or H3** (variations and sharing):

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T40 | Margins under capacity variations (v0.5 §6 step 8): re-tune per capacity scale (add `capacity_scale` to `tune_margin`) or report the drift. AI recommends re-tuning (AI-22) | Team; David implements | H+AI | A, then C | todo | — | before capacity runs | Steven | — | – |
| T41 | Pool versus coding training-window confound in the sharing comparison (walkthrough M1) | David | H+AI | C, A if the design changes | todo | — | H3 | Reina | `folds.csv` | – |
| T42 | Define "short" for the separate-server arm of the sharing comparison (walkthrough M8) | David | H+AI | A | todo | — | H3 | Steven | — | – |
| T43 | `run_id` keys for variations: w and capacity setup scenarios, output check, capacity grid (walkthrough M6) | Reina, David | H+AI | C | todo | D-M11 if adopted | before Block 3 | Steven | — | – |
| T44 | Write into §3 that w and capacity always change together; list Steven's extra `params.yaml` keys; say that input capacity assumes chat's output mix | Reina, Steven | AI | C | todo | — | before Block 3 | Steven | — | – |
| T45 | Make the step length a parameter in §0 and §4 (Alibaba data uses 10-minute steps) | Reina | AI | C | todo | — | before extensions | — | `src/common.py` already has it | – |
| T46 | Wording: one interval can be both short (per minute) and spare (5-minute average); forecaster energy is measured on a T4, idle power is an H100 node's | Reina | AI | C | todo | — | anytime | — | — | – |

## 19 Nov check-in

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T24 | Agree check-in outline, speakers, deck format and location | Team | H | A | todo | — | 12 Nov | — | `cloud-forecasting/checkin-2026-11-19.md` | – |
| T25 | Own slides and contribution line (David slide 3, Steven slide 4, Reina slides 1, 2, 5) | each | H+AI | C | todo | T24 | 16 Nov | cross-check at T26 | — | – |
| T26 | Assemble deck, fill status slide from this board, timed rehearsal (target 9:30) | Reina; all rehearse | H+AI | A for final deck | todo | T25 | 18 Nov | David checks Steven's slides, Steven checks Reina's, Reina checks David's | — | – |
| T27 | Record class feedback as a meeting note; decide which suggestions to take up | Reina | H | A | todo | check-in | 20 Nov | — | — | – |

## Open walkthrough findings not yet assigned to tasks

M1–M10 and the minor items in `notes/h1-protocol-walkthrough.md` §6 each have a suggested owner there. Turn them into board tasks at H1.
