> **What this file is for:** one readable pack for the 18 Nov meeting and the 19 Nov check-in talk: the timeline, the messages Reina sends to David and Steven, what each person does before, during and after the meeting, and copy-paste prompts for each person's own AI. **New (17 Nov 2026, Reina's AI):** it applies Reina's two choices (D80: H3 moved after the first fold timings; no result numbers on the status slide) and puts the message and prompts in one place; the decision texts and the run rules stay in [h2-meeting-2026-11-18.md](h2-meeting-2026-11-18.md).

# Meeting pack: Wednesday 18 Nov meeting → Thursday 19 Nov talk

Fill in the three placeholders before sending: **[MEETING TIME]**, **[DECK LINK]**, **[TEAM CHAT]** (where you post updates).

## 1. The plan on one page

| When | What | Who |
| --- | --- | --- |
| **Tue 17 Nov, tonight** | Pre-work, 30–45 minutes each: own slides, own answers, Colab minutes. Reina sends message 1 and 2 or 3 below | David, Steven, Reina |
| **Wed 18 Nov, morning** | Short reminder (message 4). Everyone has pulled the repository and has a Colab T4 runtime ready | Reina sends |
| **Wed 18 Nov, meeting** (about 2.5 hours, section 5) | Decide four questions → read Phase A together → Phase B decision → start the long jobs → review time for the new H3 date → finish and cross-check the deck → one timed rehearsal | everyone |
| **Wed evening** | Each person writes speaker notes and does a timed run alone (section 7) | each |
| **Wed, after the first folds finish** | Each person posts the minutes their first job took; Reina sets the new H3 date | each, Reina |
| **Thu 19 Nov, morning** | Deck loaded, PDF on two laptops, last read-through | Reina, backup person |
| **Thu 19 Nov, class** | 10-minute talk, all three present | everyone |
| **Thu 19 Nov, after class** | Write class feedback into a meeting note the same day; take up suggestions at the next meeting, not on the spot (T27) | Reina |

## 2. Decisions already made (nobody needs to re-argue them)

Recorded as **D80** (Reina, 17 Nov):

1. **H3 moves** (option a). It is set once each person has posted how long their first job took. H4 (23 Nov) stays for now. The meeting only has to fix the review time (proposal: the evening after the first folds finish).
2. **The status slide shows no result numbers.** Progress and the stop rule only. Reading Phase A together in the meeting is for understanding; none of it goes on a slide.

Still open for the meeting: #23, #24, #25, #27; Phase B (D79); whether ETS and ARIMA are left out of Phase B if they are not ready.

## 3. Messages to send

Written in English because the repository is English-only; ask for a Chinese version if the team chat is in Chinese.

### Message 1: to David and Steven (team chat), tonight

> Hi both. The meeting for Thursday's check-in is **tomorrow, Wed 18 Nov, [MEETING TIME]**. The plan is to settle everything for Phase B (folds 2–4) and finish the deck in that one sitting, so tonight's prep matters. About 30–45 minutes each, and you can use your own AI for it (prompts in the pack: `cloud-forecasting/meetings/meeting-pack-2026-11-18.md`, section 4).
>
> **Two things are already decided (D80):** H3 is moved until we know how long the first fold takes, and the status slide shows no result numbers.
>
> **Please do tonight, and post in [TEAM CHAT] when done:**
> 1. Put your slide in the deck ([DECK LINK]) and write your own line for the "Who did what" slide.
> 2. Tell me your Colab minutes used in Phase A (from your Colab logs).
> 3. Answer the questions that are yours alone (your own message follows).
> 4. Check your Colab T4 runtime starts and `python -m src.runner --help` works at the latest commit.
>
> **Please do not open any result file** (`results/matched.csv`, energy logs, `runs.csv` values) before the meeting. We read Phase A together tomorrow for the first time.
>
> Tomorrow's agenda is in `cloud-forecasting/meetings/h2-meeting-2026-11-18.md`. Thanks!

