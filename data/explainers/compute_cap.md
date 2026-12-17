---
written: '2026-12-17'
model: Claude Opus 5.5
basis: the tracker's design entry and the sources listed under Read more
---

## The idea in brief
A compute cap sets a maximum on the amount of computing work that may go into training one AI model. Computing work is counted in "operations" (or FLOP): the number of basic calculations the chips perform during training. Laws already use these numbers as triggers. A US executive order in 2023 asked for reports on models trained with more than 10^26 operations, and the EU AI Act gives extra duties to models above 10^25.[^eo] A cap goes further: above the line, training is not allowed at all, or only with permission.

## How it would work
A government (or a treaty) picks a number. Companies report the size of each training run. Any run above the number is banned, or needs a licence. Some versions have tiers. A 2023 proposal by davidad had a lower line that triggers oversight and a higher line where training is banned by default.[^dav] A 2025 treaty draft from MIRI's Technical Governance Team sets three tiers, from monitoring at 10^22 to a ban at 10^24.[^miri]

## Where the idea came from
In March 2023 an open letter from the Future of Life Institute asked for a six-month pause on training systems "more powerful than GPT-4". That line was set by ability, not by a number. A week later Eliezer Yudkowsky called in TIME for a ceiling on "how much computing power anyone is allowed to use in training an AI system", which would "move it downward over the coming years to compensate for more efficient training algorithms."[^yud]

## What it would slow, and what it would not
A cap acts most directly on the view that bigger training runs drive risk (see [the three views](explain/theories.html)). It does less against the other two views. Much recent progress comes from training after the main run, such as reinforcement learning (training by trial and error), and from AI systems helping with AI research. A cap on one run's size does not touch those unless it is written to.

## The case for it
Training size is easy to define and hard to hide: very large runs need large data centers and specialised chips. Heim and Koessler argue that training size is "considerably more suitable than other proposed metrics to serve as an initial filter", but "should not be used in isolation".[^hk]

## The main objections
- **Training gets cheaper every year.** The same ability needs less computing work over time, so a fixed cap lets through more and more. This is why Yudkowsky and others want the cap to fall over time, which over the long run pulls ever-smaller computers into the rule.
- **Size is a rough guide to ability.** Sara Hooker argues that thresholds "as currently implemented, are shortsighted and likely to fail to mitigate risk."[^hooker]
- **Ways around it.** Pistillo and Villalobos list fine-tuning, reusing or enlarging existing models, and heavy use of a model after training as routes that "could constitute a legal loophole".[^pv]
- **Pent-up progress.** If chips keep being built while training is capped, a large jump could follow when the cap is lifted. People often call this an "overhang".

## Open questions
Who lowers the number, and how often? Does fine-tuning count toward the limit? Should a cap apply to each company's total computing power, not only to single runs? The [design workbench](builder.html) lets you try these choices.

[^eo]: Executive Order 14110 (Oct 30, 2023) used "greater than 10^26 integer or floating-point operations" as a reporting trigger; it was revoked on Jan 20, 2025. EU AI Act, Article 51, uses 10^25 and lets the Commission change it.
[^dav]: davidad, ["Compute Thresholds: proposed rules to mitigate risk of a 'lab leak' accident during AI training runs"](https://www.lesswrong.com/posts/Zfk6faYvcf5Ht7xDx), LessWrong, Jul 22, 2023.
[^miri]: Scher, Abecassis, Barnett and Abeyta, ["An International Agreement to Prevent the Premature Creation of Artificial Superintelligence"](https://arxiv.org/abs/2511.10783), Nov 13, 2025.
[^yud]: Eliezer Yudkowsky, ["Pausing AI Developments Isn't Enough. We Need to Shut it All Down"](https://time.com/6266923/ai-eliezer-yudkowsky-open-letter-not-enough/), TIME, Mar 29, 2023.
[^hk]: Heim and Koessler, ["Training Compute Thresholds: Features and Functions in AI Regulation"](https://arxiv.org/abs/2405.10799), May 2024.
[^hooker]: Sara Hooker, ["On the Limitations of Compute Thresholds as a Governance Strategy"](https://arxiv.org/abs/2407.05694), Jul 2024.
[^pv]: Pistillo and Villalobos, ["Defending Compute Thresholds Against Legal Loopholes"](https://arxiv.org/abs/2502.00003), Jan 2025.
