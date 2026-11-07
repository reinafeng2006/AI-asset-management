# Bigger AI or Smarter Use of AI? Cutting Idle-Server Energy in Cloud AI Serving

**THE CHILI:** Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)\
CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

## 1 Project idea

AI services such as chatbots run on GPU servers that take minutes to start, so providers forecast demand and switch servers on in advance, plus a safety margin. Servers that are on but not needed still draw power (about 1.86 kW for an idle eight-GPU H100 server \[1\]), while too few servers make users wait. We study three ways a provider could waste less electricity on idle servers:

-   **A bigger forecasting model.** It may predict more accurately, but it also uses electricity.

-   **A smarter goal for the same model.** The model predicts a level that is enough 99% of the time instead of the exact demand, so the margin grows when demand is unpredictable and shrinks when it is calm.

-   **Sharing servers between services.** Two services share one pool, so their busy periods partly cancel out.

We compare the options at comparable reliability, and ask three research questions. **RQ1**: Which option saves the most idle electricity, and do the options add up or overlap when combined? **RQ2**: How much electricity can a bigger forecasting model use before it stops paying for itself, today and as AI hardware becomes more efficient? **RQ3** (extension): Does the answer change with the shape of demand, which differs between services and companies?

**Background and related work.** Google reports that reserved idle machines use about 10% of the energy of a typical Gemini request, which fell 33-fold in a year \[2\]; provisioning for peak load leaves servers heavily underused \[3\]; and ML hardware becomes about 40% more energy-efficient each year \[4\]. Forecast-based scaling saves 20--24% of GPU-hours over reacting to load \[5\], but nobody we found counts the forecaster's own energy or compares all three options.

**Why we think it is possible.** Microsoft has published request records from two Azure AI services, which we have already checked. Only three numbers come from outside sources (idle power, server capacity and start-up time), and each has a published source.

## 2 Project plan

### 2.1 What data we will need, and 2.2 how we will get it

| **Data we need** | **How we will get it** |
| ---------- | ---------------------------------------- |
| Demand over time | **Azure LLM Inference Trace 2024** \[3\], 44.1 million requests with token counts from a chat and a coding service, one week each (May 2024). |
| Idle server power | 1.86 kW for an idle eight-GPU H100 server \[1\]. |
| Server capacity | Tokens per second per server from benchmarks \[3, 6\]; we also test half and double. |
| Other demand data | **Alibaba ServeGen** \[7\] (14 days of request rates from Alibaba's cloud) and **BurstGPT** \[8\] (a small, bursty service). |
| Large forecaster | Chronos-2 \[9\], a free pre-trained forecasting model that can predict the 99% level directly. |
| Forecasters' energy | Measured with CodeCarbon and GPU power readings, or estimated if our hardware cannot measure it. |

### 2.3 What analysis we will do

1.  **Simulate the provider.** Every 5 minutes, the simulated provider decides how many servers to run 10 minutes later, as redeploying a model takes about that long \[5\] (we also try 5 and 15). The number of servers is the forecast demand plus the margin, divided by what one server can process in 5 minutes, rounded up. A minute counts as a shortage if demand exceeds what the running servers can handle, and every server that was on but not needed counts as spare. Spare server-hours become saved electricity only if those servers would really be switched off, which we assume; if they would be lent to other work, we report them as freed capacity instead.

2.  **Compare fairly.** Each model is trained on earlier days, its margin is tuned on the next day to aim for 1% shortage minutes, and it is tested on the day after; we roll this through the week and report the shortage rate reached.

3.  **Test the options.** The model ladder runs from "copy yesterday" (our baseline) through exponential smoothing, ARIMA (used in industry \[5\]), gradient boosting and a small neural network to Chronos-2, each predicting exact demand with a fixed margin. Three of them are also trained for the 99% goal. A no-AI control uses "copy yesterday" with a margin that changes by hour of day. For sharing, we pool the two services and compare on the same test days (15--16 May). This gives 30 core configurations (3 demand series × 10 model versions).

4.  **Decide whether a bigger model is worth it.** We define **headroom** as the extra idle electricity a model saves compared with the baseline, divided by the extra electricity it uses for daily retraining and forecasting. A headroom above 1 means the upgrade pays for itself. We show it for 1 to 1,000 servers and for AI 2 or 10 times more efficient.

5.  **Extension: different demand.** We describe each demand series by how bursty, large and regular it is, and rerun the same analysis on smaller samples of Azure demand, BurstGPT and Alibaba.

### 2.4 Where we need new ideas or creativity

First, we put an organisational change (sharing servers) and AI changes on one common scale: idle electricity at similar reliability, after subtracting the forecaster's own energy. Second, headroom turns the question "is a bigger model worth it?" into a single number that moves as AI becomes more efficient. Third, depending on what we find, we will turn our results into a *forecast-management method*: either a lightweight supervisor model that chooses which forecaster and margin to use under current demand, or step-by-step guidance for operations managers, for example "check how regular your demand is; if it is regular, try a changing margin before buying a bigger model".

### 2.5 How we will know we have succeeded, and what benefit we expect

We succeed if, at similar reliability, we can report every model's idle electricity under both goals, each model's headroom, the saving from sharing and its overlap with bigger models, and, as an extension, the winner for each kind of demand. Finding that a simple rule is enough would also be a result. Providers learn what to try first and when a bigger forecaster pays for itself; sustainability accounting gains estimates that include the forecaster's own energy; and managers get the method in 2.4.

### 2.6 How we will execute it

We will work in stages so that a complete result exists early. Stage 1, our minimum deliverable, compares both goals and the control across the model ladder on the chat service. Stage 2 adds Chronos-2 and headroom, and Stage 3 adds sharing and all 30 core configurations. The other demand data and the management method are extensions. We start Stage 3 only if Stage 2 is finished by 18 November and the extensions only if Stage 3 is finished by 23 November; anything unfinished on 30 November is dropped and reported. If there is too little data to train the neural network we drop it, and if Chronos-2 cannot be run we use the older Chronos-Bolt. **Milestones:** 10 Nov models running · 13 Nov Stage 1 · 18 Nov Stage 2, shown at the 19 Nov check-in · 23 Nov Stage 3 · 24--30 Nov buffer · 3 Dec presentation · 10 Dec final report.

### 2.7 What the result will look like

Figure 1 shows the electricity each option saves net of the model's own use; Figure 2 asks whether the most accurate model is the least wasteful; Figure 3 shows headroom by fleet size and efficiency; Figure 4 shows what a bigger model adds with shared servers; Figure 5 shows the winner for each kind of demand. A table lists each run's forecast error, electricity, shortage minutes and headroom. Conclusions apply to traffic like the data we test.

::: {custom-style="References"}
**References.** \[1\] Latif et al., arXiv:2412.08602. \[2\] Elsworth et al., arXiv:2508.15734. \[3\] Stojkovic et al., DynamoLLM, HPCA 2025. \[4\] Epoch AI, data insight, 2024. \[5\] Jaiswal et al., SageServe, POMACS 2025. \[6\] Chung et al., ML.ENERGY, NeurIPS 2025. \[7\] Xiang et al., arXiv:2505.09999. \[8\] Wang et al., arXiv:2401.17644. \[9\] Ansari et al., arXiv:2510.15821.
:::
