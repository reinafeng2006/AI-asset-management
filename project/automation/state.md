> **What this file is for:** the relay's shared state: who holds it now, the budget for each leg, and a log of every leg and batch with tokens used, so any team member's AI can take over exactly where the last one stopped. **New (12 Nov 2026):** created empty; the first leg starts once the team confirms the process (board AI-26).

# Relay state

## Holder

| Holder | Since (UTC, from `date -u`) | Last update (UTC) | Branch |
| --- | --- | --- | --- |
| nobody | — | — | `h1-review` |

## Budget per leg (people set these; proposals until confirmed)

| Item | Value | Status |
| --- | --- | --- |
| Sub-agent tokens per leg | 400,000 (measured from tool results) | proposed |
| Batches per leg | at most 8 | proposed |
| Stale-relay takeover | after 2 hours without an update | proposed |

## Leg log

| Leg | Holder | Batch | Commit | Issues fixed | Verified | Reopened | Decide issues added | Tests | Sub-agent tokens (measured) | Coordinator tokens (estimated) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Hand-off note

*(The leg that ends writes three lines here: where it stopped, what is half done, what to start with.)*
