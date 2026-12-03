> **What this file is for:** the 13-slide plan of the Canva deck for the final talk (Reina asked, 3 Dec 2026), fitted to the course's rules: about 12 minutes of talk and 3 of questions; it must frame the problem and approach, including related work; describe the project, what we did, the result and its implications, and what we learned (technical and about projects); all three must speak. It shortens `talk-outline-2026-12-03.md` (14 minutes) to 12 and adds two slides the course asks for: "Related work and our idea" and "What we learned". The content and numbers are the checked ones from that outline; the timings, the cut and the "learned" lines are Reina's AI's proposal for the team. The Canva link stays out of the repository (D83).

# Final talk: 13 slides in 12 minutes

| # | Time | Slide | Speaker | Course element |
| --- | --- | --- | --- | --- |
| 1 | 0:00–0:30 | The carbon price of reliability (title, the hook: an idle 8×H100 server still draws about 1.86 kW) | Reina | i. problem |
| 2 | 0:30–1:30 | The problem and our question (provider framing; 90–100%; ERCOT vs PJM, hour of day) | Reina | i. problem |
| 3 | 1:30–2:15 | Related work and our idea (Topcu et al. 2026; Qi et al. 2024, CASA; our narrower question; plan changed after check-in, fixed before any result) | Reina | i.1 related work |
| 4 | 2:15–3:15 | Data: real AI chatbot demand (Azure 2024 chat; like-day rule, 15 and 16 May; BurstGPT for the high end) | David | ii. project |
| 5 | 3:15–4:30 | Simulator: whole servers every 5 minutes (forecast, buffer, servers on, short minutes, idle server-hours) | David | iii. what we did |
| 6 | 4:30–5:30 | From idle servers to grid carbon (1.86 kW; hourly intensity, local time; EIA-930, Electricity Maps cross-check) | Steven | iii. what we did |
| 7 | 5:30–6:00 | What we compare (the seven metrics, in one table) | Reina | iii. what we did |
| 8 | 6:00–7:30 | Result 1: each extra point costs more (215 / 281 / 407 kWh; 11–15 then about 31 kWh per point; Chronos-2 about the same) | Reina | iv. result |
| 9 | 7:30–8:45 | Result 2: the grid matters; the carbon follows the users (PJM about 10% higher; dirtiest share vs the flat benchmark; extra kWh as dirty as the average hour, D105) | Steven | iv. result |
| 10 | 8:45–9:45 | Result 3: the high end, BurstGPT as an upper bound | David | iv. result |
| 11 | 9:45–10:45 | What this means for a provider, and the limits | Reina | iv. implications |
| 12 | 10:45–11:30 | What we learned: technical and about projects (one line each person) | all three | v. learned |
| 13 | 11:30–12:00 | Who did what, and questions | all three | vi. participation |

Time per person: Reina about 5:15, David about 3:15, Steven about 2:15, plus slides 12–13 together.

## What changed from the 14-minute outline (proposed, Reina's AI)

- **Cut:** page 3 "what changed since the check-in" becomes one line on slide 3. Scale-1, coding traffic, one margin all day, the forecaster-energy explanation and the 99.9% detail go to backup slides or the Q&A.
- **Added:** slide 3 (related work), which the course lists explicitly, and slide 12 (what we learned).
- **Slide 9** carries the D105 number, still marked "not yet checked" until Steven checks it.

## "What we learned": draft lines for each person to change

- **Technical (Reina):** one test day cannot tell 99.9% from 100%, because 99.9% allows only 1.44 short minutes in 1,440. The levels we can claim are set by how many days we have.
- **Technical (David):** the forecast misses barely grow with demand (1.04–1.08× against 1.44×), so how the buffer is shaped over the day matters as much as the model.
- **Projects (Steven):** fixing the question and the metrics before looking at results kept us honest when a result surprised us (one margin all day was 4% cheaper).
- **Projects (all):** every result checked by someone other than its author caught real errors before the talk (for example, a false claim about copy-yesterday and a wrong energy ratio).

## Backup slides (only if asked)

The like-day rule in numbers; scale 1; coding traffic; one margin all day (391 vs 407 kWh) and D100; 2.7 kW idle power (×1.45); forecasters' own energy (about 0.08 Wh a day for Chronos-2); how 100% is defined; why Azure 99.9% and 100% are not measurable.
