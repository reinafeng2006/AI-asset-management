> **What this file is for:** the agenda and briefing for the team meeting that makes sure everyone understands the study and lets us finish the proposal. **New:** the forecasting workflow drawn as one diagram, with industry evidence at each step. The three framing questions (who the provider is, how the workflow runs, one company or general) come first because the 17 open decisions depend on them. A boundary to discuss: real providers often lend idle GPUs to other work instead of switching them off, which changes what "saved electricity" means.

# Kickoff meeting — understand the study, finish the proposal

Prepared 6 Nov 2026 from Reina's draft agenda, reordered so that each item feeds the next.

| # | Item | Output | Suggested time |
| --- | --- | --- | --- |
| 1 | Walk through the workflow (diagram below) | Everyone can explain where each option acts | 15 min |
| 2 | Who exactly is the "provider"? | One-sentence definition with boundaries | 15 min |
| 3 | One company's data or general? | Choose a scope framing | 15 min |
| 4 | Open decisions A1–A6 | Decide or assign each, see [definitions.md](../../cloud-forecasting/definitions.md) | 30 min |
| 5 | Proposal: what must change before submission | Approved exact version | 10 min |

The workflow comes first, before Reina's item 1, because "who is the provider" is easiest to answer once everyone can see which steps the provider must control.

---

## 1. The forecasting workflow

How a provider decides how many GPU servers to keep on, and where our three options act.

```mermaid
flowchart TD
    H["Request history<br/>(tokens per interval)"] --> F["Forecast next interval(s)<br/>horizon = start-up lead time"]
    F --> M["Add a safety margin"]
    M --> C["÷ capacity per server<br/>(tokens/s one server can handle)"]
    C --> R["Round up to whole servers"]
    R --> ON["Servers switched on<br/>(decided one lead time ahead)"]
    D["Actual demand arrives"] --> CMP{"Enough servers?"}
    ON --> CMP
    CMP -- "no" --> SH["Short: slow answers or errors<br/>counts against reliability"]
    CMP -- "yes" --> IDLE["Spare servers sit idle<br/>idle kWh = spare × idle power × time"]
    IDLE --> E["Our outcome: idle electricity<br/>at equal reliability"]
    SH --> E

    L1["Option 1: bigger model<br/>(naive → Chronos-Bolt)"] -.-> F
    L2["Option 2: smarter goal<br/>(aim for 'enough 99% of the time')"] -.-> F
    L2 -.-> M
    L3["Option 3: sharing<br/>(pool both services' demand)"] -.-> H
    CTRL["No-AI control<br/>(margin by hour of day)"] -.-> M
    FE["Forecaster's own electricity"] -.-> HR["Headroom = saved ÷ used"]
    E --> HR
```

**Reading the diagram.**
- **Bigger model** acts only on the forecast.
- **Smarter goal** acts on the forecast *and* the margin together: the margin becomes part of what the model predicts.
- **Sharing** acts before forecasting, by changing what demand is forecast.
- **No-AI control** changes only the margin, to tell how much of the gain comes from the model and how much from a moving margin.
- **Not modelled:** industry systems also have a **reactive layer** that adds servers when a forecast is wrong (AWS, SageServe). We leave it out; the open decision is A3.

**Evidence for each step** (from [industry-practice.md](../../cloud-forecasting/background/industry-practice.md); ⚠ = seen through a summary or blog only, so orientation, not citable yet).

| Step | Microsoft SageServe (full text) | Others | Our current choice |
| --- | --- | --- | --- |
| Demand unit | Input tokens/s per region and model | AWS: a load metric such as CPU or network ⚠ | Tokens; which tokens is A1 |
| Forecaster | ARIMA, hourly | AWS: ML ensemble, 48 h ahead, refreshed daily ⚠; Alibaba: periodicity + trend decomposition ⚠ | Ladder from "copy last week" to Chronos-Bolt |
| Horizon and lead time | ~10 min to redeploy; re-provision about every 15 min | AWS: plans 2 days ahead, plus instance warm-up ⚠ | 5 min, one interval ahead (A2) |
| Margin | +10% of last hour's load | Google: 95th percentile of a decaying window + safety margin ⚠ | Fixed, tuned to ≤1% short intervals; smarter goal; hour-of-day control (A4) |
| Capacity per server | Profiled TPS per instance | — | One sourced value, half/double check |
| Correction layer | Reactive override if load ≥5× or ≤0.5× forecast | AWS: reactive scaling on top ⚠ | None (A3) |
| Metric | GPU-hours, P95 latency, SLA violations | Google: slack 46% → 23% ⚠ | Idle kWh at equal reliability, plus headroom |

**Our data and the workflow.** The Azure trace gives timestamp, input tokens and output tokens per request. That is enough for the "history", "actual demand" and "sharing" boxes. Every other box is either our model or an outside number (capacity, idle power).

---

## 2. Who exactly is the provider?

"Cloud AI" covers several kinds of company, and they control different steps of the diagram.

| Type | Examples | Controls the fleet? | Fits the study? |
| --- | --- | --- | --- |
| Cloud platforms serving models as a service | Azure OpenAI, AWS Bedrock, Google Vertex AI | Yes | **Yes**: our trace comes from Azure LLM inference services |
| Companies serving their own AI apps | Microsoft 365 Copilot, Gemini app, ChatGPT, Kimi | Yes, or on a dedicated cloud allocation | Yes |
| Inference-as-a-service start-ups | GPU clouds hosting open models | Yes | Yes, though usually smaller fleets, where rounding matters more |
| Firms renting GPUs to host their own model | An enterprise on rented instances | They choose instance count, but power is the cloud's | Partly: the decision is the same, but the energy is paid indirectly |
| On-device or edge AI | Phones, laptops | No fleet | No |

