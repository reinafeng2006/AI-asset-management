> **What this file is for:** David's Block 1 implementation handoff, with frozen inputs, reproducible commands, test evidence, unresolved approvals and dependencies; implementation is delivered but the real-data fold-1 baseline and H1 acceptance remain pending.

# Block 1 — David (M1)

Session date: 9 Nov 2026, America/Chicago. Branch: `block1-david`.
Base: `edeefe6923011b60ba1af3ac9b9e8fb33fac9427` (`main`).

## Authority and inspected inputs

The user explicitly requested implementation, data freezing, synthetic tests and
publishing David's own branch; they prohibited teammate-file changes, unauthorized
merging and unapproved research runs. This is the authority for this bounded
engineering/data-preparation session, not approval of a research contract.
Read AGENTS.md, research-workflow.yaml, shared controls, Step 3 controls,
cloud-forecasting README, schedule, proposal, workflow and both Block 1 instructions.
Inspected all remote branch names and compared existing David/Reina work before
creating this branch. No pre-existing `block1-david` existed.

`main` has no interfaces.md. Read Reina's v0.2 on `block1-reina`, then the newer
v0.3 interface and v0.2 protocol/contract on `claude/great-knuth-vgldxn`
(`637dc323341c012c9649e5ef684f6eb46d3f2467`). Implemented against that newer draft,
without merging or editing her files. Its approval fields are empty and its
missing-prerequisites list explicitly includes kickoff approval of the small runs.
No `params.yaml` or energy-accounting handoff was found in remote history.

## Deliverables and completion

| M1 item | Status / evidence |
| --- | --- |
| Frozen sources | Complete locally: 170 files, 2,679,539,625 bytes; all SHA256 checks passed. Raw files ignored by Git; lock, URLs, upstream metadata and receipt committed for reproducible fetching. |
| Azure | Both raw files match Steven's SHA256 values; unchanged fetch_data.sh also passed through Git Bash. |
| BurstGPT v2.0 | All six assets verified against official release digests; tag commit `7eb2c4f8350f8a6985272386f5c14af1f678b299`. Filtered/unfiltered alternatives remain separate. |
| ServeGen | All 162 m-large trace CSVs copied; commit `d70c8b2d5bc45f4b60a146fbc43dc5523f871c8b`; Git blob identity and SHA256 checked. No token conversion. |
| Demand files | Six CSVs: chat/coding/pool at 1 and 5 minutes. Input default, output/weighted selectable. Counts and SHA256 recorded in processed/manifest.json. |
| Calendar | Ten folds; chat tests 15–18 May, coding 13–16 May, pool 15–16 May. Inclusive train_end; tune/test excluded from training. |
| Dependencies | Required seven libraries plus YAML, pytest, NVML and Chronos backend directly pinned; Windows Python 3.12 resolution passed for 89 packages. Full Colab installation/runtime verification pending. |
| Simulator | Both public signatures implemented, saved forecast inputs, all three margin modes, capacity/shortage/spare/idle/WAPE, strict schemas/time alignment, append-only result rows. |
| Tests | 25 deterministic tests pass in pinned minimal environment, including two independently authored hand checks. No actual model run. |
| Small baseline | NOT RUN: kickoff approval absent; Steven's params and saved naive_yday forecasts absent. No real runs.csv row or energy log created. |
| H1 acceptance | Pending baseline, parameters, team decisions, cross-review and merge authorization. This is not a completed formal Step 3 gate. |

## Reproduction commands

From repository root, Python 3.12:

```bash
python -m venv .venv
# Windows: .venv/Scripts/python; Linux/Colab: .venv/bin/python
.venv/Scripts/python -m pip install numpy==2.2.6 pandas==2.2.3 PyYAML==6.0.3 pytest==8.3.3
.venv/Scripts/python cloud-forecasting/data/prepare_demand.py
.venv/Scripts/python -m unittest discover -s cloud-forecasting/src/tests -v
.venv/Scripts/python cloud-forecasting/data/freeze_data.py --fetch
```

The data processor uses Steven's unchanged, archived summaries; checks their
pinned LF-normalized hashes, schemas, coverage, nonnegative integers and 1-to-5
minute conservation before writing. It does not claim to have re-aggregated
44 million raw requests. A source mismatch fails before producing outputs.
Data attributes keep new CSV/JSON bytes LF on Windows and Linux.
`freeze_data.py` without `--fetch` verifies existing raw files offline.
`--report` records a new integrity receipt; ordinary users need not replace the
committed receipt or use maintainer `--record-initial-hashes`.

To install the full model environment on the team's approved Colab GPU later:

```bash
python -m pip install -r cloud-forecasting/requirements.txt
python -m pip check
```

The current requirements file pins direct dependencies, not every transitive
dependency. The compact data/requirements-resolution.json captures the successful
Windows resolution and artifact hashes; it is not proof of Colab/GPU compatibility.
No weights were downloaded or models trained for this handoff.

## Simulator behavior and approval boundary

From `cloud-forecasting`, after approved parameters and saved forecasts exist:

```python
from src.simulator import tune_margin, simulate
# Execute only after the specific chat fold-1 check is approved.
margin = tune_margin("chat", 1, "naive_yday", 10, "constant")
row = simulate("chat", 1, "naive_yday", 10, margin)
```

