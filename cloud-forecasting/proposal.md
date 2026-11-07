# Bigger AI or Smarter Use of AI? Cutting Idle-Server Energy in Cloud AI Serving

**Team THE CHILI:** Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)

CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

## 1. Project idea

AI services run on GPU servers that take minutes to start, so providers forecast demand and switch servers on in advance, plus a margin. Idle servers still draw power (about 1.86 kW for an idle 8×H100 node [1]); too few means slow answers or errors. Three ways to waste less: **a bigger forecasting model**, **a smarter goal for the same model** ("enough servers 99% of the time" instead of the exact number), and **sharing servers between services** (no forecasting at all). A bigger model learns more but uses electricity itself; a smarter goal moves the margin with demand at almost no extra cost. **We ask: at comparable reliability, which option saves the most idle electricity, do they add up or overlap, and how much electricity could a bigger forecasting model use before it stops paying for itself, now and as AI becomes more efficient? Does the answer change with demand structure?**

**Background and related work.** Reserved idle machines are about 10% of a median Gemini prompt's energy, which fell 33-fold in May 2024–May 2025 [2]; fixed provisioning for peak load leaves resources heavily underused [3]; ML hardware gains about 40% energy efficiency a year [4]. Forecast-aware autoscaling cuts GPU-hours 20–24% versus reactive scaling [5] but counts neither energy nor the forecaster's own use; none we found compares all three.

**Why we think it is possible.** Request records from two Azure AI services are public and checked. Only three settings are external (idle power, tokens per server, lead time), all sourced, two varied.

## 2. Project plan

### 2.1 What data we will need, and 2.2 how we will get it

| Data | How we will get it |
| ---------- | ---------------------------------------- |
| Demand | **Azure LLM Inference Trace 2024** (Microsoft, free [3]), checked: 44.1 M requests, input/output tokens; chat 12–18, coding 10–16 May 2024 |
| Idle server power | 1.86 kW, idle 8×H100 node, training study [1] |
| Capacity | Benchmarks (ML.ENERGY [6]; DynamoLLM [3]), tokens/s, same hardware as idle power, to confirm; also ½, 2× |
| Other demand | **Alibaba ServeGen** [7]: 14 days, 10-min rates; **BurstGPT** [8]: small, bursty |
| Large forecaster | Chronos-2 [9], free, pre-trained, has a 99% quantile |
| Model energy | Measured (CodeCarbon, GPU power) where hardware allows, else estimated |

### 2.3 What analysis we will do

1. **Simulate the provider.** Each 5-min interval, decided 10 min ahead as redeploying a model takes about that long [5] (also 5 and 15): servers on = ⌈(forecast tokens + margin) ÷ (benchmark tokens/s × 300 s)⌉; the margin is added to demand, in tokens. Servers stay fixed for the interval; a minute is *short* if its demand exceeds 60 s × capacity of the servers on. *Spare* means whole idle servers, i.e. servers on minus ⌈actual demand ÷ capacity⌉. Spare server-hours become saved electricity (× idle power) only if spare servers are switched off, which we assume; if lent out, they are freed capacity. Rolling split: train days 1…k, tune k+1, test k+2. Margins are tuned toward 1% short minutes on the tuning day; we report the rate reached on test days and compare electricity **at comparable reliability**. Sharing vs separate: same test days (15–16 May), prior data only.
2. **The options.** *Bigger models:* copy yesterday (starting point, separate servers per service), exponential smoothing, ARIMA (an industry reference [5]), gradient boosting, a small neural network and Chronos-2, each predicting the exact number with a fixed margin. *Smarter goal:* gradient boosting and the neural network retrained for "enough 99% of the time", and Chronos-2's 99% output. *No-AI control:* copy yesterday with an hour-of-day margin, separating a moving margin from the model. *Sharing:* both services in one pool. 3 demand series (chat, coding, both) × 10 versions = **30 core configurations**; test days, lead times and fleet sampling multiply runs (a check drops the first test day, which has 2 training days).
3. **Is the bigger model worth it?** **Headroom = extra idle electricity saved ÷ extra forecasting electricity**, both relative to the baseline (copy yesterday + fixed margin) and per test day: one daily retraining plus that day's forecasts, under the switch-off assumption. Above 1 the upgrade pays for itself. Shown for 1–1,000 servers (sampled requests) and 2×/10× more efficient AI.
4. **Extension: does the answer depend on demand structure?** Describe each series by burstiness, scale, daily regularity and input/output mix; rerun the same pipeline on sampled-down Azure, BurstGPT and Alibaba, redoing only training and tuning, fixing data-forced changes in advance.

**What a critic would say.** *"It depends on capacity."* That sets totals; we try ½ and 2×. *"A fixed margin may do as well."* Then that is our finding. *"Real systems react to misses."* We omit that layer and say so. *"Your computer isn't Microsoft's."* We report how far model energy must change to flip a conclusion.

### 2.4 Where we need new ideas or creativity

One electricity scale for organisational and AI changes, and a "how much AI is worth it" number.

### 2.5 How we will know we have succeeded, and what benefit we expect

At comparable reliability: (1) idle electricity per model, both goals and the control; (2) headroom by fleet size and efficiency; (3) sharing and its overlap with bigger models; (4) as an extension, the winner by demand structure. "A simple rule is enough" also counts. **Benefit:** what to try first; when bigger AI pays.

### 2.6 How we will execute it

**Stage 1** (minimum deliverable): both goals and the control across the ladder on chat. **Stage 2:** Chronos-2 and headroom. **Stage 3:** sharing and all 30 core configurations. **Extensions:** other demand structures (Alibaba first). Stop rule: stage 3 only if stage 2 is done by 18 Nov, extensions only if stage 3 is done by 23 Nov; anything unfinished on 30 Nov is dropped and reported. Backups: drop the neural network if data are too few; if Chronos-2 fails, use Chronos-Bolt (90% output + margin).

**Milestones:** 10 Nov data and ladder running on chat · 13 Nov stage 1 · 18 Nov stage 2 (shown at the **19 Nov check-in**) · 23 Nov stage 3, only if stage 2 is done · 24–30 Nov buffer, results frozen 30 Nov · 3 Dec presentation · 7 Dec full draft · 10 Dec final report (ACM template).

### 2.7 What the result will look like

**Fig. 1:** electricity saved per option, net of the model's own use. **Fig. 2:** is the most accurate model least wasteful? **Fig. 3:** headroom by fleet size and efficiency. **Fig. 4:** a bigger model's gain with shared servers. **Fig. 5:** the winning option by demand structure. **Table 1:** per run, forecast error, idle electricity, short minutes, model electricity, headroom. **Conclusions** hold for traffic like that tested.

**References.** [1] Latif et al., arXiv:2412.08602. [2] Elsworth et al. (Google), arXiv:2508.15734. [3] Stojkovic et al., DynamoLLM, HPCA 2025; Azure trace on GitHub. [4] Epoch AI, ML hardware efficiency data insight, 2024. [5] Jaiswal et al., SageServe, POMACS 2025. [6] Chung et al., ML.ENERGY, NeurIPS 2025. [7] Xiang et al., ServeGen, arXiv:2505.09999. [8] Wang et al., BurstGPT, arXiv:2401.17644. [9] Ansari et al., Chronos-2, arXiv:2510.15821.
