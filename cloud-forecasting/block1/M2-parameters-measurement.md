> **What this file is for:** the start-up instructions for the Block 1 role M2 (external parameters and energy measurement), to hand to your AI along with block1/README.md. **Goal:** by 10 Nov, every external number has a source, we know how energy will be measured on our machine, and Chronos-2's real run time is known.

# M2 — Parameters and measurement

**You own:** `cloud-forecasting/params.yaml`, `requirements.txt`, `cloud-forecasting/notes/energy-measurement.md`, `cloud-forecasting/notes/block1-m2.md`, and the outcome cells of checklist items 8–12 in `data-review-checklist.md`.
**You do not touch:** the simulator or data (M1), definitions or protocol (M3).
**Also read:** `data-review-checklist.md` (items 8–12), `forecasting-tools.md`, `industry-practice.md`.

## Tasks, in order

1. **Machine.**
   - List the options: our laptops, a university GPU, or Colab.
   - For each, record what it can *measure* versus *estimate*: CodeCarbon estimates CPU energy from the chip's rated power when no power sensor exists; NVML gives GPU power readings on NVIDIA GPUs.
   - Get the team to pick one at kickoff.
2. **Capacity (item 8).** Find tokens per second per server, input and output separately, for a named model on an 8×H100 server, the same hardware as the idle power, at a stated latency target. Sources to try:
   - the ML.ENERGY paper or its data;
   - DynamoLLM figures;
   - SageServe simulator configs (profiled TPS);
   - vLLM benchmarks.

   Read each in full and record value, model, batch size and latency target.
3. **w (item 9)** = decode throughput ÷ prefill throughput, from the same source if possible.
4. **Idle power (item 10).** Confirm whether 1.86 kW (Latif, Table 1) is the whole node, and look for any measurement of an idle *inference* server. Give a main value and a range.
5. **Energy method (item 11).** Run CodeCarbon (and NVML if available) on a dummy workload. Write step-by-step instructions that M1–M3 will all use in Block 2.
6. **Chronos-2 trial** (after kickoff approval). On one chat fold at 5-min resolution, measure run time, memory and energy. Estimate the time for the full Block 2 runs. If they would not finish by 18 Nov when started on 14 Nov, flag it.
7. **Pin versions:** `requirements.txt` with exact versions, and the Chronos-2 Hugging Face revision hash.

## Deliverables (by 10 Nov)

- **`params.yaml`:** each parameter gets `value, unit, source (citation + table/section), range, status (verified/estimate)`.
- **Checklist items 8–12** filled in.
- **`notes/energy-measurement.md`:** step-by-step measurement instructions.
- **Chronos-2 run-time estimate:** in `notes/block1-m2.md`.
- **`requirements.txt`:** exact versions.

## Done when

M1's simulator reads `params.yaml` without placeholders, and the team agrees whether H2 (start long jobs by 14 Nov) is realistic.
