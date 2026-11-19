> **What this file is for:** Reina's part of the 19 Nov check-in prepared on 16 Nov (Chicago): slide text and speaker notes for slides 1, 2, 5 and 6, the 7-slide skeleton table, a plain-language brief on the four decisions she makes at the 17 Nov meeting (#23, #24, #25, #27), and what is still open in the Phase B draft (D79). **New:** all of it follows D80 and D82 (no result numbers on any slide; H3 moved); it is the text source for Reina's pages in the shared Canva deck and the backup if Canva fails.

# Reina's check-in material (slides 1, 2, 5, 6)

**Rules followed:** no result number on any slide (D80); every setup number has a source file in the Sources table of its slide; timings are for the 10-minute talk (Reina about 4:30 in total). Items in [square brackets] need a person.

## Deck order and timing (saved in Canva, 17 Nov)

The deck has 11 pages: 1 cover (0:10), 2 problem (1:00), 3 three ways and headroom (1:00), 4 **how a forecaster fits in** (0:45; diagram with the three options marked A, B, C), 5 how we test it (David, 2:00), 6 making the comparison fair (Steven, 2:00), 7 plan and where we are (1:00), 8 **what the first small test taught us** (0:30; method finding, no numbers), 9 who did what (0:30), 10 questions for the class (1:00), 11 thank you (0:10). Total about 10 minutes. The speaker notes on these pages were shortened to fit.

- **Page 4 (diagram):** past demand, then the forecaster (option A: a better forecaster), then forecast plus safety buffer (option B: a smarter goal, a level enough 99% of the time), then servers switched on (option C: sharing servers, one pool instead of two), then real demand arrives and we count minutes with too few servers and wasted server-hours. The forecaster's own electricity is counted against what it saves (headroom).
- **Page 8 (test lesson):** most forecasters came out more reliable than aimed, so raw electricity is unfair to compare; we compare at the same reliability, reading each forecaster at exactly 1% from two nearby test points, decided before anyone looked at electricity or savings; one round and one test day, so it shows the pipeline works, not which option wins.

## Cover and closing pages (added 17 Nov; saved in Canva)

- **Cover (page 1, about 10 seconds, Reina):** team name THE CHILI 🌶️, "Cutting the electricity AI servers waste while they wait", David · Steven · Reina, Check-in · 19 Nov 2026. The team name lives here, not as a bullet on the problem slide.
- **Thank-you (page 9, about 10 seconds):** "Thank you", "Questions and feedback are welcome".
- The deck is now 9 pages: cover, 1 problem, 2 three ways, 3 how we test, 4 fair comparison, 5 plan, 6 who did what, 7 class questions, thank-you. Footers show only speaker and time (the old "page N of 7" numbers were dropped).

## Slide 1: The problem: servers waiting for nobody (1:30)

On the slide:
- AI services run on GPU servers that take minutes to start
- So providers switch servers on in advance, plus a safety margin
- An idle eight-GPU H100 server still draws about 1.86 kW
- Servers that are on but not needed waste electricity; too few make users wait

Speaker notes (about 190 words, 1:30; the team name is introduced on the cover):
"Think about a chatbot. Behind it are GPU servers, and a server takes minutes to start. So providers cannot wait until users arrive. They forecast demand and switch servers on in advance, with a safety margin on top. That margin is the problem. A server that is on but not needed still draws power: an idle eight-GPU H100 server draws about 1.86 kilowatts. Multiply that by many servers and many hours and you get electricity spent on servers waiting for nobody. The other side matters too: if you switch on too few, users wait. So the question is not how to use fewer servers at any cost, it is how to waste less electricity at the same reliability. We are three people: David, Steven and me, and each of us will present the part we built. I will start with the question, then David shows how we test it, Steven shows how we keep the comparison fair, and I come back with the plan and where we are."

| Number or claim | Source file |
| --- | --- |
| About 1.86 kW for an idle eight-GPU H100 server | `cloud-forecasting/proposal.md` §1 (ref [1]); `cloud-forecasting/params.yaml` (idle power, 1.86 kW, source Latif et al. 2024) |
| Start-up takes minutes; providers forecast and switch on in advance, plus a margin | `cloud-forecasting/proposal.md` §1 |

