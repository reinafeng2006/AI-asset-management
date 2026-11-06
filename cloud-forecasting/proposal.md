> **Draft v0.5 · 2026-11-05 · follows the course's required proposal structure · not yet approved by the team.** v0.5 (Steven): defines the two AI options and adds a no-AI control; see [review-notes-steven.md](review-notes-steven.md). Based on [combination B](../project/brainstorm/combination-b.md) (D25).

# Bigger AI or Smarter Use of AI? Cutting Idle-Server Energy in Cloud AI Serving

**Team name:** THE CHILI

**Team members:** Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu)

CMSC 29520 Sustainability and Computing · Project proposal · 6 November 2026

*Change of focus since 23 October.* We first proposed studying AI at Albert Heijn. For bread, a forecasting program's energy is tiny next to the wasted bread, so there was no trade-off to study. In cloud AI services both sides are electricity, so we moved there.

## 1. Project idea

AI services such as chatbots run on GPU servers that take time to start, so providers forecast the next few minutes' requests and switch servers on in advance, plus a safety margin. Extra servers sit idle but still use electricity, about 1.86 kW per idle 8-GPU server (Latif et al., 2024); too few servers means slow answers or errors. There are three ways to waste less: **a bigger forecasting model** (more accurate, but it uses electricity itself), **a smarter goal for the model** (aim for "enough servers 99% of the time" instead of the exact number, at no extra computing), and **sharing servers between services** (no forecasting at all). The first two are separate knobs on the same forecaster: a *bigger model* changes what it can learn and costs electricity; a *smarter goal* changes what the same model aims for (a margin that moves with demand instead of a fixed one) and costs almost none. **We ask: at the same reliability, which option saves the most idle electricity, do they add up or overlap, and how much electricity could a bigger forecasting model use before it stops paying for itself, now and as AI becomes more efficient?**

**Background and related work.** Studies of real AI services (DynamoLLM, Stojkovic et al., 2025; Google's 2025 Gemini study) find idle and spare servers a large part of their energy use. AI is getting more efficient fast: Google reports energy per Gemini request fell 33-fold in a year; Epoch AI estimates leading AI chips gain about 40% efficiency a year. Planning for "enough most of the time" rather than the exact number is standard in inventory management. We have not found a study comparing all three options in electricity while counting the forecasting model's own use.

**Why we think it is possible.** Microsoft's real request records from two Azure AI services are public, and we have downloaded and checked them. Idle electricity follows from a simple rule and two published numbers. The forecasting models are free and open, and their electricity can be measured while they run.

## 2. Project plan

### 2.1 What data we will need, and 2.2 how we will get it

| What data we will need | How we will get it |
| --- | --- |
| AI requests over time | **Azure LLM Inference Trace 2024** (Microsoft, free to use), already downloaded and checked: 27.3 million requests, 12–18 May 2024; a chat and a coding service overlap 12–16 May. BurstGPT (121 days, public) for training |
| Power of an idle server | Published measurement: 1.86 kW per idle 8-GPU server (Latif et al., 2024) |
| Requests one server can handle | Published tests (DynamoLLM; ML.ENERGY); we try half and double the value |
| A large forecasting model | Chronos-Bolt, a free pre-trained model from Amazon |
| The models' own electricity | Our measurement while they run (CodeCarbon / GPU power readings) |

Only idle power and requests per server come from outside sources.

### 2.3 What analysis we will do

1. **Simulate the provider.** Every 5 minutes: servers on = forecast ÷ requests per server + margin; idle electricity = spare servers × idle power. Each option's margin is tuned so servers run short in at most 1% of 5-minute periods, so all options are compared **at the same reliability**.
2. **Starting point:** separate servers per service; forecast = "same as this time last week", with a fixed margin.
3. **The three options.** *Bigger models:* copy last week, exponential smoothing, gradient boosting, a small neural network and Chronos-Bolt, trained to guess the exact number, each with a fixed margin. *Smarter goal:* the same gradient boosting and neural network retrained for "enough 99% of the time", and Chronos-Bolt's 99% output used instead of its middle estimate, so the margin is small when demand is steady and large when it jumps. A fixed margin tuned to 1% is already a crude version of this goal, so the real test is a constant margin vs one that moves. *No-AI control:* "same as last week" with a margin set by hour of day, to show whether any gain comes from the moving margin or from the model. *Sharing:* both services in one pool. 3 request series (chat, coding, both) × 9 versions = 27 runs show each option alone and whether they add up.
4. **Is the bigger model worth it?** For each model, **headroom = electricity it saves ÷ electricity it uses**. Above 1 it pays for itself; 100 means it could use 100 times more and still pay off. We show headroom for fleets of 1 to 1,000 servers and with AI 2× or 10× more efficient, without extra runs.

**What a critic would say about this method.** *"It all depends on requests per server."* That sets the totals; we try half and double, and expect the ranking to move less. *"The model's electricity is tiny, so it always pays off."* Then headroom says by how much; the ranking of options does not depend on it. *"Services can't always share servers."* We state that assumption, and sharing comes last. *"A good fixed margin may be just as good."* Then that is our finding. *"Your computer isn't Microsoft's."* We report how much a model's electricity would have to change to flip a conclusion.

### 2.4 Where we need new ideas or creativity

Comparing an organisational change (sharing servers) with AI changes on one electricity scale, and summing up "how much AI is worth it" in one number that moves as technology improves.

### 2.5 How we will know we have succeeded, and what benefit we expect

We succeed if, at the same reliability, we have: (1) idle electricity per model, for both goals; (2) each model's headroom by fleet size and efficiency; (3) if time allows, the saving from sharing and whether it makes bigger models less useful. "A simple model with a good margin is enough" also counts as a result. **Expected benefit:** a reusable answer for AI providers on what to try first to cut wasted electricity, and when a bigger forecasting model is worth it.

### 2.6 How we will execute it

**Major steps,** in stages so that a complete result is guaranteed early: **stage 1** compares the exact-number and "enough 99%" goals, and the no-AI control, with the model ladder on the chat service; **stage 2** adds Chronos-Bolt and headroom; **stage 3** adds sharing and all 27 runs. Backups: train on BurstGPT if one week is too short; use the neural network if Chronos-Bolt cannot be run or measured.

| Date | Milestone |
| --- | --- |
| 13 Nov | Data loaded; starting point and model ladder running on the chat service |
| 19 Nov | **Check-in:** stage 1 complete (guaranteed) |
| 26 Nov | Stage 2 complete; stage 3 if time allows (skipped if stage 2 is not running by 22 Nov) |
| 3 Dec | Presentation |
| 10 Dec | Final report (ACM template) |

### 2.7 What the result will look like

**Fig. 1:** electricity saved by each option, minus the model's own use. **Fig. 2:** models ranked by accuracy vs by waste: is the most accurate one the least wasteful? **Fig. 3:** headroom by fleet size, with 2× and 10× efficiency. **Fig. 4 (stage 3):** a bigger model's gain once servers are shared. **Table 1:** per run: forecast error, idle electricity, periods short of servers, model electricity, headroom. **Conclusions:** we can say which option saves most and when a bigger model pays off, for this traffic and these assumptions; we cannot say how much Microsoft actually wastes or saves.
