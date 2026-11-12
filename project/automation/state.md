> **What this file is for:** the relay's shared state: who holds it now, the budget for each leg, and a log of every leg and batch with tokens used, so any team member's AI can take over exactly where the last one stopped. **New (12 Nov 2026):** created empty; the relay was adopted on 12 Nov (D51, board AI-27) and the first leg can start.

# Relay state

## Holder

| Holder | Since (UTC, from `date -u`) | Last update (UTC) | Branch |
| --- | --- | --- | --- |
| Reina's AI (cloud session, leg 3) | 2026-11-12T02:43:38Z | 2026-11-12T02:43:38Z | `h1-review` |

## Budget per leg (proposed defaults in force since 12 Nov, D51, until the people set others)

| Item | Value | Status |
| --- | --- | --- |
| Sub-agent tokens per leg | 400,000 (measured from tool results) | default |
| Batches per leg | at most 8 | default |
| Stale-relay takeover | after 2 hours without an update | default |

## Leg log

| Leg | Holder | Batch | Commit | Issues fixed | Verified | Reopened | Decide issues added | Tests | Sub-agent tokens (measured) | Coordinator tokens (estimated) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Reina's AI | 1 | see this commit | R13, R18, R24, R25 (interfaces §3–§5, §7; energy-accounting.md) | R13, R18, R24, R25 | — | — | 64 run: 56 pass, 8 skipped (no LightGBM/torch in this sandbox) | fixer 97,515 + verifier 97,211 = 194,726 | not measured |
| 1 | Reina's AI | 2 | see this commit | — (verification only) | R02, R07, R08; ML parts of R09 and R20; Linux part of R22 | — | — (6 new auto issues R27–R32) | 64 run: 56 pass, 8 skipped here; the verifier installed LightGBM 4.6.0 and torch 2.8.0 CPU outside the repo: 64/64 pass | verifier 130,534 | not measured |
| 2 | Steven's AI | 1 | see this commit | R26, R27, R29, R30, R32 (runner.py, ml.py, chronos.py; tests) | R26, R27, R29, R30, R32 | — | — (2 new auto issues R33, R34) | 69 run, 69 pass (LightGBM 4.6.0 and torch 2.8.0 installed in this sandbox, nothing skipped) | fixer 130,979 + verifier 113,880 = 244,859 | ~60,000 (estimated) |

## Hand-off note

**Leg 1 (Reina's AI, ended 2026-11-12T01:14:24Z):** 325,260 sub-agent tokens used (measured) of 400k. Coordinator tokens not measured.
1. **Done:** R13, R18, R24 and R25 fixed and verified. David's round-2 code verified (R02, R07, R08; ML parts of R09, R20; Linux part of R22). New `auto` issues R27–R32 logged (all David's files; R27 is material).
2. **Half done:** nothing. Open `auto` work for the next leg: R27 first (material), then R16, R17, R26, R29–R32. R28 waits for the device decision (R06).
3. **Start the next leg with:** batch R27 + R29 + R30 (runner and ml.py). The test sandbox needs LightGBM and torch installed, or 8 tests are skipped. Blocked on people: R01, R03, R06, R12, R19, R21, R23; `stat.py` (Steven) waits for R21; the Colab T4 check (R22) needs a person.

**Leg 2 (Steven's AI, ended 2026-11-12T01:27:22Z):** 244,859 sub-agent tokens used (measured) of 400k; coordinator ~60,000 (estimated). Stopped after 1 batch: the ~155k left would not cover another fixer + verifier pair (~200k+).
1. **Done:** R26, R27 (material: a missing energy tool now stops the run unless `--allow-missing-energy`), R29, R30, R32 fixed and verified by a fresh agent; 69/69 tests pass. New `auto` issues R33 (CUBLAS env var set at import of ml.py; set once in runner.py before `import torch`) and R34 (`--allow-cpu-for-gpu-versions` now also needs `--allow-missing-energy`; partial files remain on failure), both David's files.
2. **Half done:** nothing. Open `auto`: R16, R17 (headroom.py, Reina), R31, R33, R34 (David). R28 waits for R06.
3. **Start the next leg with:** batch R16 + R17 (headroom.py), then R31 + R33 + R34. Install LightGBM and torch in the sandbox first. Blocked on people: R01, R03, R06, R12, R19, R21, R23; person actions: Colab T4 check (R22), `stat.py` (Steven; `naive_yday` does not depend on R21).
