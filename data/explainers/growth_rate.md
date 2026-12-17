---
written: '2026-12-17'
model: Claude Opus 5.5
basis: the tracker's design entry and the sources listed under Read more
---

## The idea in brief
Most limits set a ceiling: AI may not get past a certain point. A growth-rate bound sets a speed limit instead: AI may keep improving, but no faster than a set pace. Dario Amodei put it as "Some kind of 'speed limit' on the rate of recursive self-improvement (RSI)", meaning AI that helps build better AI.[^dario1]

## Why a speed and not a level
The fear behind this approach is less about any one level of ability and more about change too fast for people to respond. That could mean safety research, institutions and the public falling behind, or AI improving itself faster than humans can check. Eth and Davidson suggest that "AI companies could intentionally avoid developing systems which would speed up AI software progress, across the entire field of research, beyond some threshold pace (e.g. 5x the recent pace of software progress)".[^ed]

## How it would work
A speed limit needs an agreed measure of ability that can be tracked over time. One candidate is METR's measure of how long a task AI can complete on its own. METR found that this length "has been doubling approximately every 7 months for the last 6 years."[^metr] A rule could forbid companies from going faster than a set pace on such a measure, or limit the inputs that drive the pace. In practice the speed limit is often enforced through another tool. Amodei's proposed waiting period would "function as a control rod that limits the speed of the AI automation loop".[^dario2] See [the waiting-period explainer](explain/deployment_gap.html).

A related idea is "breakout time". Connor Williams proposes setting the pause line far enough below danger that it would take a rogue actor a long time to cover the remaining distance. The tracker records him as wanting that time kept at two to three years at least.[^cw]

## In the bills
Lawmakers have so far given regulators the power to set a rate limit, not set one themselves. California's SB 27 lets the regulator "Limit the level or rate of advancement of frontier model capabilities". The SAFE AI Act draft lets developers set "bounds on the rate of growth in capabilities or on inputs to the development of frontier models".[^safe] Because the draft allows either one, a limit on inputs (such as computing power) could stand in for a true rate limit. See [the bill details](designs.html#growth_rate).

## The main objections
- **No agreed measure.** A speed limit is only as good as its measure of ability, and none is agreed yet.
- **Gaming.** The AI Futures Project warns that "Companies might try to game the specific metric of capabilities if they would like to progress faster".[^aifp]
- **It may not stop a dangerous level.** A slow climb still reaches the top eventually, so supporters usually pair a speed limit with a ceiling.
- **Few written treatments.** The idea appears in essays and bills, but the tracker has found no full paper on how a rate limit would be set and checked.

[^dario1]: Dario Amodei, ["We Must Pace the Frontier"](https://darioamodei.com/post/we-must-pace-the-frontier), Sep 2026.
[^ed]: Daniel Eth and Tom Davidson, ["Will AI R&D Automation Cause a Software Intelligence Explosion?"](https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion), Forethought, Mar 26, 2025.
[^metr]: METR, ["Measuring AI Ability to Complete Long Software Tasks"](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/), Mar 19, 2025.
[^dario2]: Dario Amodei, ["We Must Pace the Frontier, Part 2"](https://darioamodei.com/post/we-must-pace-the-frontier-part-2), Nov 2026.
[^cw]: Connor Williams, ["AI breakout time: a mechanism for an enforceable AI pause"](https://www.lesswrong.com/posts/BWDdSLbntJeQtZQxb/ai-breakout-time-a-mechanism-for-an-enforceable-ai-pause), LessWrong, Sep 5, 2026.
[^safe]: SB 27, §22757.22(a)(2)(A); [SAFE AI Act discussion draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf), §203(b)(1).
[^aifp]: AI Futures Project, ["How to pace the US frontier"](https://blog.aifutures.org/p/how-to-pace-the-us-frontier), Aug 5, 2026.
