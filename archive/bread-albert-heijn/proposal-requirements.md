# Proposal requirements and fix list

v2.0 · 2026-11-02 · replaces v1.0. Required content is from the course guidelines (D15). The draft is [proposal.md](artifacts/proposal/proposal.md) v1.0.

## Does the draft cover what the course asks?

| Required | Where in the draft | Covered? |
| --- | --- | --- |
| Team name, members, emails | Header | **No** — placeholders |
| Idea in one paragraph, background, related work, why it's possible | §1 | Yes, with claims to check (below) |
| What data we need, how we'll get it | §2 | Yes |
| What analysis we'll do | §3 | Yes |
| Where creativity is needed | §4 | Yes |
| How we'll know we succeeded; expected benefit | §5 | Yes |
| Major steps, timeline with dated milestones | §6 | Yes |
| What the results will look like | §7 | Yes |
| What a red team would say about the method | §8 | Yes |
| Two pages | — | **Check** — about 1,300 words plus two tables; the old budget was ~1,130 words and one table |

## Fix list

Before the 5 November freeze. Tick when done.

- [ ] **Header:** THE CHILI · Reina Feng (reinafeng2006@uchicago.edu) · Steven Zhang (stevenz66@uchicago.edu) · David Lee (djlee2@uchicago.edu).
- [ ] **Focus change:** one sentence saying the focus differs from our 23 October submission, and why.
- [ ] **Length:** cut to two pages in the submission format.
- [ ] **§1 "Every link … is measured on real data or taken from a published source":** the bake rule is our assumption and the emission factor's boundary is unconfirmed. Soften.
- [ ] **§1 "As far as we know, no study links …":** no search was done for this. Search, or soften to "we have not found".
- [ ] **§1 related work:** Huber & Stuckenschmidt (2017, 2020, 2021) and Wang et al.'s "about 7%" have been seen only through summaries ([data register](artifacts/inputs/data-availability.md) S14, S16). Check years and the figure against the papers, or cite more cautiously.
- [ ] **§2 Favorita:** fields (BREAD/BAKERY family, unit_sales, onpromotion) come from third-party descriptions; the table already says "to be confirmed". Keep that wording.
- [ ] **§2 water factors:** sources identified but not read ([accounting inputs](artifacts/inputs/accounting-inputs.md) §11). Keep "values to verify".
- [ ] **Instructor questions** for 5 November, if any.

## Optional, not decided

- **National illustration.** Multiply the per-kg result by the derived 220–290 million kg/yr band ([data register](artifacts/inputs/data-availability.md) §3.2), clearly labelled as a rough range. The draft currently reports relative changes only.
- **Bigger-model rung and diminishing returns.** Add a large pre-trained forecasting model; report what each step up buys in waste avoided versus extra computing, scaled by Albert Heijn's ~1 billion forecasts a day. Drafted in [proposal-v1.1-changes.md](artifacts/proposal/proposal-v1.1-changes.md).
