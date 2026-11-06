> **What this file is for:** the checklist teammates use to check and refine every number, dataset and claim the proposal relies on. For each item it says what kind of check is needed, how to do it, and what counts as passing. **New:** most items so far were checked only by Claude, which is not an independent review. The capacity per server (tokens/s) still has no source. Chronos-Bolt may not output a 99% quantile at all, which affects the "smarter goal" design.

# Data and claim review checklist

Prepared 6 Nov 2026 for proposal v0.6.1. Pick an item, put your name in **Owner**, record the result in **Outcome**, and link any source you read.

## Kinds of check

| Kind | Meaning |
| --- | --- |
| **Independent re-check** | Someone who did not produce the item repeats the check from the original source and compares results. Needed for anything checked only by Claude so far. |
| **Full-text read** | Read the paper or page itself, not an abstract, blog or summary, and note the exact table, section or quote. A claim seen only in a summary stays "unverified" even if we use it. |
| **Source search** | Find a citable source for a number that has none yet. Record hardware, model and conditions, not just the value. |
| **Data inspection** | Download the dataset and look at the fields, dates, counts and licence. |
| **Feasibility test** | Confirm that a tool or model does what the plan assumes, with a tiny run only. Anything larger needs approval first. |

Priority: **P1** = before submitting the proposal today · **P2** = before the Step 2 protocol · **P3** = only if the scope choice needs it.

## Checklist

| # | Item | Where it is used | Status now | Check needed | How, and what counts as passing | Priority | Owner | Outcome |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | **Chronos-Bolt quantile outputs** | §2.3 "Chronos-Bolt's 99% output" | **Not checked.** As far as we know, Chronos-Bolt predicts a fixed set of quantiles (about 0.1–0.9), which would not include 0.99 | Full-text read of the model card + feasibility test | Pass if Chronos-Bolt can output a 0.99 quantile. If not, the proposal must change, e.g. Chronos-Bolt + a tuned margin, or a different large model | **P1** | | |
| 2 | **Change-of-focus sentence** | Opening paragraph | Not compared with the 23 Oct submission | Compare with the submitted text | Pass if the 23 Oct submission named Albert Heijn as our focus | **P1** | | |
| 3 | **Bread "rough estimate"** | Opening paragraph | Claimed, source not located | Find it in `project/` history (e.g. `project/artifacts/inputs/accounting-inputs.md`) | Pass if an estimate exists showing forecasting energy is small next to the energy in wasted bread. If none is found, cut the reason or soften it to "we expected" | **P1** | | |
| 4 | **Related-work numbers** (Latif 1.86 kW; Google 10% idle share and 33×; DynamoLLM wording; Epoch 40%/yr) | §1, §2.1 | Full texts read by Claude (D27); **not independent** | Independent re-check | Pass if each number and its wording match the source; note table or section numbers in `project/decisions.md` D27 | **P1** | | |
| 5 | **SageServe**, if we cite it (20–24% fewer instance-hours, ~10 min redeploy, 10% buffer) | Proposed related-work sentence | Claude read about 80% of the full text; Appendix B not read | Independent full-text read | Pass if the numbers match and we describe correctly what it does *not* do (no energy, no forecaster cost) | **P1** | | |
| 6 | **BurstGPT** | §2.1 training data, backup in §2.6 | Seen in summaries only; duration reported as 121 *or* 213 days, record count 5.3 M *or* 10.3 M | Data inspection | Record the version, days, fields and licence. Judge whether its traffic resembles Azure chat. Feeds decision A6 | P1 if it stays in the proposal; else P2 | | |
| 7 | **Azure 2024 trace counts and dates** | §2.1 | Analysed by Claude (`checks/token_check.py`) | Independent re-check | Download the two CSVs from the dataset page and compare sha256. Rerun the script and confirm: 16,803,695 coding (10–16 May) and 27,303,999 conversation (12–18 May) requests | P1 | | |
| 8 | **Capacity: tokens per second one server can handle** | §2.1, §2.3 core formula | **No source yet.** ML.ENERGY page did not render; DynamoLLM gives no number in the text | Source search | Find input (prefill) and output (decode) throughput for a named model on 8×H100 (or 8×A100) at a stated latency target. Candidates: ML.ENERGY paper or data, DynamoLLM figures, SageServe simulator configs (profiled TPS), vLLM benchmarks. Pass = a value with hardware, model, batch size and latency target stated | P2 (proposal says "to be confirmed") | | |
| 9 | **w, the cost of an input token relative to an output token** | Sensitivity check (A1) | Not sourced | Source search, same source as item 8 if possible | w = decode throughput ÷ prefill throughput, measured on the same hardware and model | P2 | | |
| 10 | **Idle power applies to inference servers** | §1, §2.1 | 1.86 kW comes from a *training* node (Latif Table 1) | Full-text read + source search | Confirm whether the figure is whole-node or GPU-only, and find whether any inference-side idle measurement agrees. Pass = a stated range, with the reason for the main value | P2 | | |
| 11 | **Energy measurement on our own hardware** | §2.1 "Our measurement" | Not tested | Feasibility test | Confirm what CodeCarbon or nvidia-smi actually *measures* (rather than estimates) on the machine we will use. On a laptop without an NVIDIA GPU, CodeCarbon estimates from chip TDP, so label results "estimated" | P2 | | |
| 12 | **ML.ENERGY** | §2.1 | Not checked | Full-text read | Find what it reports and for which hardware; feeds item 8 | P2 | | |
| 13 | **Industry practice marked ⚠** (AWS, Google Autopilot, Alibaba AHPA, Chiron) | `industry-practice.md`, `kickoff-meeting.md` | Summaries, blogs and slides only | Full-text read | Needed only if any of these is cited in the proposal or report | P3 | | |
| 14 | **Mooncake trace** (Moonshot AI / Kimi) | Scope option (c), second demand trace | Seen through search results only; duration unknown | Data inspection | Duration, fields, licence; pass if it is long enough to train and test a forecaster | P3 | | |

## Rules for reviewers

- Record what you **read** (link, page, table) and what you **did** (commands, files). "Looks right" is not an outcome.
- Do not edit a number in the proposal yourself. Write the finding here, and the team updates the proposal and logs it in `project/decisions.md`.
- An item checked only by the person who produced it stays **not independently verified**.
- Downloads beyond the Azure traces, and any model run beyond a tiny feasibility test, need team approval first. The Step 2–3 contract is not yet redrafted (D25).
