> **What this file is for:** the plan for the final report (ACM conference format, about 10 pages plus references), mapping each item the professor requires to a section, its sources in the repo, its writer and its checker. New (11 Dec 2026): due Sat 12 Dec 2026, 23:59; written in the repo under `cloud-forecasting/report/` and built here (Reina chose this over Overleaf, 11 Dec); a half-page problem context opens the report (Reina, 11 Dec); David's and Steven's parts and AI prompts are in `report-instructions-david-steven-2026-12-11.md`. The demand-shift exploration and the developer/consumer business discussion are included as a separate, clearly labelled extension; nothing is written yet and the plan awaits Reina's approval.

# Final report plan (11 Dec 2026; deadline Sat 12 Dec, 23:59)

## What the professor requires, and where it goes

| Required item | Section |
| --- | --- |
| Team | Title block; §9 |
| Context of the problem (Reina, 11 Dec) | §1 Context, first half page |
| Objective | Abstract; §1 |
| Problem, approach, related work | §1, §2 |
| Objective and focus | §1 (the specific question and what is out of scope) |
| What we did: data sources, methods | §3, §4 |
| Results and implications | §5, §6, §7 |
| What we learned (technical and about projects), what we would do better | §8 |
| Each member's contributions | §9 |

## Sections, length and sources

| § | Title | Pages | Main content | Sources in the repo |
| --- | --- | --- | --- | --- |
| – | Abstract | 0.2 | Question, method, three numbers, one implication | talk script, metrics sheet |
| 1a | Context | 0.5 | Why it matters: AI demand and data-centre electricity are growing; users expect AI services to always answer; providers keep spare servers on so they can; those idle servers draw power on grids whose carbon changes by hour | proposal, `sources.md` (Epoch AI, Elsworth et al.), slides 1–3 |
| 1b | Introduction | 0.7 | AI services keep idle servers as a reliability margin; the carbon cost of each reliability step; the specific question; scope (one week, like days, idle energy) | `proposal.md`, `meetings/stage1-brief-2026-11-30.md`, slides 1–3 |
| 2 | Related work | 0.8 | LLM serving energy; capacity provisioning and forecasting; carbon-aware load shifting and pricing | `sources.md`, proposal references; any new citation read in full before use |
| 3 | Data and setup | 0.9 | Azure 2024 chat trace, BurstGPT, grid hourly carbon (ERCOT, PJM, May 2024), outside numbers table (idle power, capacity, start-up time) | `sources.md`, `params.yaml`, `data/README.md` |
| 4 | Methods | 1.5 | Forecasters (copy-yesterday, LightGBM, small NN, Chronos-2); margin rules (share of forecast; hour-of-day); simulator; carbon accounting; reliability levels and step cost; test design (folds, like days); independent verification | `protocol.md`, `models.md`, `definitions.md`, `meetings/metrics-formulas-2026-12-03.md`, `submission/f1-final-metrics.tex` |
| 5 | Results: the cost of reliability | 1.8 | Steady chatbot 90→99%; bursty chatbot past 99%; carbon on two grids; when the extra carbon happens; service type matters (D106) | `submission/f1-final-metrics.tex`, `results/`, deck charts |
| 6 | Extension: moving demand to clean hours | 1.2 | Design (P1/P2/P3, share, wait), break-even framing (option 1): what share must move for what saving; idle and serving results; wait limit; labelled exploration | `results/exploration/shift_v2/`, `meetings/proposal-demand-shift-2026-12-03.md`, D111–D113 |
| 7 | Implications and business model | 1.0 | Service levels by service type; developers (time-of-use price, flexible tier); consumers (allowance by hour, "deliver later" default); when the clean hours fall (ERCOT midday vs PJM night); long-term: asynchronous habits, rebound, new peaks, fairness, a moving grid | this session's discussion, to be written into a note first |
| 8 | Limitations; what we learned; what we would do better | 0.9 | Limits (like days only, idle-only main metric, assumed response, no elasticity, fixed demand); technical lessons; project lessons (slide 12: research the market first, let data set the claim, too many parameters, too little market study) | talk script slide 12, decision log |
| 9 | Contributions | 0.1 | One sentence per person (at most 35 words), written by that person (Reina, 11 Dec) | David, Steven, Reina |
| – | References | ~1 | Proposal references plus new related work | `sources.md` |

## Figures and tables (at most 6)

1. Idle electricity and carbon against reliability, steady chatbot (deck slide 8/2 chart, redrawn as vector PDF).
2. Bursty chatbot past 99% (deck slide 10 chart).
3. Grid carbon by hour, ERCOT and PJM (`meetings/figures/carbon-profiles-may2024.png`, redrawn).
4. New: demand shift, change in idle carbon against share moved, by policy (from `analysis_summary.csv`).
5. Table: outside numbers (§3).
6. Table: the two business mechanisms by customer type (§7).

## Who does what

| Part | Writer | Checker (not the writer) |
| --- | --- | --- |
| All sections except §9; figures 3, 4; tables | Reina's AI | as below |
| Figures 1 and 2 (vector PDF, from his own deck charts) | David | Reina's AI |
| Related-work and business sources: read in full, one-line notes | Steven | Reina's AI |
| Check §3, §4, §6 method | David | – |
| Check §1, §2, §5, §7 numbers and sources | Steven | – |
| §8 lessons | Reina's AI | all three |
| §9 contributions | each person, their own paragraph | Reina |
| Numbers trace: every number in the PDF to a checked file | independent verifier agent | – |

Times, hand-offs and fallbacks: `report-instructions-david-steven-2026-12-11.md`.

## Rules for this report

- Every number comes from an already verified output; the verifier traces each one.
- Citations: only sources read in full; no citation from memory.
- The demand shift is labelled exploration, with its assumed response stated in the same paragraph as its result.
- "Margin", never "buffer".
- The Canva deck link stays out of the repo (D83).

## Order of work (Chicago time)

| When | What | Who |
| --- | --- | --- |
| Fri 11 Dec evening | acmart skeleton with every section placeholder, building in the repo (done) | Reina's AI |
| Sat 12 Dec 10:00 | First full draft of all text pushed (`report/main.pdf`) | Reina's AI |
| Sat 12 Dec 12:00 | Figures 1–2 (David); source notes (Steven, 14:00) | David, Steven |
| Sat 12 Dec 15:00 | Contribution paragraphs | David, Steven, Reina |
| Sat 12 Dec 18:00 | Section checks returned | David, Steven |
| Sat 12 Dec 20:00 | Fixes done; numbers trace by the verifier | Reina's AI, verifier |
| Sat 12 Dec 22:00 | Final PDF; Reina reads it (zip for Overleaf if wanted) | Reina |
| by 23:59 | Submission | Reina only |