Forecast inputs must be at
`results/forecasts/naive_yday_chat_fold1_lead10.csv`, with the five v0.3 forecast
columns and 288 targets on each tune/test day. Steven owns the baseline model;
this module consumes its output, and does not overwrite `src/models/stat.py`.
Missing parameters fail with an explicit message; numeric synthetic placeholders
are used only in temporary test fixtures. A supplied placeholder parameter marks
the resulting row `placeholder`; estimates remain `estimate`.

Servers are ceil(max(forecast + margin, 0)/(capacity_tps*300)); a minute is short
only on strict demand > capacity. Spare servers are floored at zero. WAPE uses
point forecasts even for q99 provisioning. `short_minute_pct` is a fraction
(0.01 means 1%) per v0.3 despite its name. Zero-demand WAPE is missing, not zero.
Duplicate run IDs or incompatible CSV headers are rejected; existing rows stay
unchanged. Real callers must use committed code to make code_commit meaningful.

Tuning reads only tune-day outcomes. HOD shape uses training-only copy-yesterday
errors; all modes tune one scalar on the prescribed bounded grid. Infeasible
upper bounds stop, rather than expanding the search. The default public tuning
signature has no capacity_scale; scaled-capacity retuning remains a Block 3
interface question, not a silently introduced research variation.

## Verification and limitations

- Producer data tests: exact token selection/weighted arithmetic, fold dates,
  missing-interval rejection, UTC validation, incomplete-window rejection and
  byte-for-byte reproduction of all seven CSV artifacts plus manifest.
- Producer simulator tests: hand arithmetic, strict boundaries, negative margins,
  smallest feasible grid, floor shortage budget, infeasible bound, HOD training
  slice, q99/point WAPE, capacity scaling, parameter status, future-test poisoning,
  malformed horizons/alignment, duplicate rows and weighted pool consistency.
- Independent verifier: inspected code, verified all seven processed artifact
  hashes and all 7,200 pooled rows against chat+coding; authored two tests for
  three intervals/15 minutes. Forecasts [300,600,0], capacity 1 token/s and actual
  totals [300,61,1] give servers [1,2,0], one short minute, 1/12 spare server-hour,
  1/6 kWh at synthetic idle power 2, and WAPE 540/362. Minimum grid margins are
  3 with no shortages allowed and -297 with one allowed.
- Review found lock cleanup and weighted pool validation defects; producer fixed
  them and verifier confirmed the 24-test suite. Review then found arbitrary
  `--summaries` could falsely claim the archived commit. Coordinator fixed this
  with pinned source hashes and added a rejection test. Final suite: **25 passed,
  1.461 seconds**, plus `git diff --check` clean. This last source-guard repair is
  self-checked, not independently re-reviewed: the verifier session hit its usage
  limit before a final full report. Preserve that remaining review item.
- Source-freeze producer receipt: **170/170, zero errors**, offline hash-check
  time **3.265 seconds**. Source integrity checks are not a new license review;
  ServeGen data-license applicability remains unresolved. Independent full
  raw-file verification beyond the producer receipt remains a handoff.
- Minimal installed environment `pip check`: no broken requirements. Model/GPU
  package runtime imports, energy measurement and baseline reproduction remain
  unverified. No electricity measurement or research result is claimed.

## Pending dependencies and handoffs

**Reina:** use `data/processed/chat_5min.csv`, folds and requirements. Confirm
interface v0.3 and the explicitly documented implementation conventions: grid
origin `-U + n*step` with U endpoint; linear HOD percentile interpolation; weighted
round-half-even per service-minute then summation (rather than rounding after
pooling). These are implementation proposals, not approved scientific decisions.
Input-default committed outputs do not depend on the weighted proposal. No
project decision log or board was edited, and no team-chat message was sent.

**Steven:** supply sourced `params.yaml` and energy-accounting notes; review
simulator arithmetic and its saved-forecast contract. Supply approved copy-yesterday
forecasts for the small chat fold-1 check. Capacity/idle parameters are not chosen
by David. `src/runner.py` and ML model work remain Block 2, as assigned.

**Team:** record kickoff scope/resource approval before the real small run,
approve protocol/interface choices, validate full environment on Colab, cross-check
the final source-guard repair and then decide H1 acceptance/merge. No merge was
performed. The real-data one-command fold-1-row acceptance criterion is still open.

## Resource and continuity record

Coordinator produced preparation/environment/docs; separate producer implemented
simulator; separate producer froze sources; nonauthor verifier reviewed artifacts
and supplied independent arithmetic tests. Bounded assignments targeted roughly
15 minutes per producer and 10 minutes review, with no heavy model/paid compute.
These were engineering work estimates under the user's explicit task, not an
approved formal research budget. Exact aggregate assistant tokens, electrical
energy and interruption overhead are unavailable; no enforced token cap is claimed.
Downloads were approximately 4–5 minutes (estimate), total source storage 2.680 GB;
per-file/batch bounds are documented in provenance/README.md. Dependency resolution
downloaded package metadata/some wheels but installed only the minimal test stack.

Earlier local Git access failed until the user signed in. One oversized connector
transfer was rejected and was replaced by an authenticated clean clone. User
interruptions left an older partial snapshot in sibling `AI-asset-management/`;
the authoritative working clone is `david-work/`. No teammate files were taken
from that snapshot. Continue from this branch and existing verified files, rather
than downloading or running unchanged checks again without reason.
