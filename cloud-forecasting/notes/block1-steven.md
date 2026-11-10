> **What this file is for:** Steven's (M2) Block 1 status, findings and proposed decisions for the H1 meeting on 10 Nov. **New (10 Nov):** Colab check done: GPU energy is measured, CPU/RAM only estimated, and a warm GPU idles 3× higher than a cold one. **Earlier (9 Nov):** `params.yaml` has no placeholders (capacity and w from NVIDIA TensorRT-LLM benchmarks on 8×H100, the same hardware as idle power). One finding affects the design: at that capacity the Azure traces need only about **4–13 servers**, so whole-server rounding will dominate the results.

# Block 1 — Steven (M2) notes

Done 9 Nov, late against the 8–9 Nov hand-off dates. Everything is on branch `block1-steven`.

## Status

| Deliverable | Status | File |
| --- | --- | --- |
| `params.yaml` (capacity, w, idle power, lead time, PUE, efficiency scaling) | ✅ No placeholders; matches the key names and statuses in Reina's interfaces.md §3 (draft v0.3) | [../params.yaml](../params.yaml) |
| `notes/energy-accounting.md` | ✅ Draft for H1 | [energy-accounting.md](energy-accounting.md) |
| Colab measurement check (item 11) | ✅ Run 10 Nov 05:22 UTC on a Tesla T4: GPU measured (idle 11 W, load 66 W); CPU and RAM estimated (no RAPL) | [colab_energy_check.py](colab_energy_check.py), [log](../results/energy/colab_check_20261110T052205Z.csv) |
| B3 (PUE) and C3 (efficiency scaling) evidence for Reina | ✅ Below and in `params.yaml` | — |
| Checklist items 8–12 | ✅ All outcomes filled | [../data-review-checklist.md](../data-review-checklist.md) |

**Not independent:** every source here was read by Steven's Claude session through a web reader (or, for ML.ENERGY, by reading its data files). A teammate should open the two key sources, the TensorRT-LLM table and Latif Table 1, before H1.

## Findings

**1. Capacity and w (items 8, 9).**
- NVIDIA's TensorRT-LLM benchmarks give output throughput for Llama 3.1 70B FP8 on 8×H100 at 11 input/output length pairs, at max throughput with no latency target.
- Fitting time per request = a·input + b·output gives **a = 33.9 µs per input token** and **b = 72.4 µs per output token** per node. So **w = a/b ≈ 0.47**: at high batching an input token costs about half an output token. Range 0.44–0.83 depending on whether very long prompts are included.
- To respect a latency target, ML.ENERGY's measured data (Llama 3.1 70B, 4×H100) shows that keeping p99 inter-token latency under MLPerf's 200 ms leaves **about 65%** of max throughput.
- Main capacity: **9,000 output-equivalent tokens/s per node**, where demand = 0.47 × input + output. Range 4,500–18,000, the planned ½× and 2× variation.
- Cross-check: ML.ENERGY alone gives about 8,900 per 8 GPUs at that latency.

**2. The fleet is small (affects B1 and the fleet-size variation).**

At 9,000 tokens/s per node, the Azure traces need:

| Series | Mean servers | Peak servers |
| --- | --- | --- |
| Chat | 4.4 | 7.5 |
| Coding | 3.7 | 12.7 |

With so few servers, rounding to whole servers (⌈…⌉) decides much of the spare capacity, and a one-server margin is 10–25% of the fleet. That's realistic for a small deployment, but it makes the options hard to tell apart. Options for the team:
- **(a)** scale the request trace up (the planned fleet-size variation, but used as the main case, e.g. ×10);
- **(b)** count spare capacity proportionally (B1);
- **(c)** use a bigger model. Azure's real models are GPT-4-class, slower per node, so it would need more nodes.

My suggestion: (a) or (b) as the main analysis, with the small-fleet result kept as a finding.

**3. Idle power (item 10).** Latif's 1.86 kW is the median for an idle 8×H100 node **measured at the rack PDU** (Section 4.3), so it's whole-node, not GPU-only. That's the only measurement found. Microsoft's Oviedo et al. assume **2.7 kW** for an idle 8×H100 inference node (a modelling assumption). Main 1.86 kW, range 1.86–2.7 kW. No measurement of an idle *inference* server with a model loaded was found.

**4. B3 (PUE).** Hyperscaler PUE is about **1.05–1.40** (Oviedo et al., citing Microsoft and Google reports). Recommendation: report IT energy without PUE. Both headroom terms would be multiplied by it, so the ratio doesn't change if both run in comparable data centres; mention the range as a boundary.

**5. C3 (efficiency scaling).** Oviedo et al. model efficiency gains as multipliers on **throughput or energy per query, not on idle node power**. Recommendation: "AI 2× / 10× more efficient" rescales **forecaster energy only**. Serving-side efficiency is already covered by the capacity ½× / 2× variation, and idle power stays fixed.

**6. ML.ENERGY (item 12).** Public data (github.com/ml-energy/leaderboard) for Llama 3.1/3.3 70B on 4×H100 and 2×B200: output throughput, average power, energy per token and inter-token latency at batch sizes 8–1024, measured with Zeus (GPU energy). It reports output throughput only, no separate prefill throughput, so it can't give w on its own.

## Proposed decisions (for Reina to collect if approved)

- **P-M2-1:** add a `component` column (gpu / cpu / ram) to the energy-log interface, so measured GPU numbers are never mixed with estimated CPU/RAM numbers.
- **P-M2-2:** main headroom uses **gross** forecaster energy (including GPU idle floor), with net-of-idle as a check.
- **P-M2-3:** demand in output-equivalent tokens (`0.47 × input + output`) as the main A1 measure, with input-only and output-only as checks. It follows directly from the capacity source.
- **P-M2-4:** C3: efficiency scaling applies to forecaster energy only; idle power is fixed.
- **P-M2-5:** B3: no PUE in the main analysis; 1.05–1.40 stated as a boundary.
- **P-M2-6:** decide how to handle the small fleet (finding 2) at H1.
- **P-M2-7:** interfaces §3 says `weighted` demand uses `capacity_tps_input`, but `w × input + output` is in output-equivalent units, so it needs an output-equivalent capacity. `params.yaml` adds `capacity_tps_weighted` (9,000); the simulator should read it when `demand_measure: weighted`.
- **P-M2-8:** energy logs: keep Reina's §5 columns (`repeat`, `tool`, `timestamp_utc` are already there) and add `component`, per P-M2-1. Her §5 counts tune-day forecasts in `forecast`; my rules log them but keep them out of the main headroom. Settle at H1 (B4).

## Still to do

- A teammate opens the TensorRT-LLM table and Latif Table 1 to confirm them.