## Slide 2: Three ways to waste less, and headroom (1:15)

On the slide:
- Option A: a bigger forecaster
- Option B: a smarter goal: predict a level that is enough 99% of the time
- Option C: sharing servers between two services
- RQ1: which option saves the most idle electricity, and do they add up?
- RQ2: how much electricity can a bigger forecaster use before it stops paying for itself?
- Headroom = idle electricity saved ÷ extra electricity the model uses (above 1 = worth it)

Speaker notes (about 160 words, 1:15):
"We study three ways to waste less. First, a bigger forecaster: a better model of demand. Second, a smarter goal: instead of predicting the expected demand, the same model predicts a level that is enough 99% of the time, so the margin grows when demand is unpredictable and shrinks when it is calm. Third, sharing servers: two services use one pool, so their busy periods partly cancel out. Our first question is which of these saves the most idle electricity, and whether they add up or overlap when combined. Our second question has a twist. The forecaster itself uses electricity, for training (spread over a month of use, D87) and for forecasting. So we compute headroom: the extra idle electricity a model saves, divided by the extra electricity it uses. If headroom is above one, the upgrade pays for itself. If it is below one, the bigger model uses more than it saves. We compare everything at comparable reliability, so a saving is never bought by making users wait."

| Number or claim | Source file |
| --- | --- |
| Three options, RQ1 and RQ2 as worded | `cloud-forecasting/proposal.md` §1 |
| Headroom definition | `cloud-forecasting/proposal.md` §2.3 step 4; `interfaces.md` §8 |
| Options compared at comparable reliability | `cloud-forecasting/proposal.md` §1; `protocol.md` §5 |

## Slide 5: Plan and where we are (1:15). Status slide: no result numbers (D80)

*Updated 19 Nov: the spoken version for the 19 Nov talk is in [checkin-script-reina.md](checkin-script-reina.md): Phase B has run and the matched comparison is paused by a pre-declared check (C3). The speaker notes below date from 16 Nov and say Phase B was just starting.*

On the slide:
- Rules fixed before any run: protocol, interfaces, contract
- Phase A (chat, one fold): ran end to end and was checked independently
- Phase B (folds 2–4): [pick at end of meeting: running / partly started / waiting]
- Stop rule: Stage 3 only if Stage 2 is finished; extensions only if Stage 3 is finished; unfinished work is dropped and reported
- Fixed dates: 3 Dec presentation, 10 Dec final report; gate dates may slip a few days

Speaker notes (about 160 words, 1:15):
"Where are we? Before running anything we froze the rules: the protocol, the data and file formats, and the checks. Then we ran a small first batch, Phase A, on one fold of the chat service, end to end, and an independent check confirmed that it was complete and traceable. Today we are starting Phase B, the remaining folds. [Pick one: Phase B is running / part of Phase B has started and the rest begins when ... / Phase B starts after ... .] We are not showing result numbers today, because the first approved comparison is not complete and we do not want to show a number we cannot yet defend. The plan has stop rules, fixed in advance: we only start sharing servers if the comparison of forecasters is finished, and we only start the extensions if sharing is finished. Anything unfinished is dropped and reported, not hidden. Some of our own checkpoint dates may slip by a few days, but the 3 December presentation and the 10 December report do not move."

Status wording to choose from (write the chosen one on the slide; none has a result number):
1. *Phase B running:* "Phase A ran end to end on chat fold 1 and was checked independently. Phase B (folds 2–4) started on 17 Nov; ETS and ARIMA are pending."
2. *Only part started:* "Phase B started for [versions]; the rest begins [when]. H3 moves once the first fold timings are in."
3. *Not started:* "Phase A is done and checked; Phase B waits for [reason]. H3 moves once timings are in."

