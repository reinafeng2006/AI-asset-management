> **What this file is for:** start-up instructions for Block 1 role M2 (Steven: external parameters and energy-accounting rules), to give to your AI along with block1/README.md. **Goal:** by 10 Nov, every external number has a source and a range, and there are written rules for how energy is counted and labelled.

# M2 (Steven) — Parameters and energy-accounting rules

**You own:**
- `cloud-forecasting/params.yaml`;
- `notes/energy-accounting.md`;
- `notes/block1-steven.md`;
- the outcome cells of checklist items 8–12 in `data-review-checklist.md`.

**You don't run** the Chronos-2 trial (Reina) or maintain `requirements.txt` (David). No heavy environment setup is needed; reading and light Python at most.

## You need

| What | From | When |
| --- | --- | --- |
| `interfaces.md` (format of energy logs) | Reina | 7 Nov |

## Others need from you

| What | Who | When |
| --- | --- | --- |
| `notes/energy-accounting.md` | Reina (Chronos-2 trial), David | **8 Nov** |
| `params.yaml` | David (simulator), Reina (protocol, contract) | **9 Nov** |
| Evidence for B3 (PUE) and C3 (efficiency scaling) | Reina | 9 Nov |

## Tasks, in order

1. **Colab measurement check** (machine decided: Colab GPU, D49). On a Colab GPU runtime, confirm what is *measured* and what only *estimated*:
   - NVML (`nvidia-smi`) should give real GPU power;
   - CodeCarbon's CPU and RAM figures are estimates.

   Also record which GPU types Colab assigns. If the type changes between sessions, energy runs must note it, and comparisons use runs on the same type.
2. **`notes/energy-accounting.md`** (by 8 Nov). Say which energy counts:
   - training per fold and forecasting per test day: yes;
   - hyperparameter search: no, because hyperparameters are fixed;
   - Chronos-2 pre-training: no, stated as a boundary.

   Also say how to label each energy log as measured or estimated, how to repeat runs (e.g. 3 repeats, report the median), and the Colab steps (runtime type, how to log the GPU type, how to save logs before a session times out).
3. **Capacity (item 8).** Find tokens per second per server, separately for input and output, for a named model on an 8×H100 server (the same hardware as idle power), at a stated latency target. Sources to try:
   - the ML.ENERGY paper or its data;
   - DynamoLLM figures;
   - SageServe simulator configs;
   - vLLM benchmarks.

   Read each in full and record the model, batch size and latency target.
4. **w (item 9)** = decode throughput ÷ prefill throughput, from the same source if possible.
5. **Idle power (item 10).** Confirm that Latif's 1.86 kW (Table 1) is whole-node; look for an idle *inference* server measurement; give a main value and a range.
6. **B3 and C3 evidence** for Reina:
   - B3: typical PUE values and whether to include them;
   - C3: whether "AI gets more efficient" should also lower idle power.
7. **`params.yaml`.** For each parameter give `value, unit, source (citation + table/section), range, status (verified/estimate)`.

## Done when

David's simulator reads `params.yaml` with no placeholders, and Reina's Chronos-2 trial logs energy by your rules.
