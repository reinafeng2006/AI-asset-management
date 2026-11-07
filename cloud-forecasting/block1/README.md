> **What this file is for:** the shared rules that all three Block 1 roles (M1, M2, M3) follow, so that each person's AI can work independently and the pieces fit together at the H1 meeting on 10 Nov. **New:** Block 1 instruction docs created 6 Nov 2026; each role gets one brief file in this folder.

# Block 1 (7–10 Nov) — shared rules

Each person gives their AI **this file plus their role file**:

| Role | File | Topic |
| --- | --- | --- |
| M1 | [M1-data-simulator.md](M1-data-simulator.md) | Data and simulator |
| M2 | [M2-parameters-measurement.md](M2-parameters-measurement.md) | External parameters and energy measurement |
| M3 | [M3-protocol-contract.md](M3-protocol-contract.md) | Interfaces, protocol and contract |

**Read first:** `AGENTS.md` (repo rules); `cloud-forecasting/schedule.md` (H1 = 10 Nov); `cloud-forecasting/proposal.md` (what we promised); `cloud-forecasting/workflow.md` (the model, step by step).

**Rules for everyone**

1. **Write only your own files** (listed in your role file). If you need a change in someone else's file, ask its owner.
2. **Work on your own branch** (`block1-m1`, `block1-m2`, `block1-m3`) and push often. Branches are merged at the H1 meeting.
3. **Do not edit `project/decisions.md` directly.** Write proposed decisions in your notes file under a heading "Proposed decisions". M3 collects them into `decisions.md` after the team approves them.
4. **Units everywhere:** tokens; 5-minute decisions; 1-minute shortage checks; days and times in UTC; energy in kWh.
5. **English** in all repo files. Every new reference file starts with a one-sentence "What this file is for" summary line.
6. **No fabrication.** Every external number needs a source you read in full; anything else is marked "estimate" or "unverified". Mark energy as "measured" or "estimated".
7. **Model runs:** only the two small checks listed below (M1's copy-yesterday run on fold 1, M2's Chronos-2 trial), and only after the team approves them at the 7 Nov kickoff. The full experiments start after H1.
8. **Done means** your role file's "Done when" is met and someone else has checked it at the H1 meeting.
