> **What this file is for:** a record of what Reina proposed while the final report was written (11–12 Dec 2026), grouped by theme, with her words and what each proposal changed in the report. It is the evidence behind the reusable writing skill in [`.claude/skills/research-report-writing/SKILL.md`](../../.claude/skills/research-report-writing/SKILL.md). **New (15 Dec 2026):** built from her messages in the report-writing session; quotes are verbatim (typos kept), dates are UTC.

# What Reina proposed when writing the final report

The report ("The Carbon Cost of Reliability") was drafted by Reina's AI assistant and revised in about 30 hours, then graded 200/200. These are Reina's own proposals during that time. Proposals by David and Steven came in as page edits and are not listed here.

## 1. Goal and audience first

| When | Proposal (her words) | What it changed |
| --- | --- | --- |
| 11 Dec | "before writing it up, give me a plan according to what are required by the professor" | The report plan was written against the course requirements before any drafting |
| 11 Dec | "the goal of the report is to get submitted as a college assignment for sustainability and computing course … phrased for our target audience (the ones that our research itself target) and the professor Andrew A. Chien … to understand and get convinced of the value of our research to the area that they care about, let them feel our honesty and criticality" | Became writing rule 6 in [README.md](README.md): lead with results, show why they matter, be honest about limits |
| 11 Dec | "the sections in the report, except for the lessons part, should generally align with research paper conventions in terms of the definition and functions of each section" | Full review of every section against paper conventions |
| 11 Dec | "i dont think 'how the question changed' section is actually needed … it should be a bit more result-oriented" | Project history moved out of the introduction into the lessons |

## 2. Structure: every section has one job

| When | Proposal | What it changed |
| --- | --- | --- |
| 11 Dec | "maybe give half a page to writing up the context of the problem in the start" | A short context opening before the introduction |
| 11 Dec | "plz list out the functions of each section, how they contribute to the flow of the article … don't overlap too much"; "include also the functions of the subsections" | A function map of all sections and subsections; three trims followed |
| 11 Dec | "is it just a summary of methods? … what function does it serve"; "will there be too much overlap with methods section?" | The introduction's approach paragraph was rewritten to set up the method, not repeat it |
| 12 Dec | "it is only test design. no results should be playing around. recheck"; "reevaluate against research paper conventions of methods section" | Methods kept only the test design; a results table moved to Results |
| 11 Dec | "focus and scope might be misunderstood … refer to existing research papers to see its actual definition" | The scope paragraph was checked against how published papers use the term |
| 11 Dec | "we are aiming for 10 pages at least" then "evaluate their contributions to our goal. make sure they are not added for no reason" | Length was a target only for content that served the goal |
| 11 Dec | "do we really need CCS concepts and keywords" → "remove both" | ACM boilerplate the course did not ask for was dropped |

## 3. Motivation and value

| When | Proposal | What it changed |
| --- | --- | --- |
| 11 Dec | "mention the environmental impact as our research motivation earlier in the context section … state how it is a problem, just to approve the value of our research focus" | Environmental cost moved to the second paragraph of the context |
| 11 Dec | "visualize the electricity waste … compare it to something that ppl can feel"; then "i dont mean this way. discard those" and "do we have more data supporting the idle servers issue directly?" | Everyday comparisons were dropped; sourced data on idle AI servers was used instead |
| 11 Dec | "add also our 愿景 of a smarter energy distribution"; then "maybe just keep it vague and shorter so the audience gets the rough idea" | One short sentence on the vision, details left to the extension section |

## 4. Language a reader understands

