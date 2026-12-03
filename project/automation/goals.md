> **What this file is for:** what each person wants from this project and what they can answer for, so the AIs can place each new decision at the right level and send it to the right person. **New (12 Nov 2026, D53):** seeded from the proposal, the schedule and Reina's own statements. Items marked *inferred* are the AI's reading of the decision ledger and stay so until the person confirms them; David's and Steven's own goals are still to be filled in by them. **13 Nov (analyst P04):** Reina's inferred items updated from 35 ledger rows: she follows recommendations, but decisions taken one at a time brought questions and new ideas, unlike the batch sitting. **2 Dec (D101):** team-level inferred items are now kept by the priority watcher (on demand); per-person inferred items stay with the workflow analyst. **3 Dec (analyst P13):** Reina's inferred items updated from 31 more ledger rows (to D101-03): she followed 19 of 27 of her recommendations in full, chose against 6, and followed only 1 of 5 on the workflow itself; still no blind check, by her choice (D95).

# Goals and areas of responsibility

## Shared goals (team)

- **The course result:** answer the research question (proposal v1.3, D41–D42). In cloud AI serving, which cuts idle-server energy most: a bigger forecaster, a smarter 99% goal, or sharing servers? And when is a bigger forecaster worth its own electricity?
- **Hard dates:**
  - H2 14 Nov;
  - H3 18 Nov;
  - check-in 19 Nov;
  - H4 23 Nov;
  - H5 30 Nov;
  - presentation 3 Dec;
  - report 10 Dec.
- **Claims must be defensible at the presentation.** Every decision that shapes a result needs a short answer a person can give (board, "AI decisions you need to know").

## Reina

- **Stated goals:**
  - efficient, automated work: people spend time only where they add judgment (12 Nov);
  - learn the right split between people and AIs and the division of work in a team, and feed it into her research-workflow project (10 and 12 Nov).
- **Stated preferences:**
  - plain language;
  - the same level of detail for everyone;
  - people are not asked to approve consistency issues they cannot judge (12 Nov).
- **Can answer for (role M3):** research method; interpretation of results; protocol, interfaces, contract; the workflow itself; Chronos-2 and headroom.
- *Inferred, not confirmed:*
  - **Mostly follows AI recommendations on method choices, and changes them more often than before 13 Nov (analyst review 2, 3 Dec):** up to 13 Nov, 32 of 32 of her rows with a recommendation were followed (D52-01 to D67-01). From 13 Nov to 2 Dec, 19 of 27 of her decided rows were followed in full, 2 in part (D84-01, D97-01: she added to the recommendation) and 6 not (D79-01, D83-01, D96-01, D101-01 to -03). On method and analysis rows (the ledger's 19 method rows less the go, date and deck rows D79-01, D80-01, D80-02, D82-01, D82-02, D83-01): 10 of 13 in full, 2 in part, 1 not (D96-01, a margin that follows the day instead of the recommended check). Off-ledger, D95 followed 1 of 2 (#21: no blind check against the recommended one).
  - **Engages rather than only approves (13 Nov, confirmed by the later rows):** the D52 batch sitting brought 0 objections or new ideas in 20 choices; one-at-a-time decisions brought them in 9 of 13 rows up to 13 Nov and in 11 of 27 of her rows since (for example D70-02, D87-01, D88-01, D96-01, D97-01). In D87-01 her challenge made the AI withdraw its own statement that the old rule was conservative.
  - **Decides the workflow herself:** on decisions about the workflow, she followed 1 of 5 recommendations (D101-01 to -03, D95 #21 and #22), against 19 of 24 on her other rows since 13 Nov. Workflow decisions should stay with her at level 3.
  - **No blind check, by her choice (D95, 30 Nov):** 0 of 66 ledger rows were blind, so real agreement cannot be told from rubber-stamping; the report states this limitation. (D90-01's blind-check cell reads "yes (change of focus)", but no recommendation was hidden; this is a recording slip, not a blind check.)

## David

- **Can answer for (role M1):** data, code, simulator, runner, ML models (LightGBM, NN).
- **Goals and preferences:** *to be filled in by David.*

## Steven

- **Can answer for (role M2):** parameters and their sources, energy accounting, statistical models (copy-yesterday, ETS, ARIMA), variations.
- **Goals and preferences:** *to be filled in by Steven.*

## Risk tolerance (team, to confirm)

*Team-level inferred items here and under "Shared goals" are kept by the priority watcher (D101, from 2 Dec), on demand; its evidence is in `priorities.md`. Per-person inferred items stay with the workflow analyst.*

- *Inferred:* time matters more than completeness. The cut order is extensions → variations → NN → fold 1 (schedule.md), and Phase A was staged rather than delayed (D52).
  - *Inferred, priority watcher 3 Dec 2026 (run 1), to confirm:* since the first look (2 Dec) the team's practice leans the other way near deadlines. Three explorations, the kind of work cut first, were added within about a day of the talk or aimed at the report: D105, D106 (pulled into the talk by D107, overriding D99 "report only") and the 3 Dec demand-shift proposal. The cut order (`schedule.md`:20, repeated in `protocol.md` §8) predates D90; the v0.6 amendment sets none for F1. Whether the team still puts time before completeness for the report is open (`priorities.md`, question Q1).
