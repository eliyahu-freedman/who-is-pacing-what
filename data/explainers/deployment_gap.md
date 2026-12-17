---
written: '2026-12-17'
model: Claude Opus 5.5
basis: the tracker's design entry and the sources listed under Read more
---

## The idea in brief
When an AI company finishes training a new model, it can use that model inside the company to help build the next one. This rule makes the company wait a set number of days before doing so. It is also called a waiting period or a lag rule.

## Why internal use matters
The newest AI is used first inside the companies that build it, often well before the public sees it. Apollo Research's 2025 primer on this "internal deployment" found that its governance "appears absent".[^apollo] As AI does more of the work of AI research, each new model can speed up the making of the next. People call this loop recursive self-improvement. A wait puts a minimum gap between one generation and the next. Toby Ord's analysis shows why that matters: runaway growth needs the time between generations to shrink toward zero, and a fixed wait stops it from doing so.[^ord]

## How it would work
The rule counts from a set point, such as the end of training or the last change to a model's weights (the numbers that make up a trained model). Until the wait is over, the model may not be used to make AI more capable. Customers may or may not be allowed to use it during the wait, depending on the version. California's SB 27 counts the days from when a model's weights "were last changed", and the number of days is still blank in the bill (see [the bill details](designs.html#deployment_gap)).

## Where the idea came from
The AI Futures Project's August 2026 plan proposed that "AI R&D can only be conducted or assisted by AIs that were trained at least 9 months ago."[^aifp] In November 2026 Dario Amodei, Anthropic's chief executive, proposed a legal waiting period "set at perhaps 60 to 90 days initially", which he called "a control rod". He also said Anthropic would wait 14 days on its own as an experiment.[^dario] The AI Futures Project replied that 60 to 90 days is a good first step but too short.[^lifland]

## What it would slow, and what it would not
It acts on the [AI-improving-AI view](explain/theories.html) of risk, and does little against the other two: companies can still train bigger models during the wait. Gould and Bostock used the AI Futures Project's model to estimate that a 60-day wait would delay superintelligence by about 126 days. A wait after every release, rather than only before internal research use, would delay it by about 3 years.[^gb]

## The main objections
- **Abilities build up out of sight.** Brach-Neufeld argues a wait "would cause capabilities to build up without real world feedback on alignment".[^bn]
- **When does training end?** Brach-Neufeld also notes it is "quite difficult to determine where to draw the line as to what constitutes the end of training."[^bn] He still judges the rule "a significant improvement over the status quo".
- **Short waits do little.** If the wait is short compared with how often new models arrive, the total delay is small (see Gould and Bostock).
- **Checking it.** An outsider has to be able to tell which model a company's researchers are using, which needs reporting on how computing power is used.

[^apollo]: Stix and others (Apollo Research), ["AI Behind Closed Doors"](https://arxiv.org/abs/2504.12170), Apr 16, 2025.
[^ord]: Toby Ord, ["The Dynamics of Intelligence Explosions"](https://www.forethought.org/research/the-dynamics-of-intelligence-explosions), Forethought, Aug 28, 2026: "one cannot have singular growth unless the generation time rapidly approaches zero."
[^aifp]: AI Futures Project, ["How to pace the US frontier"](https://blog.aifutures.org/p/how-to-pace-the-us-frontier), Aug 5, 2026.
[^dario]: Dario Amodei, ["We Must Pace the Frontier, Part 2"](https://darioamodei.com/post/we-must-pace-the-frontier-part-2), Nov 2026.
[^lifland]: Eli Lifland, ["Reacting to Dario's 'We Must Pace the Frontier, Part 2'"](https://blog.aifutures.org/p/reacting-to-darios-we-must-pace-the), Dec 1, 2026.
[^gb]: Gould and Bostock, ["A 60-day waiting period would delay ASI by only 126 days"](https://lesswrong.com/posts/r5o4GpEXfdahWuTFm/a-60-day-waiting-period-would-delay-asi-by-only-126-days), LessWrong, Dec 2, 2026.
[^bn]: Brach-Neufeld, ["Downsides of a Mandatory Training-to-Internal Deployment Gap"](https://www.lesswrong.com/posts/h2xMiGsQQRKabKdrh/downsides-of-a-mandatory-training-to-internal-deployment-gap), LessWrong, Oct 5, 2026.
