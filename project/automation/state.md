> **What this file is for:** the relay's shared state: who holds it now, the budget for each leg, and a log of every leg and batch with tokens used, so any team member's AI can take over exactly where the last one stopped. **New (12 Nov 2026):** created empty; the relay was adopted on 12 Nov (D51, board AI-27) and the first leg can start.

# Relay state

## Holder

| Holder | Since (UTC, from `date -u`) | Last update (UTC) | Branch |
| --- | --- | --- | --- |
| Reina's AI (cloud session, leg 1) | 2026-11-12T01:07:20Z | 2026-11-12T01:09:16Z | `h1-review` |

## Budget per leg (proposed defaults in force since 12 Nov, D51, until the people set others)

| Item | Value | Status |
| --- | --- | --- |
| Sub-agent tokens per leg | 400,000 (measured from tool results) | default |
| Batches per leg | at most 8 | default |
| Stale-relay takeover | after 2 hours without an update | default |

## Leg log

| Leg | Holder | Batch | Commit | Issues fixed | Verified | Reopened | Decide issues added | Tests | Sub-agent tokens (measured) | Coordinator tokens (estimated) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Reina's AI | 1 | see this commit | R13, R18, R24, R25 (interfaces §3–§5, §7; energy-accounting.md) | R13, R18, R24, R25 | — | — | 40 pass | fixer 97,515 + verifier 97,211 = 194,726 | not measured |

## Hand-off note

*(The leg that ends writes three lines here: where it stopped, what is half done, what to start with.)*