| When | Proposal | What it changed |
| --- | --- | --- |
| 11 Dec | "the article shouldn't use ai phrasings like 'rule, fixed, ...'"; "list the AI phrasings across the article" | Banned-word list (writing rule 2 in [README.md](README.md)) and a full pass |
| 11 Dec | "stop referring to decisions records that are made from the past... the report is for submission" | No decision IDs or internal records in the printed text (rule 1) |
| 11 Dec | "we don't need to repeatedly emphasize the fact that we 'added this after seeing the main results', just preserve this in at most two most important places" | Rule 3 |
| 11 Dec | "make the abstract starting sentence more vivid"; "abstract is for new comers" (12 Dec) | New abstract opening; abstract rewritten for first-time readers |
| 11 Dec | "replace the word fleet with some term that is used more by humans" | Plainer terms throughout |
| 12 Dec | "phrase it in a more supplier central way? to make it sound more human" | The extension opens from the provider's point of view |
| 12 Dec | "this is too abstract"; "i dont understand this"; "this reads awkward"; "this is not clear enough" | Each flagged sentence was rewritten concretely, usually from 2–3 offered options |
| 11 Dec | "make sure the formulas are easy to read, and the centered ones are actually essential so that they dont haunt the readers"; "make S_t formula more reader friendly. decide if it should be included in language or an explicit formula is needed" (11 Dec) | Metric formulas added, with only the essential ones displayed |

## 5. Every claim checked against the work

| When | Proposal | What it changed |
| --- | --- | --- |
| 11 Dec | "this might not be true. are these services actually stating their different levels of reliability…" | A claim about providers' service tiers was checked and narrowed |
| 11 Dec | "did we research on extra carbon per step, or is it only electricity" | Carbon per step was added where the report only gave electricity |
| 11 Dec | "proposed no, designed yes. it was proposed by our instructor" | Credit in the contributions corrected |
| 12 Dec | "is this new to the abstract"; "is it from our results" | New abstract sentences were traced to results before staying |
| 12 Dec | "the six dirtiest hours that are not among the six cleanest / is it just the six dirtiest?"; "did we really consider discarding the clean hours" | Policy descriptions corrected to what the code did |
| 12 Dec | "do we care about this"; "why do we need that rule" → "then just drop it" | Sentences with no job in the argument were deleted |
| 12 Dec | "state also the reason behind the choice" | Each design choice in Methods gives its reason |

## 6. Reasoning she added to the content

| When | Proposal | What it changed |
| --- | --- | --- |
| 11 Dec | "why are we insisting on P1 and disregarding P2. isn't P3 the most reasonable one?" and her reasoning from the carbon and forecasting viewpoints (19:42) | P3 (charge hours where demand × carbon is highest) became the main pricing policy, with the reasons set out |
| 11 Dec | "how did you evaluate P1, P2, and P3. did you model ppl's behaviors or is it just plain induction" | The report states that customer response is assumed, not modelled |
| 11 Dec | Ways a price change reaches customers given subscriptions, how customers notice it, long-term effects; "keep developers and consumers" | The table of how a clean-hour price could reach each customer group |
| 12 Dec | "we will figure out different ways (including different ways of pricing) to shift demands … maybe we can get price elasticity somewhere or model it" | Future work item on comparing pricing designs and measuring elasticity |
| 12 Dec | "we dont regret changing the focus … because of our insufficient knowledge of the market"; restructure into "research the market" and "check the data and set parameters" | Lessons §9.2 restructured into these two |

## 7. How the team checked it

| When | Proposal | What it changed |
| --- | --- | --- |
| 11 Dec | "generate an artifact that copies the article and goes page by page with corresponding reference / evidence printed on the side" | The evidence walkthrough page |
| 11 Dec | "update the artifact whenever there's an update in the article"; "make each paragraph shown in the artifact editable" | Walkthrough rebuilt on every change; in-page edits applied back to the LaTeX |
| 11 Dec | "maybe ai prompts we generated first and then human check second?" | Each teammate ran an AI check first, then checked by hand |
| 11 Dec | "divide the checking work not by pages but by sections" | Checking split by section owner |
| 11 Dec | "everyone's responsible for the paragraphs they are assigned, rather than their previous roles"; "the lessons shouldn't be assigned to a single member" | Rule 5 |
| 11 Dec | "the checked parts of mine should always stay mine"; "make sure that the checked contents are recorded if some parts of them are trimmed" | Checks kept with their checker across edits; trimmed checked text archived |
| 11 Dec | "did he walk through his parts manually"; "did he edit anything" | Progress was read from actual checks and edits, not reports |
