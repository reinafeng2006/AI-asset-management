> **What this file is for:** the file map of the cloud forecasting study: which file to open for each kind of question, grouped by what it is used for. **New (12 Nov 2026, D57):** rewritten as a file map after the repo restructure; the Block 1 start-up docs and the brainstorm moved to `archive/`, and background surveys to `background/`.

# Cloud forecasting study — file map

For where the project stands, see the [board](../project/board.md). The question and the three options are summarised in [models.md](models.md).

## The method (frozen once the first approved run starts)

| File | Open it to… |
| --- | --- |
| [protocol.md](protocol.md) | See the research protocol: design, folds, winner rule, what is reported and in what order |
| [models.md](models.md) | See every forecasting model: inputs, structure, training, outputs, which option it stands for (checked against the code) |
| [interfaces.md](interfaces.md) | See exact file formats and function signatures shared by the code |
| [definitions.md](definitions.md) | Check what each term means and where its limits are |
| [params.yaml](params.yaml) | See the external numbers (capacity, idle power, `w`) with sources |
| [sources.md](sources.md) | One short list of every outside source: data, numbers, models, papers |
| [notes/energy-accounting.md](notes/energy-accounting.md) | See how the forecasters' own electricity is counted and labelled |

## Code and data

| Location | What is there |
| --- | --- |
| [src/](src/) | `simulator.py`, `runner.py`, `headroom.py`, `common.py`, `models/` (ML and Chronos-2; `stat.py` to come), `trials/`, `tests/` |
| [data/](data/README.md) | Demand series and folds (in git), provenance, checksums, scripts to fetch and rebuild |
| [checks/](checks/) | Small descriptive checks behind decisions (e.g. the token check cited in definitions.md) |
| [requirements.txt](requirements.txt) | Pinned dependencies |
| `results/` | Run outputs (written by the runner) |

## Open work and reviews

| File | Open it to… |
| --- | --- |
| [meetings/pre-block2-review.md](meetings/pre-block2-review.md) | See the live issue register the relay works from |
| [meetings/h1-2026-11-10.md](meetings/h1-2026-11-10.md) | Look up H1 decision IDs (D-M, D-IN, D-m, D-AP, D-P) cited by the protocol and the code |
| [notes/h1-protocol-walkthrough.md](notes/h1-protocol-walkthrough.md) | See the independent Step 2 walkthrough the contract cites (B- and M-findings) |
| [notes/block1-reina.md](notes/block1-reina.md), [notes/block1-steven.md](notes/block1-steven.md) | Block 1 notes still cited by the code and `params.yaml` (Chronos-2 trial steps; capacity source) |

## Plans and deliverables

| File | Open it to… |
| --- | --- |
| [schedule.md](schedule.md) | See hard deadlines H1–H5 and what each block delivers |
| [meetings/h2-meeting-2026-11-17.md](meetings/h2-meeting-2026-11-17.md) | Run the 17 Nov meeting: pre-work per person, agenda, draft Phase B decision (D79), H3 decision, deck and speech split |
| [meetings/meeting-pack-2026-11-17.md](meetings/meeting-pack-2026-11-17.md) | Send the pre-meeting messages, give each person's AI its prompts, run the 17 Nov agenda, prepare speeches for 19 Nov |
| [alignment-guide.md](alignment-guide.md) | Go through together on screen in the meeting (about 16 minutes plus a 5-minute check): 14 short screens in plain words, with appendices for numbers, a plain-words-to-project-terms table and likely questions |
| [meetings/phase-b-colab-instructions.md](meetings/phase-b-colab-instructions.md) | Run Phase B on Colab: who runs what, setup, exact commands, checkpoint after every group, disconnects, what to report |
| [checkin-2026-11-19.md](checkin-2026-11-19.md) | Prepare the 19 Nov check-in |
| [proposal.md](proposal.md), [submission/](submission/README.md) | Read the final proposal (v1.3) and its submitted formats |

## Background and evidence from the proposal week

| File | Open it to… |
| --- | --- |
| [workflow.md](workflow.md) | See the original end-to-end model sketch (now specified by protocol.md and models.md; kept because the protocol cites it) |
| [data-review-checklist.md](data-review-checklist.md) | See the checks of numbers and sources the protocol cites (items 1, 3, 6, 7, 15) |
| [background/other-traces.md](background/other-traces.md) | See non-Microsoft demand traces (Alibaba ServeGen for the Block 3 extension) |
| [background/industry-practice.md](background/industry-practice.md) | See how large providers forecast capacity |
| [background/forecasting-tools.md](background/forecasting-tools.md) | See which libraries and pre-trained models supply each forecaster |

Older material (Block 1 start-up docs, the original multi-agent proposal, the brainstorm that chose the question, the bread project) is in [../archive/](../archive/README.md).
