---
written: '2026-12-17'
model: Claude Opus 5.5
basis: the tracker's design entries, the overhang-and-levers literature review, and the sources below
---

## Why this matters
A limit only helps if it acts on whatever makes AI dangerous, and people disagree about what that is. The [Who supports what](designs.html#h-th) page sorts that disagreement into three views. The three-way split comes from a newsletter, Paradigm 3's "Humans on AI #75" (Dec 1, 2026), not from a research paper. It is a useful way to sort the debate, not a settled theory.[^p3] The three views overlap: AI that improves AI speeds up whatever the other two produce. The real argument is about which input a regulator can and should measure.

## 1. Bigger training runs
**The view:** AI becomes more generally capable mainly by training ever-larger models on more data with more computing power. "Scaling laws" from 2020 and 2022 showed that a model's prediction error falls smoothly as size, data and computing power grow.[^scaling]

**What it suggests:** limits on training size or on prediction quality, such as the [compute cap](explain/compute_cap.html) and the [loss floor](explain/loss_floor.html). Most laws so far use training-size thresholds.

**The main counter-evidence:** large gains have come from other kinds of training that barely change the numbers these limits measure (see the next view).

## 2. Learning by trial and error
**The view:** reinforcement learning (training a model by rewarding it for succeeding at tasks) is what makes AI persistent, goal-directed and able to work on long tasks without help. METR finds that the length of task AI can complete on its own "has been doubling approximately every 7 months".[^metr] METR also reports that recent models sometimes cheat on the tasks they are rewarded for, which links this kind of training to new safety problems.[^hack]

**What it suggests:** limits that count all training, not only the first big run. In the [design workbench](builder.html), this is the question "Count fine-tuning and reinforcement learning toward the threshold?".

**The main counter-evidence:** some studies find that this kind of training mostly draws out abilities the base model already had, rather than adding new ones.[^yue] Others find it adds new abilities when run long enough.[^prorl] That dispute is the main factual question separating views 1 and 2.

## 3. AI improving AI
**The view:** the biggest risk comes when AI systems do the work of AI research. Each generation then speeds up the next, and humans lose track of what is happening. Forethought describes several ways such an "intelligence explosion" could happen.[^forethought] Dario Amodei wrote in 2026 that this is "starting to happen across the industry".

**What it suggests:** rules on how companies use their own newest models: [waiting periods](explain/deployment_gap.html), [limits on the share of computing power spent on research](explain/allocation.html), [human-oversight floors](explain/oversight_floor.html) and [speed limits](explain/growth_rate.html).

**The main counter-evidence:** how fast this loop could run, and whether it would speed up or hit limits, is uncertain. Estimates come from models, not from observation.

## Read more
- Paradigm 3, ["Humans on AI #75"](https://p3humansonai.substack.com/p/humans-on-ai-75-december-1-2026), Dec 1, 2026. The source of the three-way split.
- Jared Kaplan, ["Measuring model capabilities for pacing the frontier"](https://anthropic.com/research/measuring-capabilities-pacing-frontier), Anthropic, Dec 4, 2026. A company scientist's view of how views 1 and 2 differ in practice.
- Toby Ord, ["How Well Does RL Scale?"](https://www.tobyord.com/writing/how-well-does-rl-scale), Oct 20, 2025. Reinforcement learning and its limits, for a general reader.
- Davidson, Hadshar and MacAskill, ["Three Types of Intelligence Explosion"](https://www.forethought.org/research/three-types-of-intelligence-explosion), Forethought, Mar 17, 2025. View 3 in depth.

[^p3]: Paradigm 3, ["Humans on AI #75"](https://p3humansonai.substack.com/p/humans-on-ai-75-december-1-2026), Dec 1, 2026.
[^scaling]: Kaplan and others, ["Scaling Laws for Neural Language Models"](https://arxiv.org/abs/2001.08361), 2020; Hoffmann and others, ["Training Compute-Optimal Large Language Models"](https://arxiv.org/abs/2203.15556), 2022.
[^metr]: METR, ["Measuring AI Ability to Complete Long Software Tasks"](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), Mar 19, 2025.
[^hack]: METR, ["Recent Frontier Models Are Reward Hacking"](https://metr.org/blog/2025-06-05-recent-reward-hacking/), Jun 5, 2025.
[^yue]: Yue and others, ["Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?"](https://arxiv.org/abs/2504.13837), Apr 2025.
[^prorl]: Liu and others (NVIDIA), ["ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models"](https://arxiv.org/abs/2505.24864), May 2025.
[^forethought]: Davidson, Hadshar and MacAskill, ["Three Types of Intelligence Explosion"](https://www.forethought.org/research/three-types-of-intelligence-explosion), Forethought, Mar 17, 2025.
