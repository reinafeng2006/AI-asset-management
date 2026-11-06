> **What this file is for:** a simplified diagram showing where model complexity, forecasting goal and server sharing change the workflow, so everyone can follow the comparison without changing the research protocol.

# The three things we change

Added for David · 6 November 2026 · Simplified explanation of [combination B](../project/brainstorm/combination-b.md).

```mermaid
flowchart TD
    A["Past demand from chat and coding services"]

    A --> B{"③ Server arrangement"}
    B -->|"Separate pools"| C["Forecast each service separately"]
    B -->|"Shared pool"| D["Combine demand and forecast together"]

    C --> E["Predict future demand"]
    D --> E

    M["① Model complexity<br/>Simple model vs more complex model"] -.-> E

    E --> F["Choose server capacity<br/>with protection against uncertainty"]

    G["② Forecasting goal<br/>Accuracy + fixed cushion<br/>vs quantile forecast with adaptive cushion"] -.-> F

    F --> H["Prepare servers"]
    H --> I["Actual demand arrives"]
    I --> J["Measure unused capacity<br/>and capacity shortages"]
    J --> K["Compare at similar reliability<br/>and include forecasting electricity"]
```

We test whether **a bigger model, a different forecasting goal, or sharing servers** produces the greatest benefit—and whether combining them helps. Dotted arrows show the settings we change; solid arrows show the workflow.

Unused capacity becomes electricity savings only when unnecessary servers can be powered down. Reliability here means simulated capacity adequacy, not measured customer latency. The separate simple moving-cushion control and detailed accounting choices are described in the [proposal](proposal.md) and [definitions](definitions.md); this diagram is an explanation, not a replacement for them.
