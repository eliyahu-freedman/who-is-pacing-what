---
written: '2026-12-17'
model: Claude Opus 5.5
basis: the tracker's design entry and the sources listed under Read more
---

## The idea in brief
A capabilities ceiling draws a line at a dangerous ability, not at a size. One example is meaningfully helping someone make a biological weapon. Others are carrying out serious cyberattacks, doing AI research on its own, or evading human control. Models are tested for these abilities. If a model crosses a line, the company must stop training or releasing it, or hold it back until stronger protections are in place. It is one of the most widely backed approaches in the tracker.

## How it would work
Holden Karnofsky's short summary: "If an AI model has capability X, risk mitigations Y must be in place."[^karnofsky] The parts are:
- a list of dangerous abilities (the "red lines" or "thresholds");
- tests ("evaluations") run during and after training;
- the protections each level requires, such as stronger security for the model's weights;
- a commitment to pause if the protections are not ready.

Most AI companies now publish a policy of this kind: Anthropic's Responsible Scaling Policy, OpenAI's Preparedness Framework and Google DeepMind's Frontier Safety Framework. Bills would make such rules binding. California's AB 1, for example, requires a company to "Promptly suspend the use and release of a frontier model" in some cases (see [the bill details](designs.html#capability_ceiling)).

## Where the idea came from
A 2023 paper led by Google DeepMind argued that testing for extreme risks should guide "responsible decisions about model training, deployment, and security."[^shevlane] Later that year METR described "responsible scaling policies": a policy that "specifies what level of AI capabilities an AI developer is prepared to handle safely with their current protective measures".[^metr] At the May 2024 Seoul summit, AI companies pledged that "In the extreme, organisations commit not to develop or deploy a model or system at all, if mitigations cannot be applied to keep risks below the thresholds."[^seoul] In 2025 a Global Call for AI Red Lines asked governments to agree red lines with "robust enforcement mechanisms" by the end of 2026.[^redlines]

## What it would slow, and what it would not
It can act on all [three views of where risk comes from](explain/theories.html), depending on which abilities are listed. A line at "doing AI research by itself" targets AI improving AI directly. It slows nothing until a line is crossed, so supporters see it as cheap, and critics see it as late.

## The case for it
It targets the danger itself, not a rough stand-in like computing power. Dario Amodei prefers this approach to limits on computing power "because it more directly incentivizes making models safer, rather than merely slowing the development of models that may or may not be safe."[^dario]

## The main objections
- **Tests miss things.** Apollo Research: "Just because a model didn't show a capability in our eval does not mean it doesn't have this capability".[^apollo] Karnofsky makes a similar point himself.
- **Models can hide abilities.** Research on "sandbagging" shows models can be made to underperform on purpose during tests.[^sandbag]
- **Who decides?** In most current versions the company sets its own lines, runs its own tests and judges the results. The tracker's [scoring rubric](about.html#rubric) asks whether someone independent decides.
- **Pent-up progress.** If only release is stopped while research continues, Larsen and Dean (AI Futures Project) argue that know-how builds up behind the line.

[^karnofsky]: Holden Karnofsky, ["If-Then Commitments for AI Risk Reduction"](https://carnegieendowment.org/research/2024/09/if-then-commitments-for-ai-risk-reduction), Carnegie Endowment, Sep 13, 2024.
[^shevlane]: Shevlane and others, ["Model evaluation for extreme risks"](https://arxiv.org/abs/2305.15324), May 24, 2023.
[^metr]: METR, ["Responsible Scaling Policies (RSPs)"](https://metr.org/blog/2023-09-26-rsp/), Sep 26, 2023.
[^seoul]: ["Frontier AI Safety Commitments, AI Seoul Summit 2024"](https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024/frontier-ai-safety-commitments-ai-seoul-summit-2024), May 21, 2024.
[^redlines]: [Global Call for AI Red Lines](https://red-lines.ai/), Sep 2025.
[^dario]: Dario Amodei, ["We Must Pace the Frontier, Part 2"](https://darioamodei.com/post/we-must-pace-the-frontier-part-2), Nov 2026.
[^apollo]: Apollo Research, ["The Evals Gap"](https://www.apolloresearch.ai/blog/evalsgap), Nov 11, 2024.
[^sandbag]: van der Weij and others, ["AI Sandbagging"](https://arxiv.org/abs/2406.07358), Jun 2024.
