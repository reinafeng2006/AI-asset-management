> **Draft v0.13 · 2026-11-06 · copy yesterday, 1-min reliability check with rotating test days, 30 core runs + extra demand structures, SageServe in related work, hardware and measurement caveats, reactive layer named · Chronos-2 replaces Chronos-Bolt, ARIMA added as industry reference (30 runs) · demand structure as a research dimension, Alibaba ServeGen as second company · citation wording fixed after independent re-check · spare server-hours vs saved electricity (David); change-of-focus paragraph removed · scope: one provider's demand, two services, varied settings and scale · Chronos-Bolt goal fixed, BurstGPT dropped, lead time sourced, train/tune/test split · demand in tokens, trace size corrected · Steven's v0.5 (two AI options defined, no-AI control; see [review-notes-steven.md](review-notes-steven.md)) cut to two pages, schedule moved earlier with buffer, related work checked · not yet approved by the team.** Based on [combination B](../project/brainstorm/combination-b.md) (D25).

# Bigger AI or Smarter Use of AI? Cutting Idle-Server Energy in Cloud AI Serving

**Team THE CHILI:** Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)

CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

## 1. Project idea

AI services such as chatbots run on GPU servers that take time to start, so providers forecast the next few minutes' demand and switch servers on in advance, plus a safety margin. Idle servers still use electricity: an idle 8×H100 node drew about 1.86 kW in a training study (Latif et al., 2024); too few servers means slow answers or errors. There are three ways to waste less: **a bigger forecasting model**, **a smarter goal for the same model** ("enough servers 99% of the time" instead of the exact number), and **sharing servers between services** (no forecasting at all). A bigger model learns more but uses electricity itself; a smarter goal gives a margin that moves with demand, at almost no extra computing. **We ask: at the same reliability, which option saves the most idle electricity, do they add up or overlap, and how much electricity could a bigger forecasting model use before it stops paying for itself, now and as AI becomes more efficient? And does the answer change with the demand structure, which differs between services and companies?**

**Background and related work.** Google's 2025 Gemini study (Elsworth et al., 2025) counts reserved idle machines as about 10% of energy per median text prompt; DynamoLLM (Stojkovic et al., 2025) finds that provisioning a fixed number of instances for peak load leaves resources heavily underused. AI is getting more efficient: Google reports energy per median Gemini text prompt fell 33-fold from May 2024 to May 2025; Epoch AI (2024) estimates leading ML hardware gains about 40% energy efficiency a year. Forecast-aware autoscaling already cuts GPU-hours by 20–24% versus reactive scaling (SageServe, Jaiswal et al., 2025), but it counts neither energy nor the forecaster's own use. We have not found a study comparing all three options in electricity while counting the forecasting model's own use.

**Why we think it is possible.** Microsoft's request records from two Azure AI services are public, and we have downloaded and checked them. Only three settings come from outside sources (idle power, tokens per server, lead time); each is sourced, and capacity and lead time are also varied. The forecasting models are free, and we can measure their electricity.

## 2. Project plan

### 2.1 What data we will need, and 2.2 how we will get it

| Data | How we will get it |
| ------------ | ---------------------------------------- |
| AI demand over time | **Azure LLM Inference Trace 2024** (Microsoft, free), downloaded and checked: 44.1 million requests with input and output tokens; chat 12–18 May, coding 10–16 May 2024, overlap 12–16 May. Rolling split: train on earlier days, tune margins on the next day, test on the day after |
| Idle server power | 1.86 kW, idle 8×H100 node, measured in a training study (Latif et al., 2024) |
| Server capacity (tokens/s) | Published benchmarks (ML.ENERGY, DynamoLLM), value to be confirmed, taken for the same hardware as idle power; we also try half and double |
| Other demand structures | **Alibaba ServeGen** (Alibaba Cloud Model Studio, public): 14 days of 10-minute request rates, to be checked further; **BurstGPT** (public) as a small, bursty service |
| Large forecaster | Chronos-2, a free pre-trained model from Amazon that outputs quantiles up to 99% |
| Models' electricity | Measured while they run (CodeCarbon / GPU power readings) where our hardware allows; otherwise estimated and labelled as such |

### 2.3 What analysis we will do

