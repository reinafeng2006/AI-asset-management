> **What this file is for:** the relay's shared state: who holds it now, the budget for each leg, and a log of every leg and batch with tokens used, so any team member's AI can take over exactly where the last one stopped. **New (12 Nov 2026):** created empty; the relay was adopted on 12 Nov (D51, board AI-27) and the first leg can start.

# Relay state

## Holder

| Holder | Since (UTC, from `date -u`) | Last update (UTC) | Branch |
| --- | --- | --- | --- |
| nobody | — | 2026-11-16T23:41:05Z (Reina's AI released after the H2 meeting draft, not a leg; held from 2026-11-16T23:40:24Z) | `h1-review` |

## Budget per leg (proposed defaults in force since 12 Nov, D51, until the people set others)

| Item | Value | Status |
| --- | --- | --- |
| Sub-agent tokens per leg | 400,000 (measured from tool results) | default |
| Batches per leg | at most 8 | default |
| Stale-relay takeover | after 2 hours without an update | default |

## Leg log

| Leg | Holder | Batch | Commit | Issues fixed | Verified | Reopened | Decide issues added | Tests | Sub-agent tokens (measured) | Coordinator tokens (estimated) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

*From 12 Nov (D54), each batch also records the fixer model in the "Issues fixed" column, e.g. "(fixer: opus)". Earlier legs: leg 1 batch 1 sonnet; leg 3 batch 1 sonnet, repair sonnet (resumed); legs 2 and 4 not recorded.*

| 1 | Reina's AI | 1 | see this commit | R13, R18, R24, R25 (interfaces §3–§5, §7; energy-accounting.md) | R13, R18, R24, R25 | — | — | 64 run: 56 pass, 8 skipped (no LightGBM/torch in this sandbox) | fixer 97,515 + verifier 97,211 = 194,726 | not measured |
| 1 | Reina's AI | 2 | see this commit | — (verification only) | R02, R07, R08; ML parts of R09 and R20; Linux part of R22 | — | — (6 new auto issues R27–R32) | 64 run: 56 pass, 8 skipped here; the verifier installed LightGBM 4.6.0 and torch 2.8.0 CPU outside the repo: 64/64 pass | verifier 130,534 | not measured |
| 2 | Steven's AI | 1 | see this commit | R26, R27, R29, R30, R32 (runner.py, ml.py, chronos.py; tests) | R26, R27, R29, R30, R32 | — | — (2 new auto issues R33, R34) | 69 run, 69 pass (LightGBM 4.6.0 and torch 2.8.0 installed in this sandbox, nothing skipped) | fixer 130,979 + verifier 113,880 = 244,859 | ~60,000 (estimated) |
| 3 | Reina's AI | 1 | see this commit | R38, R39, R42 written (interfaces v0.7, protocol v0.3, definitions, contract v0.3); then 13 corrections applied | — | R38, R39, R42 (first verification) | R50 (Alibaba conversion conflict) | all checks pass; 64 run, 55 pass, 9 skipped here | fixer 131,955 + verifier 130,887 + fixer repair 144,863 = 407,705 (over the 400k budget) | not measured |
| 4 | Steven's AI | 1 | see this commit | R48, R49 (definitions.md, interfaces.md); re-check of R38, R39, R42 | R38, R42, R48, R49 | R39 (second time, so now a people's decision: headroom median vs total) | R39 (decisions-waiting #9), R52 (#10); new auto R51 | all checks pass (unit tests, formats, v0.7 refs, 52 issues) | fixer 99,814 + verifier 125,792 = 225,606 | ~30,000 (estimated) |
| — | Reina's AI (process work, not a leg) | models.md | see this commit | models.md written; 10 prose corrections (fixer: opus) | models.md prose (verifier: opus; 6 gaps logged as R54–R57 and one check fix) | — | R54 (option C counting, Reina) | 69 run, OK (9 skipped here) | verifier 76,645 + fixer 48,782 = 125,427 | not measured |
| — | Reina's AI (repo restructure, not a leg) | consultation | see this commit | no issues fixed; restructure D57 (archive moves, register split, link check); new issues R58, R59 | — | — | — | all checks pass; 69 run (9 skipped here) | analyst 84,534 + verifier 88,243 + fixer 30,698 = 203,475 | not measured |
| — | Reina's AI (D58, not a leg) | consultation | see this commit | AGENTS.md trimmed; 3 files archived; T12 closed | AGENTS.md trim checked rule by rule (verifier: nothing lost, 4 phrasings restored) | — | — | all checks pass | verifier 38,032 + analyst 13,361 + fixer 22,694 = 74,087 | not measured |
| 5 | Reina's AI | 1 | see this commit | R39, R51, R58 (protocol.md, contract; fixer: opus) | R39, R51, R58 | — | — (3 new level-1 issues R60–R62) | all checks pass; 69 run, OK (9 skipped here) | fixer 33,600 + verifier 41,306 = 74,906 | not measured |
| 5 | Reina's AI | 2 | see this commit | R45, R46, R47, R31 (simulator.py, runner.py, tests, interfaces §6–§7, models.md; fixer: opus) | R45, R46, R47, R31 | — | — (1 new level-1 issue R63) | all checks pass; 74 run, OK (9 skipped here) | fixer 70,339 + verifier 46,652 = 116,991 | not measured |
| 5 | Reina's AI | 3 | see this commit | R60, R61, R62, R63 (protocol, contract, simulator docstring; fixer: sonnet) | R60, R61 | R62 (D-AP6 and D-AP1 shown as settled) | — (new R64) | all checks pass | fixer 38,227 + verifier 36,598 = 74,825 | not measured |
| 5 | Reina's AI | 3 repair | see this commit | R62 repair, R64, R63 wording (fixer: opus, fresh) | R63, R64 | R62 (second time: contract :8-9; the #13 row was missing, since added) → decisions-waiting #14 | #13 (D-AP6, team), #14 (R62, Reina) | all checks pass | fixer 22,121 + verifier 35,548 = 57,669 | not measured |
| 6 | Steven's AI | 1 | see this commit | R40, R41 (closes R28), R33, R34 (ml.py, runner.py, tests; models.md); fixer model: opus | R40, R41, R28, R33, R34 (R43 part 1 checked, but see batch 2: owner rule) | — | — (new level 1: R66, R67, R68) | 86 run, 86 pass (LightGBM and torch installed); all checks pass | fixer 77,710 + verifier 47,349 = 125,059 | ~25,000 (estimated) |
| 6 | Steven's AI | 2 | see this commit | R37 (weighted data rebuilt), R66, R67, R68 (params.yaml, data/processed, data/README.md, models.md, stat.py, runner.py, ml.py, tests); fixer model: opus | R37, R68 (R66, R67 and R43 part 1 checked but not countable: Steven owns them, so another person's AI must verify) | — | R70 (level 3, Reina; digest #15); new level 1: R69 | 93 run, 93 pass; all checks pass | fixer 81,815 + verifier 42,248 = 124,063 | ~15,000 (estimated) |
| 6 | Steven's AI | 3 | see this commit | R53 (net saving, D56), R16, R17, R69 (headroom.py, simulator.py, protocol §5, interfaces §8, models.md, tests); fixer model: opus | R53, R16, R17, R69 | — | R71, R73 (Reina), R72 (Steven); digest #16–#18 | 99 run, 99 pass; all checks pass | fixer 64,365 + verifier 35,871 = 100,236 | ~15,000 (estimated) |
| 8 | David's AI | analyst review | see this commit | R59 (workflow analyst, ledger review 1: P02 levels wording; P03 owner order; P04 goals.md inferred items; P05 shallow clones) | R59; P02, P03, P04, P05 (P04, P05 after one repair) | P04, P05 (first check) | #20 notice to Reina; #21 (P06), #22 (P07) for Reina; new level 1: R86 | all checks pass; 107 run, OK (11 skipped here) | analyst 91,078 + verifier 47,485 + verifier 38,687 = 177,250 | ~60,000 (estimated) |
| 9 | Steven's AI | 1 | see this commit | R71, R72, R73, R62 (D61, D66 written into protocol.md, interfaces.md, energy-accounting.md, contract.yaml); fixer model: opus | R71, R72, R73 | R62 (one added clause; exact fix given) | — (new level 1: R87, R88, R89) | 107 run, 107 pass; all checks pass | fixer 30,623 + verifier 38,527 = 69,150 | ~15,000 (estimated) |
| 9 | Steven's AI | 2 | see this commit | R76, R77, R78, R79, R84 (D62–D65, D67 written into protocol.md, models.md, step-2-3-checks.yaml); fixer model: opus | R76, R77, R79, R84 | R78 (one label; exact fix given) | R91, R92 (Reina), R93 (team); digest #23–#25; new level 1: R90 | 107 run, 107 pass; all checks pass | fixer 68,511 + verifier 48,258 = 116,769 | ~15,000 (estimated) |
| 9 | Steven's AI | 3 | see this commit | R85, R81, R80 (simulator.py, runner.py, interfaces §6-§7, models.md, tests), R62, R78 (one-line fixes); fixer model: opus | R85, R81, R80, R62, R78 | — | R95 (Reina, #27); R80 veto notice to David (#26); new level 1: R94 (material, headroom.py), R96, R97 | 111 run, 111 pass; all checks pass | fixer 84,734 + verifier 39,045 = 123,779 | ~15,000 (estimated) |
| 10 | Reina's AI | 1 | see this commit | R82, R83, R89 (models.md, stat.py, energy-accounting.md; fixer: opus) | R82, R83, R89; R66, R67 (leg-6 fixes, first non-owner check) | — | — (new R98) | all checks pass; 112 run, OK (LightGBM 4.6.0 and torch 2.8.0 CPU installed, nothing skipped) | fixer 28,456 + verifier 28,656 = 57,112 | not measured |
| 10 | Reina's AI | 2 | see this commit | R96, R97, R56, R75 (runner.py, simulator.py, ml.py, chronos.py, tests; fixer: opus); R57 already fixed (d1ec817) | R96, R97, R57, R75; R56 ml.py part (chronos.py part awaits a non-Reina check) | — | — (new R99-R101) | all checks pass; 118 run, OK, none skipped | fixer 80,651 + verifier 43,008 = 123,659 | not measured |
| 10 | Reina's AI | 3 | see this commit | R94 (headroom.py, interfaces §8), R99, R100, R101 (simulator.py, runner.py; fixer: opus) | R99, R100, R101 (R94 checked advisory only: Reina's file) | — | — (new R102) | all checks pass; 120 run, OK, none skipped | fixer 58,445 + verifier 34,515 = 92,960 | not measured |
| 10 | Reina's AI | 4+5 | see this commit | R74, R98, R102, R87 (fixer: opus); R65, R88, R90 (fixer: sonnet) | R74, R98, R102 (R87, R65, R88, R90 advisory only: Reina's files) | — | — (R86 left to the analyst: fixers may not edit project/automation/) | all checks pass; 120 run, OK | fixer 27,734 + 22,185 + verifier 30,363 = 80,282 | not measured |
| 11 | Steven's AI (verify only) | 1 | see this commit | verify-only: R94, R56 (chronos.py), R65, R87, R88, R90 (Reina's leg-10 fixes) | R94, R56, R65, R87, R88, R90 | — | — (no new issues) | 120 run, 120 pass; all checks pass | verifier 46,329 | ~8,000 (estimated) |
| 12 | Steven's AI | 1 | see this commit | R103 (new src/resimulate.py, tests, interfaces §6–§7); fixer model: opus, one repair round | R103 | R103 once (whole-tree provenance refused all Phase A forecasts; repaired with a narrowed level-2 check) | R103 provenance rule: level-2 notice to David (#29); new: R111, R112 (level 1), R113 (level 2) | 132 run, 132 pass; all checks pass | fixer 80,649 + repair 93,896 + verifier 43,391 + verifier 46,877 = 264,813 | ~20,000 (estimated) |
| 12 | Steven's AI | 2 | see this commit | R109 (new src/matched.py, tests, interfaces §8); fixer model: opus | R109 | — | R114 (level 3, Reina, #30); level-2 notice R115 (#31); new level 1: R116 | 141 run, 141 pass; all checks pass | fixer 48,210 + verifier 34,475 = 82,685 | ~10,000 (estimated) |
| 13 | David's AI | 1 | see this commit | R108 (protocol v0.4 §3, §5, §9, §10; contract C3 and Phase A repeats 1→3 per D70; checks CHK-04, CHK-12–14), R106, R107 (results/phase-a-note.md); R104 verify-only (fixer: opus; repair: opus, fresh) | R104, R106, R107, R108 (R108 after one repair) | R108 (first check: effect wording at :134, scope at :138) | #32 (Reina: model-energy term in D74's matched net saving) | all checks pass; 141 run, OK (14 skipped here) | fixer 89,022 + verifier 63,287 + repair fixer 41,907 + verifier 41,944 = 236,160 | ~40,000 (estimated) |
| 13 | David's AI | 2 | see this commit | R114 (src/matched.py: one fixed copy-yesterday baseline at its 1% target, D74/D75; extra model energy per D56, pending #32), R116 (NaN shares not counted); tests; interfaces §8 (fixer: opus) | R114, R116 | — | — (new level 1: R117, R118) | all checks pass; 149 run, OK (14 skipped here); new tests fail on the old per-target baseline | fixer 52,721 + verifier 55,385 = 108,106 | ~20,000 (estimated) |
| 14 | Reina's AI | 1 | see this commit | R111, R112, R113 (src/resimulate.py, tests; David's files; fixer: opus) | R111, R112, R113 | — | — (new level 1: R120, R121, R122, David's) | 154 run, 154 pass (14 skipped: no LightGBM/torch here); all checks pass | fixer 36,789 + verifier 35,353 = 72,142 | ~25,000 (estimated) |
| 14 | Reina's AI | 2 | `5dac5dd` | R110 (re-simulation at 0.005–0.05 and `python -m src.matched`, run by the coordinator itself as an exception, D77; no fixer: the fixer refused, rule 5) | R110 (integrity only; C3 met, 7 of 8 bracket 1%) | — | #33 (Reina, wide bracket), #34 (David notice R113), #35 (Reina, who runs approved runs) | check_all passes; 154 run, OK (14 skipped here) | fixer refused 20,244 (measured) + verifier 37,024 (measured) = 57,268; batch 1 was 72,142 | ~40,000 (estimated) |
| — | Reina's AI (Phase A check, not a leg) | check | see this commit | Phase A outputs (a84b04d) checked independently: complete, traceable to 9776dcd/D70, no look-ahead, notebook rows identical to runner output | — | — | R105-R107 logged; #28 PAUSE (band) | n/a | verifier 54,490 | not measured |
| 7 | David's AI | 1 | `43f6034` | R44 code: `src/trials/pretest_band.py` + tests (fixer: opus); repair of 5 verifier items (fixer: opus) | R44 code verified; repair 4 of 5 verified, 1 reopened → new R75 (minor) | — | — | 96 run, 96 pass, 11 skipped (no LightGBM/torch here) | fixer 63,495 + verifier 48,707 + fixer 29,783 + verifier 36,419 = 178,404 | ~70,000 (estimated) |
| 7 | David's AI | 2 | see this commit | R44 run at `43f6034` → `results/checks/r44_pretest_band.json` | output verified (independent recomputation, all numbers match) | — | #19 (band, team) | check_all passes | verifier 20,084 | ~20,000 (estimated) |

## Hand-off note

Only the latest note is kept here; older notes are in [archive/relay-handoffs-legs-1-4.md](../../archive/relay-handoffs-legs-1-4.md) (D57).

board page out of date

**H2 meeting draft (Reina's AI, ended 2026-11-16T23:41:05Z; not a leg, nothing run, nothing viewed):** wrote `cloud-forecasting/meetings/h2-meeting-2026-11-17.md` (agenda, draft D79 for Phase B, run checklist per person); board AI row proposed. D79 is NOT recorded: the team confirms it at the 17 Nov meeting, after deciding #23, #24, #25, #27 and reading Phase A's matched values. Next leg (non-Reina AI): R118, R119, R123, R120-R122.

board page out of date

**D78 recording (Reina's AI, ended 2026-11-16T18:12:00Z; not a leg, nothing run, nothing viewed):** Reina chose (a) for #33 and #35. Next leg (non-Reina AI): R123 (write D78 into README, fixer.md, protocol §5, interfaces §8), R118, R119, David's R120-R122.

board page out of date

**Leg 14 (Reina's AI, ended 2026-11-16T17:36:11Z):** sub-agent tokens 129,410 (measured: 72,142 + 57,268) of 400k; coordinator ~65,000 (estimated). No energy, spare-server-hour, idle-kWh or net-saving value was printed or read by any agent (D72).
1. **Done:** R111, R112, R113 (David's resimulate.py; verified by a non-owner); R110 (Phase A re-simulated at all 6 targets, `matched.csv` written, integrity verified; run by the coordinator as an exception, D77). Contract C3 met: 7 of 8 versions bracket 1%. New: R120, R121, R122 (David, level 1), #33, #34, #35.
2. **Half done:** nothing.
3. **Start the next leg with (non-Reina AI, P03):** R117 (superseded by R119), R118, R119 (Reina's files: replace 'pending #32' wording by 'decided, D76'), and David's R120–R122. The people may now read Phase A's matched values together under the agreed rules; no AI prints them. Phase B (folds 2–4) is the people's go/no-go.

board page out of date

**D76 recording (Reina's AI, ended 2026-11-16T06:23:29Z; not a leg, no code changed, nothing viewed):** Reina chose (a) for #32: the matched net saving subtracts each version's extra model energy over copy-yesterday's (D56), as built in leg 13. Written in D76, decisions-waiting #32, board AI-50 (confirmed) and register R119.
1. **Next leg:** R110 (re-simulate chat fold 1 at 0.005, 0.015, 0.02, 0.03, 0.05, run `python -m src.matched`, integrity-only check, bracketing against C3); R119 (replace the 'pending #32' wording by 'decided, D76' in protocol §5 item 4, interfaces §8, `src/matched.py`:123-124, CHK-14; supersedes R117); R118; R111-R113 by a non-David AI.
2. Matched values may be viewed by the people once R110's integrity check has passed; no AI prints them. Pages and the daily analyst task stay in the old account; Reina's old-account session republishes the pages and removes the first line above.

board page out of date

**D75 recording (Reina's AI, ended 2026-11-14T01:02:40Z; not a leg, no code changed, nothing viewed):** the D74 baseline point is confirmed as copy-yesterday at its 1% target. The next leg (David's AI, leg 13) must put D74 and D75 into R108's protocol wording and into `src/matched.py`; #30 is answered.

board page out of date

**D74 recording (Reina's AI, ended 2026-11-14T00:57:13Z; not a fixing leg, no code changed, no sub-agents, no matched value viewed):** Reina chose option (b) for #30 (R114): one fixed copy-yesterday baseline for every version. Written in D74, decisions-waiting #30, register R114 (decided, to build) and board.
1. **Next leg (fixer + non-author verifier):** change `src/matched.py` (and `src/headroom.py`:128 if needed) to use one fixed copy-yesterday idle kWh (default: at the 1% target), then the protocol §5/§10 amendment (R108), R104, R106, R107; then R110. Nobody views a matched value before R108 is verified.
2. Pages and the daily analyst task stay in the old account (Reina, 14 Nov); her old-account session republishes the pages and removes the first line above.

(Board page republished from the old account by Reina's AI, 13 Nov; the pages and the daily analyst task stay in the old account until the new organization allows publishing and scheduled tasks.)

**Account move (Reina's AI, ended 2026-11-13T21:22:37Z; not a fixing leg, no experiment, no sub-agents, no energy or savings viewed):** D73, board AI-48.
1. **Done:** relay taken and released; D73; board row and "Where we are".
2. **Not done:** board and study pages not republished (no artifact tool in this session); links unchanged; daily analyst task not created (scheduled tasks off for the organization). MIGRATION.md steps 2, 3, 5, 6 open.
3. **Next:** Reina's AI session with the artifact tool republishes the board and study pages and removes the first line of this note; link update + `check_all.py`; admin enables scheduled tasks; recreate the analyst task with the repo as a source; then Steven's AI runs the next relay leg (R103, R109, R108, R104, R106, R107; R110 if budget allows).

**Leg 8 (David's AI, ended 2026-11-13T00:36:16Z; workflow analyst review only, README step 3):** (board page republished by Reina's AI, 13 Nov.) 177,250 sub-agent tokens used (measured) of 400k; coordinator ~60,000 (estimated). Stopped after the analyst and its verifier, as README step 3 requires (35 ledger rows, none reviewed before).
1. **Done:** P02–P05 applied by the analyst and verified (P04, P05 after one repair); R59 verified; #20 roll-back notice and #21, #22 for Reina in decisions-waiting; board AI-46 and study card `r-ledger-review`; new R86 (minor, analyst). R80 re-classed level 2 (format choice, notice to David once done). The 'What this file is for' check failed only because the clone was shallow (now P05).
2. **Half done:** nothing.
3. **Start the next leg with (P03: files the holder does not own first):** Reina's protocol work R76–R79, R84, R65 and the decided R62 (contract :8-9), R71, R73 and R72's citation (check whether already written in); Steven's R82, R83; verify R66, R67 (Steven's, fixed in leg 6) and R52; R86. David's own R56, R57, R74, R75, R80, R81, R85 suit a leg held by Reina's or Steven's AI. R50's veto window closes 2026-11-14T08:09Z.

**Leg 7 (David's AI, ended 2026-11-12T23:39:07Z; scope R44 only):** board page out of date. 198,488 sub-agent tokens used (measured) of 400k; coordinator ~90,000 (estimated).
1. **Done:** R44 pre-test check written, verified, run at `43f6034` and its output independently recomputed: shift −1.0 point (13 May 0.90% → 14 May 0%), driven by tuning on a Sunday→Monday step. Band → team (#19). New R75 (minor test gap, David).
2. **Half done:** nothing. Not recorded here, by David's request: a read-only verifier check of R43 part 1 (David's AI, outside the leg) that he will pass to Steven and Reina.
3. **Start the next leg with:** R75; R56, R57, R74 (David's files); R62/R65 wording; then Phase A once #2 (go/no-go), #13 (D-AP6) and #19 (band) are decided at H2.

**Leg 5 (Reina's AI, ended 2026-11-12T20:07:53Z):** 324,391 sub-agent tokens used (measured) of 400k; coordinator not measured. Stopped: the ~75k left would not cover a code fixer + verifier pair.
1. **Done:** R39, R51, R58 (protocol: headroom > 1 by the total rule, ratio of totals, in band), R45, R46, R47, R31 (simulator: margins tuned per capacity scale, new `fractional_spare_server_hours` column, skip-worktree check), R60, R61, R63, R64 verified. R62 reopened twice → Reina (#14). New team decision #13 (D-AP6, result-viewing rule). New level-1: R65.
2. **Half done:** R62: one sentence in contract.yaml:8-9, waiting for Reina's 'apply' (#14).
3. **Start the next leg with:** runner/ml code: R40, R41, R33, R34 (install LightGBM and torch first; fixer: opus); then R37 (rebuild data, weighted); R16, R17, R53 (headroom.py, net saving); R65 and, if Reina says apply, R62's sentence. R59 is for the workflow analyst at H2. R50 after the veto window (2026-11-14T08:09Z).

**D58 follow-up (Reina's AI, ended 2026-11-12T19:52:18Z):** 74,087 sub-agent tokens (measured). AGENTS.md shortened (no rule lost, verified); `docs/calibration-decisions.md`, `docs/control-walkthrough.md` and `notes/multi-agent-workflow.md` archived; T12 closed. The board page was republished. The next leg starts as in the note below.

**Repo restructure (Reina's AI, ended 2026-11-12T19:40:26Z, not a fixing leg):** 203,475 sub-agent tokens (measured; three read-only consultations). D57.
1. **Done:** archive moves, register split (32 live rows, 27 archived with closing commits), decision log index, trimmed decisions-waiting and board, new READMEs, link check in `check_all.py`. The board page was republished by Reina's AI.
2. **Start the next leg with:** R39 + R51 + R58 (protocol and register wording), then a fresh verifier. Then the code batch from the leg-4 note: R45, R46, R47, R31; R40, R41, R33, R34; R37; R16, R17; R53. R59 is for the workflow analyst (at H2 or earlier).
3. **Level 2, after the veto window:** R50 (Alibaba conversion), unless Reina vetoes by 2026-11-14T08:09Z or the H2 meeting.

**Leg 6 (Steven's AI, ended 2026-11-12T22:51:06Z):** 349,358 sub-agent tokens used (measured) of 400k (batch 1: 125,059; batch 2: 124,063; batch 3: 100,236); coordinator ~55,000 (estimated). Stopped after 3 batches: ~50k left is not enough for a fixer + verifier pair. All fixers ran on opus (code changes).
1. **Done:** verified R40, R41 (closes R28), R33, R34, R37 (weighted data rebuilt, w 0.47), R68, R53 (net saving), R16, R17, R69. R43 part 1, R66 and R67 (Steven's) were checked by a fresh verifier with no defect, but the owner rule needs David's or Reina's AI to verify them. New people's decisions: R70, R71, R73 (Reina), R72 (Steven), digest #15–#18.
2. **Half done:** nothing.
3. **Start the next leg with:** (David's or Reina's AI) a verifier pass on R43 part 1, R66, R67 (`src/models/stat.py`, `src/tests/test_stat.py`, `models.md:1`); then R62/R65 wording (Reina's), R63, R60 if open. Phase A still needs: the pre-test reliability check (R44, now unblocked: copy-yesterday and weighted data exist), the Colab T4 check (R22, a person), and the go/no-go.

**Leg 10 (Reina's AI, ended 2026-11-13T01:24:03Z):** 354,013 sub-agent tokens used (measured) of 400k; coordinator not measured. Stopped: about 46k left.
1. **Done and verified:** Steven's R82, R83, R89 and his leg-6 R66, R67; David's R96, R97, R75, R99, R100, R101, R74, R98 (Steven's), R102, R57 (already fixed), R56's ml.py part. 120 tests run with LightGBM and torch installed.
2. **Fixed, awaiting a counting check by David's or Steven's AI (Reina's files):** R94 (headroom.py keys on shortage_target, material), R56's chronos.py part, R87, R65, R88, R90. Advisory checks found no defect. A verify-only session (one fresh verifier, about 50k tokens) clears them; no fixer needed. R86 (relay README wording) is for the workflow analyst (fixers may not edit project/automation/).
3. **Next:** that verify-only check; then the team's go/no-go for Phase A with #13, #19, #25 and David's D-AP1 (#4). Reina's own decisions: #21, #22, #23, #24, #27.

**Leg 9 (Steven's AI, ended 2026-11-13T00:57:04Z):** 309,698 sub-agent tokens used (measured) of 400k (batch 1: 69,150; batch 2: 116,769; batch 3: 123,779); coordinator ~50,000 (estimated). Stopped after 3 batches: ~90k left is below the ~150k a batch needs. All fixers ran on opus.
1. **Done:** D61–D67 written into the protocol, interfaces, models.md, energy rules, contract and checks registry, and verified: R71, R72, R73, R62, R76, R77, R78, R79, R84. David's code: R85 (shortage_target, D67), R81 (unregistered versions refused), R80 (per-block file, level 2, veto notice #26). New people's questions: R91, R92, R95 (Reina, #23, #24, #27), R93 (team, #25).
2. **Half done:** nothing.
3. **Start the next leg with:** (Reina's AI) R94 first (headroom.py must key on shortage_target before any D67 curve run; material); then R82, R83 and R89 (Steven's files: not Steven's AI); R87, R88, R90 (Reina's wording); R96, R97 (David); R65; then R74, R56, R57.

**Leg 13 (David's AI, ended 2026-11-14T21:09:54Z):** board page out of date.
1. **Done:** batch 1: R108 (protocol v0.4 matched-reliability amendment D72/D74/D75, contract C3, checks CHK-04, CHK-12–14; Phase A repeats 1→3 per D70), R106/R107 (`results/phase-a-note.md`), R104 verified; batch 2: R114, R116 (`src/matched.py`, fixed copy-yesterday baseline) verified. New: #32 (Reina, level 3: model-energy term), R117, R118 (level 1, Reina). Tokens: 344,266 sub-agent (measured) of 400k; coordinator ~60,000 (estimated). Viewing rule kept: no agent opened or printed any energy, spare, idle, net-saving or headroom value.
2. **Half done:** nothing. Batch 3 (R110) not started: ~56k left is below the ~120k a batch needs.
3. **Start the next leg with:** R110 (re-simulate chat fold 1 for all 8 versions at 0.005, 0.015, 0.02, 0.03, 0.05 with `python -m src.resimulate ... --approval D72`, run `python -m src.matched`, integrity-only check, report bracketing against C3; prerequisites R108 and R114 are verified); then R117, R118 (Reina's) and, by a non-David AI, R111–R113. People view matched values only after Reina answers #32.

**Leg 12 (Steven's AI, ended 2026-11-13T22:28:20Z):** 347,498 sub-agent tokens used (measured) of 400k (batch 1: 264,813 including one repair round and two verifiers; batch 2: 82,685); coordinator ~35,000 (estimated). Stopped after 2 batches: ~52k left is below the ~120k a batch needs. Viewing rule (D72) kept: no agent opened or printed an energy, spare-server-hour, idle-kWh, net-saving or headroom value; the new code ran on made-up data only.
1. **Done:** R103 (re-simulate command, src/resimulate.py; its narrowed provenance rule is a level-2 notice to David, #29; all 7 Phase A forecasts pass it) and R109 (matched analysis, src/matched.py), both verified by fresh agents. New: R114 (level 3, Reina, #30: which copy-yesterday baseline the matched net saving uses), R115 (level-2 notice to Reina, #31), R111, R112, R116 (level 1), R113 (level 2, David).
2. **Half done:** nothing.
3. **Start the next leg with:** batch 3 of this scope: R108 (dated protocol amendment §5/§10, contract C3, checks registry), R104 (verify freeze_record and human_authorization match D70/D71), R106/R107 (results/phase-a-note.md with the Phase A run facts listed in the leg-12 prompt). Then R110 (re-simulate chat fold 1 at 0.005, 0.015, 0.02, 0.03, 0.05 with approval D72, run matched.py, integrity-only check) — only after R108 is verified and Reina has answered #30. Keep the D72 viewing rule in every prompt.
