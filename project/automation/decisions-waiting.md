> **What this file is for:** the only list the people need to read between meetings, under the v0.2 rules (D53). It has level-3 decisions, each routed to the one person (or the team) who can answer for it, and level-2 notices: decisions an AI has taken that its owner may veto. Each comes in plain language with options, evidence and a recommendation. **New (12 Nov 2026, D57):** trimmed to open items only; settled items and leg notes removed (see the note at the end). Earlier on 12 Nov (D53), #8 became a level-2 notice open for Reina's veto.

# Decisions waiting for the people

The full H1 list, 41 items, is on the [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy). This file holds the ones the review rounds have raised so far, most urgent first.

**Decided on 12 Nov (D52):** all six items that were here (Phase A plan, demand measure, season length, ML design, file formats, device), and the Block 3 company setup (#7), the method choices and the inputs. The relay now writes them into the documents and code (register R37–R44).

**Still for the people:**

| # | Decision or action | Why | When |
| --- | --- | --- | --- |
| 1 | **Approvals (v0.2 rule, D53):** the protocol, interfaces and contract pass once a fresh verifier and `check_all.py` have passed them. People approve **decisions**, not the documents that write them down; D52 is approved. Interfaces v0.7 and contract v0.3 are verified (leg 4). The protocol passes once the relay fixes #9 | No people's action needed for the documents | — |
| 2 | **Go / no-go for Phase A** | Starts Block 2 | With the approvals |
| 3 | **David and Steven confirm D52 or object** | The choices were made by Reina at the meeting | Now |
| 4 | **David: did his copy-yesterday check show any test-day numbers?** (D-AP1) | Keeps the comparison clean | Now |
| 5 | **David and Steven: consent to the field log** (D-P5) | Records about their effort | Now |
| 6 | **Steven writes `stat.py`**, starting with copy-yesterday (R43) | Phase A needs copy-yesterday | copy-yesterday written 12 Nov, awaiting a non-author check; ETS/ARIMA later |
| 7 | ~~A person runs the Colab T4 check (R22) and the Chronos-2 trial (D50)~~ **Done by Reina, 12 Nov:** both passed; see `data/README.md` and `results/trials/` | The relay can't reach Colab | Before Phase A |
| 8 | **Level-2 notice to Reina (veto by 2026-11-14T08:09Z or the H2 meeting, whichever comes first): the AI decided that Alibaba demand uses the weighted form,** rate × (w × mean input + mean output) per 6-hour window, as D52 chose weighted tokens for every trace. This supersedes minor item D-m14 ("rate × mean input tokens"), which was passed before weighted was chosen (R50) | It follows from a higher-level decision. ServeGen has output-token distributions (R36) | No action unless you veto |
| 11 | **For Reina (method), level 3: how option C (sharing) is counted** (R54). Which quantities are summed for 'chat + coding' (spare servers and idle kWh), and how forecaster energy counts when the separate fleets run two forecasters and the pool runs one? | It changes option C's net saving, now the headline (D56) | Before Block 3 (sharing runs). AI recommendation: sum spare server-hours and idle kWh over the two separate fleets; charge the separate arm two forecasters' energy and the pool one, so the net saving includes this real difference |
| 12 | ~~Team: close board task T12~~ **Closed by Reina for the team (D58):** the multi-agent proposal is superseded by the relay (D51, D53, D55) and archived to `archive/cloud-block1/multi-agent-workflow.md` | — | — |
| 13 | **Team, level 3: the result-viewing rule (D-AP6, protocol §5 :107).** H1 proposed: 'results may be read as they arrive after H1, but no method, margin, criterion or stop rule changes because of them'. D52 left it undecided. The protocol now carries a phase-tied version, marked proposed: no test-day results of a phase before that phase's go decision (Phase A: go/no-go; Phase B: its own decision), then read as they arrive, with the same no-change rule | It decides when anyone may first see test-day numbers, which protects the comparison. The two versions differ only in timing; the phase-tied one is slightly stricter | With the Phase A go/no-go. AI recommendation: the phase-tied version, because it ties viewing to the same decision that starts each phase |
| 14 | ~~R62's last sentence~~ **Reina: apply (D61).** The next relay leg changes contract.yaml:8-9 and a fresh verifier checks it | — | — |
| 15 | ~~Confirm the weighted-token rounding (R70)~~ **Confirmed by Reina (D60):** round half-even per service-minute, then sum, as in `data/README.md` | — | — |
| 16 | **For Steven, level 3: which energy figure decides the winner (R72).** The protocol's winner rule (:102) uses gross energy at efficiency scale 1 and labels it 'decided, D56', but D56 doesn't say so; it traces back to Steven's own proposal P-M2-2 (gross main, net of idle a check), never confirmed. Gross includes the GPU's idle floor, so it is conservative against GPU forecasters (NN, Chronos-2) | Can flip a GPU model's win/loss | Before reading results. Options: (a) gross at scale 1 decides, net and the efficiency scales are checks; (b) a win only if gross and net agree; (c) net decides. AI recommendation: (a), as P-M2-2 proposed: it is the case where a GPU is kept on just to forecast, and net is still reported |
| 17 | ~~Primary outcome (R71)~~ **Reina: (a) net energy saving is primary (D61)**; spare server-hours reported third. The relay updates protocol :9 and :95 | — | — |
| 18 | ~~Pending or estimated energy in the winner rule (R73)~~ **Reina: (a) rule 5's labels (D61):** pending energy = no winner claim; estimated = claim labelled 'estimated'. The headroom rule (rule 5) stays as it is; rules 3 and 5 now share the same structure | — | — |

**Settled and removed on 12 Nov (D57):** #7 (Block 3 company setup, decided in D52), #9 and #10 (level 1, settled by the AI, D53), and the notes from relay legs 1, 2 and 4. They are in D52/D53, in `project/automation/state.md` and in git (commit `2e87b70`). Item numbers are not reused.

All other H1 items (the method choices D-M2–D-M10, inputs, minor items, approvals) remain on the [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy) (R12).

**Fixes that moved numbers:** none yet. No results exist yet, so no fix has moved a number.

**Notice to David from relay leg 5 (12 Nov, no action needed unless you object):** in `simulator.py`, `tune_margin` now takes `capacity_scale` (R45); `runs.csv` has a new column `fractional_spare_server_hours` = Σ max(0, servers_on − actual ÷ (capacity × scale × 300)) × 5/60, the fractional check D52 asked for, name chosen by the fixer (R46); `code_commit` also refuses assume-unchanged and skip-worktree files (R31). All verified by a fresh agent; 74 tests run. No numbers moved (no results exist).
