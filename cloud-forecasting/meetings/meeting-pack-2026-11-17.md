> **What this file is for:** one readable pack for the 17 Nov meeting and the 19 Nov check-in talk: the timeline, what each person does before, during and after the meeting, and copy-paste prompts for each person's own AI. **New (17 Nov 2026, Reina's AI):** it applies Reina's two choices (D80: H3 moved after the first fold timings; no result numbers on the status slide) and puts the message and prompts in one place; the decision texts and the run rules stay in [h2-meeting-2026-11-17.md](h2-meeting-2026-11-17.md).

# Meeting pack: Tuesday 17 Nov meeting → Thursday 19 Nov talk

Fill in the three placeholders before sending: **[MEETING TIME]**, **[DECK LINK]**, **[TEAM CHAT]** (where you post updates).

## 1. The plan on one page

| When | What | Who |
| --- | --- | --- |
| **Mon 16 Nov, tonight** | Pre-work, 30–45 minutes each: own slides, own answers, Colab minutes. Reina sends the team message and each person's own message | David, Steven, Reina |
| **Tue 17 Nov, morning** | Short reminder message. Everyone has pulled the repository and has a Colab T4 runtime ready | Reina sends |
| **Tue 17 Nov, meeting** (about 55 minutes, section 5; most items are done individually in the chat first) | Decide four questions → read Phase A together → Phase B decision → start the long jobs → review time for the new H3 date → finish and cross-check the deck → one timed rehearsal | everyone |
| **Tue evening** | Each person posts the minutes their first job took; Reina sets the new H3 date (she has little time on Wed) | each, Reina |
| **Wed 18 Nov** (the original H3 date) | Each person writes speaker notes and does a timed run alone (section 7). Nothing needs Reina; a second all-three rehearsal only if everyone can | each |
| **Thu 19 Nov, morning** | Deck loaded, PDF on two laptops, last read-through | Reina, backup person |
| **Thu 19 Nov, class** | 10-minute talk, all three present | everyone |
| **Thu 19 Nov, after class** | Write class feedback into a meeting note the same day; take up suggestions at the next meeting, not on the spot (T27) | Reina |

## 2. Decisions already made (nobody needs to re-argue them)

