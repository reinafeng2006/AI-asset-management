> **What this file is for:** the rules and the shared issue list for the H1 meeting's round-robin review, where David's, Steven's and Reina's AIs take turns to check and fix every file that needs approval until nothing blocks Block 2. **New (12 Nov 2026):** created with the open pre-Block-2 items from the board (T31–T38, D-IN5) as the first entries. The team chose the round-robin format; the rules below are proposals for the team to confirm at the start of the meeting.

# Pre-Block-2 review rounds (H1 meeting)

## Files in scope

Only these files are reviewed. Anything else found goes to the backlog.

| File | Owner (whose AI applies fixes) |
| --- | --- |
| `cloud-forecasting/interfaces.md` | Reina |
| `cloud-forecasting/protocol.md` | Reina |
| `project/stages/step-2-3-contract.yaml`, `step-2-3-checks.yaml` | Reina |
| `cloud-forecasting/params.yaml`, `notes/energy-accounting.md` | Steven |
| `cloud-forecasting/src/simulator.py`, `data/`, `requirements.txt` | David |
| `cloud-forecasting/src/headroom.py`, `src/common.py`, `src/models/chronos.py`, `src/trials/` | Reina |

## Rules for every round

1. **Order:** each person runs their own AI, at most 3 rounds each.
   - **Cycle 1:** Steven's → David's → Reina's. Steven's AI starts because it had the least part in writing v0.6, so its check is the most independent. Reina's AI, which wrote v0.6, goes last and fixes what the other two found.
   - **Cycle 2:** David's → Steven's → Reina's.
   - **Cycle 3, if needed:** as cycle 1.

   Switching the direction changes who checks whom. In cycle 1 Steven's fixes are checked by David's AI, David's by Reina's and Reina's by Steven's; in cycle 2 the pairs are reversed. So by the end each person's fixes have been checked by both other AIs, and no AI runs twice in a row.
2. **One AI at a time, on `block1-reina`:** pull first, make one commit named `Review round N (<name>'s AI)`, push, and say "done" in the meeting. The next person starts only after that.
3. **In each round, the AI:**
   - verifies every issue marked `fixed` by someone else: `verified` or `reopened`, with the evidence;
   - adds new issues with `file:line`, class and type;
   - fixes issues in its own person's files only;
   - for another person's file, writes the proposed change in the issue and leaves the file alone.
4. **No self-verification.** The AI that fixed an issue never marks it `verified`.
5. **Type `decision` is for humans.** Anything that changes method, meaning, scope or budget, such as A1 or the reliability band, is never fixed by an AI. The three of you decide it in the meeting, and the result is recorded with the decision ID from the checklist page.
6. **Run the tests in every round** that changes code: `python -m unittest discover -s cloud-forecasting/src/tests`. The number that pass goes into the round log.
7. **Stop when:**
   - every `blocking` issue is `verified` and every `decision` is decided, **or**
   - 3 rounds each have been used, **or**
   - an issue has been reopened twice. That issue then goes to the humans.

   `minor` issues found after round 3 go to the backlog and do not block Block 2.
8. **After the last round** the three of you approve the exact commits (D51–D53). AI verification is not approval.

**Statuses:**
- `open`;
- `fixed` (commit);
- `verified` (round, by whose AI);
- `reopened`;
- `needs decision`;
- `decided` (decision ID);
- `backlog`.

## Issues

| ID | File:line | Problem | Class | Type | Owner | Status | Fixed by (commit) | Verified by (round, AI) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | interfaces §1, `params.yaml` | Which tokens measure demand (A1, D-M1); if `weighted`, the data must be rebuilt before any forecast | blocking | decision | Team | needs decision | — | — |
| R02 | `src/simulator.py` | If A1 = weighted, read `capacity_tps_weighted` instead of `capacity_tps_input` | blocking (if weighted) | fix | David | open | — | — |
| R03 | interfaces §3, §5, §6 | Steven's three file-format changes (D-IN5): component column, tune phase, weighted capacity | blocking | decision | Team | needs decision | — | — |
| R04 | interfaces v0.6 (all "v0.6, proposed" parts) | Third check of the v0.6 changes | blocking | fix | Reina | fixed | `097da3b` | — |
| R05 | interfaces §4, `stat.py` | Confirm statsforecast `AutoETS.forward()` / `AutoARIMA.forward()` update state without refitting (T33) | blocking | fix | Steven | open | — | — |
| R06 | interfaces §5 | Device for each version: statistical models and LightGBM on CPU, NN and Chronos-2 on GPU (T34, proposal) | blocking | decision | Team | needs decision | — | — |
| R07 | `src/simulator.py` `simulate()` | Refuse to write a row from a working tree with uncommitted changes (T35) | blocking | fix | David | open | — | — |
| R08 | `src/models/ml.py` | Fixed random seeds for LightGBM and NN, written in the docstring (T36) | blocking | fix | David | open | — | — |
| R09 | `stat.py`, `ml.py` | Implement `forecast(..., days=...)` so tune and test passes are timed separately (T32) | blocking | fix | Steven, David | open | — | — |
| R10 | `src/headroom.py`, interfaces §8 | Shortage rates carried into headroom; negative headroom defined (T37) | material | fix | Reina | fixed | `097da3b` | — |
| R11 | protocol, contract | References now cite interfaces v0.6 draft (T38) | minor | fix | Reina | fixed | `097da3b` | — |
| R12 | protocol "Outstanding choices", checklist page | All remaining H1 decisions: D-M2–D-M10, D-IN1–D-IN4, the minor items, D-AP1–D-AP6, D-P1–D-P7 | blocking | decision | Team | needs decision | — | — |

## Round log

| Round | Whose AI | Commit | Issues verified | Issues fixed | New issues | Tests | Time and tokens (measured or estimated) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Reina's (set-up) | this commit | — | R04, R10, R11 (before the meeting) | R01–R12 seeded | 40 / 40 pass | not measured |
