---
row: proposals-hardwired-pause-working-group-feasibility
written: '2026-12-15'
model: Claude
basis: the tracker row, its linked sources and related rows
---

## What it is
On Oct 9, 2026, the Working Group on AI Pause Feasibility, organized by William Fithian and Wesley H. Holliday of UC Berkeley, released [“The Feasibility of a Hardwired Pause of Frontier AI Training”](https://hardwired-pause.ai/paper.html) (current version 1.0.2, Oct 26). It is an academic study, not a bill. It asks whether a pause is feasible in “pause-willing futures”, where US and Chinese leaders would pause if they could trust others to do the same; it does not judge whether a pause is desirable or likely.

Its [abstract](https://hardwired-pause.ai/abstract.html) concludes that a hardwired pause “would be feasible to implement now or in the near future, if world leaders wanted to pause”. The [executive summary](https://hardwired-pause.ai/executive-summary.html) sets four conditions for a pause of a decade or more: governed chip manufacturing, shared information to find pre-pause chips, inference-only chips built in time, and post-pause training-efficiency gains no faster than before the pause.

## What it would pace
- **Training:** no new models above a ceiling (illustrative 13B parameters), including post-training.
- **Chips:** training-capable chip production halted or sharply cut; a global census and licensing of existing chips.
- **Deployment:** inference only on a whitelist of existing models, increasingly on chips that cannot practically train; the switch is estimated at under five years.

A treaty authority would keep per-state compute ledgers and run inspections. The report proposes an initial term of, for example, ten years with renewals, and says it would be “premature to name technical conditions” for lifting the pause.

## How it compares
- The [hardware throttles](verification.html#verification-hardware-throttles) row already cites this report. The report itself conditions the decade on the four conditions above and estimates the pause would be about half as durable if efficiency gains ran at 2.7x a year.
- [MIRI's draft agreement](proposals.html#proposals-miri-tgt-international-asi-agreement) also caps training under a US–China coalition but adds limits on AI research; the hardwired pause sets no research limits and replaces chips instead.
- [AI 2040: Plan A](proposals.html#proposals-ai-futures-project-ai-2040-plan-a) imagines a 2029 US–China deal; the report draws on its verification plan for monitoring the remaining chips.
- [GovAI's embedded evaluators](proposals.html#proposals-govai-charnock-verifying-frontier-ai-pause-claim) verify company-declared pauses; this design relies on government chip accounting.

## What to watch
- Whether any government takes up the design. The report expects most countries whose heads of state signed the September 2026 [“Call for Control of Frontier AI Models”](international.html#international-22-23-signatories-netherlands-led) would take part.
- New versions of the report, and progress on inference-only and model-specific chips.
- Independent estimates of training-efficiency gains, on which the decade depends.