| Number or claim | Source file |
| --- | --- |
| Phase A ran end to end and was checked independently | `cloud-forecasting/results/phase-a-note.md`; `project/decisions.md` D70, D77 |
| Stop rules and cut order | `cloud-forecasting/protocol.md` §7 (stop rules) and §8 (cut order); `proposal.md` §2.6 |
| Dates: 3 Dec and 10 Dec fixed; gate dates may slip | `project/decisions.md` D80, D82 |
| No result numbers on the slide | `project/decisions.md` D80 |

**Check before saying it:** the stop rule on the slide has no dates on purpose. D82 records, as the AI's reading and not yet confirmed by you, that the stop-rule dates move with H3 and H4. Confirm that reading before you say "a few days" about the stop rules; the notes above only say checkpoint dates may slip.

## Slide 6: Who did what (0:30 to 1:00)

Saved in Canva on 17 Nov. One summary sentence under the title, then each person's own column as one sentence in the same style. Each person writes only what they can explain clearly.

Summary sentence: "We split the work by strength: David built the test, Steven tied it to real-world numbers and energy, and Reina wrote the rules we compare by and coordinated the project."

| David | Steven | Reina |
| --- | --- | --- |
| *(David's own words, on the Canva page)* Built the shared code: the demand data and test-day split, the server simulator and margin tuning, the runner, and the LightGBM and neural-network forecasters, with their tests | *(Steven's own words, on the Canva page)* Found and checked the outside numbers (idle power, capacity, start-up time), wrote the energy-measurement rules and ran the first Colab energy check; Block 2: copy-yesterday, with ETS and ARIMA to follow | Wrote the research question, the proposal and the rulebook for a fair comparison; set up Chronos-2 and built the headroom calculation; set up how we use AI and check its work |

Speaker notes (about 70 words, 0:30 to 1:00): "We split the work by strength. David built the test: the data, the simulator and the machine-learning models. Steven tied it to real-world numbers and energy. I wrote the rules we compare by, the question, Chronos-2 and the headroom calculation, and kept the project coordinated. Everyone used AI, under rules: AI wrote and checked code, and every method decision was taken by the team and written down."

| Number or claim | Source file |
| --- | --- |
| Roles | `cloud-forecasting/schedule.md` "Who does what"; the owner files in `schedule.md` "Code and file owners" |
| How we used AI | `project/board.md` AI-13 |

## The 7-slide skeleton (paste into the deck; already built in the shared Canva design)

| # | Slide | Owner | Speaker | Time | Checked by |
| --- | --- | --- | --- | --- | --- |
| 1 | The problem: servers waiting for nobody | Reina | Reina | 1:30 | David |
| 2 | Three ways to waste less, and headroom | Reina | Reina | 1:15 | David |
| 3 | How we test it: real demand, simulated servers | David | David | 2:00 | Reina |
| 4 | Making the comparison fair, and counting the forecaster's energy | Steven | Steven | 2:00 | David |
| 5 | Plan and where we are (no numbers) | Reina | Reina | 1:15 | Steven |
| 6 | Who did what | each writes their own line | each reads their own line | 0:30 | Steven checks Reina's line, David checks Steven's, Reina checks David's |
| 7 | Questions for the class | all five questions listed, no names (D86) | whoever asks; everyone can explain every question | 1:30 | none |

Reina speaks about 4:30 (slides 1, 2, 5 and her line on 6), David and Steven about 2:30 each.

## Brief: your four decisions for the meeting (#23, #24, #25, #27)

You decide #23, #24 and #27; the team decides #25. The AI recommendations are proposals. All four are to be decided **before anyone opens a result file**.

### #23: Which forecaster stands for options B and C in the headline comparison

- **The question.** To say which option saves the most, we compare A (a bigger forecaster), B (the 99% goal) and C (sharing). B and C each need one chosen forecaster to stand in for them, and copy-yesterday has no 99% version, so it cannot be B's.
- **Options.** (a) Use Chronos-2 for B and C, like A, so one forecaster stands behind all three. (b) Report every forecaster for B and C and name no single headline.
- **AI recommendation: (a).** One headline, named before any result, so it cannot be picked afterwards to look good. It matches AI-06, where Chronos-2 is already named in advance for A.
- **What it changes.** (a) gives one clean "A vs B vs C" answer, but that answer depends on Chronos-2, so another forecaster could rank them differently; every model is still reported. (b) shows more, but there is no single headline.

