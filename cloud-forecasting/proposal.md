# Bigger AI or Smarter Use of AI? Cutting Idle-Server Energy in Cloud AI Serving

**Team THE CHILI:** Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)

CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

## 1. Project idea

AI services run on GPU servers that take minutes to start, so providers forecast demand and switch servers on in advance, plus a safety margin. Idle servers still use electricity (an idle 8×H100 node drew about 1.86 kW; Latif et al., 2024); too few servers means slow answers or errors. There are three ways to waste less: **a bigger forecasting model**, **a smarter goal for the same model** ("enough servers 99% of the time" instead of the exact number), and **sharing servers between services** (no forecasting at all). A bigger model learns more but uses electricity itself; a smarter goal makes the margin move with demand at almost no extra computing. **We ask: at the same reliability, which option saves the most idle electricity, do they add up or overlap, and how much electricity could a bigger forecasting model use before it stops paying for itself, now and as AI becomes more efficient? And does the answer change with the demand structure, which differs between services and companies?**

**Background and related work.** Reserved idle machines are about 10% of the energy of a median Gemini text prompt, which fell 33-fold from May 2024 to May 2025 (Elsworth et al., 2025); provisioning a fixed number of instances for peak load leaves resources heavily underused (Stojkovic et al., 2025); leading ML hardware gains about 40% energy efficiency a year (Epoch AI, 2024). Forecast-aware autoscaling already cuts GPU-hours by 20–24% versus reactive scaling (SageServe, Jaiswal et al., 2025), but it counts neither energy nor the forecaster's own use. No study we found compares all three in electricity.

**Why we think it is possible.** Microsoft's request records from two Azure AI services are public and already downloaded and checked. Only three settings come from outside sources (idle power, tokens per server, lead time), each sourced; the last two are also varied.

## 2. Project plan

### 2.1 What data we will need, and 2.2 how we will get it

| Data | How we will get it |
| ---------- | ---------------------------------------- |
| AI demand over time | **Azure LLM Inference Trace 2024** (Microsoft, free; Stojkovic et al., 2025), checked: 44.1 M requests, input/output tokens; chat 12–18, coding 10–16 May 2024 |
| Idle server power | 1.86 kW, idle 8×H100 node, training study (Latif et al., 2024) |
| Capacity (tokens/s) | Published benchmarks (ML.ENERGY, Chung et al., 2025; DynamoLLM), to be confirmed, same hardware as idle power; also half and double |
| Other demand | **Alibaba ServeGen** (Model Studio; Xiang et al., 2025): 14 days of 10-min rates; **BurstGPT** (Wang et al., 2024): small, bursty |
| Large forecaster | Chronos-2 (Ansari et al., 2025), free, pre-trained, has a 99% quantile |
| Models' electricity | Measured (CodeCarbon, GPU power) where hardware allows, else labelled estimates |

### 2.3 What analysis we will do

1. **Simulate the provider.** Every 5 minutes, servers on = forecast tokens ÷ tokens per server + margin, decided 10 minutes ahead, as redeploying a model takes about that long (Jaiswal et al., 2025; we also try 5 and 15). We report spare server-hours; they become saved electricity (× idle power) only if spare servers are switched off, which we assume; if lent to other work they are freed capacity. Each option's margin is tuned on the day before the test day so servers fall short in at most 1% of minutes, so all options are compared **at the same reliability**. Rolling split: train on days 1…k, tune on k+1, test on k+2, for 4 test days.
2. **The options.** *Bigger models:* copy yesterday (starting point, separate servers per service), exponential smoothing, ARIMA (used for Office 365 in SageServe, as an industry reference), gradient boosting, a small neural network and Chronos-2, each predicting the exact number with a fixed margin. *Smarter goal:* gradient boosting and the neural network retrained for "enough 99% of the time", and Chronos-2's 99% output. *No-AI control:* copy yesterday with an hour-of-day margin, to tell whether gains come from a moving margin or from the model. *Sharing:* both services in one pool. 3 demand series (chat, coding, both) × 10 versions = 30 core runs (a check drops the first test day, with only 2 training days).
3. **Is the bigger model worth it?** **Headroom = electricity it saves ÷ electricity it uses**, under the switch-off assumption. Above 1 it pays for itself. We show it for fleets of 1 to 1,000 servers (smaller providers simulated by sampling Azure requests) and for AI 2× or 10× more efficient.
4. **Does the answer depend on demand structure?** We describe each series by burstiness, scale, daily regularity and input/output mix, and rerun the same pipeline on Azure chat and coding, sampled-down Azure, BurstGPT and Alibaba; only training and margin tuning are redone, and data-forced adjustments (e.g. 10-min steps) are fixed in advance.

