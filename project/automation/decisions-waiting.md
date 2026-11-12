> **What this file is for:** the only list the people need to read between meetings: every open choice that can change a result (how models are built, parameter values and sources, how data is obtained, how results are measured, scope and budget), plus any AI fix that moved numbers. Each has plain-language options, evidence and a recommendation. **New (12 Nov 2026):** seeded from the review register and Steven's round 1; the relay keeps it current.

# Decisions waiting for the people

The full H1 list, 41 items, is on the [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy). This file holds the ones the review rounds have raised so far, most urgent first.

**Decided on 12 Nov (D52):** all six items that were here (Phase A plan, demand measure, season length, ML design, file formats, device), and the Block 3 company setup (#7), the method choices and the inputs. The relay now writes them into the documents and code (register R37–R44).

**Still for the people:**

| # | Decision or action | Why | When |
| --- | --- | --- | --- |
| 1 | **Approve the protocol (v1.0), the interfaces and the contract (Phase A only) on an exact commit** (D-AP3–D-AP6) | They become the frozen rules for every run | After the relay has written D52 into them: R38 and R42 now verified (leg 4); the protocol waits on #9 (R39) and a wording fix (R51) |
| 2 | **Go / no-go for Phase A** | Starts Block 2 | With the approvals |
| 3 | **David and Steven confirm D52 or object** | The choices were made by Reina at the meeting | Now |
| 4 | **David: did his copy-yesterday check show any test-day numbers?** (D-AP1) | Keeps the comparison clean | Now |
| 5 | **David and Steven: consent to the field log** (D-P5) | Records about their effort | Now |
| 6 | **Steven writes `stat.py`**, starting with copy-yesterday (R43) | Phase A needs copy-yesterday | Now |
| 7 | **A person runs `data/colab_env_check.py` on a Colab T4** (R22), and the Chronos-2 trial (D50) | The relay can't reach Colab | Before Phase A |
| 8 | **Alibaba demand under weighted tokens** (R50, Block 3): minor item D-m14 said "rate × mean input tokens", but weighted tokens (D52) would mean rate × (w × mean input + mean output). Which applies? | The two passed choices conflict; ServeGen has output tokens (R36), so the weighted form is possible | Before Block 3. AI recommendation: the weighted form, so all traces use the same measure |
| 9 | **How "headroom > 1" is read across folds** (R39, new from relay leg 4). protocol.md:104 says the **median** headroom across folds is above 1 and at least 3 of 4 folds; D52 and the protocol's own table (:157) give the winner rule as the **total** and at least 3 of 4 (2 of 2 for the shared pool). Which applies to headroom? | It decides how the RQ2 headline is read, and the two can disagree when one fold has a very large or very small ratio | Before approving the protocol (#1). Options: (a) total: Σ idle kWh saved ÷ Σ extra forecaster kWh > 1, plus at least 3 of 4 folds (2 of 2 for the pool), matching the winner rule; (b) median across folds, as :104 says now. AI recommendation: (a), because D52 says the same rule applies and a ratio of totals weights each fold by its actual energy; the median stays as a check. The relay will not choose |
| 10 | **D52 says "all 13 minor items pass", but there are 14** (R52; D-m14 is the Alibaba item, #8) | Only the Block 3 extension | Settle together with #8 |

### Block 3 (decided 12 Nov, D52)

| # | Decision | Why it matters for results | Options | AI recommendation | Register |
| --- | --- | --- | --- | --- | --- |
| 7 | **Hardware and software setup when comparing companies' traces** (Azure main, Alibaba ServeGen extension) | The extension asks whether the winner changes with the demand pattern. If each company's trace also got its own `w` and capacity, a changed ranking could come from the assumed hardware instead of the demand, and no company publishes its per-token costs | (a) The same `w`/capacity pair for every trace, plus the same sensitivity scenarios for all of them: low H100 TP2 (w 0.37), main H100 TP8 (w 0.47), high H200 TP4 (w 0.61), all from the NVIDIA table. (b) A guessed `w` per company. (c) A separate variation for split input/output machine pools (as in Microsoft's Splitwise research): a different system model, not a different `w` | (a): it isolates the demand effect, and the scenarios still test whether rankings survive different setups. (b) would be invented precision. Consider (c) only if time allows | R35 |

**Finding for decision 7 (Reina's AI, 12 Nov, needs an independent check):** ServeGen's `chunk-i-dataset.json` holds separate input-token and output-token length distributions per client and 6-hour window. Checked in `m-large/chunk-0-dataset.json` at the pinned commit `d70c8b2`. So weighted demand is possible for Alibaba: request rate × (w × mean input + mean output) per window; the means are enough, so the two distributions need not be joined (R36).

All other H1 items (the method choices D-M2–D-M10, inputs, minor items, approvals) remain on the [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy) (R12).

**Fixes that moved numbers (`notify`):** none yet. No results exist yet, so no fix has moved a number.

**Note from relay leg 1 (12 Nov):** David's ML forecasters and runner passed an independent check: no look-ahead, training-only fitting, separate timing of training and forecasting, results only from committed code. The check was not of the design itself, which is still decision 4. One finding needs care before the first run (R27, being fixed by the relay): if an energy-measuring tool is missing, the runner only warns, so energy could be silently understated. Decision 6 (device per version) also decides R28.

**Note from relay leg 2 (12 Nov, Steven's AI):** R27 is fixed and verified: a missing energy tool now stops the run instead of warning, unless someone passes `--allow-missing-energy` on purpose. Four smaller code fixes (R26, R29, R30, R32) were also verified. No numbers moved (no results exist). Nothing new for the people to decide.

**Note from relay leg 4 (12 Nov, Steven's AI):** a fresh agent re-checked the D52 write-up after leg 3's 13 corrections. The interfaces (R38) and the contract (R42) match D52 and are verified; two citation and comment fixes (R48, R49) are verified. The protocol (R39) was reopened a second time, so under the relay rules it is now the people's decision #9: one sentence reads headroom with a median where D52 says total. Nothing moved a number (no results exist).
