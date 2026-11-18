> **What this file is for:** one 30–40 minute read that gets David, Steven and Reina to the same understanding of the whole study before the 19 Nov check-in and the later presentation: the story, how the experiment runs, every key decision in plain language (D52 to D86), what we do and do not claim, the numbers to know with their source files, likely questions, and a 16-question self-test. **New (17 Nov 2026, Reina's AI):** written at Reina's request so that information is fully aligned; it contains no Phase A result number, it replaces nothing (the decision records and `project/explainers.md` stay the sources), and where it is simplified the source is named so it can be checked.

# Alignment guide: THE CHILI 🌶️ (cloud forecasting study)

**How to use it.** Read it once start to finish (30–40 minutes), then do the self-test in section 8 without looking. Anything you cannot answer, open the file named next to it. If something here disagrees with a decision record (`project/decisions.md`) or the protocol (`cloud-forecasting/protocol.md`), the record wins; tell Reina's AI so this guide is corrected. **Status date: 17 Nov 2026.**

## 1. The story in five minutes

**The problem.** AI services such as chatbots run on GPU servers, and a server takes minutes to start. So providers cannot wait for users to arrive: they forecast demand and switch servers on in advance, plus a safety margin. Servers that are on but not needed still draw power (about 1.86 kW for an idle eight-GPU H100 server), while too few servers make users wait.

**Three ways to waste less** (our options):
- **A. A bigger forecaster:** a better model of demand (for us, Chronos-2 is "the bigger forecaster", named in advance).
- **B. A smarter goal:** the same model predicts a level that is enough 99% of the time instead of the average, so the margin grows when demand is unpredictable and shrinks when it is calm.
- **C. Sharing servers:** two services (chat and coding) use one pool, so their busy periods partly cancel.

**Our questions.** RQ1: which option saves the most idle electricity, and do the options add up or overlap? RQ2: how much electricity can a bigger forecaster use before it stops paying for itself? (RQ3, an extension: does the answer change with the shape of demand?)

**The twist: headroom.** The forecaster itself uses electricity (training every day, forecasting). **Headroom = extra idle electricity saved ÷ extra electricity the forecaster uses.** Above 1, the upgrade pays for itself. We read results in this order: net energy saving first, then headroom, then spare server-hours.

**How we know.** We do not run a real fleet. We take real Azure demand (chat and coding, one week each) and simulate a provider, then count wasted and missing capacity. Every version is compared **at comparable reliability**, so a saving is never bought by making users wait.

**Where we are.** The rules were frozen before anything ran. Phase A (one fold of chat, 8 versions) ran end to end and was checked independently. Phase B (chat folds 2–4) was authorised on 17 Nov (D79). H3 is moved (D80, D82). We show no result numbers on Thursday (D80).

Sources: `proposal.md` §1–2; `protocol.md` Decision summary; `models.md`.

## 2. Where we are now: stage, status and what we may say about results

**Stage (status of 17 Nov 2026, evening).**

| Layer | Where we are |
| --- | --- |
| Workflow step | The small-scale end-to-end check (workflow Step 3, our "Phase A") is **done and independently checked**. **Formal execution (Phase B) was authorised on 17 Nov (D79)**; no Phase B result has been reported yet, and the first jobs start at or after the 17 Nov meeting. |
| Research stage (`proposal.md` §2.6) | **Stages 1 and 2** (the model ladder on chat with both goals and the no-AI control, plus Chronos-2 and headroom) are what Phase B runs on folds 2–4. **Stage 3** (sharing servers and all 30 core configurations) and the **extensions** have not started and run only if the stop rules allow. |
| Gates | **H3** (Stages 1–2 complete) is **moved** (D80, D82); its new date is set once the first Phase B jobs report how long they took. H4 and H5 may slip a few days. Fixed: 19 Nov check-in, 3 Dec presentation, 10 Dec final report. |
| Rulebook | Frozen: protocol (v0.4 with the matched-reliability amendment), interfaces v0.7, contract. All "before results are read" decisions are made (#23, #24, #25, #27: D84, D85). A few are still to be written into the protocol and model description by the next relay leg. |
| Still open | ETS and ARIMA (not written; they join when ready); David's and Steven's confirmation of D79 and of D52; the contract's one-fold rerun by a reviewer (needs its own approval); the new H3 date. |

**What exists as evidence.**
- **Phase A** (13 Nov, code `9776dcd`, approval D70): chat fold 1, 8 versions (`naive_yday`, `lgbm`, `lgbm_q99`, `nn`, `nn_q99`, `chronos2`, `chronos2_q99`, `control_hod`), 3 energy repeats, one Colab T4 runtime. One Colab disconnect was resumed and recorded. It was checked independently: complete, traceable to the code and the approval, no look-ahead.
- **Matched-reliability analysis of Phase A** (D72, D77): run and integrity-checked; contract check C3 (at least 80% of versions bracket 1% achieved) **was met, so no pause**. People may now read the matched values, each shown with its bracket and its width (D78).
- **Not yet existing:** any Phase B result, any all-fold comparison, any winner, any headroom conclusion, any sharing (option C) or variation run.

**What we may say publicly today** (the check-in on 19 Nov, and any talk before the results are frozen):
- the question, the three options, headroom, and how the test works (sections 1 and 3);
- that the rules were frozen and checked before anything ran;
- that **Phase A ran end to end and was checked independently**, that **Phase B (folds 2–4) is authorised and starting**, and the plan with its stop rule (the status slide wording);
- the setup numbers with their source files (section 6).

**What we do not show or say** (D80, and the claims in section 5):
- **No result number on any slide on 19 Nov:** no energy, spare-server-hour, saving, headroom or ranking value, not even labelled preliminary. This is stricter than the check-in plan's old rule, on purpose.
- No winner and no "X saves more than Y", from Phase A or any partial run. Phase A is one fold and one test day: it shows the pipeline works, not which option wins.
- No claim about real providers, other hardware or significance.

**When results can be shown at all.** Only after all four folds of a comparison are in, the numbers come from approved runs, someone other than their author has checked them, and (for the December presentation) the results are frozen at H5 (tag `results-frozen`, planned for 30 Nov, may slip a few days). Anything shown before that is labelled preliminary and only if the team decides so. External publication is a separate decision and is not authorised by any of the above.

Sources: `project/board.md` "Where we are"; `project/decisions.md` D70–D86; `cloud-forecasting/results/phase-a-note.md`; `checkin-2026-11-19.md`; `schedule.md`.

## 3. How the experiment runs, step by step

Think of one test day as a game the simulator plays against real demand.

1. **Data.** Microsoft's Azure LLM inference trace: chat (12–18 May 2024) and coding (10–16 May 2024), 44.1 million requests in total. Demand is measured in **weighted tokens** per interval: 0.47 × input tokens + output tokens (the 0.47 is Steven's measured cost ratio; D52). Files are frozen with checksums. (`data/README.md`)
2. **Folds.** For each of 4 folds: train on the first k days, **tune** on day k+1, **test** on day k+2. Chat test days are 15–18 May, coding 13–16 May, the pool 15–16 May. Neither the tune day nor the test day is used to fit a model. (`protocol.md` §3)
3. **Forecast.** Every 5 minutes, the provider decides how many servers to run for the interval that starts 10 minutes later. Because the last complete interval ends at decision time, that is **3 steps ahead**, not 2. Each model is fitted once on training days, then may use all data observed up to the decision moment ("fit once, then filter forward"). It never sees the future. (`protocol.md` §4, D52)
4. **Servers.** Servers on = round up of (forecast + margin) ÷ capacity of one server. Capacity is one sourced tokens-per-second value for every server. (`params.yaml`)
5. **Margin.** The safety margin is tuned on the **tune day** to the smallest value that keeps short minutes at or below 1%. A **short minute** is a minute where demand exceeds the capacity switched on. Each version has its own margin, so versions are comparable. (`interfaces.md` §6)
6. **Test.** Apply the tuned margin on the test day. Count **short minutes** (too few servers) and **spare server-hours** (more servers than needed). Whole servers are the headline; the fractional unused capacity is a check, because the chat fleet is small (about 4–8 servers) and rounding adds noise.
7. **Energy.** Idle electricity = spare server-hours × the idle power of a server. The forecaster's own energy = one training run + that day's forecasts, measured on a Colab GPU (T4): **GPU energy is measured** with NVML, **CPU and memory are estimated** with CodeCarbon, and each result says which. Median of 3 repeats. (`notes/energy-accounting.md`)
8. **Net saving and headroom.** Net saving = idle electricity saved against copy-yesterday − the forecaster's extra electricity over copy-yesterday's. Headroom = saved ÷ extra. Both are read as **totals over the test days**, not averages of daily ratios.
9. **Matched reliability.** Versions hit different reliability levels on the test day, so each is compared at the same **achieved** level (1% short minutes) by interpolating between two re-tuned points (0.5%–5% targets), never extrapolating. (`protocol.md` §5 matched-reliability amendment, D72)

The model ladder (10 versions): copy-yesterday (`naive_yday`), `ets`, `arima`, `lgbm`, `nn`, `chronos2`, their 99% versions (`lgbm_q99`, `nn_q99`, `chronos2_q99`), and the no-AI control (`control_hod`, an hour-of-day margin on copy-yesterday). `ets` and `arima` join Phase B only when written and checked by someone else. (`models.md`)

## 4. The key decisions in plain language

Each line: what, why, where. IDs are in `project/decisions.md`.

**What we measure and compare**
- **Demand in weighted tokens** (D52). A server spends time reading input and writing output; one weighted measure gives one capacity for chat, coding and the shared pool.
- **Whole servers headline, fractional check** (D52). The chat fleet is small; rounding adds noise, so we show both.
- **Comparable reliability, with a band** (D52, D70, D71). Short minutes should be near 1%; the band is 0.75%–1.5% at the 1% target, scaled for other targets (0.375%–0.75% at 0.5%, 1.5%–3% at 2%).
- **Equal achieved reliability** (D72). In Phase A most versions came in more reliable than targeted, so energy cannot be compared directly. We compare at the same achieved level by interpolation. This was declared **before** anyone looked at energy or savings.
- **One fixed copy-yesterday baseline** (D74, D75): copy-yesterday's idle electricity at its 1% target is the yardstick for every version. **Extra forecaster energy only** (D76): each version is charged what it uses beyond copy-yesterday's own forecaster.
- **Every matched value is shown with its two bracketing points and their gap** (D78); a wide gap is less reliable.

**How a winner is called**
- **The rule is fixed in advance** (D52, D56, D61, D66). Total net saving over the test days **and** better on at least 3 of 4 days (2 of 2 for the pool), both versions inside the band. Otherwise "inconclusive". We make no significance claims: four test days is too few. Gross forecaster energy at scale 1 decides; net-of-idle and the efficiency scales are checks.
- **Headroom is a ratio of totals** (D53/R39), above 1 in total and on at least 3 of 4 days, only for versions inside the band.
- **Chronos-2 is named "the bigger forecaster" in advance** (AI-06), so the headline cannot be chosen after seeing results.
- **Option C counted with one formula** (D62–D64): each option is one switch changed alone against copy-yesterday, exact goal, separate fleets; a combination table shows whether options add up. Option C is compared on 15–16 May only, the only days with a pooled run; the separate arm pays for two forecasters, the pool for one.
- **#23 (D84):** Chronos-2 stands for options B and C in the headline comparison; every model's result is also kept and reported, in case it is needed later.
- **#24 (D84):** all three options use the pool-calendar coding runs for 15–16 May, so each is counted on the same cells.
- **#25 (D85):** option C's separate arm is checked against the band on the **combined** short-minute share, with each fleet's share also reported.
- **#27 (D84):** the forecaster's daily energy is split into four equal parts for the four 6-hour blocks of a day, stated as an allocation, not a measurement.
- **Time of day and weekday** (D65): results by 6-hour block, and a check that drops the two days where copy-yesterday crosses the weekend.

**What stops us fooling ourselves**
- **Result-viewing rule** (D70): a phase's test-day results are first viewed after that phase's go decision, and afterwards no method, margin, criterion or stopping rule changes because of what we see.
- **Margins tuned on a separate day** (AI-08); **no tuning on test days** (fixed model settings, AI-26).
- **Independent checks:** nobody verifies their own work (stat by David, ML by Reina, simulator by Steven, and so on, AI-12); every change to a result-bearing rule is written down as a decision.
- **Staged start** (D70, D79): Phase A (one fold, small) first, then Phase B. Phase A has one test day, so it shows the pipeline works, not a winner.

**Energy and boundaries**
- **GPU measured, CPU estimated, one Colab T4 for GPU versions** (D49, D52). A cheap T4 is not a production H100; we say so (class question 3).
- **Training counts in full against every test day** (AI-17): conservative against bigger models.
- **No life-cycle assessment** (AI-19): manufacturing emissions are outside the boundary; our saving is electricity from switching servers off, and manufacturing emissions are avoided only if fewer servers are bought, which a day-level simulation does not model.
- **The forecaster's electricity is tiny next to idle servers** (AI-41, trial only): the real question is whether a forecaster saves server-hours at equal reliability.

**Plan and workflow**
- **Phase B** (D79, Reina for the team; David and Steven asked to confirm): chat folds 2–4, 3 energy repeats, GPU versions first, Colab budget 600 minutes expected and 1,500 hard.
- **H3 moved** (D80, D82); H4 and H5 may slip a few days; the 19 Nov check-in, the 3 Dec presentation and the 10 Dec report are fixed. **Cut order if time runs short:** extensions → variations → neural network → fold 1 (`protocol.md` §8).
- **How we use AI** (D51–D55, AI-13): AI writes and checks code under rules, a separate verifier agent can only read, and people decide anything that could change a result. A decision ledger records where we follow the AI or object.
- **Thursday's talk** (D80, D83, D86): no result numbers; one shared Canva deck; page 7 lists five class questions with no names; each person can explain all of them.

## 5. What we claim, and what we do not

**We may conclude:** for traffic like the series we test, which option uses the fewest spare server-hours at comparable reliability, and whether the options add up; each model's headroom across fleet size and AI efficiency; as an extension, whether the winner changes across demand structures.

**We do not claim:**
- Microsoft's or Alibaba's actual waste or savings (one provider's public demand, simulated servers);
- that spare server-hours are saved electricity if servers would really be lent to other work (we then speak of "freed capacity");
- any result that depends on placeholder parameters;
- forecaster energy on hardware other than the one we measured (a Colab T4);
- a winner from Phase A or from fewer than all four folds, or any significance statement.

Source: `protocol.md` §1.

## 6. Numbers to know, and where they come from

| Number | What it is | Source file |
| --- | --- | --- |
| about 1.86 kW | idle power of an eight-GPU H100 node (measured at the rack, Latif et al. 2024) | `params.yaml` |
| 44.1 million | requests in the two weeks of trace (27,303,999 chat + 16,803,695 coding) | `data/README.md` |
| 5 min / 10 min | decision interval / lead time (3 steps ahead) | `params.yaml`; `protocol.md` §4 |
| 1% (band 0.75%–1.5%) | short-minute target and its reliability band | `params.yaml`; D70, D71 |
| 4 test days | chat 15–18 May, coding 13–16 May (pool 15–16 May, 2 days) | `data/README.md`; `folds.csv` |
| 0.47 | weight of input tokens versus output tokens | `params.yaml`; D52 |
| 10 versions | 6 exact goal, 3 at 99%, 1 no-AI control | `models.md` |
| 3 repeats | energy measurements per version and fold; the median is kept | `protocol.md` §3 item 7 |
| 600 / 1,500 minutes | Colab budget, expected and hard | `project/stages/step-2-3-contract.yaml` |
| 3 Dec, 10 Dec | presentation and final report; fixed dates | `cloud-forecasting/schedule.md` |

## 7. Questions you may get, with short answers

Full set: the "AI decisions you need to know" table in `project/board.md`; the cards in `project/explainers.md`.

1. **Why does forecasting matter for energy at all?** Servers must be started before demand arrives. A better forecast keeps fewer idle servers as a safety buffer, which saves their idle electricity.
2. **Why no results yet?** We froze the rules before running anything. Phase A ran end to end and was checked independently; the full comparison needs all four folds, which Phase B is now running.
3. **With only four test days, how do you know a difference is real?** We make no significance claims. A win must hold in total and on at least 3 of 4 days; mixed results are reported as inconclusive.
4. **Why Chronos-2, not your best model?** We named it in advance so the choice cannot depend on test results; every model is still reported.
5. **Do your models see the test day?** Only data before each decision time, as in real operation; no parameter is re-learned on the tune or test day.
6. **How do you make models comparable?** Each gets its own margin tuned to the same 1% shortage target on a day never used for testing; then versions are compared at the same achieved reliability.
7. **Is CPU energy measured?** No. Colab gives no CPU sensor; CPU and memory are load-scaled estimates and every result says so; GPU energy is measured.
8. **Is a T4 credible for an H100 world?** It is a stated limitation: we measure forecaster energy on one T4 type and do not claim other hardware; the forecaster's energy is also small next to idle servers.
9. **Is training energy charged fairly?** Yes: training counts in full against every test day, which is conservative against bigger models.
10. **Why no embodied carbon or life-cycle assessment?** Our saving is electricity from switching servers off; manufacturing emissions are avoided only if fewer servers are bought, which a day-level simulation does not model.
11. **How did you use AI?** AI wrote and checked code under rules; a separate verifier cannot edit files; every method decision was taken by the team and logged.
12. **Why is Stage 2 not finished?** We chose to freeze rules and check them before running; the stop rules say what is dropped if time runs short.

## 8. Self-test (answers below; no peeking)

1. What are the three options, and which one is "the bigger forecaster"?
2. Define headroom in one sentence. What does "above 1" mean?
3. How far ahead is each forecast, and why is that 3 steps, not 2?
4. What is a "short minute"? What is a "spare server-hour"?
5. How is the safety margin chosen, and on which day?
6. What is the reliability band, and why does a version have to be inside it to win?
7. Why did we compare versions at the same achieved reliability (D72), and what did we do about it?
8. State the winner rule in one sentence.
9. How is headroom aggregated across days, and why?
10. Which part of the forecaster's energy is measured, and which is estimated?
11. What is the baseline every version is compared against, and what does "extra forecaster energy" mean?
12. What do we claim, and what do we explicitly not claim?
13. When may results be viewed, and what may not change after we view them?
14. Which dates are fixed and which may slip? What is cut first if time runs short?
15. Why is Phase A not a result?
16. Which stage are we in, and what may we say about results today?

**Answers.**
1. A: a bigger forecaster (Chronos-2, named in advance); B: a smarter 99% goal; C: sharing servers.
2. Extra idle electricity a model saves ÷ extra electricity it uses; above 1 the upgrade pays for itself.
3. Every 5 minutes for the interval starting 10 minutes later; the last complete interval ends at decision time, so the target is the third interval ahead.
4. A minute where demand exceeds the capacity switched on; server-hours switched on beyond what demand needed.
5. The smallest margin that keeps short minutes at or below 1%, tuned on the tune day (never the test day).
6. 0.75%–1.5% at the 1% target; otherwise a saving could simply come from being less reliable.
7. Most Phase A versions were more reliable than targeted, so energy was not comparable directly; we re-tuned to several targets and read each version's values at 1% achieved by interpolation, declared before anyone saw energy or savings.
8. A beats B if it has higher total net saving and is better on at least 3 of 4 days (2 of 2 for the pool), both in the band; otherwise inconclusive.
9. As a ratio of totals (total saved ÷ total extra), not an average of daily ratios, so one day with tiny extra energy cannot dominate.
10. GPU energy is measured (NVML); CPU and memory are estimated (CodeCarbon).
11. Copy-yesterday at its 1% target; the version is charged only the forecaster energy it uses beyond copy-yesterday's own.
12. See section 5: we claim the ranking for this traffic and setup; we do not claim real-provider savings, other hardware, significance, or a winner from Phase A.
13. A phase's results are first viewed after its go decision; afterwards no method, margin, criterion or stopping rule changes because of what we see.
14. Fixed: 19 Nov check-in, 3 Dec presentation, 10 Dec report. H3 is moved; H4 and H5 may slip a few days. Cut first: extensions, then variations, then the neural network, then fold 1.
15. It is one fold and one test day: it shows the pipeline works and was checked, not which option wins.
16. Phase A is done and checked; Phase B (chat folds 2–4, Stages 1–2) is authorised and starting; Stage 3 and extensions have not started; H3 is moved. We may say the question, the method, that Phase A ran end to end and was checked, and the plan; we show no result number and claim no winner (D80).

## 9. Where to look next

- Decisions in time order: `project/decisions.md`. What still waits for people: `project/automation/decisions-waiting.md`. Board and AI decisions: `project/board.md`.
- This guide as a web page (private until shared from the page's Share menu): https://claude.ai/artifact/X5ggw5w2HyE2mDVS7bHWsQ. The file in the repository is the source; republish the page when the file changes.
- The full rulebook: `cloud-forecasting/protocol.md`, `interfaces.md`, `models.md`, `notes/energy-accounting.md`, `params.yaml`.
- The talk: `meetings/checkin-slides-*.md`, `checkin-2026-11-19.md`, and the shared Canva deck.
- Study cards by person with a self-test page: `project/explainers.md` and https://claude.ai/artifact/1QqKMBKYKgd2TTKe9ks5ii (generated from `project/explainers.json`).
