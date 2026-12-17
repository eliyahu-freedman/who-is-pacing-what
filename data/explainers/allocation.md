---
written: '2026-12-17'
model: Claude Opus 5.5
basis: the tracker's design entry and the sources listed under Read more
---

## The idea in brief
Instead of capping how big one training run may be, this rule caps the **share** of a company's computing power that may go to building more capable AI. The rest must go to serving customers or to safety work. The same rule can be written either way: a cap on capabilities research, or a floor on everything else.

## How it would work
Each covered company reports how its computing power was used: training and testing new models, running products for customers, safety research. Outside auditors check the reports. The share spent on making AI more capable may not go above a set percentage. In the AI Futures Project's fullest version, by Larsen and Dean, the cap is around 15–20%.[^ld] California's SB 27 leaves the percentage blank for now (see the bill details on [Who supports what](designs.html#allocation)).

## Where the idea came from
The first version was voluntary. In July 2023 OpenAI said it was "dedicating 20% of the compute we've secured to date over the next four years" to a safety team.[^oai] In May 2024 Fortune reported that "OpenAI never fulfilled its commitment".[^fortune] The idea came back in 2026 as a way to set the pace of AI. The AI Futures Project's August 2026 plan, "How to pace the US frontier", proposed a minimum share for serving customers and a minimum for safety.[^aifp]

## What it would slow, and what it would not
Its supporters' main argument is that it acts on all three [views of where risk comes from](explain/theories.html). It limits big training runs, trial-and-error training and AI doing AI research alike, because all of them use computing power counted as capabilities work. Larsen and Dean estimate that a 15% cap starting in January 2027 "would delay the intelligence explosion by a year", and they say a year is probably not enough on its own.[^ld]

## The case for it
It slows research itself, not only the final product, so less unused know-how builds up behind the limit. It scales with the company, and a share is easier to check than a judgment about what a model can do. Lifland's proposal for verified disclosures describes how auditors could check the numbers.[^vcad]

## The main objections
- **Drawing the line.** Someone has to decide what counts as "capabilities" work. Westover and Sheffield suggest counting everything as capabilities work except a closed list of exempt uses.[^ws]
- **Cheating.** Larsen and Dean themselves note that "the stricter the limit, the greater the incentive to cheat".[^ld]
- **Unused chips.** Computing power held back from research can be turned to it later. The AI Futures Project calls such idle capacity "dry tinder".[^aifp]
- **It may not help if safety research doesn't work.** Li Gan's formal model finds that safety floors help most when safety research is productive. Rules that only slow research can raise risk when it is not.[^gan]
- **A share or a fixed amount?** Felix Moses argued for a fixed cap instead, then updated the post to say he had changed his mind.[^moses]

[^ld]: Larsen and Dean (AI Futures Project), ["Pacing AI via Compute Reallocation"](https://blog.aifutures.org/p/pacing-ai-via-compute-reallocation), Nov 18, 2026.
[^oai]: OpenAI, ["Introducing Superalignment"](https://openai.com/index/introducing-superalignment/), Jul 5, 2023.
[^fortune]: Jeremy Kahn, [Fortune](https://fortune.com/2024/05/21/openai-superalignment-20-compute-commitment-never-fulfilled-sutskever-leike-altman-brockman-murati/), May 21, 2024.
[^aifp]: AI Futures Project, ["How to pace the US frontier"](https://blog.aifutures.org/p/how-to-pace-the-us-frontier), Aug 5, 2026.
[^vcad]: Eli Lifland, ["Verified Compute Allocation Disclosures"](https://blog.aifutures.org/p/verified-compute-allocation-disclosures), Nov 10, 2026.
[^ws]: Westover and Sheffield, ["How should we define 'capabilities activities' for the purpose of pacing?"](https://blog.redwoodresearch.org/p/how-should-we-define-capabilities), Redwood Research, Nov 17, 2026.
[^gan]: Li Gan, ["Risk Ceilings and Development Deadlines"](https://arxiv.org/abs/2610.11093), Nov 2026.
[^moses]: Felix Moses, ["Against Compute Reallocation"](https://www.lesswrong.com/posts/TCvngNB5eSJ8jkEtQ/against-compute-reallocation), LessWrong, Nov 20, 2026.
