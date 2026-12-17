---
written: '2026-12-17'
model: Claude Opus 5.5
basis: the tracker's design entry and the sources listed under Read more
---

## The idea in brief
Language models learn mainly by predicting the next word in huge amounts of text. "Loss" (or "perplexity") measures how wrong those predictions still are: the lower the loss, the better the model predicts. A loss floor would forbid training any model whose loss goes below a set level. It limits the result of training, not the computing power spent on it.

## Why loss
Since 2020, "scaling laws" have shown that loss falls in a smooth, predictable way as models, data and computing power grow.[^kaplan2020] That makes it one of the few numbers about a model that can be forecast before training. Unlike a cap on computing power, a loss limit does not get weaker as training gets more efficient, because it limits how good the model gets, not what it took to get there.

## Where the idea came from
The tracker found no policy proposal for a loss limit before November 2026. On Nov 22, 2026, OpenAI's chief scientist Jakub Pachocki proposed "common limits, based on perplexity and other measurements, that developers are committed to not crossing" until tools for monitoring AI behaviour reach a set milestone.[^pachocki] Microsoft's Mustafa Suleyman voiced support the same day (see [Who supports what](designs.html#loss_floor)).

## What it would slow, and what it would not
It acts on the [bigger-training-runs view](explain/theories.html) of risk. Pachocki himself names the main gap: "chain-of-thought reasoning does not reduce perplexity achieved by the model, even though it leads to a drastic increase in capabilities." Training by trial and error (reinforcement learning) and AI doing AI research would not be limited.

## The main objections
- **Loss misses a lot.** Anthropic's Jared Kaplan wrote that "Loss misses a lot about what makes models capable", and that "If pretraining is capped and RL isn't, labs will do more RL."[^kaplan]
- **Pent-up progress.** Kaplan also warns of progress building up behind the limit: "These gains would accumulate, and capabilities could jump as soon as the limit was lifted or ignored."[^kaplan]
- **Not comparable across companies.** Loss depends on how a model splits text into pieces and on the test text used. In the discussion of Zvi Mowshowitz's post, David Manheim argued that a shared limit could favour one company over another.[^zvi]
- **Gaming.** A company can choose how and when it measures the reported loss.
- **Better, but not best.** An AI Futures Project analysis judged that a perplexity limit "would be good, but less good than other pacing proposals".[^aifp]

## Open questions
No one has yet proposed how an outsider would check a company's loss figures, or which test text all companies would use. Kaplan suggests that a fixed waiting period and capability measures could be used together.

[^kaplan2020]: Kaplan and others, ["Scaling Laws for Neural Language Models"](https://arxiv.org/abs/2001.08361), Jan 2020.
[^pachocki]: Jakub Pachocki, ["Perplexity and Intelligence"](https://openai.com/index/perplexity-and-intelligence/), OpenAI, Nov 22, 2026.
[^kaplan]: Jared Kaplan, ["Measuring model capabilities for pacing the frontier"](https://anthropic.com/research/measuring-capabilities-pacing-frontier), Anthropic, Dec 4, 2026.
[^zvi]: Zvi Mowshowitz, ["OpenAI Shares Perplexity As Measure of Intelligence"](https://www.lesswrong.com/posts/63Jz9KEikesjYXqjS/openai-shares-perplexity-as-measure-of-intelligence), LessWrong, Nov 30, 2026, and comments.
[^aifp]: Larsen, Lifland and Westover, ["Analysis of limiting pre-training perplexity"](https://blog.aifutures.org/p/analysis-of-limiting-pre-training), AI Futures Project, Dec 2, 2026.
