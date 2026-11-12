> **What this file is for:** the relay hand-off notes of legs 1–4 and the process update of 08:10 UTC (12 Nov 2026), kept verbatim because they explain what each leg did, what it cost and why it stopped. **New (12 Nov 2026):** moved from `project/automation/state.md` in the repo restructure (D57); the leg log with measured tokens stays live there.

# Relay hand-off notes, legs 1–4 (archived)

Live state: [project/automation/state.md](../project/automation/state.md).

**Leg 1 (Reina's AI, ended 2026-11-12T01:14:24Z):** 325,260 sub-agent tokens used (measured) of 400k. Coordinator tokens not measured.
1. **Done:** R13, R18, R24 and R25 fixed and verified. David's round-2 code verified (R02, R07, R08; ML parts of R09, R20; Linux part of R22). New `auto` issues R27–R32 logged (all David's files; R27 is material).
2. **Half done:** nothing. Open `auto` work for the next leg: R27 first (material), then R16, R17, R26, R29–R32. R28 waits for the device decision (R06).
3. **Start the next leg with:** batch R27 + R29 + R30 (runner and ml.py). The test sandbox needs LightGBM and torch installed, or 8 tests are skipped. Blocked on people: R01, R03, R06, R12, R19, R21, R23; `stat.py` (Steven) waits for R21; the Colab T4 check (R22) needs a person.

**Leg 2 (Steven's AI, ended 2026-11-12T01:27:22Z):** 244,859 sub-agent tokens used (measured) of 400k; coordinator ~60,000 (estimated). Stopped after 1 batch: the ~155k left would not cover another fixer + verifier pair (~200k+).
1. **Done:** R26, R27 (material: a missing energy tool now stops the run unless `--allow-missing-energy`), R29, R30, R32 fixed and verified by a fresh agent; 69/69 tests pass. New `auto` issues R33 (CUBLAS env var set at import of ml.py; set once in runner.py before `import torch`) and R34 (`--allow-cpu-for-gpu-versions` now also needs `--allow-missing-energy`; partial files remain on failure), both David's files.
2. **Half done:** nothing. Open `auto`: R16, R17 (headroom.py, Reina), R31, R33, R34 (David). R28 waits for R06.
3. **Start the next leg with:** batch R16 + R17 (headroom.py), then R31 + R33 + R34. Install LightGBM and torch in the sandbox first. Blocked on people: R01, R03, R06, R12, R19, R21, R23; person actions: Colab T4 check (R22), `stat.py` (Steven; `naive_yday` does not depend on R21).

**Leg 3 (Reina's AI, ended 2026-11-12T02:50:18Z):** 407,705 sub-agent tokens used (measured), **over the 400k budget**. Resuming the fixer for the repair cost 144,863, much more than expected for a short follow-up. Lesson: a resumed agent re-reads its whole context, so for a repair a fresh, narrow fixer is probably cheaper.
1. **Done:** D52 written into interfaces v0.7, protocol v0.3, definitions.md and contract v0.3 (R38, R39, R42). The first verifier reopened all three with 13 corrections, and the fixer applied them. **Not yet re-verified.**
2. **Half done:** R48 (the citation repair in definitions.md went to the wrong items) and R49 (the signature comment). New code issues for David: R45 (`tune_margin` capacity_scale), R46 (fractional waste column), R47 (stale comment). New people's decision R50 (Alibaba conversion).
3. **Start the next leg with:** a fresh verifier re-checking R38, R39 and R42 against D52 and the 13 corrections, with R48 and R49 fixed first in the same batch. Then the code batch R37 (rebuild data for weighted tokens), R40 (99% point forecast from the twin's file), R41 (device rule, closes R28), R45–R47. The board page is current (republished by Reina's AI).

**Leg 4 (Steven's AI, ended 2026-11-12T03:10:54Z):** 225,606 sub-agent tokens used (measured) of 400k; coordinator ~30,000 (estimated). Stopped after 1 batch: the ~174k left would not cover a code fixer + verifier pair (~220k+). Note: even a tiny two-line doc fix cost a fresh fixer ~100k, mostly start-up context.
1. **Done:** R48, R49 fixed and verified; the leg-3 D52 write-up re-checked by a fresh verifier: R38 (interfaces v0.7) and R42 (contract v0.3) verified. R39 (protocol) reopened a second time: protocol.md:104 reads headroom with the median across folds, D52 says total; now a people's decision (decisions-waiting #9). New: R51 (auto, stale "proposed" wording in protocol and contract), R52 (decision, "all 13 minor items" vs 14, linked to R50).
2. **Half done:** nothing.
3. **Start the next leg with:** the code batch for `src/simulator.py`: R45 (capacity_scale), R46 (fractional waste column), R47 (stale comment), R31 (skip-worktree); then runner/ml: R40, R41 (closes R28), R33, R34; then R37 (rebuild data, weighted); R16, R17 (headroom.py); R51 (wording, after #9 is decided if it touches protocol:104). LightGBM and torch must be installed in the sandbox.

**Process update (Reina's AI, 2026-11-12T08:10:05Z, not a fixing leg; no sub-agents, 0 sub-agent tokens):** relay v0.2 adopted (D53). The README has the levels, routing, gates and analyst role. New files: `decision-ledger.csv` (D52 backfilled), `goals.md`, `workflow-proposals.md` (P01 applied). Items #9, #10 and #8 re-classed (R39 level 1, R52 closed, R50 level 2 with a veto window).
1. **Start the next leg with:** R39 (protocol.md:104: headroom uses the total rule, as D52 says) together with R51 (stale wording), then a fresh verifier. Then the code batch from leg 4's note: R45, R46, R47, R31 (simulator); R40, R41, R33, R34 (runner/ml); R37 (rebuild data, weighted); R16, R17 (headroom.py).
2. **Level 2, carry out after the veto window:** R50, the Alibaba conversion in protocol.md:162 and the extension text. Veto window until 48 h after this note or the H2 meeting, whichever comes first.
3. **Workflow analyst:** first review at H2 (14 Nov), or earlier if the ledger gets 10 new rows.