### #24: Which coding runs options A and B use on 15–16 May

- **The question.** The three options are compared on chat plus coding for 15–16 May, the only days with a shared-pool run. Coding for option C is re-run on the pool's calendar (training from 12 May). The protocol does not say whether A and B use those same coding runs.
- **Options.** (a) All three options use the pool-calendar coding runs. (b) A and B use the main-fold coding runs; only C uses the pool-calendar runs.
- **AI recommendation: (a).** Then every option is counted on the same cells, the same days and the same training window.
- **What it changes.** (a) is a fair like-for-like comparison but needs the extra coding runs for A and B (more compute). (b) saves those runs, but then C differs from A and B in training days, so a gap could come from the training window and not the option.

### #25: Option C's reliability check (team decision, with the band)

- **The question.** Option C's "separate" arm runs chat and coding on their own fleets. Does the arm pass the reliability band (0.75%–1.5% at the 1% target) on the **combined** short-minute share, or must **each fleet** be in band?
- **Options.** (a) Combined share, with each fleet's share also reported. (b) Each fleet must be in band.
- **AI recommendation: (a).** One number for the arm, comparable with the pool's single number, with each fleet's share shown so a failing fleet cannot hide.
- **What it changes.** (b) is stricter: a small fleet that misses the band would disqualify the arm even when the combined result is fine, so fewer option-C results count. (a) counts more results.

### #27: How the forecaster's energy is split across the day's four 6-hour blocks

- **The question.** The study also looks at results by time of day (four 6-hour blocks). Net saving and headroom per block need the forecaster's energy per block, and energy is measured per day, not per block.
- **Options.** (a) A quarter of the day's training-plus-forecast energy goes to each block, stated as an allocation (each block holds 72 of the 288 daily forecasts). (b) No per-block net saving or headroom, only spare server-hours and short minutes per block.
- **AI recommendation: (a).** It is the simplest transparent split, labelled as an allocation and not a measurement. Training is charged per day (÷ 28, D87), not per block, so (a) cannot say "it paid off at night but not by day"; read per-block headroom with that limit in mind.
- **What it changes.** (a) gives per-block net saving and headroom; (b) drops them and leaves the time-of-day look to spare server-hours and short minutes only.

## What is still open in the Phase B draft (D79)

D79 is a draft in `cloud-forecasting/meetings/h2-meeting-2026-11-17.md` and is **not recorded**. Filled from known decisions: scope, not authorised, expected outcomes, H2/H3 line (H3 moved, D80 and D82), reuse rule, budget table (contract numbers). Still open:

| Open item | Who | Where |
| --- | --- | --- |
| [FILL] Names of the people who confirm D79 (Reina is method owner) | Reina, David, Steven | D79 first line |
| [FILL] Phase A Colab minutes: Reina's from her log; David and Steven expected 0 (to confirm) | Reina, David, Steven | D79 budget |
| [FILL] Remaining budget (expected 600 / hard 1,500, minus Phase A minutes) | computed after the minutes | D79 budget |
| [FILL] Review time that sets the new H3 date (proposal: Tuesday evening, once the first timings are in) | Reina | D79 H2/H3 line |
| [DECIDE] Phase B runs without ETS/ARIMA if Steven says they are not ready | team | D79 versions line |
| [DECIDE] Contract C7 rerun (one fold per module by a non-author): include in D79's budget, or leave for a separate approval | team | proposal bullet in D79 |
| [DECIDE] #23, #24, #25, #27 (above), before the matched values are read | Reina; team for #25 | decisions-waiting |

## Still for you (not for the AI)

- Pick the status-slide wording at the end of the meeting and write it on slide 5.
- [FILL: team name] on slide 1, if there is one.
- Confirm the reading of D82's stop-rule dates before saying "a few days" about the stop rules.
- Your Phase A Colab minutes, from your Colab log.
