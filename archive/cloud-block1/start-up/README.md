> **What this file is for:** the shared rules all three Block 1 roles follow, so that each person's AI can work independently and the pieces fit together at the H1 meeting on 10 Nov. **New (7 Nov update):** roles are assigned (M1 David, M2 Steven, M3 Reina), and every hand-off between people is listed with a date and a fallback, so nobody does wasted work or gets stuck without knowing why.

# Block 1 (7–10 Nov) — shared rules

Each person gives their AI **this file plus their role file**.

| Role | Person | File | Topic |
| --- | --- | --- | --- |
| M1 | **David** | [M1-data-simulator.md](M1-data-simulator.md) | Data, simulator, Python environment |
| M2 | **Steven** | [M2-parameters-measurement.md](M2-parameters-measurement.md) | External parameters and energy-accounting rules |
| M3 | **Reina** | [M3-protocol-contract.md](M3-protocol-contract.md) | Interfaces, protocol, contract, Chronos-2 trial |

**Machine (decided 7 Nov, D49):** all model runs whose energy we report run on **Google Colab with a GPU**, the same machine for every model so energy numbers are comparable. Write and debug code wherever you like, but do the energy-measured runs on Colab and record the GPU type Colab assigns (e.g. T4) in every energy log.

**Read first:**
- `AGENTS.md` (repo rules);
- `cloud-forecasting/schedule.md` (H1 = 10 Nov);
- `cloud-forecasting/proposal.md` (what we promised);
- `cloud-forecasting/workflow.md` (the model, step by step).

## Hand-offs between people

If something you need is late, use the fallback and keep going. Never wait silently. Post in the team chat what you are waiting for.

| What | From → To | Needed by | Fallback until it arrives |
| --- | --- | --- | --- |
| `interfaces.md` (column names, file names, `forecast()` signature) | Reina → David, Steven | **7 Nov evening** | Done (v0.2, 7 Nov). [interfaces.md](../../../cloud-forecasting/interfaces.md) supersedes the old "Interfaces" list in `schedule.md` |
| `data/processed/chat_5min.csv`, `folds.csv` | David → Reina (Chronos-2 trial) | 8 Nov | Use Steven's existing `data/summaries/conv_5min.csv` and the test days listed in M1's file |
| `requirements.txt` (pinned versions) | David → everyone | 8 Nov | Install what you need, write down the versions, and send them to David to add |
| `notes/energy-accounting.md` (what counts, measured vs estimated) | Steven → Reina (Chronos-2 trial), David | 8 Nov | Log raw seconds and kWh, mark them "estimated", and relabel later |
| `params.yaml` (capacity, w, idle power, with sources) | Steven → David (simulator), Reina (protocol, contract) | 9 Nov | Placeholder values marked `# PLACEHOLDER` |
| Evidence for B3 (PUE) and C3 (efficiency scaling) | Steven → Reina | 9 Nov | Reina writes the recommended default and marks it "pending evidence" |
| Chronos-2 run-time estimate | Reina → contract budget, H2 check | 9 Nov | Contract uses a stated guess, marked as such |
| Decision on A1 (which tokens) | Team via Reina → David | 9 Nov | David builds `demand_tokens` to be selectable, defaulting to input |
| `protocol.md` draft | Reina → David, Steven (review) | 9 Nov | — (review on 10 Nov morning at the latest) |

## Rules for everyone

1. **Write only your own files.** Ownership is in the "Code and file owners" section of `schedule.md`. To change someone else's file, ask its owner.
2. **Use your own branch** (`block1-david`, `block1-steven`, `block1-reina`) and push often. Branches are merged at the H1 meeting.
3. **Don't edit `project/decisions.md` directly.** Write proposed decisions under "Proposed decisions" in your notes file; Reina collects the ones the team approves.
4. **Units:** tokens; 5-minute decisions; 1-minute shortage checks; UTC; kWh.
5. **English in all repo files.** Every new reference file starts with a one-line "What this file is for" summary.
6. **No fabrication.** Every external number needs a source you read in full; anything else is marked "estimate" or "unverified".
7. **Model runs:** only two small checks are allowed, each after the team approves it at the 7 Nov kickoff: David's copy-yesterday run on fold 1 and Reina's Chronos-2 trial. The full experiments start after H1.
