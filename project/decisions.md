> **What this file is for:** every project decision in time order, with who decided and why, so anyone can see what is settled and cite it by ID. **New (12 Nov 2026, D57):** D01–D24 (the bread era) moved verbatim to [archive/decision-log-D01-D24.md](../archive/decision-log-D01-D24.md) and a one-line index added; entries from D25 on are unchanged.

# Decision log

**Rule:** an entry is never edited after it is recorded; a change is a new decision that names the one it supersedes. IDs are never reused.

## Index (D25 onward: the cloud study)

| ID | Date | One line |
| --- | --- | --- |
| D25 | 5 Nov | Cloud study adopted (combination B); bread project dropped; work in `cloud-forecasting/` |
| D26 | 6 Nov | Proposal cut to two pages; schedule moved earlier |
| D27 | 6 Nov | Related-work check of proposal v0.5 (one producer's check) |
| D28 | 6 Nov | Merge of Steven's v0.5 → proposal v0.6 |
| D29 | 6 Nov | Proposal v0.7 applies Steven's data checks (data-review-checklist items 1, 3, 6, 7, 15) |
| D30 | 6 Nov | Generalisation assessment; proposal v0.8 scope: one provider's real demand |
| D31 | 6 Nov | David's issue written into the proposal |
| D32 | 6 Nov | Independent re-check of related-work claims |
| D33 | 6 Nov | Variation across companies kept as an extension (Alibaba ServeGen; `background/other-traces.md`) |
| D34 | 6 Nov | Chronos-2 and ARIMA added to the ladder (v0.12) |
| D35 | 6 Nov | Eight review fixes (v0.13); formal workflow saved as `workflow.md` |
| D36 | 6 Nov | Rolling folds: minimum 2 training days, four folds per 7-day series; option A main |
| D37 | 6 Nov | Proposal v1.0 (final candidate); references checked |
| D38–D42 | 6 Nov | Comment rounds → proposal v1.1, v1.2, **v1.3 final** (D42) |
| D43–D46 | 6 Nov | Schedule v2.1: hard deadlines H1–H5, alignment meetings, Block 1 start-up docs |
| D47 | 6 Nov | First archive folder |
| D48 | 7 Nov | Work split: David M1 (data, simulator, ML), Steven M2 (parameters, energy, statistics), Reina M3 (interfaces, protocol, Chronos-2) |
| D49 | 7 Nov | All energy-measured runs on Google Colab |
| D50 | 11 Nov | Chronos-2 feasibility trial on Colab approved |
| D51 | 12 Nov | H1: automated relay adopted |
| D52 | 12 Nov | **H1: method and input decisions** (weighted demand, Phase A, seasons, ML design, device, Block 3 setup) |
| D53 | 12 Nov | Relay v0.2: decision levels 1–3, routing to whoever can answer |
| D54 | 12 Nov | Workflow analyst may change rules (7-day archive); fixer model per batch |
| D55 | 12 Nov | The three relay agents are active |
| D56 | 12 Nov | **Results order:** net saving, then headroom and break-even, then spare server-hours |
| D57 | 12 Nov | Repo restructure: archived Block 1 start-up, brainstorm, D01–D24, closed register rows, old hand-offs |
| D58 | 12 Nov | Reina's answers on the restructure: D57 confirmed; AGENTS.md shortened; calibration history archived; T12 closed |
| D59 | 12 Nov | Study guide: who explains which decision (study page) |
| D60 | 12 Nov | Weighted-token rounding confirmed; Colab check passed; Chronos-2 trial run |
| D61 | 12 Nov | Primary outcome = net saving; winner rule uses the headroom rule's labels; headroom rule kept; R62 applied |
| D62 | 12 Nov | Descriptive check: would ranking by headroom change any option-A winner? (not a winner rule) |
| D63 | 12 Nov | Results read in three layers: single-switch winners, combination table, dials (Block 3 proposal) |
| D64 | 12 Nov | Option C counting and one calculation for all three options (five rules) |
| D65 | 12 Nov | Per-period evaluation (4 × 6 h, secondary); time-aware margin as a Block 3 switch; no hourly carbon weights; day-of-week labels and check |
| D66 | 12 Nov | Gross forecaster energy decides the winner; net of idle is a check (Steven, #16) |
| D67 | 13 Nov | Energy–reliability trade-off curve: margins also tuned to 0.5% and 2% (secondary; winners stay at 1%) |
| D68 | 13 Nov | Workflow analyst also reviews relay efficiency (legs, tokens, causes of extra legs) |
| D69 | 13 Nov | Analyst in its own daily sessions: quick check every day, full review at gates |
| D70 | 13 Nov | **Phase A go**: chat fold 1, 8 versions, band 0.75–1.5%, viewing after the go, D-AP1 clean |
| D71 | 13 Nov | Band scaled to each trade-off target confirmed; contract approval fields filled |
| D72 | 13 Nov | **Phase A pause resolved:** compare at equal achieved reliability (interpolated at 1% achieved; targets 0.5–5%); declared before viewing savings |
| D73 | 13 Nov | Project moved to a new Claude account: relay and records only; pages and the daily analyst task not yet migrated (publishing tool absent, scheduled tasks off) |
| D74 | 14 Nov | Matched net saving uses one fixed copy-yesterday baseline for every version (Reina, #30 / R114, option b) |
| D75 | 14 Nov | The fixed copy-yesterday baseline point in D74 is its 1% target (Reina confirmed the default) |
| D76 | 16 Nov | Matched net saving subtracts each version's extra model energy over copy-yesterday's (D56 reading), not the whole model energy (Reina, #32, option a) |
| D77 | 16 Nov | Reina's AI ran R110 (Phase A re-simulation, approved by D72) itself, as an exception to the fixer rule; C3 met (7 of 8 versions bracket 1%) |
| D78 | 16 Nov | #33: matched values reported with bracket width and a wide-bracket note; #35: the relay coordinator may run commands already approved and verified (Reina, both option a) |
| D80 | 17 Nov | H3 moved (option a: new date set after the first fold timings; H4 unchanged); check-in status slide shows no result numbers (Reina). D79 stays reserved for the Phase B decision, not yet recorded |
| D81 | 17 Nov | **Correction:** the team meeting is Tue 17 Nov, not Wed 18 Nov (the AI used the server's UTC date; Reina's local date was 16 Nov). D80's H3 choice stays recorded; Reina is asked to re-confirm it |
| D82 | 17 Nov | H3 option a re-confirmed; planning dates H3–H5 may slip a few days and be caught up later (course dates 3 Dec and 10 Dec fixed); the check-in deck is built by Claude through the Canva connector, not with Canva's own AI (Reina) |
| D83 | 17 Nov | The check-in deck is one shared Canva design; each person's Claude builds their own pages through the Canva connector (supersedes the assembly step of D82) (Reina) |
| D84 | 17 Nov | #23: one headline answer (Chronos-2 stands for B and C), and every model's result also kept and reported; #24 (a): all three options use the pool-calendar coding runs; #27 (a): forecaster energy split in four equal parts across the 6-hour blocks, stated as an allocation (Reina) |
| D79 | 17 Nov | **Phase B go:** formal execution on chat folds 2–4 (8 versions, 3 energy repeats, GPU versions first), budget from the contract, Reina authorised for the team; David and Steven asked to confirm or object. (ID reserved since 16 Nov, recorded after D84) |
| D85 | 17 Nov | #25: option C's separate arm is checked against the reliability band on the combined short-minute share, with each fleet's share also reported (Reina's choice (a); David and Steven asked to confirm or object) |
| D86 | 17 Nov | Class questions: page 7 lists all five candidate questions in talk order, with no names; everyone must be able to explain each (Reina) |
| D87 | 18 Nov | **Training energy is charged over a 28-day retraining interval**, not in full to every test day (replaces D52's "in full"; Reina; David and Steven asked to confirm or object) |
| D88 | 18 Nov | **BurstGPT becomes a formal, separate test case** beside Azure (Azure unchanged; Reina); design, budget and fleet scaling still to be settled before any run |
| D89 | 19 Nov | Check-in wording after Steven's cross-check: deck page 6 says idle power is a recorded range (not tested) and capacity and start-up variations are planned (not run); Reina's script introduces the team once, says "demand ten minutes ahead", scopes the independent check to the runs, drops the Phase B sentence on page 8 (D80), labels the Q&A headroom example as made-up numbers, and sets the page 9 order David → Steven → Reina with the 17 Nov summary sentence (Reina); later the same day the summary sentence was dropped and David's token-weighting sentence cut to bring the talk under 9:30 (Reina) |
| D90 | 25 Nov | **New main focus F1, "the carbon cost of reliability"** (team, relayed by Reina): how much electricity and grid carbon each reliability level (90/95/99/99.9/100%) costs, by grid and hour, with one simple forecaster. Settles #40 and #41. Follow-on choices still open (see D90 text) |
| D91 | 30 Nov | **Protocol v0.6 approved: all stage 1 recommendations V1–V23** (Reina for the team): Azure chat, 2 like test days, scale 0.1, LightGBM + copy yesterday, 100% as target 0.0005, hourly output in a new module (no simulator edit), carbon via Electricity Maps or EIA-930, BurstGPT as upper bound after its own go; headroom and contract C3 retired; #36, #39, #42, #43 closed |
| D92 | 30 Nov | **Go for the F1 sprint extras** (Reina): BurstGPT first look (files 1+2, one 28-day LightGBM cycle + copy yesterday, 5 targets, 8–10 test days, superposition check on a subset; CPU, at most 2 AI-days; cut-off Wed 2 Dec 18:00; upper bound); Azure coding folds 2–4 (new CPU forecasts, same grid as chat); first looks together Tue 20:00 (Azure) and Wed 20:00 (BurstGPT, coding) |
| D93 | 30 Nov | #44 robustness statement confirmed; #45 (a) coding folds 2–4 are like days (checked on input demand); #46 no veto; 11 overtaken decisions-waiting rows closed (Reina) |
| D94 | 30 Nov | #38 (a): the submitted proposal v1.3 stays as submitted; the protocol carries later changes such as D87 (Reina) |
| D95 | 30 Nov | #21 (b): no blind check; #22 (a): the owner-verification rule stays (Reina) |
| D96 | 2 Dec | F1 margins follow the day: Azure percent of forecast, BurstGPT hour-of-day error shape; one-margin runs kept as a check; approval for the re-simulations (Reina) |
| D97 | 2 Dec | Chronos-2 added to F1 as a third forecaster check, after R9: Azure chat from saved forecasts; BurstGPT needs new Chronos-2 forecasts on a GPU (Reina) |
| D98 | 2 Dec | David's replies to Reina's five points: OK to D96, D97, #48 (a) and the R9/R10 checks; BurstGPT (AI-72) is option (a), conversation traffic, cycle 1, 4 like test days; superposition check a next step (David; choice delegated to his AI) |
| D99 | 2 Dec | Steven's replies: OK to D96, D97 (BurstGPT Chronos-2 for the 10 Dec report only), #48 (a); supports BurstGPT option (a); R10 checked and passes. #48 and #49 closed (Steven) |
| D100 | 2 Dec | Reina approves one exploratory check for first-look item #4: do LightGBM's forecast misses grow with demand? Tune days only, Azure chat folds 1-2; separate from the main result |
| D101 | 2 Dec | A priority-watcher agent, run on demand at team level only, compares stated with revealed priorities, keeps team-level inferred goals and orders open AI work (Reina) |
| D102 | 2 Dec | Waiting list #50 decided (a): the old daily analyst task is switched off; one on-demand full review run now (Reina) |
| D103 | 3 Dec | Reina approves the talk's one-sentence takeaway (AI-83) and Steven's flat benchmark for the dirtiest-hours share (ERCOT 27.8%, PJM 26.3%, instead of 25%) |
| D104 | 3 Dec | Steven runs the BurstGPT Chronos-2 forecasts on Colab instead of Reina (Reina); approval stays D97, report only (D99) |
| D105 | 3 Dec | Reina approves one exploratory supporting number for the carbon timing result: how dirty each step's extra electricity is versus the day's average (talk page 8 and the levels page) |

## Before the cloud study (D01–D24, 29 Oct–3 Nov)

The team first planned a study of AI use at a European company, chose Albert Heijn's bakery (D13) and prepared a bread-waste forecasting proposal (D14–D22). D23–D24 (instructor feedback) led to the cloud AI case. Two entries still matter: **D07** (29 Oct) the repo uses one English version, with the bilingual originals in Git at `9bf701b`; **D15** the course requirements from `Project-Guidelines-26.pdf` (proposal 6 Nov, check-in 19 Nov, presentation 3 Dec, final write-up 10 Dec). Full text: [archive/decision-log-D01-D24.md](../archive/decision-log-D01-D24.md).

## Entries

D25 — 2026-11-05. Reina, for the team: "we will formally use combination-b, we'll work on the project in a new folder directly below main". Adopted: [combination B](../archive/cloud-question-brainstorm/combination-b.md), cloud only and staged — at equal reliability on the Azure LLM Inference Trace 2024, compare three levers for cutting idle-server energy (forecaster size up to Chronos-Bolt; accurate vs cost-aware quantile goal; separate vs shared servers) and report each forecaster's headroom (energy saved ÷ its own energy) across cluster sizes and efficiency gains. Stage 1 (Steven's idea 4) is the guaranteed deliverable. Bread, Albert Heijn and the supplier question are dropped; this supersedes D21's and D23's bread case and the D01 preference for a European company as the case. Work moves to the new top-level folder `cloud-forecasting/`; `project/` is kept as history. Proposal draft at cloud-forecasting/proposal.md (v0.1), not yet approved by the team. The draft Step 2–3 contract (stages/step-2-3-contract.yaml) no longer matches and must be redrafted before any downloads beyond the checked traces, model runs or metering.


D26 — 2026-11-06. Reina: cut the proposal to two pages and move the schedule earlier, because AI-assisted modelling should be fast and the team wants slack in case something goes wrong mid-way. Effect: cloud-forecasting/proposal.md v0.5. Wording is shortened and one redundant sentence is removed; no numbers, options, runs, or success criteria change. New milestones: data and model ladder running 10 Nov; stage 1 complete 13 Nov; stage 2 complete 18 Nov, so the 19 Nov check-in shows stages 1–2; stage 3 by 23 Nov only if stage 2 is done by 18 Nov; 24–30 Nov kept as buffer, with results frozen 30 Nov; full report draft by 7 Dec. Course dates are unchanged. Page fit was checked with an assumed format (Letter, 1-inch margins, 11 pt Liberation Serif, single spacing); it fills two pages with no slack, and the real submission format is not confirmed. David and Steven have not yet confirmed v0.5 or the new dates. Related-work claims still need checking against full texts.

D27 — 2026-11-06. Related-work check for proposal v0.5, done by Claude from the full texts online (arXiv HTML and the Epoch page). This is one producer's check, not an independent verification.
- Latif et al. (arXiv 2412.08602, a training study on an 8×H100 HGX node): Table 1 lists "Idle Node", median 1.86 kW. **Confirmed.** The paper does not say explicitly that this is whole-node power, but the row sits with the other node-level rows.
- Google Gemini (arXiv 2508.15734): the 33× fall is per median Gemini Apps text prompt, May 2024–May 2025. **Confirmed.** Provisioned idle machines are 10% of the 0.24 Wh. The old wording, "a large part of energy use", **overstated** this and is replaced with the 10% figure.
- DynamoLLM (arXiv 2408.00741, HPCA 2025): it says static provisioning for peak load causes "heavy underutilization" and that idle power dominates at low load. It gives no single share figure and no per-server request rate in the text. The proposal wording is changed to match. The requests-per-server value is marked "to be confirmed".
- Epoch AI ("Leading ML hardware becomes 40% more energy-efficient each year", R. Rahman, 23 Oct 2024; FP16 FLOP/s per watt, doubling about every 2 years). **Confirmed.**
- ML.ENERGY: the leaderboard page did not render, so this is **not checked**.
- Change-of-focus sentence against the 23 Oct submission: **not checked**, because the submission text is not in the repo.

D28 — 2026-11-06. Merge. Steven's v0.5 (main, 02d873a: the two AI options defined, a no-AI hour-of-day control, 27 runs, and review-notes-steven.md) was written in parallel with Reina's v0.5 branch (D26–D27: two-page cut, earlier schedule, related-work fixes). They are merged as **cloud-forecasting/proposal.md v0.6**. Steven's content is kept in full. To fit two pages, it is shortened, and two lines were removed:
- the separate "starting point" item, now folded into the first rung of the model ladder;
- the critic line "Services can't always share servers", which remains a stated assumption of the sharing option.

With the assumed format (D26), the draft fits two pages with no slack. Steven's five open points in review-notes-steven.md are **not resolved** by this merge. Epoch's 40% figure is now checked in full (D27). The team has not yet approved v0.6.

D29 — 2026-11-06, 7:52 pm. Reina: "改". Proposal v0.7 applies the results of Steven's data checks (data-review-checklist.md, items 1, 3, 6, 7 and 15). Changes:
- **Chronos-Bolt** cannot output a 99% quantile; it outputs 0.1–0.9 only (item 1). The smarter-goal version is now its 90% output plus a small tuned margin (Steven's option a).
- **BurstGPT dropped** as training data: about 170× smaller than Azure chat, burstier, and mostly API traffic (item 6). Models now train on the earlier Azure days; margins are tuned on earlier days and tested on later ones (A5 and A6 defaults).
- **Lead time:** decisions are made 10 min ahead, citing SageServe; 5 and 15 min are checks (A2 default, item 15).
- The **backup plan** no longer relies on BurstGPT.
- To keep two pages: shorter wording and table labels, and the inventory-management clause in related work is cut.

The A2, A5 and A6 choices and Chronos option (a) are Claude's recommended defaults, written in at Reina's request. Steven and David have not confirmed them. Still open before submission: item 2 (the 23 Oct focus sentence) and item 4 (an independent re-check of the related-work numbers). David's freed-capacity issue (spare server-hours vs saved electricity) is not yet reflected in the proposal.

D30 — 2026-11-06. Reina: add the generalisation assessment to the kickoff brief, then change the proposal. Proposal v0.8 scope: one provider's real demand (Azure chat and coding), varying service type, lead time, capacity and fleet size. Smaller providers are simulated by randomly subsampling Azure requests.
- **Not claimed:** generalisation to other companies' demand. All checked data is Microsoft-related.
- **Optional later:** BurstGPT as a small-provider check; Mooncake as a second company, only after inspection and team approval.
- **Proposal changes:** headroom sentence (subsampling) and the conclusions sentence; still two pages in the assumed format.

Steven and David have not yet confirmed this; it is kickoff item 3.

D31 — 2026-11-06. Reina: write David's issue into the proposal, and leave out the 23 Oct sentence because the professor already knows about the change of focus from several discussions. Proposal v0.9:
- §2.3 now says results are reported as spare server-hours. These count as saved electricity only if spare servers are switched off, which we assume; if spare servers are lent to other work, the result is freed capacity instead.
- Headroom is stated under the switch-off assumption.
- The change-of-focus paragraph is removed. Checklist item 2 is closed as not needed.

Still two pages in the assumed format. David's fuller reporting proposal (B1/B2, a capacity-freed outcome, counterfactual) goes into definitions.md for the protocol. The team has not yet approved v0.9.

D32 — 2026-11-06. Independent re-check of the related-work claims (checklist items 4–5) by a fresh subagent session that did not see earlier findings: all six claims are supported by the full texts. Reina approved applying the suggested wording fixes. Proposal v0.10:
- **Latif:** an idle 8×H100 *node* in a *training* study.
- **Google:** "about 10%" per median text prompt, cited as Elsworth et al. 2025; the 33× drop dated May 2024 to May 2025.
- **DynamoLLM:** "instances / resources", not GPUs.
- **Epoch AI (2024):** "ML hardware" and "energy efficiency".
- **SageServe:** 10 min is the time to *redeploy a model* (a simulation setting), not server start-up; cited as Jaiswal et al. 2025.

Still open: whether Epoch's 40% is still current (a later 3-year-doubling figure was seen but not opened), and the reference list format at finalisation.

D33 — 2026-11-06. Team, in discussion (via Reina): variation across companies "really makes sense": each company's demand structure differs, so the conclusions may change. Reina approved option A: change the proposal, and search for and check non-Microsoft traces (descriptive only).

**Trace results** (cloud-forecasting/other-traces.md):
- **Alibaba ServeGen:** 14 days of 10-min request rates per client; the only usable candidate. Its demand is less regular from day to day and more volatile than Azure's.
- **Mooncake:** about one hour only, so unusable for training forecasters.
- **FineServe and Chutes:** unchecked.

**Proposal v0.11:**
- The research question adds "does the answer change with the demand structure?"
- §2.1 adds Alibaba ServeGen and BurstGPT as other demand structures.
- §2.3 adds step 4: the same pipeline on five demand series, with methods fixed and data-forced adjustments fixed in advance.
- Success criterion (4), stage 3 and Fig. 5 are added, and the conclusions sentence is widened.

Not independently verified (checklist item 16). The team has not approved v0.11.

D34 — 2026-11-06. Reina: "用 Chronos-2，ARIMA 也加进去". Proposal v0.12:
- **Chronos-2** replaces Chronos-Bolt as the large model. Its config lists a 0.99 quantile, so the smarter-goal version uses its 99% output directly.
- **ARIMA** is added to the ladder as a reference for industry practice; SageServe uses hourly ARIMA for Office 365. ARIMA predicts the exact number with a fixed margin and has no smarter-goal version.
- **Runs:** 3 series × 10 versions = **30** (6 exact-number models + 3 smarter-goal + 1 no-AI control).
- **Backup:** if Chronos-2 cannot be run or measured, use Chronos-Bolt (0.9 output + tuned margin) or the neural network.

Not yet checked: Chronos-2's size, speed and energy on our hardware (forecasting-tools.md). combination-b.md still says 24 runs and is now out of date.

D35 — 2026-11-06. Reina: "做". She applied all eight review fixes to the proposal (v0.13) and saved the formal workflow as cloud-forecasting/workflow.md.

**Fixes 1–2 (the experiment could not run without them):**
1. The baseline and the no-AI control become "copy yesterday", because one week of data has no "last week".
2. Reliability is checked at 1-minute resolution, while decisions stay every 5 minutes, and test days rotate. For a 7-day series this gives 3 test days, so 1% ≈ 43 short minutes.

**Fixes 3–8:**
3. The proposal now counts 30 core runs; other demand structures are extra and may use the buffer week.
4. Three outside settings (idle power, tokens per server, lead time) instead of "two".
5. Capacity must come from the same hardware as idle power.
6. SageServe is added to related work.
7. Forecaster electricity is measured where hardware allows, otherwise labelled as estimated.
8. A critic line on the missing reactive layer.

The team has not yet approved this.

D36 — 2026-11-06. Reina: run both rolling designs, with option A as the main result. The rolling split uses a minimum of 2 training days, giving four folds per 7-day series (test days 4–7) and two folds for the 5-day shared pool.
- **Main result:** all folds.
- **Pre-declared check:** drop fold 1, which has only 2 training days. If the ranking changes, report that very little data changes the answer.

Both summaries come from the same runs. The core is now 100 fits. This also corrects workflow.md, which said the pool had 2 folds under a 3-day minimum; that design gives only 1.

D37 — 2026-11-06. Reina: "按照这个 finalize 我们的proposal". Proposal **v1.0 (final candidate)**, from v0.13 + D36:
- **Removed:** the draft banner. Its version history lives in this log (D26–D36) and in git.
- **Added:** a references list of 9 entries. Authors and IDs were checked by search: Chronos-2 arXiv 2510.15821; ML.ENERGY arXiv 2505.06371; ServeGen arXiv 2505.09999, Xiang et al.; the others as re-checked in D32. Inline citations were added for the datasets and tools.
- **Tightened:** wording throughout, with no change in content. The milestone table became one line. "Periods short" became "short minutes".

Layout uses the assumed format (Letter, 1-inch margins, 11 pt Liberation Serif, single spacing): the body fills two pages, and the references are on page 3. The real format is unconfirmed, as is whether references count toward the two pages.

Submission files: cloud-forecasting/submission/THE-CHILI-proposal.pdf and .docx. **Not yet approved by Steven and David; not submitted.** Submitting needs the team's explicit OK on this exact version.

D38 — 2026-11-06. Reina asked to read the comments in a Google Doc and revise. The doc (docs.google.com/document/d/1rJT1OVD…) needs a sign-in, and this session has no Google Drive connector, so **the comments are not yet read or addressed**. Done meanwhile, as Reina asked: the references were condensed so the whole proposal, references included, fits two pages in the assumed format.
- **Citations:** numbered inline [1]–[9] instead of author–year.
- **References:** one compact paragraph.
- **Tightening:** table labels and a few sentence ends shortened. "Not Microsoft's actual waste" was cut from the conclusions line; the scope limit "traffic like that tested" and the switch-off caveat in §2.3 remain.

The submission PDF and DOCX are updated. Still not approved by Steven and David, and not submitted.

D39 — 2026-11-06. Reina: read David's comments (on the D37 version, uploaded as a .docx) and revise as needed. All six were addressed in proposal.md (v1.1):
- **#0, units and rounding.** Servers on = ⌈(forecast tokens + margin) ÷ (benchmark tokens/s × 300 s)⌉. The margin is added to demand, in tokens. *Spare* means whole idle servers: servers on − ⌈actual ÷ capacity⌉. This settles **B1** provisionally as whole servers.
- **#1, reliability.** A margin tuned on one day cannot guarantee ≤1% on unseen days. The text now says margins are tuned *toward* 1% short minutes on the tuning day; the achieved rate on test days is reported; and electricity is compared at *comparable* reliability, also in the research question and §2.5. Minute evaluation: servers are fixed for each 5-min interval, and a minute is short if its demand exceeds 60 s × capacity of the servers on.
- **#2, pooling window.** Sharing and separate servers are compared on the same test days (15–16 May), using prior data only.
- **#3, headroom.** Headroom is now *incremental*: extra idle electricity saved ÷ extra forecasting electricity, both relative to the named baseline (copy yesterday + fixed margin) and per test day (one daily retraining plus that day's forecasts), under the switch-off assumption. This settles **B4/B5** provisionally.
- **#4, run count.** "30 core runs" becomes "30 core configurations", and the text notes that test days, lead times and fleet sampling multiply the runs. Demand structures are marked as an **extension**. Stage 1 is the minimum deliverable. Stop rule: stage 3 only if stage 2 is done by 18 Nov; extensions only if stage 3 is done by 23 Nov; anything unfinished on 30 Nov is dropped and reported.
- **#5, page policy.** References now fit inside two pages (D38), so the proposal complies either way. Confirming the policy with the instructor is still advisable.

To stay at two pages, other wording was tightened; the critic lines and the Chronos-2 backup were shortened, and no content was removed. Not yet re-reviewed by David; not approved by the team; not submitted.

D40 — 2026-11-06. Reina: remove "What a critic would say"; use the space for the required sections, especially project value; add to the creativity section the idea of a forecast-management method (a supervisor model, or step-by-step instructions for managers, depending on the conclusion); make the format more reader-friendly; and produce DOC, PDF and LaTeX versions. Proposal **v1.2**:
- **Removed:** the critic paragraph.
- **§1:** the three options as bullets; research questions numbered RQ1–RQ3, with RQ3 marked as an extension.
- **§2.3:** step 1 split into Decision / Shortage / Waste / Fair comparison.
- **§2.4:** three bullets, including the new **forecast-management method**: a supervisor model that picks forecaster and margin, or step-by-step guidance for managers, depending on findings.
- **§2.5:** split into Success and Value; value is stated for providers, for sustainability accounting and for managers.
- **§2.6:** bullets, and the management method is added to the extensions.
- **References:** shortened further (titles dropped for arXiv entries).
- **Formats:** LaTeX source (submission/THE-CHILI-proposal.tex) compiled with tectonic to the submission PDF: 2 pages, references included, 0.9-inch margins (changed from the assumed 1 inch to fit), 11 pt Times. The DOCX is built from proposal.md and is also 2 pages in LibreOffice.

No new analysis or claims beyond the management-method idea, which is stated as conditional on the findings. Not yet approved by Steven and David; not submitted.

D41 — 2026-11-06. Reina: make the phrasing less abstract, with more full sentences. Proposal **v1.3**: the whole text is rewritten in plain full sentences, in LaTeX first. proposal.md is regenerated from the LaTeX with pandoc, and the DOCX is built from it.
- §2.3 now has five numbered steps: simulate, compare fairly, test the options, decide whether a bigger model is worth it, extension.
- §2.4–§2.7 are prose paragraphs.

To stay within two pages, some details now appear only in the protocol documents (workflow.md, definitions.md):
- the exact rounding formula, now described in words;
- the check that drops fold 1;
- the "7 Dec full draft" milestone;
- the half/double sensitivity mention under "why it is possible", which remains in the data table.

No new claims. PDF (tectonic) and DOCX (LibreOffice) are both 2 pages, references included. Not yet approved by Steven and David; not submitted.

D42 — 2026-11-06. Reina: "this would be the final version". Proposal **v1.3** (commit b2b48e5; cloud-forecasting/submission/THE-CHILI-proposal.pdf, .docx and .tex) is the team's final proposal. Whether and when it was submitted to the course is not recorded here. Next: plan the schedule from proposal to final report.

D43 — 2026-11-06. Reina asked for a first schedule: hard deadlines with deliverables and task order per milestone; a work split with clear boundaries and no names, where each person handles a different topic with concrete deliverables and formats (not forced where splitting is inefficient); and suggested meeting times. Draft written: cloud-forecasting/schedule.md.
- **Blocks:** five large blocks (protocol and setup 7–10 Nov; core experiments 11–18 Nov; full grid, variations and extensions 19–30 Nov; presentation 1–3 Dec; report 4–10 Dec).
- **Modules:** three per block, linked only through interfaces frozen on 10 Nov.
- **Review:** cross-review between modules.
- **Deadlines and cut order:** latest-start dates and a pre-declared cut order.
- **Meetings:** 14 meetings, 7 of them gates.

Team reaction (via Reina): prefers large blocks of time and per-person modules rather than everything together. This would replace the "everything together" preference in AGENTS.md for execution work **once the team approves the schedule**. Not yet approved. The machine choice is still open.

D44 — 2026-11-06. Reina: assume everyone works with AI and can finish several tasks in one sitting. Keep only truly hard deadlines, those fixed by data fetching or by model run order and compute time; at most 4 before 19 Nov; drop perfectionist detail; blocks are fine. schedule.md v2:
- **Hard deadlines before 19 Nov (3):** H1 10 Nov inputs and protocol frozen; H2 14 Nov long jobs started and statistical/ML done on chat; H3 18 Nov Stages 1–2 complete.
- **After 19 Nov:** H4 23 Nov Stage 3 (stop rule) and H5 30 Nov results frozen, plus the course dates (19 Nov, 3 Dec, 10 Dec).
- **Simplified:** four blocks with one module per person; short interfaces; 7 meetings. Dropped: per-task ordering, daily status file, soft internal deadlines (13 Nov, 1 Dec, 7 Dec), detailed review matrix.

Still a draft for team approval; the machine choice is still open.

D45 — 2026-11-06. Reina: hold a meeting on each hard-deadline date to align the level of detail. schedule.md v2.1 adds alignment meetings on H1 10 Nov, H2 14 Nov (new), H3 18 Nov, H4 23 Nov and H5 30 Nov. Each meeting uses the same standard check: units and definitions, interface formats, one fold end to end per module, and go / no-go with the cut order. There are 8 meetings in total. Still a draft for team approval.

D46 — 2026-11-06. Reina approved schedule v2.1 ("ok, perfect") and asked for a very brief start-up instruction document per Block 1 role, for each person's AI to read. Written in cloud-forecasting/block1/:
- **README.md:** shared rules. Own files only; one branch per role; proposed decisions go in notes files and M3 collects them; units; no fabrication; only two small model runs, each after kickoff approval.
- **M1-data-simulator.md**, **M2-parameters-measurement.md**, **M3-protocol-contract.md:** each gives ownership, what the role does not decide, tasks in order, deliverables and "done when".

Fold test days (from D36): chat 15–18 May, coding 13–16 May, pool 15–16 May. Module-to-person assignment is still open (kickoff, 7 Nov).

D47 — 2026-11-06. Reina: move useless or outdated files into an archive folder. New top-level `archive/` (index: archive/README.md):
- **bread-albert-heijn/:** the former project/artifacts, reviews, brief, proposal-requirements, schedule, sources.json, stages (proposal-prep, Step 1 and the bread Step 2–3 draft) and project/archive (renamed process-files).
- **cloud-proposal-prep/:** kickoff-meeting.md and review-notes-steven.md.

Files were moved with `git mv`, so history is preserved, and 33 relative links were rewritten; a link check finds 0 broken links. The root, project and cloud-forecasting READMEs are updated. The M3 block-1 doc now says to write a new Step 2–3 contract rather than redraft the archived one.

Kept live: project/decisions.md, project/brainstorm/, docs/, templates/, and everything else in cloud-forecasting/.

D48 — 2026-11-07. Reina: assign the CS student to David and the economics student to Steven, subdivide so that Reina also takes CS/ML work, and state every dependency between people's files so nobody does wasted work or gets stuck.

**Assignment:**
- **David:** data, simulator, environment and runner; ML models; full grid and sharing.
- **Steven:** parameters and energy-accounting rules; statistical models; variations.
- **Reina:** interfaces, protocol and contract; Chronos-2 from the Block 1 trial on; headroom; extensions and the management method.

The Chronos-2 trial moves from M2 to Reina, `requirements.txt` from M2 to David, and Steven gains the energy-accounting rules plus evidence for B3 and C3.

**Updated files:**
- block1/README.md now has a hand-off table: what, from → to, needed by, fallback.
- The three role docs each list "You need" and "Others need from you".
- schedule.md v3 has who-does-what per block, a code and file owner table, and a hand-off table for Blocks 2–3.
- AGENTS.md: the interaction preference now points to cloud-forecasting/README.md, and execution work is split by person with cross-review. This replaces "everything together".

The machine choice is still open (kickoff).

D49 — 2026-11-07. Reina: "我们直接用colab吧". Every model run whose energy we report runs on **Google Colab with a GPU**, so that all energy numbers come from the same machine. Code may be written and debugged anywhere.
- **Measured vs estimated:** NVML gives measured GPU power; CodeCarbon's CPU and RAM figures are estimates.
- **GPU type:** each energy log records the GPU type Colab assigns. Comparisons use runs on the same type.
- **Updated files:** the block1 docs (README machine note; M2 task 1 changed from a machine comparison to a Colab measurement check; M3's Chronos-2 trial on Colab) and schedule.md.
- **Risk:** sessions time out, so long runs must save outputs as they go. Re-check after Reina's Chronos-2 trial whether free Colab is fast enough for H2.

D50 — 2026-11-11 (recorded 23:26 UTC). **Chronos-2 feasibility trial on Colab approved by the team.** Reina reported that David and Steven agreed in the team chat; the chat itself is not in the repo.
- **Scope:** `src/trials/chronos2_trial.py` at commit `7e47507`; chat fold 1 tune day (14 May) only; the script refuses test days; 3 repeats; Colab T4 GPU (the same type as Steven's energy check).
- **Budget:** about 10 Colab minutes. One retry of the unchanged command is allowed after a disconnect.
- **Output:** feasibility only (run time, memory, energy method), not a result (protocol §6). Written to `results/trials/`.
- **Runner:** Reina.
- **Not covered:** this does not approve the earlier Block 1 CPU runs (H1 item D-AP2), Phase A, or any test-day output.
- H1 meeting outcomes will be recorded as D51–D53.

D51 — 2026-11-12. **H1 meeting: the team adopts the automated relay** (Reina, for the team). It replaces the hand-run round-robin review after rounds 1 (Steven's AI) and 2 (David's AI).
- **How it works:** one person's AI at a time coordinates fixer and fresh verifier agents. People decide only `decide` issues, listed in `project/automation/decisions-waiting.md`.
- **Process and files:** `project/automation/` (README v0.1, relay prompt, state, digest, `check_all.py`); board AI-27.
- **File ownership:** fixers may fix `auto` issues in anyone's file; owners see every change in the leg log.
- **Defaults in force until the team sets others:** 400k sub-agent tokens per leg; a cheaper model for mechanical fixes and the strongest for checking `notify` fixes and writing decision options.
- **Not decided here:** the other H1 items, recorded as D52–D53 when decided.

D52 — 2026-11-12 (recorded 2026-11-12T02:34:48Z). **H1 meeting: method and input decisions.** Reina chose at the meeting, one item at a time, from the options in `project/automation/decisions-waiting.md` and the checklist page. Each choice was the AI-recommended option. David and Steven are asked to confirm or object; an objection becomes a recorded amendment.
- **Phase A (R20):** staged start. Steven writes copy-yesterday first; the chat fold-1 test batch then runs with copy-yesterday, LightGBM, the NN and Chronos-2. ETS/ARIMA join once written.
- **Demand measure (A1, D-M1, R01; resolves R19):** weighted, 0.47 × input + output. Input-only and output-only are checks. `data/processed` is rebuilt for it before any forecast.
- **ETS/ARIMA season (R21):** subtract an hour-of-day profile computed from the training days, fit non-seasonal ETS/ARIMA to the rest, add the profile back. The same in every fold.
- **LightGBM/NN design (R23):** David's design in `ml.py` is approved. A 99% version takes its point forecast from its exact twin's saved file, so no model is fitted twice.
- **File formats (D-IN5, R03):** all three of Steven's changes are accepted (component column, separate tune phase, weighted capacity).
- **Device (R06, T34):** copy-yesterday, the control, ETS, ARIMA and LightGBM on CPU; the NN and Chronos-2 on GPU; all on the same Colab T4 runtime.
- **Counting waste (D-M10):** whole spare servers are the headline; fractional unused capacity is a check.
- **Reliability band (D-M4):** set from a pre-test check (tune 13 May, measure 14 May) before any test-day result is read. Fallback 0.75–1.5%.
- **Winner rule (D-M5):** lower total AND lower on at least 3 of 4 days (2 of 2 for the pool), otherwise inconclusive. The same rule applies to headroom > 1.
- **"Add up" (D-M2, C1):** the interaction number plus its 2×2 table, against copy-yesterday on separate servers.
- **"AI more efficient" (D-M3, C3):** only forecaster energy is divided by 2 and 10, with a note that scaling idle power too cancels out.
- **New observations (D-M6, T2/T4):** fit once, then filter forward.
- **Margin and control (D-M7):** the proposed rule in interfaces §6, with David's always-feasible search.
- **Development data (D-M9):** no test-day metric before a model's settings are committed.
- **Capacity variations (Block 3, T40):** a 5-point grid (×2, ×1, ½, ¼, 1/10), with the margin re-tuned at each.
- **Company traces (Block 3, R35):** the same three setups (H100 TP2 / H100 TP8 / H200 TP4) for every trace.
- **Inputs (D-IN1–D-IN4):** Steven's parameters and energy rules and David's data, folds and simulator are accepted. Capacity and w stay labelled "estimate" with their ranges; the ML.ENERGY latency-factor source has been read only by AI.
- **Minor items:** all 13 pass.
- **Block 1 runs (D-AP2):** approved after the fact, as feasibility checks only.
- **Test-day exposure (D-AP1), Reina's side:** only run times were seen, no forecast values or accuracy numbers. David's part (the copy-yesterday check) is still to be answered.
- **Not yet decided:**
  - approval of the protocol and interfaces on an exact commit, and the contract for Phase A only (D-AP3–D-AP6), all after these choices are written into the documents;
  - go/no-go;
  - field-log consent (D-P5, David and Steven);
  - D-P items that the relay (D51) has replaced are marked so.

D53 — 2026-11-12. **Relay v0.2: decisions go to whoever can answer for them, and the boundary is learned in practice** (Reina, confirmed for the team; David and Steven asked to confirm).
- **Why (Reina):** people and AIs never share the same level of detail. People cannot answer for consistency choices they cannot judge, and pushing those to people wastes time without adding responsibility. Which decisions belong to people should be learned from where people follow the AI, object or bring new ideas.
- **Rules** (project/automation/README.md v0.2):
  - **Three levels:** (1) AI decides and fixes; (2) AI decides, and one owner is informed and may veto within 48 h or before the next gate; (3) people decide.
  - **Routing:** level-3 items go to the one person whose expertise covers them (David: data, code, ML; Steven: parameters, energy, statistical models; Reina: method, interpretation, workflow; the team for goals, scope, conclusions and budget).
  - **Approvals:** documents that only implement approved decisions pass on an independent verifier plus check_all; people keep go/no-go, Phase B, interpretation and final claims.
- **Learning:**
  - a decision ledger (`project/automation/decision-ledger.csv`, backfilled with D52's 20 rows: 19 of 19 recommendations followed, none blind);
  - `goals.md`;
  - a separate workflow-analyst agent at each gate (or after 10 new ledger rows), about 80k tokens, writing proposals only to `workflow-proposals.md`;
  - blind checks to tell agreement from rubber-stamping.
- **Applied at once (P01):**
  - #9 (headroom across folds) is level 1: the total rule, as D52 says "the same rule applies to headroom > 1"; the relay corrects protocol.md:104 (R39).
  - #10 is level 1: D52's "all 13 minor items" is correct; the list was D-m1 to D-m14 without D-m6 (R52 closed).
  - #8 is level 2: Alibaba demand uses the weighted form, superseding D-m14; Reina may veto (R50).
- **Numbering:** approvals and go/no-go, earlier planned as D53, will be D54.

D54 — 2026-11-12. **The workflow analyst may change rules, not only propose; the fixer's model is chosen per batch** (Reina; David and Steven asked to confirm).
- **Why (Reina):** the analyst exists to keep the workflow improving, so it may abolish rules that no longer help. For safety, every old version is archived for a week so it can be retrieved if something goes wrong.
- **Rule changes:**
  - The analyst may change or abolish any workflow rule except five that only people change: (1) the level-3 list, where the analyst may lower but not raise a leg budget; (2) independence, meaning no self-verification and a verifier that cannot edit; (3) research integrity, meaning the time rules and the result-viewing rule; (4) the change procedure and archive rule; (5) the analyst's own file.
  - **Procedure:** archive each changed file to `project/automation/archive/<date>/`; one logged change at a time, with evidence, effect, risk and roll-back in `workflow-proposals.md`; a fresh verifier checks consistency and authority; Reina, as workflow owner, is notified and may roll back at any time.
  - **Retention:** archives are deleted after 7 days; git history keeps every version.
- **Fixer model:** sonnet for `check_all.py` failures and wording with the exact text given. Opus for code changes, repairs of reopened issues, text that must state what the code does, and anything reopened once. The model is recorded per batch, so the analyst can tune the rule. Evidence: sonnet on wording verified 4 of 4 (leg 1); sonnet writing D52 into the documents needed 13 corrections and mis-placed two citations (leg 3).
- **Files:** `project/automation/README.md` (sections "Changing the rules" and "Which model the fixer uses"); `agents/workflow-analyst.md`, `agents/fixer.md` (drafts, still not active); `archive/README.md`; `check_all.py` (archive-age check).
- **Numbering:** approvals and go/no-go will be D55.

D55 — 2026-11-12. **The three relay roles are active Claude Code agents** (Reina; David and Steven asked to confirm).
- **What:** `fixer`, `verifier` and `workflow-analyst` moved from the drafts folder to `.claude/agents/`, the only copy, so drafts and active files cannot drift apart. Every Claude Code session on `h1-review` (and on `main` after the merge) loads them at start.
- **Limits:**
  - the verifier has no edit tools;
  - the fixer edits only the files it is given, and its model is chosen per batch (D54);
  - the analyst may change workflow rules except the five people-only rules (D54).
- **Process:** the relay prompt and README now start the agents by name. `project/automation/agents/README.md` explains them, and `check_all.py` validates their frontmatter.
- **Numbering:** decision numbers are no longer reserved in advance. Approvals and go/no-go will take the next free number when they happen.

D56 — 2026-11-12. **Results are read as net energy saving first, then headroom; both are computed** (Reina, method owner; David and Steven asked to confirm).
- **Why (Reina):** the three options should be compared by what is saved after the forecaster's own electricity, so the net saving comes first. Headroom (saved ÷ extra) stays, because the study looked at it to avoid a dull "the bigger forecaster always wins": the ratio shows by how much, and where it stops paying. Adding one number costs little.
- **Order for every comparison:**
  1. net energy saving under the switch-off assumption = idle kWh saved against copy-yesterday − extra forecaster kWh;
  2. headroom = saved ÷ extra, with the break-even point across the capacity grid;
  3. spare server-hours, which do not depend on the switch-off assumption.

  The winner rule (D52) applies to the net saving.
- **To implement (R53, level 1):**
  - `src/headroom.py` adds a `net_saved_kwh` column (per efficiency scale and energy basis);
  - interfaces §8;
  - protocol §5 (the order above).
- **Model specification:** `cloud-forecasting/models.md` is created as the single model specification, checked against the code by `check_all.py` (Reina's request, same day).

D57 — 2026-11-12 (recorded 2026-11-12T19:39:50Z). **Repo restructure for people's reading and the agents' start-up cost** (Reina's request: "reorganize all the files in the repo, archive everything that should be archived; decision processes settled long ago need not be kept", for people's ease of understanding and the three agents' efficiency, consulting the three agents). The specific choices are the AI's, proposed until Reina confirms them (board AI-36).
- **How:** the workflow analyst (comprehension and process), the verifier (traceability) and the fixer (mechanical dependencies) were consulted separately and read-only (203,475 sub-agent tokens, measured). Where they disagreed, files that live documents or code cite as evidence stayed live.
- **Archived** (`git mv`, indexed in `archive/README.md`):
  - `project/brainstorm/`, the Block 1 start-up docs and David's Block 1 notes;
  - D01–D24, verbatim; this log keeps a summary and an index;
  - the 27 register rows closed by 12 Nov, each with the commit that closed it, plus the round-robin rules and the round log;
  - the relay hand-off notes of legs 1–4;
  - the board's task tables T01–T46.
- **Moved within the live tree:** three background surveys to `cloud-forecasting/background/`. `project/README.md` was folded into the root README; the cloud-forecasting README is now a file map.
- **Kept live, though old, because live files cite them:**
  - `meetings/h1-2026-11-10.md` (the D-M/D-IN/D-m IDs);
  - `notes/h1-protocol-walkthrough.md` (cited by the contract);
  - `notes/block1-reina.md` and `notes/block1-steven.md` (cited by code and `params.yaml`);
  - `workflow.md` and `data-review-checklist.md` (cited by the protocol);
  - `proposal.md` (cited by the contract).
  `notes/multi-agent-workflow.md` stays until the team closes T12 (decisions-waiting #12).
- **New check:** `check_all.py` fails on any broken relative markdown link.
- **Rules:** IDs are never changed or reused; no status was changed by the move; decision text is unchanged, except link paths that pointed into moved folders.
- **Left for people:**
  - Reina: whether to shorten AGENTS.md's per-stage sections, and whether to archive `docs/calibration-decisions.md` and `docs/control-walkthrough.md`. Both are her calibrated text.
  - The team: T12 (decisions-waiting #12).

D58 — 2026-11-12 (recorded 2026-11-12T19:51:55Z). **Reina's answers on the restructure** (Reina; T12 for the team).
- **D57 confirmed** as carried out (board AI-36).
- **AGENTS.md shortened**, on condition that the agents' responsibilities are preserved. The six per-stage sections became:
  - a list of responsibilities that hold in every stage;
  - a pointer table to `docs/step-N.md`, with each stage's most-used rules.

  A fresh verifier compared the old and new text rule by rule against `docs/step-1..6.md` and `docs/shared-controls.md` and found nothing lost. Four rules it found looser (expected-outcome budgets with rationale, result-viewing metrics, changed exact-version and action authority, minimal technical checks at protocol review) were restored, and three rules that are specific to one stage were moved back to their stage. Words: 2,227 → about 1,600. The full earlier text is in git at `b56d7ce`.
- **`docs/calibration-decisions.md` and `docs/control-walkthrough.md` archived** to `archive/workflow-calibration/`. Reina asked what the consequences are, and to archive only if all three agents think it is fine; they did. The consequences:
  - two references were updated (`docs/shared-controls.md`, `research-workflow.yaml`);
  - the field log's pin note says the repo copy now differs from upstream v0.8 in these files and in `AGENTS.md`, so later syncs must skip or re-apply them;
  - the calibration history is one folder further away.
- **T12 closed** (decisions-waiting #12): the multi-agent proposal is superseded by the relay (D51, D53, D55) and archived to `archive/cloud-block1/`. The contract's verifier line and the field log point to the new path.
- **Consultation cost:** verifier 38,032 + analyst 13,361 + fixer 22,694 = 74,087 sub-agent tokens (measured).

D59 — 2026-11-12 (recorded 2026-11-12T22:14:53Z). **Everyone learns the decisions they will explain, while the work goes on** (Reina, during the team meeting: "we want to proceed and learn at the same time. everyone needs to know the context and the decisions made that they are responsible for explaining in presentation").
- **What:**
  - a study guide of 31 decisions, each assigned to one explainer by area, matching the check-in slides: 4 for everyone, 8 David, 10 Steven, 9 Reina;
  - each card gives what we decided, why, what we rejected or its limit, and the likely question with a short answer;
  - source `project/explainers.json`; generated `project/explainers.md`; the study page https://claude.ai/artifact/1QqKMBKYKgd2TTKe9ks5ii has a self-test, shared "I can explain this" ticks and an "Ask or object" box. The box is also where David and Steven confirm or object to the D52 choices.
- **Rule:** the AGENTS.md handoff rule now adds a card for every new board row that could be asked about in the presentation.
- **Assignment** (the AI's proposal; each person may swap cards): by owner of the work (D48), so each person explains what they built.

D60 — 2026-11-12 (recorded 2026-11-12T22:54:28Z). **Weighted-token rounding confirmed** (Reina, R70, decisions-waiting #15). The rebuilt weighted demand (R37) rounds 0.47 × input + output half-even per service-minute, then sums; this is now the confirmed convention for weighted research runs. It moves at most ±1 token on 188 tie minutes (89 chat, 99 coding). Same session: the Colab T4 package check (R22) passed after removing Colab's torchvision (new issue R74), and the approved Chronos-2 trial (D50) ran on a T4 (`cloud-forecasting/results/trials/`, feasibility output).

D61 — 2026-11-12 (recorded 2026-11-12T23:13:57Z). **Reina's answers on the reading rules** (decisions-waiting #14, #17, #18).
- **Primary outcome (R71): (a)** net energy saving is the primary outcome, as D56 reads results; spare server-hours are reported third (they need no switch-off assumption). The relay rewrites protocol.md :9 and :95.
- **Pending or estimated energy in the winner rule (R73): (a)** the winner rule (rule 3) uses the labels of the headroom rule (rule 5): pending energy gives no winner claim; estimated energy gives a claim labelled "estimated".
- **The headroom rule stays** (Reina asked to confirm): rule 5, headroom > 1 for versions in the reliability band, read as a ratio of totals over the test days plus at least 3 of 4 days (2 of 2 for the pool). Rules 3 and 5 now share one structure: in-band versions only, a total over the test days plus consistency on at least 3 of 4 days, otherwise inconclusive, and the same pending/estimated labels.
- **R62: apply.** contract.yaml:8-9 names D-AP6 and David's part of D-AP1 as still open.
- **Not decided here:** option C counting (#11); Reina asked for a full calculation structure of the three options first.

D62 — 2026-11-12 (recorded 2026-11-12T23:35:02Z). **A descriptive headroom-ranking check is added** (Reina; protocol amendment, declared before any test-day result is seen).
- **What:** for option A only (each exact-goal model against copy-yesterday, where the forecaster's extra energy is clearly positive), report whether ranking the in-band versions by total headroom (rule 5's ratio of totals) instead of total net saving would change any winner under rule 3's structure. The check is reported whatever it shows.
- **Not a winner rule:** winners are still decided only by net saving (rule 3; D56, D61). The check is descriptive and never used to pick, drop or relabel a winner.
- **Why only option A:** for option B (`chronos2_q99` shares one call with its twin) extra energy is about zero, for option C (one forecaster instead of two) it is negative, and for the no-AI control it is zero, so headroom is undefined or misleading there.
- **Why:** net saving ranks by total energy saved; headroom by efficiency. With forecaster energy about 50,000 times smaller than a spare server-hour (AI-41), the two usually agree; the check shows whether they do, so the presentation can answer "would a different measure change the winner?".
- **To do (relay, level 1):** write it into protocol §5 (after rule 5) and the step-2-3 check registry; register R76.

D63 — 2026-11-12 (recorded 2026-11-12T23:40:02Z). **Results are read in three layers** (Reina: "这三层非常合理", these three layers are very reasonable).
1. **Main result (rules frozen):** each option is one switch, changed alone against the common baseline (copy-yesterday, exact goal, separate fleets); the winner rule (rule 3, net saving) says which single switch saves most. A winner does not mean "use only that option".
2. **Combination table:** switches turned on together (2×2×2: forecaster × goal × fleet), with the interaction, saving(both) − saving(each alone), to show whether options add up or cut the same waste. Descriptive; part of the option-C structure (#11).
3. **Dials (Block 3 proposal):** how far to turn each switch, e.g. the quantile level (90%, 95%), the share of capacity pooled, or a blend of forecasters. Each setting is chosen on the tune day, never the test day. A new analysis, so it needs its own recorded approval before it runs.
- **Still open in #11:** the five calculation rules for option C (common days 15–16 May; coding re-run on the pool's calendar; separate arm = chat + coding summed; two forecasters vs one; separate-arm reliability as total short minutes ÷ total minutes) and the optional time-of-day breakdown.

D64 — 2026-11-12 (recorded 2026-11-12T23:45:33Z). **How option C (sharing) is counted, and how the three options fit one calculation** (Reina, #11, R54: "关于#11 option c的规则可以", the option C rules are fine).
- **One building block:** every run is a cell (forecaster, goal, fleet). Common baseline: copy-yesterday, exact goal, separate fleets. N(cell) = [I(baseline) − I(cell)] − [E(cell) − E(baseline)], with I = idle kWh and E = forecaster kWh.
- **Options:** A = N(Chronos-2, exact, separate); B = N(m, 99%, separate) − N(m, exact, separate); C = N(m, exact, pooled) − N(m, exact, separate). Interactions from the 2×2×2 table (D63).
- **Five rules for option C:**
  1. options are compared with each other on chat + coding, 15–16 May, the only days with a pooled run;
  2. coding is re-run for 15–16 May on the pool's calendar (training from 12 May), because its main folds 3–4 train from 10 May;
  3. separate arm = chat + coding spare server-hours and idle kWh, added day by day;
  4. the separate arm pays for two forecasters, the pool for one;
  5. separate-arm reliability = total short minutes ÷ total minutes of both fleets (each fleet's own share also reported).
- **To do (relay, level 1):** write this into protocol §5 rule 4 and models.md option C; add the coding-on-pool-calendar runs to the run list (R77).

D65 — 2026-11-12 (recorded 2026-11-12T23:52:33Z). **Time of day and day of week** (Reina: "1 now, 2 Block 3, 3 not now, add the day-of-week check"). Declared before any test-day result is seen.
1. **Now, a secondary result: evaluate by period.** Each test day is split into four fixed 6-hour blocks in UTC (00–06, 06–12, 12–18, 18–24; the trace's local time zone is not known here). For each block: net saving, spare server-hours and short-minute share per version. A block-level "A beats B" claim uses rule 3's structure inside the block (higher total over the test days and on at least 3 of 4 days, 2 of 2 for the pool) and is made only if both versions' short-minute share **within that block** is inside the reliability band. Block results never override the main (whole-day) winners. Needs the simulator to report per-block results (R80).
2. **Block 3 proposal: a time-aware margin for every version** (an hour-of-day shape learned from the training days plus one level tuned on the tune day, as `control_hod` does), treated as a fourth switch in the layer-3 framework (D63). Needs its own approval before it runs.
3. **Not now: hourly carbon-intensity or price weights.** No sourced hourly series for the datacenter's region; the constant grid factor (C4) stays, stated as a limitation.
4. **Day-of-week check.** Every result table labels each test day with its weekday (12 May 2024 is a Sunday). Copy-yesterday is weakest where its reference day crosses a weekday/weekend boundary: chat 18 May (Saturday, copies Friday) and coding 13 May (Monday, copies Sunday); the pool's 15–16 May (Wed–Thu) are unaffected. A pre-declared robustness check re-applies rules 1–5 without those days (at least 2 of 3 remaining days for a win); if a conclusion changes, both are reported and the main result stays the all-day one.

D66 — 2026-11-12 (recorded 2026-11-13T00:08:29Z). **Which forecaster energy decides the winner** (Steven, decisions-waiting #16, R72; chose option (a), the AI recommendation). Declared before any test-day result is seen.
1. The winner rule (protocol §5 rule 3) and headroom use **gross** forecaster energy at `ai_efficiency_scale` 1: GPU energy integrated over the run including the GPU's idle floor, plus estimated CPU and RAM. This is the case where a GPU is kept on just to forecast, and it is conservative against GPU forecasters (NN, Chronos-2).
2. **Net of idle** (GPU energy minus the idle baseline measured before each repeat) and the C3 efficiency scales are reported as checks. If the gross and net conclusions differ, both are reported and the main result stays the gross one.
3. This confirms Steven's Block 1 proposal P-M2-2 (`notes/block1-steven.md`), which until now was only proposed (interfaces §8 `energy_basis`, `notes/energy-accounting.md` §3).

D67 — 2026-11-13 (recorded 2026-11-13T00:19:26Z). **An energy–reliability trade-off curve is added** (Reina: "add the trade-off curve"). Declared before any test-day result is seen.
- **What:** besides the main 1% shortage target, every version's margin is also re-tuned on the tune day to **0.5%** and **2%** short minutes (the same margin search, `shortage_target` changed), and the test day is re-simulated at each target. For each version this gives three points of energy saved (net saving, spare server-hours) against test-day short-minute share: its trade-off curve.
- **How it is read:** secondary and descriptive. Winners are still decided only at the 1% target with the reliability band (rule 3). The curves report, per series, whether one version is better at every target or whether rankings cross (e.g. "A wins if 2% is acceptable, B if 0.5% is required"); a crossing is reported, not used to pick a winner.
- **Cost:** re-simulation only; forecasts are reused (like the capacity grid), so no new model runs or Colab time.
- **Why:** reliability matters in its own right (Reina); comparing energy at one reliability level only would hide methods that are better when users must be served more reliably.
- **To do:** protocol §5 and the check registry (R84, Reina's file); the margin search and runner accept a shortage target and `runs.csv` records it (R85, David's file).

D68 — 2026-11-13 (recorded 2026-11-13T00:52:01Z). **The workflow analyst also reviews relay efficiency** (Reina: "add the related issue checks to the analyst's responsibility"). Reina changed the analyst's own definition, a people-only rule (D54 rule 5).
- **What:** `.claude/agents/workflow-analyst.md` gains item 7, relay efficiency: legs per gate; tokens per leg and per fixed or verified issue; legs that fixed nothing; extra legs counted by cause (decisions made during legs, owner-rule splits, reopens, scope changes, coordination conflicts); start-up overhead; a one-line efficiency summary in every report.
- **Input for the next review (H2, 14 Nov):** Reina's AI's observations, appended to `workflow-proposals.md` as input to be tested against the data, not as findings.
- **Archive:** the previous analyst file is in git (the 7-day folder is for the analyst's own changes; this change is a person's).

D69 — 2026-11-13 (recorded 2026-11-13T00:56:33Z). **The workflow analyst runs more often, in its own sessions** (Reina: "i need the analyst to be checking and used more frequently, so we can adopt improvements in time").
- **Quick check every day** (about 40k tokens): what changed since the last check, small evidence-backed changes or proposals, and the relay-efficiency line (D68).
- **Full review at each gate** (H2 14 Nov, H3 18 Nov, H4 23 Nov, H5 30 Nov; about 80k tokens), or when 10 or more ledger rows are unreviewed.
- **Own scheduled session, not inside a fixing leg:** a scheduled task opens a fresh session each morning; it takes the relay only if it is free and releases it at once, so a burst of decisions no longer consumes a fixing leg (as in leg 8). Fallback: a leg may start a quick check only if 20 or more ledger rows are unreviewed and no analyst session ran in the last 24 hours.
- **Files changed:** `.claude/agents/workflow-analyst.md` (modes; people-only, D54 rule 5), `project/automation/README.md` and `relay-prompt.md` (when the analyst runs). Earlier versions are in git.
- **Schedule:** scheduled task `trig_01BBtJeRv7BqEnbGGGDYvJA8`, every day 13–30 Nov at 07:23 Chicago time (first run 13 Nov, 13:23 UTC), a fresh session each time, push notification to Reina. Reina can pause or delete it at any time.
- **Cost:** about 0.7–1 million tokens over 14–30 Nov (quick checks plus four full reviews, plus a verifier when rules change). Reina may stop or change the schedule at any time.

D70 — 2026-11-13 (recorded 2026-11-13T01:38:29Z; 12 Nov 2026, 19:38 CST). **Phase A go** (team, reported by Reina: "we've confirmed to start phase A right after steven's done his current relay run if there are nothing else in the way"; details confirmed by Reina the same evening).
- **Scope:** chat fold 1 only (train 12–13 May, tune 14 May, test 15 May), lead 10 min, capacity ×1, shortage target 1%; versions `naive_yday`, `control_hod`, `lgbm`, `lgbm_q99`, `nn`, `nn_q99`, `chronos2`, `chronos2_q99`; 3 energy repeats; on the Colab T4 runtime with the R74 setup step. ETS and ARIMA join later (not written).
- **Budget:** the contract's Colab minutes (expected / hard): David 300 / 750, Steven 150 / 350, Reina 100 / 250, repair 50 / 150. Phase A is expected to use well under one hour.
- **Expected outputs:** one runs.csv row (plus per-block rows) per version, forecast files with meta records, energy logs per version; then headroom rows. The run uses approval ID **D70**.
- **Start condition:** after Steven's relay leg 11 (verify-only) releases the relay, with check_all passing and nothing reopened that touches the Phase A code path (R56 Chronos guard, R94 headroom keys).
- **Reliability band (#19, D-M4):** 0.75%–1.5% at the 1% target. For the trade-off curve (D67) Reina asked the band to be "calibrated also"; the AI reads this as the same band scaled to each target: 0.375%–0.75% at 0.5% and 1.5%–3% at 2% (**AI's reading, Reina to confirm**). The curve is re-simulated from Phase A's saved forecasts once a re-simulate command exists (R103); no new model runs.
- **Result-viewing rule (#13, D-AP6):** a phase's test-day results are first viewed after that phase's go decision (this one); afterwards they may be read as they arrive, and no method, margin, criterion or stop rule changes because of them.
- **Test-day exposure (#4, D-AP1), David's part:** nothing seen.
- **Not part of this go:** Phase B (its own decision), option C runs (#25 open), the dials (Block 3).

D71 — 2026-11-13 (recorded 2026-11-13T01:41:25Z; 12 Nov 2026, 19:41 CST). **Calibrated band confirmed** (Reina: "yes"). The AI's reading in D70 is confirmed: for the trade-off curve (D67) the reliability band is scaled to each target, 0.375%–0.75% at 0.5% and 1.5%–3% at 2%, with 0.75%–1.5% at the main 1% target. The contract's freeze record and human authorization are filled from D70 and D71.

D72 — 2026-11-13 (recorded 2026-11-13T03:01:55Z; 12 Nov 2026, 21:01 CST). **Phase A pause resolved: compare versions at equal achieved reliability** (team, via Reina: "b"; decisions-waiting #28). Declared **before anyone has looked at energy, spare server-hours or savings**; only the test-day short-minute shares were seen (needed to apply the pause rule).
- **Why:** on 15 May only 1 of 8 versions reached the band (0.75%–1.5%); most were more reliable than targeted (0%–0.69%). Comparing energy across versions at different reliability is unfair, and widening the band would leave copy-yesterday (0%) unequal to everyone.
- **Method (protocol amendment, §10):**
  1. For every version, the margin is re-tuned on the **tune day** to each of the targets **0.5%, 1%, 1.5%, 2%, 3% and 5%** short minutes (the D67 curve, extended so the achieved test-day levels can bracket 1%), and the test day is re-simulated with the saved forecasts. No refit, no new forecasts, no new Colab runs.
  2. Each version then has points (achieved test-day short-minute share; spare server-hours, idle kWh, net saving). Energy at a common achieved level s* is read by **linear interpolation between the two bracketing points**, after sorting by achieved share.
  3. **Main comparison level s* = 1%** achieved short minutes (the original target); **0.5% is a secondary level.** A version whose points do not bracket s* is "not comparable at s*" and is reported, never extrapolated. If energy is not monotone in achieved shortage between the bracketing points, the comparison is flagged.
  4. The winner rule (rule 3: total over the test days and at least 3 of 4 days, 2 of 2 for the pool; gross energy at scale 1, D66) and the headroom rule (rule 5) are applied to these matched values. Phase A has one test day, so it shows the pipeline, not a winner claim.
  5. The fixed-target results (1% target with the band) are still reported unchanged, as the pre-registered view.
  6. Contract C3 becomes: at least 80% of versions bracket s* = 1%; otherwise pause.
- **Specifics** (target grid, s* levels, interpolation) are the AI's proposal under the team's choice (b); Reina may change them, but only before any energy or savings figure is viewed.
- **To do (relay):** the re-simulate command (R103, David's file); the analysis code for matched comparison (new); the protocol §5/§10 amendment and contract C3 (Reina's files); then re-simulate Phase A. All by an AI that does not own the files it verifies.

D73 — 2026-11-13 (recorded 2026-11-13T21:22:37Z; 13 Nov 2026, 15:22 CST). **Project moved to a new Claude account (Reina's request); migration partly done.** Reina's AI session in the new account read the repo (branch `h1-review`, commit `72a3223`) and took the relay as a non-leg session. Scope per Reina: no experiment, no re-simulation, no relay fixing leg, no viewing of energy or savings (D72 rule kept).
- **Done:** repository access and the relay hold/release; this record; board row AI-48 and "Where we are".
- **Not done, and why:** (1) the board page and the study page were **not republished**: this session has no artifact-publishing tool, so there are no new links; the old links in `AGENTS.md`, `README.md`, `project/board.md`, `project/explainers-url.txt`, `project/automation/README.md` and `scheduled-analyst-prompt.md` are unchanged and the old pages are out of date (MIGRATION.md steps 2, 3, 5 still open). (2) The daily workflow-analyst task was **not recreated**: creating it was refused with "Scheduled tasks are off for your organization" (admin setting Organization settings → Capabilities). No workaround was tried. The old task `trig_01BBtJeRv7BqEnbGGGDYvJA8` is therefore still the only one, in the old account (MIGRATION.md step 6 still open; do not delete it until the new one exists).
- **Needs a person:** Reina publishes the two pages from a session that has the artifact tool (or asks the organization admin), then gives the new links so the link update and `check_all.py` can be run; an organization admin enables scheduled tasks; then the task is recreated with the repo attached as a source (steps in the hand-off).

D74 — 2026-11-14 (recorded 2026-11-14T00:57:13Z; 13 Nov 2026, 18:57 CST). **Matched net saving uses one fixed copy-yesterday baseline for every version** (Reina: "b"; decisions-waiting #30, issue R114). Decided **before anyone has viewed a matched value** (D72's condition).
- **Rule:** net saving at s* = copy-yesterday's idle kWh at one fixed reference point (the AI's proposed default: its 1% target; the exact point is a detail Reina may still change before any matched value is viewed) − the version's idle kWh interpolated at s* − the version's own model energy. The same baseline is used for every version, so net-saving rankings are on one yardstick. Rejected: (a) per-target baselines with a footnote; (c) ranking only on idle kWh and spare server-hours (it would drop model energy from the headline, against D61 and D66).
- **Why:** versions bracketed by different targets would otherwise get different baselines; copy-yesterday stays near 0% achieved, so its own curve cannot be matched at s*.
- **To do (relay):** change `src/matched.py` (and `src/headroom.py`:128 if the baseline is read there) and the protocol §5/§10 wording (R108); a fresh verifier from a different person's AI checks it. No code or document was changed in this session. Reina's instruction (14 Nov): pages and the analyst task stay in the old account; after each relay leg the hand-off note starts with "board page out of date".

D75 — 2026-11-14 (recorded 2026-11-14T01:02:40Z; 13 Nov 2026, 19:02 CST). **Baseline point confirmed:** Reina confirmed the default in D74: the one fixed copy-yesterday baseline for the matched net saving is copy-yesterday's idle kWh at its 1% target. Reina added that it may be adjusted later according to the actual results. **Boundary recorded by the AI (to be confirmed by Reina):** under D72 and D70, a change made *after* anyone has viewed a matched value would be a method change based on results; it would need its own decision, with the original rule and results kept and the change labelled as a post-hoc sensitivity check, not a replacement. Before any matched value is viewed, the point may still be changed freely.

D76 — 2026-11-16 (recorded 2026-11-16T06:23:18Z; 16 Nov 2026, 00:23 CST). **Model-energy term of the matched net saving: D56's extra energy** (Reina: "a"; decisions-waiting #32). Decided before any matched value was viewed. D74's words "the version's own model energy" are read as D56's *extra* model energy, i.e. the version's model energy minus copy-yesterday's own forecaster energy (divided by the efficiency scale for scales 2 and 10; gross energy at scale 1 decides the winner, D66).
- **Rule:** net saving at s* = copy-yesterday's idle kWh at its 1% target (D74, D75) − the version's idle kWh interpolated at s* − the version's extra model energy (D56). One definition of net saving in the fixed-target and the matched views. Rejected: (b) the whole model energy (every version would shift by the same amount; rankings and rule-3 wins unchanged, only level, sign and break-even change).
- **Already built this way** (leg 13, labelled "pending Reina"). To do (relay, level 1, R119): replace the "pending" wording by "decided, D76" in `protocol.md` §5 item 4, `interfaces.md` §8, the `src/matched.py` docstring and CHK-14; no calculation changes. A fresh verifier from a person other than the author checks it.

D77 — 2026-11-16 (recorded 2026-11-16T17:36:11Z; 16 Nov 2026, 11:36 CST). **R110 run by the relay coordinator as an exception to the fixer rule; Phase A matched analysis written; contract C3 met.** The fixer agent refused R110 because its definition (`.claude/agents/fixer.md` rule 5) forbids computing any metric on a test day. Reina chose "I run it" (16 Nov): Reina's AI session ran the approved commands itself (`python -m src.resimulate ... --approval D72` at 0.005, 0.015, 0.02, 0.03, 0.05 for all 8 versions, then `python -m src.matched`) and committed the rows (`5dac5dd`). Output was redirected to scratch files; no energy, spare-server-hour, idle-kWh or net-saving value was printed or read by any agent. This is an exception, not a rule change; who may run approved re-simulations in future legs is left to the workflow analyst (proposal) and the people.
- **Integrity check (fresh verifier, short-minute shares and provenance only):** 48 runs rows (8 versions × 6 targets), 192 block rows, 40 provenance rows with approval D72 and forecast hashes matching; original rows byte-identical; no forecast, energy or model file changed; margins tuned on 14 May only.
- **Contract C3:** 7 of 8 versions bracket s* = 1% (87.5%, at least 80%), so no pause. naive_yday (copy-yesterday, achieved shortage 0 at every target) is "not comparable at s*", as expected; nn does not bracket 0.5%. 6 of 8 bracket 0.5%. Matched values (`results/matched.csv`) exist and are first viewed by the people.

D78 — 2026-11-16 (recorded 2026-11-16T18:12:00Z; 16 Nov 2026, 12:12 CST). **Two choices by Reina, both option (a)** (decisions-waiting #33 and #35). Decided before the matched values were read together.
- **#33, wide brackets:** every matched value is reported with its bracket (the two achieved short-minute shares it interpolates between) and its width; a note says that wide brackets are less reliable (example: control_hod, about 0.07% to 2.0%). No threshold rule and no change to D72's linear interpolation.
- **#35, who runs approved re-simulations:** the relay coordinator may run commands that a recorded decision and a verified protocol already approve (as R110 did under D72 and D77), with all output kept out of view; a fresh agent then checks integrity only. Fixers still never run experiments, and the viewing rules (D70, D72) still hold. Anything not already approved still needs a person (go/no-go, Phase B, new trials).
- **To do (relay, level 1, R123):** write #35's rule into `project/automation/README.md` (decision rights) and `.claude/agents/fixer.md` cross-reference, and #33's reporting note into protocol §5 and interfaces §8. Nothing was changed in this session beyond records.

D80 — 2026-11-17 (recorded 2026-11-17; Reina, in chat with Reina's AI). **Two choices by Reina for the 18 Nov meeting.** ID D79 stays reserved for the Phase B decision (draft in `cloud-forecasting/meetings/h2-meeting-2026-11-17.md`), which the team records after the meeting.
- **H3 moved, option (a).** The team meeting is on 18 Nov, the original H3 date, and Phase B has not started, so H3 (Stages 1–2 complete) moves. The new H3 date is set once each person has posted the wall-clock minutes of their first (module, fold) job; H4 (23 Nov) is unchanged for now. The AI proposed, and Reina has not yet confirmed, a fixed review time: the evening after the first folds finish [FILL: date and time]. No result value may drive the date (D70). If the timings show H4 is at risk, the cut order in protocol §8 and a new decision apply.
- **Status slide without numbers.** The 19 Nov check-in status slide shows progress and the stop rule only: no energy, spare-server-hour, saving or headroom number, even labelled preliminary. This is stricter than `checkin-2026-11-19.md` rule 1, which allows labelled numbers from checked runs; the check-in plan is updated to say so.
- **Not decided here:** Phase B (D79), ETS/ARIMA being left out of Phase B, and #23, #24, #25, #27.
- **Supersedes:** nothing; it applies option (a) of the H3 item in the meeting sheet and sets the status-slide option the sheet recommended.

D81 — 2026-11-17 (recorded 2026-11-17T03:30Z; Mon 16 Nov 2026, evening, Chicago). **Correction of a date error that affected D80.** Reina said the meeting is on Tuesday 17 Nov. Reina's AI had read "tomorrow" against the server clock (UTC, already 17 Nov) and wrongly moved the meeting sheet and pack to Wed 18 Nov, and described the meeting as falling on the H3 date. The error is the AI's.
- **What is corrected:** the meeting is Tue 17 Nov; tonight (Mon 16 Nov) is the pre-work; 18 Nov is H3's original date, the day after the meeting; Reina has little time on Wed 18 Nov, so nothing in the plan needs her that day. Files renamed to `h2-meeting-2026-11-17.md` and `meeting-pack-2026-11-17.md`; board AI-54 corrected.
- **D80 is not edited** (the log is append-only). Its status-slide choice (no result numbers) is unaffected. Its H3 choice, option (a), was made on the mistaken premise that the meeting is on H3's date; the plan still treats it as in force, with the new date set on Tuesday evening once the first timings are in. **Reina to re-confirm or change it.** If she reverses it, a new decision follows.

D82 — 2026-11-17 (recorded 2026-11-17; Mon 16 Nov 2026, evening, Chicago). **Three choices by Reina, answering the question in D81.**
- **H3 move re-confirmed:** option (a) of D80 stands ("顺延"). The new H3 date is set on Tuesday evening once each person has posted the minutes of their first (module, fold) job.
- **Planning dates may slip.** Reina: the earlier plan can all be pushed back a few days and caught up later. So the planning dates H3 (18 Nov), H4 (23 Nov) and H5 (30 Nov) may each move by a few days; the number of days is not set yet and is set with the new H3 date. **Fixed by the course and not moved:** the 19 Nov check-in, the 3 Dec presentation and the 10 Dec report. The cut order (protocol §8) is unchanged. **AI's reading, for Reina to confirm:** the stop-rule dates (Stage 3 only if Stage 2 is done by H3; extensions only if Stage 3 is done by H4) move with their gates by the same number of days; `schedule.md` and the contract keep the old dates until the new ones are set, and each date change gets its own entry.
- **Deck tool.** The check-in deck is built by Claude working in Canva through the Canva connector; Canva's own AI generation is not used (Reina: "用canva连接器连claude"). Claude writes all the text. Each person's AI writes their own slide text in `cloud-forecasting/meetings/checkin-slides-<name>.md`; Reina's AI assembles the deck in Canva from those files, so three people never edit one design. Fallback if the connector fails: a slides artifact or a PowerPoint file made by Claude. *Corrected before commit: the first version of this entry misread Reina's message as "not Canva".*

D83 — 2026-11-17 (recorded 2026-11-17; Mon 16 Nov 2026, evening, Chicago). **Shared Canva design, each person builds their own pages with their own Claude** (Reina: "I would like Canva set as shared, everyone can use their Claude for their Canva page creations"). Supersedes the assembly step in D82's deck-tool bullet; the rest of D82 stands.
- **Rule:** one shared Canva design with edit access for the team; everyone connects the Canva connector to their own Claude. Claude writes the text and chooses the layout; Canva's own AI generation is not used. Page ownership: David page 3; Steven page 4; Reina pages 1, 2, 5 and the skeleton; pages 6 and 7 one line or question per person. Nobody edits another person's page.
- **Risks the AI noted (Reina may accept or change them):** two people editing one design at once, and three Claudes giving three looks. Mitigations: page ownership, a skeleton first, plain shared fonts and colours, and the slide text kept in `checkin-slides-<name>.md` as a backup. The Canva link is an edit link and is not stored in the repository.
- **Not verified:** that the connector can create and edit pages as described; the AI resolved the shortlink to a Canva design editor URL but did not open the design. A failing connector falls back to a slides artifact or .pptx.

D84 — 2026-11-17 (recorded 2026-11-17T23:30Z; Tue 17 Nov 2026, 17:30 CST). **Reina's choices on three decisions that had to be made before Phase A's matched values are read** (decisions-waiting #23, #24, #27; register R91, R92, R95). Decided by Reina, who owns these level-3 questions. #25 (option C band check) is a team decision and is still open.
- **#23: option (a) with an addition.** Chronos-2 stands for options B and C in the cross-option headline comparison, matching A, so there is one headline answer. **Addition by Reina: every model's result is also kept and reported**, in case it is needed later. Reading: the headline is fixed now and never changed after results are seen (AI-06); the other forecasters' results for B and C are saved and shown in a per-model table or appendix, as the plan already runs every version; they do not replace the headline. This needs no new runs beyond the existing plan. *The addition is the AI's wording of Reina's words; Reina may correct it.*
- **#24: option (a).** Options A, B and C are all counted on the pool-calendar coding runs for 15–16 May (training from 12 May), so every option is counted on the same cells. Cost: the extra coding runs for A and B, which are Block 3 work, not Phase B.
- **#27: option (a).** The forecaster's daily training-plus-forecast energy is split into four equal parts, one per 6-hour block (each block holds 72 of the 288 forecasts), stated as an allocation and not a measurement. Per-block net saving and headroom are therefore computed. Limit to remember: training is a daily cost, so the split cannot show a block-level payback.
- **To do (relay, level 1; none changes a number already seen):** write #23, #24, #27 into `protocol.md` (:57, :113), `models.md` and `interfaces.md` (§8, :216), and close R91, R92, R95 in the register; a fresh verifier from a different person's AI checks the wording.

D79 — 2026-11-17 (recorded 2026-11-17T23:27:55Z; Tue 17 Nov 2026, evening, Chicago). **Phase B go: formal execution on chat, folds 2–4.** Authorised by Reina, the method owner, for the team (Reina: "我授权就好了"). David and Steven are asked to confirm or object; an objection becomes a recorded amendment, as for D52. The ID was reserved on 16 Nov for this decision and is recorded after D84.
- **Scope.** Chat series, lead 10, capacity scale 1.0, shortage target 1% plus the trade-off targets 0.5%–5% (D67, D72); folds 2, 3, 4 (fold 1 is not rerun unless Phase A outputs fail a check). Versions: the 8 in Phase A (`naive_yday`, `lgbm`, `lgbm_q99`, `nn`, `nn_q99`, `chronos2`, `chronos2_q99`, `control_hod`); `ets` and `arima` join when written and checked by a non-author, without a new decision and inside the budget below; if they are not ready they do not run and are reported as pending. 3 energy repeats per fold and version, median kept (D70, contract). Headroom per interfaces §8. Runner approval ID: **D79**.
- **Not authorised.** Block 3 (coding, pool, sharing runs, variations, extensions), option C runs (#25 decides its band first), new methods, new targets, the contract C7 rerun by a reviewer (it needs its own approval or an explicit line here; the AI left it out), or any change to a rule fixed in D52–D84.
- **Budget.** Colab minutes (expected / hard), as in the contract: David 300/750, Steven 150/350, Reina 100/250, repair reserve 50/150; total expected 600, hard 1,500; checkpoints at 80% of hard. Phase A ran on Reina's Colab; its minutes count against Reina's allowance and are to be posted by Reina from her Colab log (David's and Steven's are expected to be 0, to be confirmed by them). The missing figure does not change the limits authorised here: the contract's totals are the limits. Tokens and hours are self-reported estimates and cannot be enforced. Stop conditions are the contract's: no new passing output for 2 working days, 2 failed repair rounds, 2 retries per job, or a hard limit; any stop pauses the work and is reported.
- **Expected outcomes.** `runs.csv` rows, forecasts and energy logs for folds 2–4; re-simulation at the trade-off targets and the matched comparison (relay, D72, D78); headroom; `results/stage2-summary.md`. Passing the checks CHK-01 to CHK-08 for each (module, fold). **Not expected:** a winner claim before all four folds are in. Phase B results may be read as they arrive (D70, D-AP6), but no method, margin, criterion or stopping rule changes because of them.
- **H2 and H3.** H2 minimum bar: all long jobs started, with David's and Reina's GPU versions (`nn`, `nn_q99`, `chronos2`, `chronos2_q99`) first because they are slowest, then fold 2, 3, 4. H3 is moved (D80, D82): its new date is set by Reina once each person has posted the wall-clock minutes of their first (module, fold) job; H4 and H5 may slip a few days (D82). A late job is reported on the status slide, not hidden.
- **Reuse.** Valid Phase A outputs and forecasts are kept and not rerun. A Colab disconnect is resumed with the same command, unchanged, only for the missing (module, fold); anything else is a deviation: pause and report first. Checkpoint (commit forecasts, energy and `runs.csv` rows, then run `check_all.py` and the tests) after every (module, fold).
- **Why now, before everyone has confirmed.** Reina chose to authorise at once so the long jobs can start; it follows the D52 practice (Reina decides for the team, David and Steven may object). **AI's treatment of three open items from the draft, for Reina to correct:** ETS/ARIMA run only if ready; C7 left out; Phase A minutes left to be posted.
- **To do:** each person starts their first group, GPU versions first (`python -m src.runner --series chat --fold F --lead 10 --versions V1,V2 --repeats 3 --approval D79`, run from `cloud-forecasting/`); David and Steven reply confirm or object; after the runs the relay re-simulates and a fresh agent checks integrity only (D77, D78). Board AI-53 is updated.

D85 — 2026-11-17 (recorded 2026-11-18T02:36Z; Tue 17 Nov 2026, evening, Chicago). **#25 (register R93): option C's reliability check.** Reina chose option (a). #25 is a team decision; the AI had proposed a chat vote with a majority, but only Reina's choice is known, so it is recorded under the same practice as D52 and D79: Reina decides for the team and David and Steven may object, and an objection becomes a recorded amendment. *This recording is the AI's; Reina may change it.*
- **Rule.** The separate arm (chat and coding on their own fleets) is checked against the reliability band on the **combined** short-minute share: total short minutes of both fleets divided by total minutes of both fleets (protocol §5, D64 rule 5). **Each fleet's own share is also reported**, so a fleet outside the band cannot be hidden. The band itself is unchanged (0.75%–1.5% at the 1% target, D70, D71).
- **Effect.** Fewer option-C results are excluded than under (b). Example: chat 0.5% and coding 1.4% with equal minutes give a combined 0.95%, which is in band.
- **Not changed.** No run is started by this decision; option C runs are Block 3 and not authorised by D79. With #23, #24, #27 (D84), all four "before results are read" decisions are now made, so people may read Phase A's matched values on their own, with no method change because of them (D70, D72, D78).
- **To do (relay, level 1):** write it into `protocol.md` §5 and `models.md`, and close R93; a fresh verifier from a different person's AI checks the wording.

D86 — 2026-11-17 (recorded 2026-11-18T05:00Z; Tue 17 Nov 2026, late evening, Chicago). **Class questions are not assigned to people** (Reina: "没有必要标注人名...每个人都可以解释也都应该搞清楚在问什么，所以直接把我们认为有用的所有问题按合理顺序列上去就好"). Page 7 of the Canva deck lists all five candidate questions from `checkin-2026-11-19.md`, numbered, with no names, in the order of the talk: fleet size, idle servers (off or lent), forecaster energy measured on a T4, four test days, extension choice. Reina named the extension choice and the idle-servers question as the most useful to her. Everyone should be able to explain every question. Supersedes the "one question each" lines in the check-in plan and the meeting pack. Saved in Canva on 17 Nov.

D87 — 2026-11-18 (recorded 2026-11-18T18:20Z; Wed 18 Nov 2026, Chicago). **Training energy is spread over a 28-day retraining interval** (Reina: "record D88 and D87 as drafted", after asking for a researched, realistic retraining frequency). The AI proposed it; Reina confirmed it. David and Steven are asked to confirm or object; an objection becomes a recorded amendment (practice of D52 and D79). *The 28-day figure is the AI's reading of one source; Reina may change it.*
- **Rule.** For every forecaster we train (the neural net, LightGBM, and any fitted statistical model), each test day is charged **training kWh ÷ 28 + that day's forecasting kWh**. This replaces D52's rule that training kWh is "counted in full against each test day" (`notes/energy-accounting.md` §1, `definitions.md` D52 line). Training is still logged once per fold and per version, so no rerun is needed.
- **Chronos-2** is unchanged: its pre-training is not counted (D52), stated as a boundary. Its cost is shared by every user and cannot be allocated to us. Any fine-tuning by us, if ever done, would count under the same 28-day rule.
- **Why.** Retraining a forecaster every day is not what is done in practice, and the old rule overcharged trained models against Chronos-2 (which has no training cost to us). Source: Zanotti, "On the retraining frequency of global models in retail demand forecasting" (arXiv:2505.00356 v3, Jan 2026; read in full text, results figures not inspected). Point-forecast accuracy was practically unchanged when retraining less often; the best interval was about 3 weeks (daily M5) and 8-10 weeks (weekly VN1); for probabilistic forecasts about 2 weeks (M5) and 4 weeks (VN1); the paper recommends monthly retraining. The paper's M5 text says both "3 to 4 weeks" and "about 21 observations", which disagree, so we cite about 3 weeks. Limits it states: two retail datasets, stable demand, no drift-triggered retraining, no transformers; it measures compute time and money, not energy. **28 days is an anchor, not a proof.**
- **Timing.** Declared before any Phase B result is viewed (D70). Chat fold 1 (Phase A) was viewed in part under D52; it is marked as computed under D52 and recomputed under D87 from the logged train and forecast kWh. The earlier statement that "in full" is "conservative against bigger models" was too simple (it worked against trained models and in favour of Chronos-2) and is withdrawn.
- **Not changed.** The decision of D52 on what counts at all (training and test-day forecasting count; hyperparameter search and Chronos-2 pre-training do not); gross as the main figure (D66); median of 3 repeats.
- **To do (relay, level 1):** replace the sentence in `notes/energy-accounting.md` §1, `definitions.md`, `protocol.md` and `models.md` where they read "in full"; recompute the headroom and net-saving totals with training ÷ 28; a fresh verifier from a different person's AI checks the arithmetic and the wording. Steven owns the area and explains it.

D88 — 2026-11-18 (recorded 2026-11-18T18:20Z; Wed 18 Nov 2026, Chicago). **BurstGPT becomes a formal test case** (Reina: "make burstgpt also a formal test case then. keep azure as it is, but burstgpt then requires more attention than before"; confirmed as drafted). David and Steven are asked to confirm or object.
- **What.** BurstGPT gets its own series (`burstgpt`), its own results table and its own winner statement. It is **never pooled with Azure**, and the headline answer still comes from Azure. Azure is unchanged. This moves BurstGPT from the optional extension of `protocol.md` §3 item 10 (only if H4 is met) to a formal case; D29 (BurstGPT rejected as *training data for Azure models*) still stands: Azure models do not train on it, and BurstGPT models train on BurstGPT days.
- **Why.** Azure gives four test days per service because each trace is exactly one week. BurstGPT spans about 121 days (files 1+2, 5.29 M requests), so it can show whether the Azure conclusions hold on a very different service and with far more test days.
- **Why it needs more attention (data check, 6 Nov).** About 170 times smaller than Azure chat (mean 81 requests per 5 minutes; 15% of intervals empty), much burstier, about 89% API traffic, and timestamps are seconds from day 1, so there are no calendar weekdays.
- **Fits D87.** With a 28-day retraining interval, 121 days make about four retraining cycles: train, then test on the following days with the frozen model.
- **Still to be decided before any BurstGPT run (all new decisions, none made here):** (1) the test-day design (AI suggestion: train on the first 28 days, then about 30 scheduled test days; or all later days); (2) the Colab-minute budget and which days get measured energy (AI suggestion: cheap versions on all test days, measured energy with 3 repeats on a fixed subset of about 8 days); (3) the fleet-size rule, because capacity is scaled for Azure (David proposes it and writes it into the protocol first); (4) how the winner rule is restated for about 30 days instead of 4. Without these, no run is authorised; the contract's scope and budget do not yet cover BurstGPT.
- **Timing.** Not before Phase B and the 19 Nov check-in. In the talk it appears only as a next step. The result-viewing rule (D70) applies: viewed after its own go decision, no method change afterwards.
- **To do:** David and Steven reply confirm or object; Reina answers items 1, 2 and 4 and David proposes item 3; then a go decision with scope, budget and expected outcomes (a separate D-number).

D90 — 2026-11-25. **New main focus: F1, "the carbon cost of reliability"** (Reina: "we agreed with F1"; the team's choice after the professor's check-in feedback and the 20 Nov meeting with Rajini Wijayawardana). Settles #40 (change of focus toward sustainability through the power grid) and #41 (reframed question).
- **Question.** "How much electricity and grid carbon does each extra level of reliability cost an AI chatbot service, and how does that cost change with the grid and the hour of day?"
- **Design as proposed** (`cloud-forecasting/meetings/new-focus-options-2026-11-24.md`): one simple forecaster; reliability targets 90, 95, 99, 99.9, 100%; re-simulation from saved forecasts with hourly output; extra spare server-hours × idle power = electricity; × hourly average grid carbon intensity = carbon; grids ERCOT and PJM.
- **Not decided by D90 (each needs its own decision):** which forecaster; whether F2 (carbon-aware margin) is the extension and F3 a slide; dropping option C and the 2 × 2 × 2 table (#39); carbon data source (EIA-930 + emission factors, or Electricity Maps); the test split (#42) and the C3 pause (#36), both before any Phase B energy value is viewed; the 2.7 kW check.
- **Next.** A dated protocol amendment (v0.6) for F1, proposed for team approval before any F1 run. No result value has been viewed.

D91 — 2026-11-30. **Protocol amendment v0.6 approved** (Reina: "approve all recommendations"; the vote list `cloud-forecasting/meetings/stage1-vote-list-2026-11-30.md`, V1–V23, built from David's, Steven's and Reina's AI reviews and Steven's check against the recordings). David and Steven took part through their reviews and may object.
- **Text:** `cloud-forecasting/protocol-amendment-v0.6.md`, merged into `protocol.md` ("Amendment v0.6"), with a §10 log entry.
- **Key choices:** like-day rule strict (chat folds 1–2; V1, V2); hourly output via `src/hourly.py`, `simulator.py` not edited (V3); 100% as target 0.0005 (V4); capacity scale 0.1 main, 1 check (V5); LightGBM + copy yesterday, forecaster energy dropped (V6); chat only (V7); carbon from Electricity Maps via Rajini's group if it arrives by 1 Dec, else EIA-930 × EIA 2023 factors, with alignment, day types and a sanity stop rule (V10–V12); limits wording (V13); 2.7 kW as range, F2 future work, dirtiest-hours share as a main slide (V14); BurstGPT design and 2–3-day budget, own go still needed (V16–V20); narrowed novelty claim (V21); "not separable" rule and openness about the change (V22); Steven emails Rajini (V23).
- **Retired:** "headroom"; contract clause C3 and checks CHK-04, CHK-12–14 for new work (contract amendment). **Closed:** #36 (C3 pause), #39 (2 × 2 × 2 table, suspended), #42 (test split), #43 (this approval).
- **Approval ID for F1 re-simulations:** D91 (Azure only). BurstGPT needs its own go (D88). No result value has been viewed.

D92 — 2026-11-30. **Sprint extras approved** (Reina: "go 1, 2, 3 as suggested"); David and Steven may object.
1. **BurstGPT first look** (settles D88's go for this scope): files 1+2; weekday rule and scale k as protocol v0.6 §5.2; LightGBM trained on the first 28 days and frozen (runner change), copy yesterday as reference; targets as Azure; 8–10 like test days; superposition check on a fixed subset. Budget: CPU only, at most 2 AI-days, Colab only if CPU fails. Expected outcome: a first-look price curve including 99.9–100%, presented as an upper bound. Cut-off Wed 2 Dec 18:00; otherwise "next step" in the talk.
2. **Azure coding, folds 2–4:** new LightGBM and copy-yesterday forecasts (CPU), then the same re-simulation grid as chat (approval D92).
3. **Result viewing:** the team looks together, first at Tue 1 Dec 20:00 (Azure chat), then Wed 2 Dec 20:00 (BurstGPT, coding). No one views results before.
Schedule: `cloud-forecasting/meetings/sprint-2026-11-30.md`.


D93 — 2026-11-30 (recorded 2026-11-30T23:08:30Z; Mon 30 Nov 2026, 17:08 CST). **Four answers from Reina** ("close group 4, #44 confirm, #45 a, #46 no veto"). Declared before any F1 energy, carbon or savings value has been viewed.
- **#44, the robustness statement (protocol v0.6 §6.4).** Confirmed as the analysis code tests it: "each step costs more per percentage point of reliability than the step before". It is tested on kWh and on each grid's carbon. Azure counts it as holding when it holds in total and on both like test days; BurstGPT when it holds in total and on at least 75% of test days, where a day without a usable step counts as not holding. Otherwise the result is "inconclusive". The analysis output's label "statement pending team decision #44" now reads as decided (D93). Changing it is a wording-only update, done in the next code change; it is not needed before the run.
- **#45, coding like days: (a).** Azure coding folds 2, 3 and 4 pass the §5.1.2 like-day rule on input demand, and fold 1 fails. The table below was computed independently by David's AI on 30 Nov (stage 1 review) and again by Reina's AI on 30 Nov, with the same results. Coding is run with `--like-days` set to these test days (14, 15, 16 May); `f1_analysis.py` is not changed. Coding stays a backup / second-look result (D92).

  | Fold | Tune → test | r of 24 hourly sums | Total gap | Day type |
  | --- | --- | --- | --- | --- |
  | 1 | Sun 12 → Mon 13 May | 0.649 | 263.9% | differs (fail) |
  | 2 | Mon 13 → Tue 14 May | 0.989 | 9.5% | same (pass) |
  | 3 | Tue 14 → Wed 15 May | 0.993 | 1.5% | same (pass) |
  | 4 | Wed 15 → Thu 16 May | 0.997 | 4.8% | same (pass) |

- **#46: no veto.** The three level-2 choices in `src/f1_analysis.py` stand:
  - hours tied at the dirtiest-25% cut-off share the weight equally;
  - every BurstGPT test day counts as a like day unless `--like-days` is given;
  - coding needs `--like-days`.
- **Closed as overtaken** (decisions-waiting rows #1, #6, #8, #20, #26, #29, #31, #34, #37, #40, #41):
  - #8, #26, #29 and #34: their veto windows passed with no veto;
  - #31 and #37: they concern the matched comparison and headroom, which v0.6 replaced (D91);
  - #40 and #41: decided in D90;
  - #6: ETS/ARIMA are not part of F1 (v0.6 §5.1.3);
  - #1 and #20: records only, with no roll-back requested.

D94 — 2026-11-30 (recorded 2026-11-30T23:10:25Z; Mon 30 Nov 2026, 17:10 CST). **#38 (a): the final proposal v1.3 stays as submitted** (Reina: "#38 a"). Its phrase "daily retraining" in the headroom definition (`proposal.md`:43) is not edited. Later method changes, such as D87 (training energy ÷ 28) and v0.6 (headroom retired, D91), are carried by the protocol and its amendment log. The final report says that the method changed after the proposal and cites the protocol. Rejected: (b) a proposal v1.4 with new PDF/DOCX; (c) a note in `proposal.md` only. Register R125 is closed by this decision.

D95 — 2026-11-30 (recorded 2026-11-30T23:12:15Z; Mon 30 Nov 2026, 17:12 CST). **Two workflow choices by Reina** ("#21 b, #22 a").
- **#21 (b): no blind check** (workflow-proposals P06). People keep seeing the AI recommendation with each question. The report's section on AI use states the limitation: the decision ledger cannot tell real agreement from following the recommendation, because no decision was taken blind.
- **#22 (a): the owner-verification rule stays** (workflow-proposals P07). A fix in a person's file counts as verified only when another person's AI, or a fresh verifier that did not make the fix and was not started by the file's owner, checks it. This keeps P03's ordering (files the holder does not own first). It is unchanged from current practice.

D96 — 2026-12-02 (recorded 2026-12-02T20:20Z; Wed 2 Dec 2026, 14:20 CST). **F1 margins follow the day** (Reina: "B", then the details in four answers). Chosen **before any F1 result was viewed** (the Tue 20:00 first look did not take place; gate 2 had been closed).
- **What changes:** v0.6 tuned one margin per run, the same all day (protocol §5 item 5, `models.md`, interfaces §6; the code matched). Reina chose a margin that varies within the day for the main F1 runs. The AI had recommended option C (keep one margin, add day-varying margins as a report check); Reina chose B.
- **Azure (chat and coding): percent of forecast.** Servers on = ceil(max((1 + c) × forecast, 0) ÷ server capacity); one c per level, tuned on the tune day by bisection on a 0.001 grid. Reason (Reina): Azure has too few training days to learn an hourly error shape. This form was the AI's recommendation among the shapes.
- **BurstGPT: hour-of-day error shape** (Reina). margin[h] = c + e_h, with e_h the 99th percentile of copy-yesterday errors in hour h (trace clock) over the training days (the `control_hod` method, `simulator.hour_of_day_shape`), used for both forecasters; one c per level tuned on the tune day.
- **The 80 Azure chat runs with one margin per day are kept as a check** (not deleted; reported as "does the cost curve change when the buffer follows the day?").
- **Scope (all F1 runs) and approval for re-simulation from saved forecasts, no new forecasts:** Azure chat, 80 runs (`lgbm`, `naive_yday` × folds 1–4 × targets 0.10, 0.05, 0.01, 0.001, 0.0005 × capacity scales 0.1 and 1); Azure coding, 60 runs (folds 2–4, same grid); BurstGPT runs under D7 use the hour-of-day shape. New module `src/shaped.py` writes `results/runs_shaped.csv` and `results/runs_shaped_hourly.csv`; `src/simulator.py` is not edited (V3, R103).
- **Budget:** 3 hours and 300,000 tokens across all agents, counted from 20:17 UTC; stop and report if exceeded. BurstGPT keeps its Wed 18:00 cut-off.
- **Checks:** a fresh verifier checks `src/shaped.py` before any shaped run is analysed; the hourly sums must equal the daily rows (v0.6 §8). Viewing rule unchanged: no energy, carbon or spare-server value is opened before the first look.
- **David and Steven may object** (one line each).

D97 — 2026-12-02 (recorded 2026-12-02T20:35Z; Wed 2 Dec 2026, 14:35 CST). **Chronos-2 becomes a third forecaster check in F1** (Reina: "yes, after R9, but burstgpt should also be applied chronos 2"). Chosen **before any F1 result was viewed**.
- **Why:** with only LightGBM and copy-yesterday, the cost of each reliability level could depend on the forecaster; a strong pre-trained model shows whether the conclusion holds. Chronos-2 was dropped for F1 by D91 (V6: one simple forecaster, forecaster energy set aside), not because of any result.
- **Azure chat (after R9):** the saved `chronos2` (median) forecasts for folds 1–4, lead 10, re-simulated with the D96 percent-of-forecast margin: 40 runs (folds 1–4 × 5 targets × capacity scales 0.1 and 1). Needs a small change to `src/shaped.py` (allow `chronos2`), tests, and a check by a non-author before the runs; provenance via `resimulate.check_forecast`. Approval ID for these runs: **D97**.
- **BurstGPT:** no Chronos-2 forecasts exist. New forecasts must be made with `src/models/chronos.py` on a GPU (Colab T4; this cloud container has no GPU and no `chronos` package), then re-simulated with the D96 hour-of-day margin. Waits for the BurstGPT design (D7, AI-72) and its own go (D88). Who runs it: to agree (Reina owns Chronos-2; David owns BurstGPT).
- **Talk vs report:** in the 3 Dec talk only if run and checked in time; otherwise in the 10 Dec report. Azure coding is not included.
- **Budget (proposed by the AI, to confirm):** Azure part inside the D96 envelope (3 h, 300,000 tokens from 20:17 UTC). The BurstGPT Colab run needs its own time estimate from the person who runs it.
- **David and Steven may object** (one line each).

D98 — 2026-12-02 (recorded 2026-12-02T23:15Z; Wed 2 Dec 2026, 17:15 CST). **David's replies to Reina's five points** (Reina asked David and Steven for "OK" or an objection on each, before the remaining experiments). David asked his AI to decide for him ("decide for me and note it down"), so the choices below are the AI's, recorded on David's instruction. Read them as delegated, not as David's independent judgement (see D95 #21). Chosen **before any F1 result was viewed**; no result file was opened.
1. **D96 (margins that follow the day): OK.** For the talk: Azure (share of the forecast) and BurstGPT (hour-of-day shape) now use different margin forms, so their costs are not compared head to head without saying so. D7 uses `src/shaped.py`, not `resimulate.py` (#49); `data/burstgpt/RUNBOOK.md` is updated to match.
2. **D97 (Chronos-2 as a third forecaster check): OK.** Reina runs the BurstGPT Chronos-2 forecasts on a GPU (her message of 2 Dec), which settles "who runs it". Those forecasts cover the four like days of point 4 and still need D88's go and a time estimate. Before R4 includes Chronos-2, the verifier's last correction to `test_f1_analysis` should be re-checked: it was applied but not re-verified (state.md, Reina's AI, 21:10 UTC).
3. **#48 (main carbon source): OK to (a)**, EIA-930 main and Electricity Maps as the cross-check. This departs from the literal wording of v0.6 §5.4 ("Electricity Maps if it arrives by 1 Dec") because the data came through Steven's own academic licence, which forbids sharing the raw files, and the cross-check changes no comparison (about −6% on every value, same dirtiest hours on ERCOT, 5 of 6 on PJM). The unresolved 1-hour PJM offset goes in the limitations. This is David's vote; #48 closes when Steven has replied.
4. **AI-72 (which BurstGPT test days): option (a)**, conversation traffic only, cycle 1: like test days 32, 36, 41, 44 (folds 4, 8, 13, 16; stand-in dates 2001-02-04, 02-08, 02-13, 02-16), model trained on days 0–27.
   - Why: (b) needs cycle-2 preparation that is not written and doubles the runtime, so it cannot meet the 18:00 cut-off; (d) would put every claim on unlike days, which v0.6 §2 bars; (c) gives up BurstGPT although (a) is ready to run. (a) also matches the question (a chatbot service). It was the AI's recommendation on AI-72.
   - Cost: 4 like days, below D92's 8–10 (above the stop rule's 2). BurstGPT is reported as a first look and an upper bound.
   - Needs a v0.6 amendment to §5.2.1 ("both log types" becomes conversation traffic only); the protocol text is Reina's, citing D98.
   - R5 passes `--like-days 2001-02-04,2001-02-08,2001-02-13,2001-02-16`, overriding D93 #46's every-day default.
   - **Fallback (D92):** if D5 and D7 are not run and checked by Wed 2 Dec 18:00 CST, BurstGPT is a next step in the talk and runs for the 10 Dec report.
   - **Superposition check (v0.6 §5.2.3): a next step**, as the runbook recommends; its three design choices stay open. The rate × k result is reported as an upper bound, as v0.6 §2 says.
5. **Checks: OK.** David checks R9 (140 shaped runs) for counts and sums only: 80 chat + 60 coding with unique ids, 24 hourly rows each (3,360), hourly sums equal to the daily rows, approval D96, forecast provenance. No outcome value is opened. Steven checks R10. R4 on the shaped runs uses `--out results/f1_shaped` (verifier M4).
- **Approval for the BurstGPT runs:** D5 forecasts under D92 (scope); D7 shaped re-simulations under D98 (`--approval D98`), margin form from D96.

D99 — 2026-12-02 (recorded 2026-12-02T23:20Z; Wed 2 Dec 2026, 17:20 CST). **Steven's replies to Reina's five points** (relayed by Reina). Chosen **before any F1 result was viewed**.
1. **D96: OK.**
2. **D97: OK.** The Azure part is done (R10). BurstGPT Chronos-2 forecasts are for the 10 Dec report only, not the talk (no time before 3 Dec).
3. **#48: OK to (a)**, EIA-930 main, Electricity Maps as the cross-check. With David's D98, **#48 is closed: (a)**.
4. **AI-72 (BurstGPT test days):** David's call; Steven supports conversation traffic only, 4 like days, "for the report". David's D98 chose option (a); protocol v0.8 records it. Whether BurstGPT also appears in the talk depends on the D92 cut-off (18:00 CST).
5. **Checks: OK.** R10 checked by Steven's AI: passes (40/40 runs, 24 hourly rows each, all sums equal, forecast files match; no values opened); `cloud-forecasting/meetings/r10-check-steven-2026-12-02.md`.
- **#49 (D96 confirm or object) is closed:** both David (D98) and Steven confirmed.

D100 — 2026-12-02 (recorded 2026-12-03T02:20Z; Wed 2 Dec 2026, about 20:20 CST). **Reina approves one exploratory check** (Step 4: exploration needs prior approval), for first-look observation #4 (one margin all day about 4% cheaper than the margin that follows the day; `cloud-forecasting/meetings/first-look-explanations-draft-2026-12-02.md`). Decided **after** the first look; it is exploration, reported apart from the main result, and cannot change any method, criterion or result.
- **Question:** do LightGBM's forecast misses grow in proportion to demand (which suits a share-of-forecast buffer) or stay roughly constant (which suits one margin)?
- **Scope:** LightGBM's saved forecasts for Azure chat folds 1 and 2, **tune days only** (14 and 15 May), against observed 5-minute demand; no test-day data beyond what fold 2's tune day already is (15 May, fold 1's test day, already viewed). No re-simulation, no new forecast, no model run.
- **Outputs:** the relation between miss size and demand level (by demand band and by hour), with a plain verdict: proportional, constant, or in between. A script in `cloud-forecasting/checks/` and a record in `cloud-forecasting/meetings/`.
- **Budget:** about 15k tokens and 20 minutes (estimate), within the current 200k extension.
- **Check:** Reina waived a second check for this session's applied wording; for this new analysis, a non-author check by David or Steven is still the default and is requested, not required before the talk.
D101 — 2026-12-02 (recorded 2026-12-03T00:59Z; Wed 2 Dec 2026, 18:59 CST). **A priority watcher: is the work going where the people want it?** (Reina: "we need a subagent constantly keeping an eye on what humans are actually prioritizing, as an individual and as a team"). Reina's AI asked three questions; Reina chose:
1. **Scope: team level only.** No profile of any one person's priorities or effort, and no comparison between people (recommended: track Reina and the team now, David and Steven after their consent; not chosen). Consent to effort records (decisions-waiting #5) stays open.
2. **Authority: report, update goals, and reorder AI work** (recommended: report and update goals; Reina added reordering). The agent keeps `project/automation/priorities.md` and the team-level inferred items in `goals.md`, and sets the "Order for AI work", which coordinators follow within the owner order (relay README step 4). It never adds, cuts or changes work, never orders people's tasks, and never overrides gates, dependencies, the protocol's time and result-viewing rules, the owner rule or an order a person has stated.
3. **Cadence: on demand only** (recommended: daily until 10 Dec; not chosen).
- **Carried out by Reina's AI (its choices, proposed, board AI-81):**
  - the agent file `.claude/agents/priority-watcher.md` (opus; Bash for reading git history only; about 40k tokens per run);
  - its signals: where the team's time went by topic, stated against revealed priorities, how much work started from a person's request versus an AI proposal, and engagement by category of decision;
  - gaps go to the team as one plain question with options, never as a change;
  - a fresh verifier checks any change it makes to `goals.md` or the order;
  - the per-person inferred items in `goals.md` stay with the workflow analyst;
  - only people change the watcher's file, as with the analyst (D54 rule 5);
  - the analyst's own file (people-only, D54 rule 5) was edited to hand the team-level inferred items to the watcher; this edit stands only once Reina confirms AI-81.
- **Ledger:** D101-01 to D101-03. None of the three AI recommendations was followed (0 of 3).

D102 — 2026-12-02 (recorded 2026-12-03T01:14Z; Wed 2 Dec 2026, about 19:14 CST). **#50: switch off the old analyst task and run one review** (Reina: "switch off the old task and run the analyst review"). Option (a), as recommended. The scheduled task was switched off at 2026-12-03T01:14Z; the full review ran on demand (P10–P17, board AI-82). Whether the analyst runs again stays on demand (P14 open).

D103 — 2026-12-03 (recorded 2026-12-03T01:35Z; Wed 2 Dec 2026 evening CST). **Takeaway and flat benchmark approved** (Reina: "approve the flat benchmark and the takeaway").
- **Takeaway (AI-83):** "For an AI chatbot service, each point of reliability from 95% to 99% costs 2–3 times more idle electricity than each point from 90% to 95%, and the extra carbon falls wherever the users are, across the whole day." Wording as changed after Steven's check (no claim that timing would not help, V13).
- **Flat benchmark (Steven's check, `cloud-forecasting/meetings/explanations-check-steven-2026-12-03.md`):** the dirtiest-hours share is compared with what flat extra electricity would give, the dirtiest 6 hours' share of the day's average intensity: ERCOT 27.8%, PJM 26.3% (arithmetic on `data/carbon/profiles.csv`; no result file involved). Reading: ERCOT 27–29% is about flat; PJM 19–23% is below flat. This changes the wording of a reading, not a metric, method or result.
- **Also applied:** David's check of explanations #1, #4, #5, #6 (`cloud-forecasting/meetings/explanations-check-david-2026-12-03.md`), wording only; checks by non-authors, so AI-80's explanations are now checked.
- **Ledger:** D103-01, D103-02. Both followed the AI's proposal.

D104 — 2026-12-03 (recorded 2026-12-03T01:44Z; Wed 2 Dec 2026 evening CST). **Steven runs the BurstGPT Chronos-2 forecasts** (Reina: "give me the colab steps for chronos-2 on burstgpt. I'll let steven do it"). This changes who runs the forecasts (D97 and D98 had Reina); scope, approval (D97) and use (10 Dec report only, D99) are unchanged. Steps: `cloud-forecasting/meetings/burstgpt-chronos2-colab-steps.md`.
- **Approved by Reina (3 Dec, "approve the budget"):** Colab budget of 45 minutes expected and 90 hard, with a stop at 72. Reina's AI runs the simulation, and David checks it (neither Steven nor Reina's AI checks its own part).
- **Ledger:** D104-01.

D105 — 2026-12-03 (recorded 2026-12-03T02:05Z; Wed 2 Dec 2026 evening CST). **Exploration approved: the effective intensity of each step's extra electricity** (Reina: "批准第1项，加到第8页和图里", i.e. approve item 1 and add it to talk page 8 and the chart). Proposed by Reina's AI after Reina asked whether the dirty/clean split alone is enough.
- **What:** effective intensity = the step's extra kg CO₂ ÷ its extra idle kWh, from the like-day values at exactly each level (the M4 values, checked by Steven), compared with the unweighted 24-hour mean of the grid's profile for that day type. Ratio 1 means the extra kWh is as dirty as an evenly spread kWh. Arithmetic on committed outputs only; no run. Script `cloud-forecasting/checks/extra_intensity.py`, output `cloud-forecasting/results/exploration/extra_intensity_d105.csv` (kept apart from the main outputs).
- **Result:** Azure chat, every like day, forecaster and step: ERCOT 313.5–314.8 kg/MWh against a weekday mean of 314.8 (ratio 0.996–1.000); PJM 344.9–345.2 against 346.2 (0.996–0.997). BurstGPT: ratio 0.993–1.005.
- **Status:** exploration, reported as supporting evidence for M7, not a main metric. It changes no method, criterion or conclusion. Needs a non-author check (Steven proposed).
- **Not approved here:** item 2 (other cut-offs: 3 / 12 hours) and item 3 (hourly correlation), proposed for the 10 Dec report; item 4 (marginal intensity) stays out of scope (V13).
- **Ledger:** D105-01.

D106 — 2026-12-03 (recorded 2026-12-03T05:30Z; Wed 2 Dec 2026, about 23:30 CST). **Exploration approved: the share-of-forecast margin on BurstGPT for LightGBM and Chronos-2** (Reina: "go with (b)", after asking why Chronos-2 is about even with LightGBM on BurstGPT but slightly better on Azure chat). Proposed by Reina's AI. Chosen **after** the F1 results were viewed, so it is exploration only: it does not replace D96 (the hour-of-day shape stays the main BurstGPT margin) and changes no main result, criterion or conclusion.
- **Question:** does Chronos-2's edge on Azure chat come from the margin form? Re-run BurstGPT with the Azure form, (1 + c) × forecast, for both forecasters, and compare them at each level.
- **Scope:** `burstgpt_conv`, folds 4, 8, 13, 16, lead 10, capacity scale 4.561e-05, targets 0.10, 0.05, 0.01, 0.001, 0.0005, versions `lgbm` and `chronos2` (40 runs). Copy-yesterday is left out: 386 of its 2,304 forecasts are zero. Re-simulation from the saved forecasts only; no new forecast, `src/simulator.py` not edited; c tuned on the tune day only (T5).
- **Floor rule (chosen by the AI before any exploration value was seen):** a forecast of zero or below is treated as 1 token, so at least one server stays on in that interval. It touches one interval: LightGBM, fold 8 test day (forecast −124.6 tokens); no tune day and no Chronos-2 interval is affected.
- **Outputs:** `cloud-forecasting/checks/pct_burstgpt_d106.py`; runs and hourly rows in `cloud-forecasting/results/exploration/` (kept apart from `results/runs_shaped*.csv`); level values from the unchanged `src.f1_analysis`, written to `results/exploration/f1_pct_burstgpt/`.
- **Budget:** 30 minutes and 60,000 tokens (estimated) for build, run and write-up; the check by a non-author (David) is extra.
- **Ledger:** D106-01.

## D107 — 2026-12-03 (recorded about 06:10Z by Reina's AI)
**Chronos-2 on BurstGPT and the D106 exploration go into the talk** (Reina: "I want chronos-2 on the slide anyway"; on D106: "include it in the talk"). Slide 10 shows both, labelled as being checked by David; the D106 result is shown as a test, not a change of method (D96 stands). This overrides D99 ("report only") for these two items. Same session, Reina also asked for slides 2–5 to be reworked (real demand line on slide 2; real-world reliability tiers on slide 3; the two services as parallel tests on slide 4; the two forecasters and the forecaster-energy point on slide 5). Chart scripts: `cloud-forecasting/checks/deck_charts_3dec/`. Canva saves still need Reina's approval of the preview.

**D107 addendum (3 Dec, about 09:30Z, Reina's AI):** David checked slide 10 against the D106 output files: every figure matches (cost-per-point ranges, Chronos-2 within 0.955–1.041× of LightGBM, 5.1× and 8.5× at 99%). On his advice the line "bursts need a buffer set by the hour" (a reason the test never tested) became "on bursty traffic, a buffer that scales with the forecast costs far more", "does not favour Chronos-2" became "Chronos-2 does worse under it", and "4 like days" became "like days" (each range rests on 3 of the 4). The "being checked by David" note was removed with Reina's approval of the preview. Still open: David did not check that Steven's main Chronos-2 BurstGPT runs are complete and correctly recorded, and did not recompute level values from the raw runs. Reina also approved (preview, then "commit"): slide 5 as a LightGBM / Chronos-2 comparison table under "Predict demand" with the forecaster energy as two numbers; slide 6 carbon formula in MWh × kg CO₂ per MWh; slide 7 cut to a one-screen overview (reliability staircase and three questions), with the metric definitions moved to its speaker notes.

## D108 — 2026-12-03 (recorded about 12:30Z by Reina's AI)

**Deck simplified for a 12-minute talk; one word ("margin") and one unit (kWh).** David's AI reviewed the whole deck and found it too dense to present. Reina asked her AI to judge each suggestion and adopt the reliable ones; she approved the preview ("commit"). She also decided the terminology: "buffer -> margin. keep the same terminology".
- Adopted: slide 2 chart with direct labels and a one-line takeaway (about twice the idle electricity, 423 vs 222 kWh); slide 3 related work in one sentence (citations kept, the course requires related work); slide 4 one line per chatbot, limits to the notes; slide 6 formula in plain words (the exact one in the notes, so no MWh on screen); slide 8 daily totals (90->95% adds 66 kWh a day, 95->99% adds 126 for 4 points); slide 9 dot plots replaced by two numbers (ERCOT 27-29%, PJM 19-23% of the extra CO2 in the 6 dirtiest hours, against 27.8% and 26.3% if spread evenly); slide 10 chart in thousand kWh and "margin"; slide 11 short bullets; slide 12 the unchecked "demand rises 44%" line removed (D100 side check, wording flagged).
- Not adopted: moving the slide 5 margin table to backup and keeping a forecaster-energy line (Reina asked for the table and dropped that point); cutting the share-of-forecast chart on slide 10 (D107 keeps it in the talk); folding slide 12 into 11 (the course requires "what we learned" with all three speaking); the "someone is editing" warning (that was this session's own slide 10 edit).
- Also: slide 5's title had become "Our workflowForecasting workflow" in the saved version; fixed. The forecaster-energy point (about a million times less than one step) is now only in slide 11's notes.
- Open: Steven checks D105 (slide 9's "each extra kWh about as dirty as the day's average hour") and slide 6; David checks the redrawn slide 2 and slide 10 charts (labels and units only; the scripts reproduce 144 and 8 short minutes and 5.7 / 28.7 / 48.1 thousand kWh a day).

## D109 — 2026-12-03 (recorded about 07:30Z by Reina's AI)

**Slide 10 trimmed, the share-of-forecast chart moved to a backup slide, and the two margin rules shown side by side** (Reina: "keep slide 10, but trim it to half"; then, on her own question about slides 5, 8 and 10, "go" and "commit" after the preview). This partly overrides D107: the D106 exploration is no longer on slide 10's main area but on backup slide 13, with one line on slide 10 pointing to it.
- **Why:** Reina noticed that with slide 10's right chart gone, Azure and slide 5's formula no longer connected to slide 10, and that slides 8 and 10 made the same claim on different data. Slide 5 had shown only Azure's rule, with BurstGPT's hourly rule as a grey footnote.
- **What changed in the deck:** slide 5's panel is "Two margin rules" (steady traffic, Azure chat: forecast × (1 + margin); bursty traffic, BurstGPT: forecast + a margin for each hour of the day). Slide 8 is titled "Steady chatbot: the last few points cost the most"; slide 10 "Bursty chatbot: past 99%, even steeper", with the left chart only, one headline line (180–280 → 480–600 → 1,600–4,500 kWh per point) and one grey line ("Azure chat's share-of-forecast rule would cost 5–8.5× more here at 99% (backup)"). Slide 10's notes give the three reasons its numbers are about 10× slide 8's (burstiness, a different rule, upper-bound scaling) and the D96 reason for two rules. Slide 12 got the Projects card (three lessons, see the notes for who says what). Backup slide 13 holds the D106 chart.
- **Correction (Reina's AI):** the chart and backup text had called the share-of-forecast rule "Azure's margin rule … (test)", which reads as Microsoft's rule. It is our rule for Azure chat. Relabelled "(our Azure rule)" / "(our BurstGPT rule)"; commit e9136ad.
- **Method unchanged:** D96's rules, the results and D106's status as an exploration stand; only the presentation changed.
- **Open:** David checks the slide 5 and 10 wording on the two rules and the redrawn slide 10 and backup charts; Steven still checks D105 and slide 6.
- **Ledger:** D109-01.

## D110 — 2026-12-03 (recorded about 08:30Z by Reina's AI)

**Results reordered (steady → bursty → carbon), a car-equivalent tile on slide 8, and the carbon slide rewritten** (Reina: "add a reference to carbon consumption on page 8 (like visualizing the impact)"; "we might also reevaluate the page order of the three results. page 9 is not explained clearly enough"; "commit" after the preview).
- **Order:** slide 8 steady chatbot (Azure chat, to 99%), slide 9 bursty chatbot (BurstGPT, past 99%), slide 10 carbon (grid and hours). The two electricity results now sit together and the carbon slide follows slide 8's carbon tile. Slide 7's pointers updated ("Slides 8 and 9", "Slide 10").
- **Slide 8 tile:** "90% → 99% adds 60–66 kg CO₂ a day: like driving another 150–170 miles every day, or about 5 more cars on the road all year." From `results/f1_shaped/levels_azure_chat_c0.1.csv` (LightGBM, in_main_result, mean of the 2 like days): +60.1 kg (ERCOT), +66.1 kg (PJM). Factors from the US EPA Greenhouse Gas Equivalencies calculations page (read 3 Dec, 2022 data): 3.93 × 10⁻⁴ t CO₂e per mile (average gasoline car) and 4.29 t CO₂e per car a year. Miles 153–168; cars 5.1–5.6 a year, assuming every day is like the two like days. EPA factors are CO₂e, ours CO₂ (a small mismatch, stated in the notes as an equivalence only). Fleet about 46 servers; a real provider is far larger.
- **Carbon slide:** title "Carbon: the grid matters more than the hour"; headline "Same kWh: about 10% more CO₂ on PJM (weekdays)"; the two shares now say what they are compared with (ERCOT 27–29%, about the same as an even spread of 27.8%; PJM 19–23%, less than 26.3%). The unchecked D105 line ("each extra kWh about as dirty as the average hour") moved to the notes only. "They run when users are busy" is our explanation of the shares, not a measurement.
- **Open:** Steven checks the carbon slide wording and the car arithmetic (his area: outside numbers, energy); D105 and slide 6 checks still open.
- **Ledger:** D110-01.

D111 — 2026-12-11 (recorded about 00:20 CST by Reina's AI).

**Exploration approved: moving flexible demand out of charged hours (the demand-shift test), full version** (Reina: "Full proposal", after asking for the method step by step on 3 Dec and choosing idle + serving carbon). Proposed by Reina's AI in `cloud-forecasting/meetings/proposal-demand-shift-2026-12-03.md` (commits cd682e8, 2c20e55). Chosen **after** the F1 results were viewed, so it is exploration only: it changes no main result, criterion or conclusion.

- **Scope:** policies P1 (busy-hour charge: the 6 hours with the highest mean demand on the training days) and P2 (carbon-aware charge: the grid's 6 dirtiest hours); demand moved to the grid's 6 cleanest hours, forward in time only, the day treated as a loop (like-day assumption); shares 10% and 20%; maximum wait 12 h and no limit (24 h); Azure chat (scale 0.1, like folds 1–2) and BurstGPT (scale 4.561e-05, folds 4, 8, 13, 16); LightGBM only; ERCOT and PJM; the main study's level targets and margin rules (D96), re-tuned on the shifted tune day; `src/simulator.py` not edited.
- **Measures:** idle kWh and kg CO₂ at each level and per point, against the no-shift baseline; serving carbon of the moved work, reported per kW of busy-server power until Steven supplies a sourced figure (Reina chose idle + serving).
- **Business model:** not built yet. Reina: build it "after running the remaining tests and discussing", most likely a price schedule; the runs must log enough parameters for it (hourly demand, moved volume, waits, charged and destination hours, servers on, peak servers).
- **Budget (estimates, no telemetry):** ~350k AI tokens expected, 600k hard limit; under 30 CPU minutes expected, 2 CPU hours hard. Expected outcomes are those stated in the proposal §7 before any run.
- **Check:** an independent verifier (a fresh agent, not the author) before any result is viewed; David asked to re-check for the report.
- **Ledger:** D111-01.

D112 — 2026-12-11 (recorded by Reina's AI). **The demand-shift script checks forecasts by recorded hash instead of the input-wide R103 guard** (Reina: "go with 1", after being told what it changes). `resimulate.check_forecast` refuses every saved forecast once any simulation input changed (R103); adding BurstGPT data after the Azure forecasts trips it for Azure chat, whose own inputs did not change. For `src/shift.py` only (D111 exploration): each forecast file must hash to the `forecast_sha256` recorded with the main study's shaped runs, and the share-0 baseline must reproduce those runs exactly (idle kWh and achieved short-minute share), or nothing is written. Known exception (AI-88): the BurstGPT LightGBM forecasts were hashed with Windows line endings; the script also accepts the hash of the same bytes with CRLF restored (checked 11 Dec: all four folds match only that way, so the content is identical). The main study's code, results and guard are unchanged. David, owner of the guard, is asked to review this exception. **Ledger:** D112-01.

D113 — 2026-12-11 (recorded by Reina's AI). **Demand-shift scope revised: P3 (carbon-weighted charge) is the main policy; P1 is the true busiest hours; P1 and P2 are comparisons** (Reina: "1", after asking for busy, clean and dirty to be defined, noting that "we charge because of the carbon consumption, so both busyness and dirtiness should be taken into consideration", and asking why P3 is not the main one). Changes D111's scope; proposed by Reina's AI after the independent check reopened P1's definition (issue 1: the code had silently charged the busiest *non-clean* hours).

- **Definitions.** Busy hours: the chatbot's 6 clock hours with the highest mean demand on the fold's training days. Dirty / clean hours: the grid's 6 hours with the highest / lowest kg CO₂ per MWh on that day's profile (main-study profiles). Destination: the clean hours that are not charged.
- **P1 (busy only):** charge the 6 busiest hours, including any that are clean (a plain peak-hour price does not know the grid). **P2 (dirty only):** unchanged. **P3 (busy × dirty, main):** score each hour by mean training-day demand × the grid's intensity in that hour (roughly the carbon its requests cause); charge the 6 highest-scoring hours that are not clean.
- **Runs:** all scenarios rerun into `results/exploration/shift_v2/` (baseline, P1, P2, P3 × shares 10/20% × max wait 12/24 h × ERCOT/PJM; Azure chat and BurstGPT as in D111). The first runs (`results/exploration/shift/`, commit 0696f7d) are superseded; their P1 is the "busiest non-clean" variant and is not reported. Off-grid serving columns are left blank (check issue 3).
- **Budget:** within D111's (about 10 CPU minutes more). Same independent check before any result is viewed. **Ledger:** D113-01.

D114 — 2026-12-11 (recorded by Reina's AI). **Final report: framing and format** (Reina, 11 Dec).
- **Demand shift reported as a break-even result (option 1):** "how much demand must move to save how much carbon"; the response is assumed, not modelled; no price elasticity is used (Reina: "let's just use option 1"). The elasticity chain (option 2) was judged too weak for a conclusion in the time left.
- **Business discussion covers developers and consumers only** (Reina: "keep developers and consumers"): implementation of a clean-hour price signal, how customers notice it, and long-term consequences. Companies are left out.
- **Report built in the repo** (`cloud-forecasting/report/`, ACM sigconf, `nonacm`), not Overleaf (Reina: "maybe build it here instead"); due Fri 11 Dec 2026, 23:59 Chicago time (corrected by Reina, Thu 10 Dec 23:16 CST; team parts due Fri 5 pm); a half-page context section opens it (Reina).
- **Plan and parts:** `cloud-forecasting/meetings/report-plan-2026-12-11.md`, `report-instructions-david-steven-2026-12-11.md`.
- **Provider facts used** (pages read directly 11 Dec 2026): OpenAI Batch API 50% lower cost, 24-hour turnaround; OpenAI asynchronous windows 30% (2 h) and 40% (8 h) below standard; Anthropic Message Batches 50% of standard prices, 24-hour window; none of the four pages mentions carbon or the grid. **Ledger:** D114-01.
- **Note (11 Dec, after the independent draft check):** the report says the price-signal idea was "raised by our instructor as a business strategy". Source: Reina in this session ("he acc proposed the business strat of raising price", about Prof. Chien); not otherwise recorded in the repo. Reina cut the sentence (11 Dec: "cut"). The checker's 26 other findings (13 wrong, 13 overstated) were fixed in the draft; `submission/f1-final-metrics.tex` line 93 had the same copy-yesterday error and was corrected.
- **Correction (11 Dec, Reina):** the demand-shift idea (a price signal for busy or dirty hours) was proposed by the instructor; Reina designed the extension ("proposed no, designed yes. it was proposed by our instructor"). The report's contribution line says "designed"; the instructor sentence stays out of the report body (Reina's "cut").

**Note to D114 (11 Dec, Reina):** in the abstract the demand-shift extension is called "a tentative solution" instead of "an exploratory extension" (Reina: "we can drop the exploratory label. or just mention it as a tentative solution"). §7 still states that it was approved after the main results were viewed, and the abstract keeps the assumed response visible ("if demand moves"). Table 4 and Figure 6 captions now say "(tentative)" instead of "(exploration)" (Reina, 11 Dec).

**Note to D114 (11 Dec, Reina):** at Reina's request, §1 Context now states the environmental motivation with a new source, LBNL's *United States Data Center Energy Usage Report: 2025 Update* (Smith et al., 2026, LBNL-2001758, doi 10.71468/P1RP4F; full text read): US data centers 192 TWh in 2024 (4.7% of US electricity), 11.8% (9.5–15.3%) projected for 2030, and idle power has a substantial effect on these estimates because AI inference runs at low utilization. Not yet independently checked. The IEA *Energy and AI* page refused automated fetching, so it is not cited.

**Note to D114 (11 Dec, Reina: "visualize the electricity waste… compare it to something that ppl can feel"):** §6.1 adds a homes figure (`report/figures/fig_homes.py`, from the verified LightGBM like-day levels) and two comparisons: idle electricity at 90 / 95 / 99% ≈ 7.3 / 9.5 / 13.8 average US homes' daily use (EIA FAQ id=97: 10,791 kWh a year, 2022, read 11 Dec), about one more home per point from 95 to 99%; and 90→99% carbon ≈ 150–170 miles of driving an average gasoline car a day (EPA equivalencies factor from D110; EPA's factor is CO₂e, ours CO₂). Not yet independently checked.