**What a critic would say.** *"It depends on tokens per server."* That sets totals; we try half and double. *"A good fixed margin may do as well."* Then that is our finding. *"Real systems also react when forecasts miss."* We omit this reactive layer and say so. *"Your computer isn't Microsoft's."* We report how much a model's electricity must change to flip a conclusion.

### 2.4 Where we need new ideas or creativity

One electricity scale for an organisational change and AI changes; a "how much AI is worth it" number that moves with technology.

### 2.5 How we will know we have succeeded, and what benefit we expect

At equal reliability: (1) idle electricity per model, both goals and the control; (2) headroom by fleet size and efficiency; (3) if time allows, sharing and its overlap with bigger models; (4) whether the winner changes across demand structures. "A simple rule is enough" also counts. **Benefit:** a reusable answer on what to try first, and when a bigger model is worth it.

### 2.6 How we will execute it

**Stage 1** (guaranteed): both goals and the control across the ladder on chat. **Stage 2:** Chronos-2 and headroom. **Stage 3:** sharing and all 30 core runs, then other demand structures (Alibaba first). Backups: drop the neural network if training days are too few; if Chronos-2 cannot be run or measured, use Chronos-Bolt (90% output + margin) or the neural network.

**Milestones:** 10 Nov data and ladder running on chat · 13 Nov stage 1 · 18 Nov stage 2 (shown at the **19 Nov check-in**) · 23 Nov stage 3, only if stage 2 is done · 24–30 Nov buffer, results frozen 30 Nov · 3 Dec presentation · 7 Dec full draft · 10 Dec final report (ACM template).

### 2.7 What the result will look like

**Fig. 1:** electricity saved per option, net of the model's own use. **Fig. 2:** is the most accurate model least wasteful? **Fig. 3:** headroom by fleet size and efficiency. **Fig. 4:** a bigger model's gain with shared servers. **Fig. 5:** the winning option by demand structure. **Table 1:** per run, forecast error, idle electricity, short minutes, model electricity, headroom. **Conclusions** hold for traffic like the series tested, not Microsoft's actual waste.

### References

Ansari, A. F., et al. (2025). Chronos-2: From univariate to universal forecasting. arXiv:2510.15821.

Chung, J.-W., et al. (2025). The ML.ENERGY Benchmark: Toward automated inference energy measurement and optimization. NeurIPS 2025 Datasets and Benchmarks; arXiv:2505.06371.

Elsworth, C., et al. (2025). Measuring the environmental impact of delivering AI at Google scale. arXiv:2508.15734.

Epoch AI (2024). Leading ML hardware becomes 40% more energy-efficient each year. Data insight, 23 Oct 2024, epoch.ai.

Jaiswal, S., et al. (2025). SageServe: Optimizing LLM serving on cloud data centers with forecast aware auto-scaling. Proc. ACM Meas. Anal. Comput. Syst. (POMACS); arXiv:2502.14617.

Latif, I., et al. (2024). Empirical measurements of AI training power demand on a GPU-accelerated node. arXiv:2412.08602.

Stojkovic, J., Zhang, C., Goiri, Í., Torrellas, J., & Choukse, E. (2025). DynamoLLM: Designing LLM inference clusters for performance and energy efficiency. HPCA 2025. Azure LLM Inference Trace 2024: github.com/Azure/AzurePublicDataset.

Wang, Y., et al. (2024). BurstGPT: A real-world workload dataset to optimize LLM serving systems. arXiv:2401.17644.

Xiang, Y., et al. (2025). ServeGen: Workload characterization and generation of large language model serving in production. arXiv:2505.09999; data at github.com/alibaba/ServeGen.
