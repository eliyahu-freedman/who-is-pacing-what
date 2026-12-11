---
row: states-ca-ab-1-assure-act-bauer-kahan
written: '2026-12-11'
model: Claude Opus 5.5
basis: the tracker row, its linked sources and related rows
---

## What it is
AB 1, the ASSURE Act, was introduced by Assemblymember Rebecca Bauer-Kahan on Dec 7, 2026, the first day of California's 2027–28 session, co-sponsored by Secure AI Project and Encode AI ([author's release](https://bauer-kahan.asmdc.org/assure-act-ai-safety-standards-uniform-review-and-enforcement-act)). It amends SB 53, California's existing frontier-AI transparency law.

Its core is **state-assigned embedded evaluators**. For large frontier developers (over $100M a year in frontier spending), the state's Office of Emergency Services (OES) assigns evaluators who work inside the company with access to staff, compute and models, rotate after three years, and can be removed only by the state. The developer "cannot internally use or release the model until the evaluator's report is filed with OES" (release). It adds 24-hour incident reports and lets OES issue emergency orders, including to "stop working on, using, or releasing a frontier model."

## What it would pace
- **Deployment limit and evals:** no release, and on the release's wording no internal use either, before an evaluator's report is filed.
- **Halt or pause:** OES emergency orders to stop work on, use of or release of a model.
- **Incident reports:** 24 hours, and one hour for imminent risk of death or serious injury.
- **Internal AI R&D:** indirectly. The bill text treats recursive self-improvement outside an evaluation as a catastrophic risk and requires "active and continuous human oversight," but it sets no limit on how much AI-driven research a lab can do.

## How it compares
- It is the evaluator-centred counterpart to California's other Dec 7 bill, the [Keeping Human Control of AI Act](states.html#states-ca-keeping-human-control-of-ai-act-becker), which instead limits *compute* for frontier R&D.
- Its embedded evaluators resemble the federal [MONITOR Act](congress.html#congress-monitor-act-s-5856-schiff) (≥2 licensed monitors per lab) and [SAFE AI](congress.html#congress-safe-ai-act-discussion-draft-beyer-jacobs-maloy), but here the lab pays its own evaluator at "a reasonable market rate," while SAFE AI pays verifiers from a fund. The lab cannot choose or fire the evaluator, which softens that issuer-pays problem.
- It builds on the [auditor registry](states.html#states-ca-sb-813-ab-1405-verification-organizations-and) California enacted in September.

## What to watch
- Blanks to be filled in: the property-damage threshold and penalty percentages.
- Whether the release gate is read to cover internal R&D use, where AI-driven AI research happens. The bill text ties the gate to use that "could foreseeably affect a third party."
- Emergency orders have no written time limit or exit rule.
- As an urgency bill it needs a two-thirds vote.
