# Bigger AI or Smarter Use of AI? Cutting Idle-Server Energy in Cloud AI Serving

**THE CHILI:** Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)\
CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

## 1 Project idea

AI services run on GPU servers that take minutes to start, so providers forecast demand and switch servers on in advance, plus a safety margin. Spare servers still draw power (about 1.86 kW for an idle 8×H100 node [1]); too few servers mean slow answers or errors. We compare three ways to waste less:

- **Bigger forecasting model**: more accurate, but it uses electricity itself.
- **Smarter goal for the same model**: aim for "enough servers 99% of the time" instead of the exact number, so the margin moves with demand at almost no extra cost.
- **Sharing servers between services**: one pool for two services; no forecasting needed.

**Research questions**, all at comparable reliability: **RQ1** Which option saves the most idle electricity, and do the options add up or overlap? **RQ2** How much electricity can a bigger forecaster use before it stops paying for itself, now and as AI becomes more efficient? **RQ3** (extension) Does the answer change with demand structure, which differs between services and companies?

**Background and related work.** Reserved idle machines are about 10% of a median Gemini prompt's energy, which fell 33-fold in a year [2]; fixed provisioning for peak load leaves resources heavily underused [3]; ML hardware gains about 40% energy efficiency a year [4]. Forecast-aware autoscaling cuts GPU-hours by 20–24% versus reactive scaling [5] but counts neither energy nor the forecaster's own use; none we found compares all three.

**Why we think it is possible.** Request records from two Azure AI services are public and already checked. Only three settings are external (idle power, tokens per server, lead time); all are sourced, two varied.

## 2 Project plan

### 2.1 What data we will need, and 2.2 how we will get it

| Data | How we will get it |
| ---------- | ---------------------------------------- |
| Demand | **Azure LLM Inference Trace 2024** (Microsoft, free [3]), already checked: 44.1 M requests with input and output tokens; chat 12–18 May, coding 10–16 May 2024 |
| Idle server power | 1.86 kW for an idle 8×H100 node, measured in a training study [1] |
| Server capacity | Benchmarks (ML.ENERGY [6]; DynamoLLM [3]) in tokens/s, same hardware as idle power, value to confirm; we also try ½× and 2× |
| Other demand | **Alibaba ServeGen** [7]: 14 days of 10-minute rates; **BurstGPT** [8]: a small, bursty service |
| Large forecaster | Chronos-2 [9]: free, pre-trained, outputs a 99% quantile |
| Model energy | Measured (CodeCarbon, GPU power) where our hardware allows, otherwise estimated |

### 2.3 What analysis we will do

1. **Simulate the provider.**
   - *Decision:* every 5 minutes, made 10 minutes ahead as redeploying a model takes about that long [5] (also 5 and 15): servers on = ⌈(forecast tokens + margin) ÷ (tokens/s × 300 s)⌉. The margin is added to demand, in tokens.
   - *Shortage:* servers stay fixed for the interval; a minute is short if its demand exceeds 60 s × the capacity of the servers on.
   - *Waste:* spare servers = servers on − ⌈actual demand ÷ capacity⌉. Spare server-hours × idle power is saved electricity only if spare servers are switched off (assumed); if lent out, they are freed capacity.
   - *Fair comparison:* rolling split (train days 1…k, tune day k+1, test day k+2). Margins are tuned toward 1% short minutes on the tuning day; we report the rate reached on test days and compare at comparable reliability. Shared vs separate servers: same test days (15–16 May), earlier data only.
2. **The options.** *Bigger models:* copy yesterday (baseline), exponential smoothing, ARIMA (industry reference [5]), gradient boosting, a small neural network, Chronos-2; each predicts the exact number plus a fixed margin. *Smarter goal:* gradient boosting and the neural network retrained for "enough 99% of the time", and Chronos-2's 99% output. *No-AI control:* copy yesterday with an hour-of-day margin. *Sharing:* both services in one pool. 3 series (chat, coding, both) × 10 versions = **30 core configurations**; test days, lead times and fleet sampling multiply runs.
3. **Is the bigger model worth it?** **Headroom** = extra idle electricity saved ÷ extra forecasting electricity, both relative to the baseline and per test day (one daily retraining plus that day's forecasts), under the switch-off assumption. Above 1, the upgrade pays for itself. Shown for 1–1,000 servers and AI 2×/10× more efficient.
4. **Extension: demand structure.** Describe each series by burstiness, scale, daily regularity and input/output mix; rerun the pipeline on sampled-down Azure, BurstGPT and Alibaba.

### 2.4 Where we need new ideas or creativity

- **One scale for different kinds of change.** Organisational (sharing) and AI changes in one unit: idle electricity at comparable reliability, net of the forecaster's own energy.
- **A "how much AI is worth it" number.** Headroom turns "is a bigger model worth it?" into one figure that moves as AI gets more efficient.
- **From findings to a forecast-management method.** Depending on what we find, we will turn the results into either a lightweight *supervisor model* that picks the forecaster and margin for current demand conditions, or *step-by-step guidance for operations managers*, e.g. "check how regular your demand is; if it is regular, try a moving margin before a bigger model".

### 2.5 How we will know we have succeeded, and what benefit we expect

**Success**, at comparable reliability: (1) idle electricity for every model, both goals and the control; (2) headroom by fleet size and efficiency; (3) the saving from sharing and its overlap with bigger models; (4) as an extension, the winner by demand structure. "A simple rule is enough" also counts.
**Value.** For *AI providers*: what to try first, and when a bigger forecaster pays for its own electricity. For *sustainability accounting*: the forecaster's own energy is counted, which autoscaling studies omit. For *managers*: the method in 2.4.

### 2.6 How we will execute it

- **Stage 1** (minimum deliverable): both goals and the control across the model ladder on chat. **Stage 2:** Chronos-2 and headroom. **Stage 3:** sharing and all 30 core configurations. **Extensions:** other demand structures (Alibaba first), then the management method.
- **Stop rule:** stage 3 only if stage 2 is done by 18 Nov; extensions only if stage 3 is done by 23 Nov; anything unfinished on 30 Nov is dropped and reported. **Backups:** drop the neural network if data are too few; Chronos-Bolt if Chronos-2 fails.
- **Milestones:** 10 Nov ladder running · 13 Nov stage 1 · 18 Nov stage 2 (**19 Nov check-in**) · 23 Nov stage 3 · 24–30 Nov buffer, results frozen · 3 Dec presentation · 7 Dec draft · 10 Dec final report.

### 2.7 What the result will look like

**Fig. 1:** electricity saved per option, net of the model's own use. **Fig. 2:** is the most accurate model the least wasteful? **Fig. 3:** headroom by fleet size and efficiency. **Fig. 4:** gain with shared servers. **Fig. 5:** winner by demand structure. **Table 1:** per run, error, idle and model electricity, short minutes, headroom. Conclusions hold for traffic like that tested.

::: {custom-style="References"}
**References.** [1] Latif et al., arXiv:2412.08602. [2] Elsworth et al., arXiv:2508.15734. [3] Stojkovic et al., DynamoLLM, HPCA 2025. [4] Epoch AI, data insight, 2024. [5] Jaiswal et al., SageServe, POMACS 2025. [6] Chung et al., ML.ENERGY, NeurIPS 2025. [7] Xiang et al., arXiv:2505.09999. [8] Wang et al., arXiv:2401.17644. [9] Ansari et al., arXiv:2510.15821.
:::