1. **Simulate the provider.** Every 5 minutes, servers on = forecast tokens ÷ tokens per server + margin, decided 10 minutes ahead, as redeploying a model takes about that long (SageServe, Jaiswal et al., 2025; we also try 5 and 15). We report spare server-hours; they are saved electricity only if spare servers are switched off, which we assume (if lent to other work, they are freed capacity instead). Idle electricity = spare server-hours × idle power. Each option's margin is tuned on the day before the test day so that servers fall short in at most 1% of minutes (checked at 1-minute resolution, while decisions stay every 5 minutes). The test day rotates across the week to give enough test data, so all options are compared **at the same reliability**.
2. **The options.** *Bigger models:* copy yesterday (our starting point, separate servers per service; one week of data rules out "last week"), exponential smoothing, ARIMA (used in the SageServe study of Office 365 serving, as a reference for industry practice), gradient boosting, a small neural network and Chronos-2, each predicting the exact number with a fixed margin. *Smarter goal:* the same gradient boosting and neural network retrained for "enough 99% of the time", and Chronos-2's 99% output instead of its middle estimate. *No-AI control:* "same as yesterday" with an hour-of-day margin, to tell whether a gain comes from a moving margin or from the model. *Sharing:* both services in one pool. 3 demand series (chat, coding, both) × 10 versions = 30 core runs, each tested on up to 4 rotating days (a check drops the first, which has only 2 training days).
3. **Is the bigger model worth it?** **Headroom = electricity it saves ÷ electricity it uses**, under the switch-off assumption. Above 1 it pays for itself. We show it for fleets of 1 to 1,000 servers, simulating smaller providers by randomly sampling Azure requests, and for AI 2× or 10× more efficient.
4. **Does the answer depend on demand structure?** We describe each demand series by burstiness, scale, daily regularity and input/output mix, then rerun the same pipeline on Azure chat, Azure coding, sampled-down Azure, BurstGPT and Alibaba. Methods stay fixed; only model training and margin tuning are redone, with any data-forced adjustments (e.g. 10-minute steps for Alibaba) fixed in advance.

**What a critic would say.** *"It all depends on tokens per server."* It sets the totals; we try half and double. *"A good fixed margin may be just as good."* Then that is our finding. *"Real systems also add servers when a forecast is wrong."* We leave this reactive layer out and say so. *"Your computer isn't Microsoft's."* We report how much a model's electricity would have to change to flip a conclusion.

### 2.4 Where we need new ideas or creativity

Putting an organisational change (sharing servers) and AI changes on one electricity scale, and one "how much AI is worth it" number that moves as technology improves.

### 2.5 How we will know we have succeeded, and what benefit we expect

We succeed if, at equal reliability, we have (1) idle electricity per model for both goals and the no-AI control, (2) each model's headroom by fleet size and efficiency, (3) if time allows, the saving from sharing and its overlap with bigger models, and (4) whether the winning option changes across demand structures. "A simple rule with a good margin is enough" also counts. **Expected benefit:** a reusable answer for AI providers on what to try first, and when a bigger model is worth it.

### 2.6 How we will execute it

In stages, so a complete result comes early: **stage 1** compares both goals and the no-AI control across the model ladder on the chat service; **stage 2** adds Chronos-2 and headroom; **stage 3** adds sharing and all 30 core runs; the other demand structures (Alibaba first) follow, using part of the buffer week if needed. Backups: drop the neural network if a few days are too short to train it; if Chronos-2 cannot be run or measured, Chronos-Bolt (90% output plus a tuned margin) or the neural network is the largest model.

| Date | Milestone |
| ---------- | ---------------------------------------- |
| 10 Nov | Data loaded; starting point and model ladder running on the chat service |
| 13 Nov | Stage 1 complete (guaranteed result) |
| 18 Nov | Stage 2 complete; **19 Nov check-in** shows stages 1–2 |
| 23 Nov | Stage 3, only if stage 2 is done by 18 Nov |
| 24–30 Nov | Buffer for fixes, reruns and any remaining demand structures; results frozen 30 Nov |
| 3 Dec / 10 Dec | Presentation / final report (ACM template); full draft by 7 Dec |

### 2.7 What the result will look like

**Fig. 1:** electricity saved by each option, net of the model's own use. **Fig. 2:** is the most accurate model least wasteful? **Fig. 3:** headroom by fleet size, with 2× and 10× efficiency. **Fig. 4 (stage 3):** a bigger model's gain once servers are shared. **Fig. 5 (stage 3):** which option wins, by demand structure. **Table 1,** per run: forecast error, idle electricity, periods short of servers, model electricity, headroom. **Conclusions** apply to providers whose traffic resembles the demand series we test; varying lead time, capacity, fleet size and demand structure shows how far the ranking carries. They do not measure Microsoft's actual waste.
