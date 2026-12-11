# Scoring rubric for pacing proposals (version 2, Dec 11, 2026)

Each proposal is scored on 11 design criteria and 3 readiness criteria, 0–2 each, or "?" when the text is silent
(silence counts as 0 in totals). Design is out of 22, readiness out of 6. Every numeric score must rest on a
verbatim quote (≤40 words) from the primary text, with its URL.

Version 2 adds four criteria (D8–D11) and revises D3, D6, D7, R3 and the China flag, drawing on the evaluation
factors used by the AI Futures Project and Zvi Mowshowitz in their 2026 pacing posts (a memo of their criteria, with
quotes, is kept by the maintainer). Version 1 had D1–D7 and R1–R3, with design out of 14.

## Design (0–2)

- **D1 Acts on AI-driven AI research.**
  - 2 = directly limits, delays or gates AI-automated AI research or self-improvement (e.g. a compute-share cap, a wait before new models build the next, a ban).
  - 1 = indirect (reporting or monitoring of it, or a general capability limit that also catches it).
  - 0 = does not touch it.
- **D2 Independent of the company.**
  - 2 = the trigger or pause decision is made outside the company (government, independent regulator, court).
  - 1 = the company decides but with mandatory outside review or verification.
  - 0 = the company assesses itself.
- **D3 Checkable without the company's own judgment.**
  - 2 = compliance can be checked by outsiders: either from objective measures (computing power, dates, logs), or by independent evaluators making the judgment calls.
  - 1 = partly.
  - 0 = rests on the company's own assessment.

  (v1 said "without lab judgment"; independent evaluators' judgment now counts in favour.)
- **D4 Hard to get around**, judged at the proposed setting (the stricter the limit, the stronger the incentive to evade).
  - 2 = covers affiliates and partners, internal use, fine-tuning and reinforcement learning, and models under any size threshold where it matters, with enforceable rules.
  - 1 = clear loopholes.
  - 0 = voluntary or easily evaded.
- **D5 Checks on whoever pulls the brake.**
  - 2 = due process, court or independent review, orders that expire, published reasons, a sunset or anti-favouritism limits.
  - 1 = some.
  - 0 = none.
- **D6 Has a defined exit.**
  - 2 = states the conditions for ending or relaxing the limit, and who confirms they are met.
  - 1 = some exit (a sunset, or stated conditions with no one to confirm them).
  - "?" = silent.

  (Costs moved to D7 and D10; sharp releases are judged in D9.)
- **D7 Legible, with low side costs.**
  - 2 = simple to understand and run, and little burden on activities that pose no risk.
  - 1 = moderate.
  - 0 = complex or heavily burdens unrelated activity.

  A measure is not marked down for being costly to the frontier companies it targets: real cost can be a credible signal of commitment. (v1: "Low cost and legible".)
- **D8 Real slowdown.** How much, and how durably, it would delay the arrival of AI that can automate AI research (not just the next model).
  - 2 = a published estimate of more than about 6 months, or 1–6 months plus it slows the rate of progress (not just shifts it) or can be dialled up to a full stop.
  - 1 = a published estimate of 1–6 months, or the text makes a clear case for a substantial slowdown without an estimate.
  - 0 = less than a month.
  - "?" = no basis to judge.
- **D9 Overhang and leakage.** What happens to progress during and after the limit. Score one point for each of these, up to 2:
  - (a) limits the build-up of unused algorithmic progress (not only training or deployment);
  - (b) relaxes gradually rather than all at once;
  - (c) pairs the limit with security to stop banked progress or weights leaking or being stolen;
  - (d) closes routes around it, such as small models, outsourcing, distillation or other firms.
- **D10 Side effects.** Count the following problems; 2 = none, 1 = one, 0 = two or more:
  - squeezes or forbids safety research, or has a safety carve-out broad enough to relabel capability work as safety;
  - creates an incentive to rush releases or skip fixes;
  - pushes effort toward less visible or riskier training;
  - concentrates power over AI in few hands without checks;
  - imposes a large burden on uses that pose no risk.
- **D11 Enforcement and teeth.**
  - 2 = penalties large enough to deter frontier companies (revenue-scaled fines, injunctions, criminal liability for deliberate violation) and independent verification starting within about 12 months of the obligation.
  - 1 = smaller civil penalties, or strong penalties with verification starting later.
  - 0 = no penalties, or disclosure only.

## Readiness (0–2), as of the scoring date

- **R1 Binding status.**
  - 2 = in force.
  - 1 = introduced bill or formal proposal by an authority that could adopt it.
  - 0 = research proposal, essay, or unintroduced draft.
- **R2 Political vehicle.**
  - 2 = an active vehicle likely to move.
  - 1 = a vehicle exists but is stalled, minority-only or early.
  - 0 = none.
- **R3 In time.**
  - 2 = could bind within about 6 months of adoption, or companies could adopt it voluntarily now.
  - 1 = 6–18 months.
  - 0 = later than about 18 months, or it needs a treaty first.

  Judged against the risk window: published estimates put a real chance on AI that can automate AI research arriving in 2027. (v1: "Time to start".)

## Not scored

- **Stack role:** gauge (measures), limit, brake, referee (independent decider or verifier), exit.
- **Flags:**
  - `needs_china_cooperation` (true if it only works with China's participation);
  - `us_lead_effect`: "may shrink", "unclear", or "holds or grows (paired with security)". This is the effect on the US lead over China given current security; domestic pacing can still slow China, which fast-follows and distills;
  - `antitrust_exposure` (requires company-to-company coordination).
