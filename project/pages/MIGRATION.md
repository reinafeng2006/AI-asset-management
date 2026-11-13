> **What this file is for:** the checklist for moving this project's AI pages and scheduled task to another Claude account (for example an enterprise account), and the backups that make it possible. **New (13 Nov 2026):** created at Reina's request; the repo itself moves with GitHub, but the pages, their stored data and the scheduled task belong to the Claude account that made them.

# Moving to another Claude account

## What moves by itself

The GitHub repository holds everything else: code, data, Phase A results, decisions D1–D72, the issue register, `project/board.md`, the study guide source (`project/explainers.json`), the relay rules and the three agents in `.claude/agents/`. A new account only needs access to the same GitHub repository (connect GitHub and install the Claude GitHub App for `reinafeng2006/AI-asset-management`).

## Backups in this folder (13 Nov 2026)

| Item | Old address | Backup |
| --- | --- | --- |
| Board page | https://claude.ai/artifact/WoXhAJ4m3YKEX7CnjrXHnH | [board.html](board.html) (page body as published, version of 13 Nov); text source is `project/board.md` |
| Study page | https://claude.ai/artifact/1QqKMBKYKgd2TTKe9ks5ii | page rebuilt by `python project/automation/build_explainers.py <out.html>`; stored data in [data/study-page/](data/study-page/progress/) (3 progress records; 0 notes) |
| H1 checklist page | https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy | [h1-checklist/index.html](h1-checklist/index.html); stored data in [data/h1-checklist/](data/h1-checklist/decisions/) (`decisions`, `history`). Its decisions are also recorded in D52 |
| Daily analyst task | `trig_01BBtJeRv7BqEnbGGGDYvJA8` | [../automation/scheduled-analyst-prompt.md](../automation/scheduled-analyst-prompt.md) |

The stored data refers to people by opaque IDs (`u_…`) that only mean something inside the old account; in a new account the people tick again.

## Steps in the new account, in order

1. **Connect GitHub** and give the new account access to `reinafeng2006/AI-asset-management` (and its Claude GitHub App).
2. **Republish the board page** from `project/pages/board.html` (a Claude session in the new account can publish it as a new page). Note the new link.
3. **Republish the study page:** run `build_explainers.py` to a file and publish it with the same database capability (`db` with rules: `progress` read view / write owner, `progress/{self}` write interact, `notes` read view / write interact; plus `user`). Optionally write the old progress records back.
4. **Republish the H1 checklist page** only if it is still needed (its decisions are already in D52).
5. **Change the links** to the new pages in `AGENTS.md` (page-view rule and "Who explains it" rule), `project/explainers-url.txt`, `README.md`, `project/board.md`, `project/automation/README.md` (step 8, board page) and `project/automation/scheduled-analyst-prompt.md`. Run `python project/automation/check_all.py`, commit and push.
6. **Recreate the daily analyst task** with the saved prompt and schedule, **with the repository attached as a source of the task** (see below), then **delete the old task** in the old account so it does not run twice.
7. Share the new pages with David and Steven.

## Known problem with the scheduled task (13 Nov)

The first run (13 Nov, 09:02 Chicago time) stopped without doing anything: the scheduled session started without the repository and could not clone it (GitHub refused, no credentials, no tool to attach the repo). **Fix:** in the task's settings on claude.ai/code, add `reinafeng2006/AI-asset-management` as a source, so it is cloned when each session starts and the agents load. This applies to the current task and to any recreated one.