Recorded as **D80** (Reina, 16 Nov Chicago time). D81 corrects the meeting date to Tue 17 Nov (an earlier version of this pack had Wed 18 Nov, from the server's UTC date); Reina is asked to re-confirm the H3 choice:

1. **H3 moves** (option a, re-confirmed in D82). H4 and H5 may also slip a few days and be caught up later; the 19 Nov talk, the 3 Dec presentation and the 10 Dec report do not move. It is set once each person has posted how long their first job took. H4 (23 Nov) stays for now. The meeting only has to fix the review time (proposal: Tuesday evening, once the first timings are in).
2. **The status slide shows no result numbers.** Progress and the stop rule only. Reading Phase A together in the meeting is for understanding; none of it goes on a slide.

Still open for the meeting: #23, #24, #25, #27; Phase B (D79); whether ETS and ARIMA are left out of Phase B if they are not ready.

## 3. Messages

The message texts are not kept in this file; Reina's AI gives them in chat. They cover: one team message tonight, one short message each for David and Steven with their own items, and a reminder on the morning of the meeting.

## 4. Before the meeting: tasks and prompts for each person's AI

**How to use a prompt.** Open Claude Code in your clone of the repository, paste the **common setup** first, then your own task prompt. The AI helps with text and checks; **decisions and Colab runs are done by you.** Work on your own branch (the setup creates it) and push only that branch; Reina's AI merges. Do not push to `main` or `h1-review`; `h1-review` belongs to the relay.

### Common setup (everyone pastes this first)

```text
You are <NAME>'s AI (Claude Code) in the clone of reinafeng2006/AI-asset-management. <NAME> is one of David, Steven, Reina. Today is Mon 16 Nov 2026 (Chicago time); the team meets Tue 17 Nov and gives a 10-minute check-in talk on Thu 19 Nov.

Setup:
1. git fetch origin && git checkout claude/epic-curie-tkkfp5 && git pull origin claude/epic-curie-tkkfp5, then git checkout -b <name>/meeting-prep (<name> in lower case).
2. Read AGENTS.md, cloud-forecasting/README.md, cloud-forecasting/meetings/meeting-pack-2026-11-17.md, cloud-forecasting/meetings/h2-meeting-2026-11-17.md and cloud-forecasting/checkin-2026-11-19.md.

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
4. Check that python -m src.runner --help works in cloud-forecasting/ and list the exact Colab cells I need for my Phase B jobs (nn, nn_q99 on the T4 first, then lgbm, lgbm_q99), using the setup in data/README.md and results/phase-a-note.md. Do not run any job. Also walk me through running data/colab_env_check.py once on a Colab T4 (instructions are in the file): it is the setup check, not Phase A, and it is the first Colab run I have done for this project if I have not run one before.
5. Save the slide text, notes and contribution line in cloud-forecasting/meetings/checkin-slides-david.md (with the blockquote line), commit on my branch and push it.
```

### Steven: task prompt

```text
My tasks for tonight (Steven). Do them in this order and keep each answer short.

1. Slide 4, "Making the comparison fair, and counting the forecaster's energy", 2:00 spoken. Use cloud-forecasting/checkin-2026-11-19.md (slide 4 row), params.yaml, notes/energy-accounting.md, models.md and the proposal section 2.3. Write the slide text (at most 6 lines) and speaker notes of about 250 words for 2 minutes. Cover: the three outside numbers (idle power, server capacity, start-up time) each with its source and tested range, how forecaster energy is measured (GPU measured, CPU and memory estimated, on a Colab T4), and the model ladder from copy-yesterday to Chronos-2. No result numbers; every setup number gets a file name in a table at the end.
2. My contribution line for the "Who did what" slide: one sentence from schedule.md and what is in the repo for my files.
3. ETS and ARIMA status (R43 part 2). Read src/models/stat.py, src/tests/test_stat.py, the interfaces section on ETS/ARIMA, and R43 in cloud-forecasting/meetings/pre-block2-review.md. Tell me, with evidence, what exists and what is missing, how long the rest realistically takes, and who could check it (the owner rule: not me). Do not write code unless I ask. I answer yes, no or "yes if X" myself.
4. Brief me on the items that are mine to answer: D52 confirmation (#3), field-log consent (#5), and R105 (GPU idle-baseline flag) in project/automation/decisions-waiting.md and the register. Do not answer for me.
5. Check that python -m src.runner --help works, and list the exact Colab or local commands for my Phase B CPU jobs (naive_yday, control_hod, ets/arima if ready), using results/phase-a-note.md. Do not run any job. Also walk me through running data/colab_env_check.py once on a Colab T4 (instructions are in the file): it is the setup check, not Phase A, and it is the first Colab run I have done for this project if I have not run one before.
6. Save slide text, notes, contribution line and the ETS/ARIMA summary in cloud-forecasting/meetings/checkin-slides-steven.md (with the blockquote line), commit on my branch and push it.
```

### Reina: task prompt

```text
My tasks for tonight (Reina). Do them in this order.

1. Slides 1, 2, 5 and 6 of the check-in deck, from cloud-forecasting/checkin-2026-11-19.md: slide 1 "The problem" (1:30), slide 2 "Three ways to waste less; headroom" (1:15), slide 5 "Plan and where we are" (1:15), slide 6 "Who did what" (0:30, three columns). Write slide text (at most 6 lines each) and speaker notes for the given times. Slide 5 is the status slide: no result numbers (D80), only progress and the stop rule, using one of the three wordings in h2-meeting-2026-11-17.md; leave the final choice of wording as [pick at end of meeting].
2. The deck skeleton: a list of all 7 slides with owner, speaker, time and checker (the table in the meeting sheet), so I can paste it into the deck.
3. Brief me on #23, #24, #25 and #27 (project/automation/decisions-waiting.md): the question, the options in plain language, the AI recommendation, and what each answer changes. I decide.
4. Fill what can be filled in the D79 draft in h2-meeting-2026-11-17.md without the Colab minutes, and list what is still [FILL].
5. Save the slides, notes and skeleton in cloud-forecasting/meetings/checkin-slides-reina.md (with the blockquote line), commit on my branch and push it.
```

### Deck tool: one shared Canva design, each person's Claude builds their own pages (D83)

- **One shared Canva design** ([DECK LINK], shared with edit access; the link is kept out of the repository). Everyone connects the Canva connector to their own Claude (claude.ai, Settings, Connectors, Canva) and builds **only their own pages** with it.
- **Claude writes all the text and chooses the layout; Canva's own AI generation is not used** (Reina's preference, D82/D83).
- **Page ownership:** David page 3; Steven page 4; Reina pages 1, 2, 5 and the skeleton; page 6 ("Who did what") has one line per person, each in their own column; page 7 lists all five class questions with no names. Nobody edits, moves or deletes another person's page.
- **Order of work tonight:** the 7 titled pages already exist (below). David and Steven fill pages 3 and 4; Reina fills pages 1, 2, 5 and her part of 6; page 7 is done.
- **Text first, then Canva.** Each person's AI still saves the slide text in `cloud-forecasting/meetings/checkin-slides-<name>.md` (fixed format: `## Slide N: title`, at most 6 short lines, `Speaker notes:`, `Sources:` with each number and its file). It is the backup if Canva fails, and the source the checker uses.
- **Cross-check is on the Canva pages**: the checker opens the page and the file behind each number.
- **Fallback** if the connector fails twice: Claude builds the same page as a slides artifact or .pptx; Reina pastes it into the design. Do not retry a failing connector call more than twice.
- **Thursday:** Reina exports the PDF from Canva.

