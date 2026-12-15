---
name: research-report-writing
description: Write, revise and check a research report or paper with Reina's team, from plan to final formatting. Use in Step 5 (synthesis) of the research workflow whenever a final report, paper, or results write-up is drafted or revised, when Reina asks to make text clearer or "more reader friendly", or when teammates divide checking of a draft. Distilled from what worked on "The Carbon Cost of Reliability" (CMSC 29520, graded 200/200).
---

> **What this file is for:** a reusable writing procedure for research reports, distilled from what Reina proposed while writing the CMSC 29520 final report; evidence in `cloud-forecasting/report/writing-proposals.md`. **New (15 Dec 2026).** To use it in another project, copy this folder into that repository's `.claude/skills/`.

# Research report writing

People decide; the AI drafts, proposes and checks. Offer 2–3 options with a recommendation when wording or structure is a judgment call, and accept that Reina may reject all of them and give her own structure.

## 1. Plan before drafting

1. Collect the assignment's requirements (instructor's guidelines, template, length, deadline) and write a plan against them before any prose. Get Reina's approval of the plan.
2. Name the two audiences: the people the research itself is for, and the grader or reviewer (by name if known). State the aim: they should understand the work, be convinced of its value to the area they care about, and feel its honesty and criticality.
3. Fix the target length as a range, and treat it as a ceiling on padding, not a quota: every added paragraph must serve the aim.

## 2. Give every section one job

1. Follow research-paper conventions for what each section does (introduction, related work, data, methods, results, discussion, limitations, conclusion). Only the lessons section may deviate.
2. Write a function map: one line per section and subsection saying what it does for the reader and how it leads to the next. Use it to find overlap (for example an introduction "approach" paragraph that repeats Methods) and trim.
3. Methods describe the test design only. No results, no hints of results. Each design choice states its reason.
4. Results lead. Project history ("how the question changed") belongs in the lessons, not the introduction.
5. Open with a short context (about half a page) that says why the problem matters, with the environmental or societal stake stated early and backed by sourced numbers. Keep visions and extensions to one plain sentence until their own section.
6. When a term like "scope" or "contribution" is used, check how published papers in the field use it.
7. Drop template boilerplate the assignment does not ask for (e.g. CCS concepts, keywords).

## 3. Write for a newcomer

- The abstract is for first-time readers: a vivid, concrete opening sentence, then question, method, main numbers, and limits.
- No internal records in the printed text: no decision IDs, board rows, relay, ledgers, or repository history.
- No AI wording. Avoid: "fixed before results were viewed", "declared", "pre-registered", "holds", "verdict", "robustly", "labelled as such", "explicit setting", "sourced", "could not be read", "where the cost is decided", "dominate". At the start of a revision pass, list every such phrase across the article and fix them together.
- Caveats like "added after seeing the main results" appear in at most two places, where they matter most.
- Prefer everyday words to jargon ("servers", not "fleet"). Tell it from a real actor's side (the provider, the customer).
- Formulas: give each metric a formula, but display only the essential ones; say the rest in words.
- Treat "too abstract", "i dont understand this", "this reads awkward" as signals: rewrite that sentence concretely, with the mechanism and the actor visible, and offer options.
- Delete any sentence whose job in the argument nobody can name ("do we care about this?").

## 4. Check every claim against the work

- Each number traces to a results file and is checked by someone who did not write it.
- New sentences in the abstract or conclusion are traced to results before they stay.
- Descriptions of methods match what the code actually did; when Reina asks "is it just X?" or "did we really do Y?", check the code or data before answering.
- Claims about outside practice (prices, products, industry behaviour) are checked against sources and narrowed if the source does not say it.
- Report both outcomes the study measured (e.g. electricity and carbon), not just the easier one.
- Credit is exact: "proposed" vs "designed" vs "ran".
- State assumptions plainly where something was assumed rather than modelled (e.g. customer response).

## 5. Check as a team

1. Build an evidence walkthrough: the article paragraph by paragraph with its source and check on the side, editable in place, rebuilt after every change.
2. Divide checking by section, not by page. Each person is responsible for the paragraphs assigned to them; shared sections (lessons) belong to the team; each person writes or approves their own contribution sentence.
3. Working order per checker: run the AI check prompt first, then check by hand.
4. A checked paragraph stays with its checker across edits. If checked text is trimmed, archive it so no check is lost.
5. Read progress from actual ticks and edits, not from status messages.

## 6. Finish

- Place floats next to the text that cites them; fix overfull lines.
- Rebuild, confirm zero undefined references, and republish the walkthrough.
- Submission is a human action. Never submit on anyone's behalf.
