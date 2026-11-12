> **What this file is for:** the only list the people need to read between meetings, under the v0.2 rules (D53). It has level-3 decisions, each routed to the one person (or the team) who can answer for it, and level-2 notices: decisions an AI has taken that its owner may veto. Each comes in plain language with options, evidence and a recommendation. **New (12 Nov, D53):** items #8–#10 were consistency questions or followed from earlier choices, so the AI settles them; #8 is open for Reina's veto.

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
| 6 | **Steven writes `stat.py`**, starting with copy-yesterday (R43) | Phase A needs copy-yesterday | Now |
| 7 | **A person runs `data/colab_env_check.py` on a Colab T4** (R22), and the Chronos-2 trial (D50) | The relay can't reach Colab | Before Phase A |
| 8 | **Level-2 notice to Reina (veto by 2026-11-14T08:09Z or the H2 meeting, whichever comes first): the AI decided that Alibaba demand uses the weighted form,** rate × (w × mean input + mean output) per 6-hour window, as D52 chose weighted tokens for every trace. This supersedes minor item D-m14 ("rate × mean input tokens"), which was passed before weighted was chosen (R50) | It follows from a higher-level decision. ServeGen has output-token distributions (R36) | No action unless you veto |
| 9 | ~~How "headroom > 1" is read across folds~~ **Level 1, settled by the AI (D53):** D52 says "the same rule applies to headroom > 1" as to the winner rule, i.e. the total over folds plus at least 3 of 4 folds (2 of 2 for the pool). protocol.md:104's "median" is leftover text; the relay corrects it (R39) | Consistency with D52 | — |
| 10 | ~~13 or 14 minor items~~ **Level 1, settled by the AI (D53):** the list passed in D52 had 13 items, D-m1 to D-m14 without D-m6 (which became D-M10). It included D-m14, which #8 now supersedes (R52) | A counting mix-up in the record | — |
| 11 | **For Reina (method), level 3: how option C (sharing) is counted** (R54). Which quantities are summed for 'chat + coding' (spare servers and idle kWh), and how forecaster energy counts when the separate fleets run two forecasters and the pool runs one? | It changes option C's net saving, now the headline (D56) | Before Block 3 (sharing runs). AI recommendation: sum spare server-hours and idle kWh over the two separate fleets; charge the separate arm two forecasters' energy and the pool one, so the net saving includes this real difference |

### Block 3 (decided 12 Nov, D52)

| # | Decision | Why it matters for results | Options | AI recommendation | Register |
| --- | --- | --- | --- | --- | --- |
| 7 | **Hardware and software setup when comparing companies' traces** (Azure main, Alibaba ServeGen extension) | The extension asks whether the winner changes with the demand pattern. If each company's trace also got its own `w` and capacity, a changed ranking could come from the assumed hardware instead of the demand, and no company publishes its per-token costs | (a) The same `w`/capacity pair for every trace, plus the same sensitivity scenarios for all of them: low H100 TP2 (w 0.37), main H100 TP8 (w 0.47), high H200 TP4 (w 0.61), all from the NVIDIA table. (b) A guessed `w` per company. (c) A separate variation for split input/output machine pools (as in Microsoft's Splitwise research): a different system model, not a different `w` | (a): it isolates the demand effect, and the scenarios still test whether rankings survive different setups. (b) would be invented precision. Consider (c) only if time allows | R35 |

**Finding for decision 7 (Reina's AI, 12 Nov, needs an independent check):** ServeGen's `chunk-i-dataset.json` holds separate input-token and output-token length distributions per client and 6-hour window. Checked in `m-large/chunk-0-dataset.json` at the pinned commit `d70c8b2`. So weighted demand is possible for Alibaba: request rate × (w × mean input + mean output) per window; the means are enough, so the two distributions need not be joined (R36).

All other H1 items (the method choices D-M2–D-M10, inputs, minor items, approvals) remain on the [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy) (R12).

**Fixes that moved numbers:** none yet. No results exist yet, so no fix has moved a number.

**Note from relay leg 1 (12 Nov):** David's ML forecasters and runner passed an independent check: no look-ahead, training-only fitting, separate timing of training and forecasting, results only from committed code. The check was not of the design itself, which is still decision 4. One finding needs care before the first run (R27, being fixed by the relay): if an energy-measuring tool is missing, the runner only warns, so energy could be silently understated. Decision 6 (device per version) also decides R28.

**Note from relay leg 2 (12 Nov, Steven's AI):** R27 is fixed and verified: a missing energy tool now stops the run instead of warning, unless someone passes `--allow-missing-energy` on purpose. Four smaller code fixes (R26, R29, R30, R32) were also verified. No numbers moved (no results exist). Nothing new for the people to decide.

**Note from relay leg 4 (12 Nov, Steven's AI):** a fresh agent re-checked the D52 write-up after leg 3's 13 corrections. The interfaces (R38) and the contract (R42) match D52 and are verified; two citation and comment fixes (R48, R49) are verified. The protocol (R39) was reopened a second time, so under the relay rules it is now the people's decision #9: one sentence reads headroom with a median where D52 says total. Nothing moved a number (no results exist).