### Canva status (16 Nov, Chicago, evening)

- **Skeleton: done.** Reina's Claude built the 7-page skeleton in the shared Canva design "AI Check-In" and it is saved: 16:9, one page per slide, each with a title, an "owner · time · page" line and a speaker note, plain shared fonts and colours. All elements are normal editable Canva text boxes and shapes. The original blank page was kept as page 1; nothing was deleted. Do not re-run a skeleton prompt; it would add pages.
- **Reina's pages: done and saved.** Pages 1, 2 and 5 hold the final slide text and spoken notes; page 5's Phase B line is left as `[pick at end of meeting: running / partly started / waiting]`, with the three wording options in the page's speaker notes. Page 6 has three columns (David, Steven, Reina): Reina's line is filled, David's and Steven's are grey placeholders for them to overwrite. The text source is `checkin-slides-reina.md`.
- **Cover and thank-you pages: done** (17 Nov): the deck now has 9 pages (cover, the 7 slides, thank-you); the team name THE CHILI 🌶️ is on the cover. Footers show only speaker and time.
- **Still to do:** David fills page 3 and his column of page 6; Steven fills page 4 and his column of page 6; page 7 is **done**: it lists all five class questions, no names (D86). Then the cross-check (David checks Steven's, Steven checks Reina's, Reina checks David's) and the PDF export on Thursday morning.

### Prompt: build your own pages in the shared Canva design (after your slide text is written)

```text
Canva pages (<NAME>). Paste the common setup first, then:

1. Read my slide text in cloud-forecasting/meetings/checkin-slides-<name>.md.
2. Open the shared Canva design with the Canva connector (link: [DECK LINK]; expand it first if it is a canva.link). Check which Canva tools you have.
3. Fill ONLY my pages: <David: page 3 | Steven: page 4 | Reina: pages 1, 2, 5, and the Reina column of page 6>. Page 6: only my own line. Page 7 is done (all five questions listed, no names). Never edit, move or delete another person's page or text. If my page is missing, add it at the right position (the 7-page order is in the meeting pack).
4. You write all the text and choose the layout; do NOT use Canva's own AI design or image generation. Keep my page to at most 6 short lines, one idea, readable from the back of a room, and match the fonts and colours of the skeleton. Put speaker, time and page number in a small footer.
5. Check every number on my page against the Sources lines; list any number without a file, and any number from Phase A results (there must be none: no result numbers on any page, D80).
6. If a Canva call fails twice, stop and give me the fallback instead (the page as a slides artifact or a .pptx, plus the text), and tell me what failed.
7. Give me the page link and a one-line summary of what you changed.
```

## 5. The meeting: short version (17 Nov, after Reina's instruction: do individually whatever can be done individually)

**Rule of thumb:** the meeting is only for what needs three voices at once. Everything else is done on your own, in the team chat, before the meeting. Target: **about 55 minutes**, including 16 minutes for the alignment guide on screen.

### Done individually, before the meeting (post a one-line result in [TEAM CHAT] when done)

| Item | Who | How |
| --- | --- | --- |
| Slides: fill your own Canva page and your own column on page 6 | David: page 3; Steven: page 4; Reina: done | Your AI, the "Canva pages" prompt below |
| **Cross-check** your assigned pages in Canva, with the file behind each number: David checks Steven's page 4 and Steven's column; Steven checks Reina's pages 1, 2, 5 and her column; Reina checks David's page 3 and his column | each checker | Post "OK" or a list of fixes in the chat; the author fixes. No meeting time |
| D52: confirm or object (#3); field-log consent (#5); vetoes #26, #29, #34 | David, Steven (vetoes: David) | One-line chat reply each |
| ETS and ARIMA: yes, no, or "yes if X" (R43 part 2) | Steven | One-line chat reply |
| Colab environment check passed (`data/colab_env_check.py`) | David, Steven | One-line chat reply |
| Phase A Colab minutes | Reina (David and Steven: 0) | From the Colab log |
| **#23, #24, #27** decided | Reina | Tell Reina's AI the three picks; it records them (decision cards below) |
| **#25** (option C band check) | team | David and Steven each reply (a) or (b); Reina's pick counts too; majority wins |
| ~~One class question for page 7~~ | — | Not needed: page 7 lists all five questions, no names (D86); read them and be able to explain each |
| Read Phase A's matched values (`results/matched.csv`), **only after #23, #24, #25, #27 are recorded**, each person on their own; no method, margin or criterion changes because of what you read (D70, D72, D78) | each | Note questions for the meeting |
| **D79 (Phase B go)**: recorded by Reina on 17 Nov evening (decisions.md). **No chat message is sent first (Reina, 17 Nov): David and Steven confirm or object, and the first jobs are started, in the meeting** | all three | Meeting, 0:10–0:30 |

### In the meeting (about 55 minutes)

| Time | Item | Who |
| --- | --- | --- |
| 0:00–0:16 | **Alignment guide on screen** (screens 1–13 of `alignment-guide.md`, projected; one-sentence version read aloud, check question to a different person each time). Screen 14 (self-test) is done alone afterwards, not in the meeting | Reina hosts; all |
| 0:16–0:24 | Questions about the matched values (only what is unclear); confirm nothing changes in method | team |
| 0:24–0:32 | D79 (already recorded by Reina): David and Steven confirm or object; the open items (Phase A minutes, ETS/ARIMA, C7 left out); set the time of the H3 review | team |
| 0:32–0:40 | Start the jobs: each person in their own Colab (section 6 prompt), GPU first. Jobs run while you continue | David, Reina (GPU); Steven (CPU) |
| 0:40–0:55 | One timed run of the whole talk (target 9:30), all three, from the Canva deck; note where time is lost; fix the status wording on page 5 | all |

If D79 is recorded before the meeting, start the jobs then and use the meeting only for the guide, the matched values and the rehearsal. If the meeting must be shorter, cut the matched-values questions first (people read them alone), then shorten the guide by going quickly over screens 4, 8, 10 and 13.

### Decision cards for the four questions

| # | Plain question | Options | AI recommendation (a proposal; the owner decides) |
| --- | --- | --- | --- |
| 23 | When we compare the three options for "most savings", which forecaster do options B and C use? Copy-yesterday has no 99% version, so B cannot use it | (a) Chronos-2 for B and C, like A. (b) Report every forecaster, no single headline | (a): one headline, declared before results |
| 24 | Which coding runs do options A and B use on 15–16 May? | (a) The pool-calendar coding runs for all three options. (b) The main-fold runs for A and B, pool-calendar runs for C only | (a): every option is counted on the same cells |
| 25 | For option C (chat and coding on their own servers), does the reliability band apply to the combined short-minute share or to each fleet? | (a) Combined share, with each fleet's share reported. (b) Each fleet must be in band | (a), with each fleet's share reported |
| 27 | How is the forecaster's energy split across the four 6-hour blocks of a day? | (a) A quarter of the day's energy per block, stated as an allocation. (b) No per-block net saving or headroom | (a): it is an allocation, not a measurement |

### Status slide: pick the true wording at the end of the meeting (no numbers in any)

1. *Phase B running:* "Phase A ran end to end on chat fold 1 and was checked independently. Phase B (folds 2–4) started on 17 Nov; ETS and ARIMA are pending."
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
| 7 | Questions for the class | all five listed, no names | 1:30 | none |

Reina speaks about 4:30, David and Steven about 2:30 each. Move slide 5 to David or Steven if the team wants an even split.

## 6. In the meeting: prompt for starting Phase B jobs (only after D79 is recorded)

The step-by-step instructions for the three people are in [phase-b-colab-instructions.md](phase-b-colab-instructions.md); the prompt below helps your AI prepare the cells.

Paste the **common setup** first (its "no results" rule still holds: after D79 is recorded, results may be read as they arrive, but only for the jobs you run and only to check they ran; no method change from them). Then:

```text
D79 (Phase B go) has just been recorded. Help me start my Phase B jobs.

1. git pull origin claude/epic-curie-tkkfp5 and confirm project/decisions.md contains a recorded D79 (not a draft). If it does not, stop and tell me.
2. Read the "Run checklist" in cloud-forecasting/meetings/h2-meeting-2026-11-17.md and the D79 entry in project/decisions.md. My versions are: <David: nn, nn_q99 (GPU T4 first), then lgbm, lgbm_q99 (CPU) | Reina: chronos2, chronos2_q99 (GPU T4) | Steven: naive_yday, control_hod (CPU), ets and arima only if the team confirmed they are ready and checked by someone else>. Folds 2, 3, 4, in that order.
3. Give me the exact commands for ONE (version group, fold) at a time, run from cloud-forecasting/, in this form: python -m src.runner --series chat --fold F --lead 10 --versions V1,V2 --repeats 3 --approval D79. Check python -m src.runner --help first. I run them on Colab myself.
4. After each finished group: remind me to commit the forecasts, energy files and runs.csv rows before starting the next, then run python project/automation/check_all.py and python -m unittest discover -s cloud-forecasting/src/tests -p 'test_*.py'. A failure stops that module: tell me and do not continue.
5. If Colab disconnects: re-run the same command unchanged, with --versions set to the missing versions only. Anything else is a deviation: stop and tell me first.
6. Ask me for the wall-clock minutes of my first group and the Colab minutes used so far; give me one line to post in the team chat: "<NAME>: first job <versions> fold <F> took <N> minutes; Colab minutes used so far <M>".
7. Never change code, margins, targets or approvals; never run versions outside my list.
```

After the runs (not a person's job): the relay re-simulates each new fold and a fresh agent checks integrity only (D77, D78). The people read the matched values after that.

## 7. After the meeting: speeches, rehearsal, Thursday

### What each person does (Tue evening to Thu morning)

| Person | Do | Done when |
| --- | --- | --- |
| David | Speaker notes for slide 3 and your line on slide 6; be able to explain all five class questions on page 7; alone, timed run | fits 2:00 + 0:30; you can name the file behind every number |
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
4. Status slide uses the wording chosen on Tuesday, with no numbers (D80).

### After class (same day)

Reina writes the feedback as a meeting note in `cloud-forecasting/meetings/`. Suggestions that would change a method, criterion or stopping rule are not taken on the spot: they go to the next team meeting and need a recorded decision (T27, `checkin-2026-11-19.md` rule 3).

## 8. If something goes wrong

| Problem | What to do |
| --- | --- |
| Someone's page is not ready | The owner finishes it with their own Claude. Reina does not draft other people's pages (Reina, 17 Nov). If it is still missing at the meeting, say so in the status, and the owner fixes it afterwards |
| Colab T4 not available | Tell the team before the meeting; the GPU jobs move to whoever has a T4; report the GPU type (a type change is logged and reported) |
| Steven says ETS/ARIMA cannot be ready | Phase B runs without them; the status slide says "pending"; the team confirms this in the D79 item |
| The meeting runs out of time | Cut the rehearsal first, not the D79 decision or the cross-check; rehearse alone and report minutes in the chat |
| The team disagrees on D79 or on a card | Present both views and vote; record the dissent in the decision entry; no forced consensus |
| A first job fails | Report cause, minutes lost and saved work in [TEAM CHAT]; resume only with the same command for the missing group; anything else needs a decision |