**Proposed definition (for discussion):** *an organisation that runs a fleet of GPU servers to answer LLM requests from many users under a latency target, and decides at least every few minutes how many servers to keep on, knowing that a server takes several minutes to start.*

**Boundaries this implies:**
- Many users, so demand is an aggregate that can be forecast.
- Start-up delay, so forecasting matters at all.
- Idle servers draw power.

**Boundary to discuss.** At large providers, a spare GPU is often **lent to other work** rather than switched off: SageServe shifts capacity to spot and batch work, and Google counts reserved idle machines as 10% of energy per prompt. If spare servers do other useful work, the "saved" idle electricity is really **freed capacity**, not electricity that disappears. Options:
- (a) state that we assume spare servers can be switched off;
- (b) report results as idle server-hours, which convert to electricity if switched off or to capacity if reused;
- (c) both.

---

## 3. One company's data, or general?

**What the evidence says.** The *structure* (forecast load + margin ÷ capacity per server = servers) is shared across Microsoft (full text), AWS, Google and Alibaba (summaries). The *details* differ: horizon (minutes to days), demand unit (tokens, CPU, memory), margin rule and correction layer. So the structure generalises; the parameter values do not.

**Public LLM-serving traces we know of:**

| Trace | Company | What we know | Checked? |
| --- | --- | --- | --- |
| Azure LLM Inference 2024 | Microsoft | Coding 16.8 M requests (10–16 May), conversation 27.3 M (12–18 May); timestamps and token counts | **Yes, downloaded and analysed** |
| BurstGPT | Azure OpenAI GPT, one region (via a university team) | About 121 days or more; token lengths, model type, failures | Seen in summaries ⚠ |
| SageServe traces | Microsoft Office 365 | In the GitHub repo; format undocumented | Not checked ⚠ |
| Mooncake | Moonshot AI (Kimi) | JSONL with timestamp (ms), input and output length; duration not checked | Not checked ⚠ |

Most public traces come from **Microsoft** services, so "general across companies" cannot rest on traces alone.

**Options:**
- **(a) One company:** the Azure traces only; conclusions hold "for a provider like Azure". Simplest, and honest about scope.
- **(b) General by varying parameters:** keep the Azure demand, but vary what differs between companies: lead time (5/10/15 min), capacity per server, idle power, fleet size. This generalises the *workflow settings*, not the *demand shape*.
- **(c) (b) plus a second demand trace** (BurstGPT or Mooncake) as a check that the ranking holds for different traffic. This adds data work and must be checked first.

Reina's idea of "simply varying data in the model" is (b). Note its limit: varying parameters does not make the demand pattern general. Only another trace does that.

**What our data records support** (assessed 6 Nov 2026 from [data/README.md](../../cloud-forecasting/data/README.md) and the [checklist](../../cloud-forecasting/data-review-checklist.md)):

| Direction | Supported? | Basis |
| --- | --- | --- |
| Across **service types** | ✅ Yes | Two real services with very different shapes. Peak ÷ mean is 3.4 for coding and 1.7 for chat; input ÷ output tokens is 111 for coding and 15 for chat |
| Across **scale** (large vs small provider) | 🟡 Partly | Randomly subsample Azure requests to mimic smaller providers. This keeps the real demand pattern while adding the relative noise and rounding waste of small fleets, so it is more realistic than scaling results proportionally (C2). BurstGPT (about 81 requests per 5 min, 15% of intervals empty) can serve as a real small, bursty check; not for training |
| Across **workflow settings** (lead time, capacity, idle power) | ✅ Yes | Sourced ranges: lead time 5/10/15 min (SageServe, Runpod), capacity half/double, idle power (Latif) |
| Across **companies** (non-Microsoft demand) | ❌ No | All checked data is Microsoft-related (both Azure traces; BurstGPT is also Azure OpenAI). Mooncake and SageServe's Office 365 traces are unchecked (checklist item 14) |
| A specific company's **actual savings** | ❌ No | We do not have Azure's autoscaler, capacity or power data |

**Recommendation (adopted for proposal v0.8, still for team confirmation):**
- **Main analysis:** one provider's real demand (Azure chat and coding), varying service type, lead time, capacity and fleet size (by subsampling).
- **Optional after stage 3:** BurstGPT as a small-provider check; Mooncake as a second company, only after a data inspection and team approval.
- **Do not claim** that Azure data plus varied parameters generalises to all companies: parameters vary the *practice*, not the *demand shape*.

---

## 4. Open decisions to settle

The full list with options is in [definitions.md](../../cloud-forecasting/definitions.md). For the meeting:

- **A1 Which tokens.** Evidence is in: conversation looks the same whichever tokens we use; coding is almost all input (median output 8 tokens), and its input and output peaks disagree. The recommendation is input tokens in the main analysis, output tokens as a check.
- **A2 Lead time**, **A3 reactive baseline**, **A4 extra no-AI control**: depend on items 2–3 above.
- **A5 Reliability and where margins are tuned**, **A6 training data**: needed before any model runs.
- B and C items can be decided after the proposal is submitted.

## 5. Proposal changes before submission

- [x] Fix the trace size: done in v0.6.1 (44.1 M requests; coding 10–16 May). v0.6.1 also changes requests to tokens and marks the bread estimate as rough.
- [ ] Review items marked P1 in [data-review-checklist.md](../../cloud-forecasting/data-review-checklist.md), especially Chronos-Bolt's quantiles.
- [ ] Reflect the item 2 and 3 framing if it changes the scope sentence.
- [ ] Check that it still fits two pages, then the team approves the exact version.