### Message 2: to David (only his items)

> David, your items for tonight:
> - **Slide 3** ("How we test it", 2:00): data, simulator, and where your part stands, no result numbers.
> - **Your contribution line** for slide 6.
> - **D52 (#3):** confirm or object. Reina made those 20 choices at the H1 meeting; you and Steven are asked to confirm.
> - **Field-log consent (#5):** yes or no.
> - **Your three veto windows #26, #29, #34:** keep the AI's choice or veto. Each is a short entry in `project/automation/decisions-waiting.md`.
> - **Phase A Colab minutes** for the D79 budget.
>
> Your AI can brief you on the decision items, but the answers are yours. Phase B GPU jobs for you tomorrow: `nn` and `nn_q99`, then `lgbm` and `lgbm_q99`.

### Message 3: to Steven (only his items)

> Steven, your items for tonight:
> - **Slide 4** ("Making the comparison fair", 2:00): outside numbers, energy measurement (GPU measured, CPU estimated), model ladder; no result numbers.
> - **Your contribution line** for slide 6.
> - **D52 (#3)** and **field-log consent (#5):** as for David.
> - **ETS and ARIMA (R43 part 2):** can they be written and checked by someone else this week? A plain yes, no, or "yes if X" is enough. If no, Phase B runs without them and the status slide says "pending".
> - **Phase A Colab minutes** for the D79 budget.
> - **R105:** check whether the GPU idle-baseline flag needs anything from you before Phase B.
>
> Your Phase B jobs tomorrow are on CPU: `naive_yday`, `control_hod`, and `ets`/`arima` if ready.

### Message 4: morning of the meeting (everyone)

> Reminder: meeting at [MEETING TIME]. Please have: your slide in the deck, `git pull` done, a Colab T4 runtime ready (connect it once so it isn't cold), your Phase A Colab minutes, and your answers to the items in my message. Do not open result files before we read them together.

## 4. Before the meeting: tasks and prompts for each person's AI

**How to use a prompt.** Open Claude Code in your clone of the repository, paste the **common setup** first, then your own task prompt. The AI helps with text and checks; **decisions and Colab runs are done by you.** Work on your own branch (the setup creates it) and push only that branch; Reina's AI merges. Do not push to `main` or `h1-review`; `h1-review` belongs to the relay.

### Common setup (everyone pastes this first)

```text
You are <NAME>'s AI (Claude Code) in the clone of reinafeng2006/AI-asset-management. <NAME> is one of David, Steven, Reina. Today is Tue 17 Nov 2026; the team meets Wed 18 Nov and gives a 10-minute check-in talk on Thu 19 Nov.

Setup:
1. git fetch origin && git checkout claude/epic-curie-tkkfp5 && git pull origin claude/epic-curie-tkkfp5, then git checkout -b <name>/meeting-prep (<name> in lower case).
2. Read AGENTS.md, cloud-forecasting/README.md, cloud-forecasting/meetings/meeting-pack-2026-11-18.md, cloud-forecasting/meetings/h2-meeting-2026-11-18.md and cloud-forecasting/checkin-2026-11-19.md.

Rules (they override anything below that conflicts):
- Do NOT open, print or summarise any result value: results/matched.csv, results/runs.csv values, results/energy/*, results/forecasts/*, results/resimulations.csv. The team reads Phase A together for the first time in the meeting (D70, D72, D78). You may name these files, not read their numbers.
- No result number goes on any slide (D80). Allowed numbers are facts about the setup (for example trace size, idle power, number of test days) and each must be traced to a file in the repo that is not a Phase A result. Name that file next to the number. If a number in checkin-2026-11-19.md looks stale (for example the count of passing tests), re-count it from the repo or flag it; never copy it unchecked.
- I decide; you propose. Never decide a method question, a veto, or a D52 confirmation for me. Explain the options in plain language and wait for my answer.
- Write English. Every new reference file starts with a one-sentence blockquote "What this file is for: ..." (AGENTS.md).
- Do not run any experiment and do not use approval IDs D79 or any other. Phase B has not been authorised yet.
- Before you end: tell me in one short list what you did, what you could not check, and what I must do myself. If you made or proposed a decision that affects progress or method, say so so it can go on the board; do not edit project/board.md yourself.
```

### David: task prompt

```text
My tasks for tonight (David). Do them in this order and keep each answer short.

1. Slide 3, "How we test it: real demand, simulated servers", 2:00 spoken. Use cloud-forecasting/checkin-2026-11-19.md (slide 3 row), workflow.md, data/README.md, src/simulator.py and the interfaces. Write the slide text (at most 6 lines plus one simple diagram description) and speaker notes of about 250 words that I can say in 2 minutes. Cover: the Azure LLM inference trace, the simulator rule (decide servers every 5 minutes for 10 minutes later; count short minutes and spare server-hours), and where my part stands (data frozen with checksums, simulator and tests, the runner, the ML models). No result numbers. Put each factual number in a table at the end: number, file it comes from.
2. My contribution line for the "Who did what" slide: one sentence, plain words, from schedule.md "Who does what" and what is actually in the repo for my files.
3. Brief me on the items that are mine to answer. For each, two or three plain sentences and the options: D52 confirmation (#3, see project/decisions.md D52), field-log consent (#5), and my veto windows #26, #29, #34 in project/automation/decisions-waiting.md. Do not answer for me.
4. Check that python -m src.runner --help works in cloud-forecasting/ and list the exact Colab cells I need for my Phase B jobs (nn, nn_q99 on the T4 first, then lgbm, lgbm_q99), using the setup in data/README.md and results/phase-a-note.md. Do not run any job.
5. Save the slide text, notes and contribution line in cloud-forecasting/meetings/checkin-slides-david.md (with the blockquote line), commit on my branch and push it.
```

### Steven: task prompt

```text
My tasks for tonight (Steven). Do them in this order and keep each answer short.

1. Slide 4, "Making the comparison fair, and counting the forecaster's energy", 2:00 spoken. Use cloud-forecasting/checkin-2026-11-19.md (slide 4 row), params.yaml, notes/energy-accounting.md, models.md and the proposal section 2.3. Write the slide text (at most 6 lines) and speaker notes of about 250 words for 2 minutes. Cover: the three outside numbers (idle power, server capacity, start-up time) each with its source and tested range, how forecaster energy is measured (GPU measured, CPU and memory estimated, on a Colab T4), and the model ladder from copy-yesterday to Chronos-2. No result numbers; every setup number gets a file name in a table at the end.
2. My contribution line for the "Who did what" slide: one sentence from schedule.md and what is in the repo for my files.
3. ETS and ARIMA status (R43 part 2). Read src/models/stat.py, src/tests/test_stat.py, the interfaces section on ETS/ARIMA, and R43 in cloud-forecasting/meetings/pre-block2-review.md. Tell me, with evidence, what exists and what is missing, how long the rest realistically takes, and who could check it (the owner rule: not me). Do not write code unless I ask. I answer yes, no or "yes if X" myself.
4. Brief me on the items that are mine to answer: D52 confirmation (#3), field-log consent (#5), and R105 (GPU idle-baseline flag) in project/automation/decisions-waiting.md and the register. Do not answer for me.
5. Check that python -m src.runner --help works, and list the exact Colab or local commands for my Phase B CPU jobs (naive_yday, control_hod, ets/arima if ready), using results/phase-a-note.md. Do not run any job.
6. Save slide text, notes, contribution line and the ETS/ARIMA summary in cloud-forecasting/meetings/checkin-slides-steven.md (with the blockquote line), commit on my branch and push it.
```

### Reina: task prompt

```text
My tasks for tonight (Reina). Do them in this order.

1. Slides 1, 2, 5 and 6 of the check-in deck, from cloud-forecasting/checkin-2026-11-19.md: slide 1 "The problem" (1:30), slide 2 "Three ways to waste less; headroom" (1:15), slide 5 "Plan and where we are" (1:15), slide 6 "Who did what" (0:30, three columns). Write slide text (at most 6 lines each) and speaker notes for the given times. Slide 5 is the status slide: no result numbers (D80), only progress and the stop rule, using one of the three wordings in h2-meeting-2026-11-18.md; leave the final choice of wording as [pick at end of meeting].
2. The deck skeleton: a list of all 7 slides with owner, speaker, time and checker (the table in the meeting sheet), so I can paste it into the deck.
3. Brief me on #23, #24, #25 and #27 (project/automation/decisions-waiting.md): the question, the options in plain language, the AI recommendation, and what each answer changes. I decide.
4. Fill what can be filled in the D79 draft in h2-meeting-2026-11-18.md without the Colab minutes, and list what is still [FILL].
5. Save the slides, notes and skeleton in cloud-forecasting/meetings/checkin-slides-reina.md (with the blockquote line), commit on my branch and push it.
```

## 5. The meeting: agenda and how to run it

**Roles.** Chair and timekeeper: Reina. Scribe: Reina's AI writes D79 in `project/decisions.md` afterwards; David or Steven checks the wording against what was said. **Rule for everyone:** nobody changes a method, margin, criterion or stopping rule because of a value read in the meeting (D70, D72, D78). All three have a Colab T4 runtime open, but **no job starts before D79 is recorded.**

| Time | Item | What to do | Who |
| --- | --- | --- | --- |
| 0:00–0:15 | **Four questions before any result is opened** | Decide #23, #24, #25, #27 one at a time (cards below). Write each answer in one line | team; Reina decides #23, #24, #27; team #25 |
| 0:15–0:45 | **Read Phase A together** | Reina opens `results/matched.csv`. Read each value with its bracket and width (D78). Questions about meaning only; no change of method. Nothing goes on a slide (D80) | team |
| 0:45–1:15 | **Phase B decision (D79)** | Read the draft in the meeting sheet. Confirm, change or reject. Fill [FILL]: names of those who confirm, Phase A Colab minutes, remaining budget, and the H2/H3 line. Also decide: **if ETS and ARIMA are not ready, Phase B runs without them** | team |
| 1:15–1:30 | **Start the jobs** | As soon as D79 is recorded: pull, then each person starts their first job (section 6 prompt). GPU versions first | David, Reina (GPU); Steven (CPU) |
| 1:30–1:40 | **Review time for the new H3 date** | Agree when to set the date: for example the evening after the first folds finish. Each person posts their first job's minutes in [TEAM CHAT] | team |
| 1:40–2:25 | **Deck** | Everyone's slides in. Cross-check: **David checks Steven's slides, Steven checks Reina's, Reina checks David's.** The checker opens the file behind each number. Choose the status-slide wording (below), pick 2–3 class questions (one each), settle who covers whom if someone is absent | team |
| 2:25–2:35 | **Timed rehearsal** | Run once, target 9:30. Note where time is lost | all |
| after | Speeches | Each person prepares their own part (section 7) | each |

### Decision cards for the four questions

| # | Plain question | Options | AI recommendation (a proposal; the owner decides) |
| --- | --- | --- | --- |
| 23 | When we compare the three options for "most savings", which forecaster do options B and C use? Copy-yesterday has no 99% version, so B cannot use it | (a) Chronos-2 for B and C, like A. (b) Report every forecaster, no single headline | (a): one headline, declared before results |
| 24 | Which coding runs do options A and B use on 15–16 May? | (a) The pool-calendar coding runs for all three options. (b) The main-fold runs for A and B, pool-calendar runs for C only | (a): every option is counted on the same cells |
| 25 | For option C (chat and coding on their own servers), does the reliability band apply to the combined short-minute share or to each fleet? | (a) Combined share, with each fleet's share reported. (b) Each fleet must be in band | (a), with each fleet's share reported |
| 27 | How is the forecaster's energy split across the four 6-hour blocks of a day? | (a) A quarter of the day's energy per block, stated as an allocation. (b) No per-block net saving or headroom | (a): it is an allocation, not a measurement |

### Status slide: pick the true wording at the end of the meeting (no numbers in any)

1. *Phase B running:* "Phase A ran end to end on chat fold 1 and was checked independently. Phase B (folds 2–4) started on 18 Nov; ETS and ARIMA are pending."
2. *Only part started:* "Phase B started for [versions]; the rest begins [when]. H3 moves once the first fold timings are in."
3. *Not started:* "Phase A is done and checked; Phase B waits for [reason]. H3 moves once timings are in."

### Deck: who builds, who checks, who speaks

| # | Slide | Builds and speaks | Time | Checked by |
| --- | --- | --- | --- | --- |
| 1 | The problem: servers waiting for nobody | Reina | 1:30 | David |
| 2 | Three ways to waste less; headroom | Reina | 1:15 | David |
| 3 | How we test it | David | 2:00 | Reina |
| 4 | Making the comparison fair; counting the forecaster's energy | Steven | 2:00 | David |
| 5 | Plan and where we are (no numbers) | Reina | 1:15 | Steven |
| 6 | Who did what | each reads their own line | 0:30 | Steven (Reina's line), David (Steven's), Reina (David's) |
| 7 | Questions for the class | one each | 1:30 | none |

Reina speaks about 4:30, David and Steven about 2:30 each. Move slide 5 to David or Steven if the team wants an even split.

## 6. In the meeting: prompt for starting Phase B jobs (only after D79 is recorded)

Paste the **common setup** first (its "no results" rule still holds: after D79 is recorded, results may be read as they arrive, but only for the jobs you run and only to check they ran; no method change from them). Then:

```text
D79 (Phase B go) has just been recorded. Help me start my Phase B jobs.

1. git pull origin claude/epic-curie-tkkfp5 and confirm project/decisions.md contains a recorded D79 (not a draft). If it does not, stop and tell me.
2. Read the "Run checklist" in cloud-forecasting/meetings/h2-meeting-2026-11-18.md and the D79 entry in project/decisions.md. My versions are: <David: nn, nn_q99 (GPU T4 first), then lgbm, lgbm_q99 (CPU) | Reina: chronos2, chronos2_q99 (GPU T4) | Steven: naive_yday, control_hod (CPU), ets and arima only if the team confirmed they are ready and checked by someone else>. Folds 2, 3, 4, in that order.
3. Give me the exact commands for ONE (version group, fold) at a time, run from cloud-forecasting/, in this form: python -m src.runner --series chat --fold F --lead 10 --versions V1,V2 --repeats 3 --approval D79. Check python -m src.runner --help first. I run them on Colab myself.
4. After each finished group: remind me to commit the forecasts, energy files and runs.csv rows before starting the next, then run python project/automation/check_all.py and python -m unittest discover -s cloud-forecasting/src/tests -p 'test_*.py'. A failure stops that module: tell me and do not continue.
5. If Colab disconnects: re-run the same command unchanged, with --versions set to the missing versions only. Anything else is a deviation: stop and tell me first.
6. Ask me for the wall-clock minutes of my first group and the Colab minutes used so far; give me one line to post in the team chat: "<NAME>: first job <versions> fold <F> took <N> minutes; Colab minutes used so far <M>".
7. Never change code, margins, targets or approvals; never run versions outside my list.
```

After the runs (not a person's job): the relay re-simulates each new fold and a fresh agent checks integrity only (D77, D78). The people read the matched values after that.

## 7. After the meeting: speeches, rehearsal, Thursday

### What each person does (Wed evening to Thu morning)

| Person | Do | Done when |
| --- | --- | --- |
| David | Speaker notes for slide 3 and your line on slide 6; your class question; alone, timed run | fits 2:00 + 0:30; you can name the file behind every number |
| Steven | Same for slide 4 and your line | fits 2:00 + 0:30; you can explain "GPU measured, CPU estimated" in two sentences |
| Reina | Same for slides 1, 2, 5, 6; fill the status slide last; set the new H3 date once the first timings are in | fits 4:30; deck loaded Thursday morning, PDF on two laptops, one backup person (David or Steven) |

Everyone: agree one hand-off sentence between speakers, and do a second timed run with all three if time allows. **If someone cannot attend:** the person presenting the next slide covers it from the same slides and says who built it.

### Prompt: speaker notes and timing

```text
Speech preparation (<NAME>). Paste the common setup first, then:

Read my slide text and notes in cloud-forecasting/meetings/checkin-slides-<name>.md (the final version is in the deck: [DECK LINK]). My part is <slides and times>. Do these:
1. Rewrite my speaker notes as short spoken sentences (not slide text), with a time mark per slide; flag anything longer than my time. Keep to the words I would naturally say; no result numbers.
2. Give me a one-sentence hand-off to the next speaker and one from the previous speaker.
3. List every number I will say aloud with the file it comes from, and flag any that is not in a file.
4. Update checkin-slides-<name>.md with the final notes, commit on my branch and push.
```

### Prompt: likely-questions drill

```text
Q&A drill (<NAME>). Paste the common setup first, then:

Read the "AI decisions you need to know" table in project/board.md, the study guide cards in project/explainers.md for my area, and the questions list in cloud-forecasting/checkin-2026-11-19.md. Then act as a course instructor who has just heard my part of the talk (<slides>). Ask me ONE question at a time, from the likely questions for my area (David: data, simulator, small fleet, four test days; Steven: T4 versus H100, CPU energy estimated, outside numbers; Reina: why Chronos-2 is named in advance, no life-cycle assessment, how we used AI, why no results yet). After each of my answers, give me the board's short answer, say what I missed in one sentence, and move on. Ask 8 questions, then list the two I handled worst. Do not accept an answer as correct just because it sounds fluent: compare it with the board entry and the file it cites.
```

### Thursday checklist (Reina, with the backup person)

1. Deck loaded on the class computer before class starts (teams are picked at random at the start of class).
2. PDF copy on two laptops.
3. Backup person knows slide order and who covers whom.
4. Status slide uses the wording chosen on Wednesday, with no numbers (D80).

### After class (same day)

Reina writes the feedback as a meeting note in `cloud-forecasting/meetings/`. Suggestions that would change a method, criterion or stopping rule are not taken on the spot: they go to the next team meeting and need a recorded decision (T27, `checkin-2026-11-19.md` rule 3).

## 8. If something goes wrong

| Problem | What to do |
| --- | --- |
| Someone's slide is not ready tonight | Reina drafts it from the repository files; the owner corrects it in the meeting (fallbacks in `schedule.md`, hand-offs) |
| Colab T4 not available | Tell the team before the meeting; the GPU jobs move to whoever has a T4; report the GPU type (a type change is logged and reported) |
| Steven says ETS/ARIMA cannot be ready | Phase B runs without them; the status slide says "pending"; the team confirms this in the D79 item |
| The meeting runs out of time | Cut the rehearsal first, not the D79 decision or the cross-check; rehearse alone and report minutes in the chat |
| The team disagrees on D79 or on a card | Present both views and vote; record the dissent in the decision entry; no forced consensus |
| A first job fails | Report cause, minutes lost and saved work in [TEAM CHAT]; resume only with the same command for the missing group; anything else needs a decision |
