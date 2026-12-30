---
row: proposals-jurkovic-against-safety-case-based-pacing
written: '2026-12-30'
model: Claude Opus 5.5
basis: the tracker row, its linked source and related rows
---

## What it is
On Dec 29, 2026, Nikola Jurkovic published "[Against safety case based pacing](https://www.lesswrong.com/posts/5fsK2ZgdYiFucWEco/against-safety-case-based-pacing)" on LessWrong. It describes safety case based pacing as "a regime where, before each model is trained, there is a safety case for why that training will be safe," usually reviewed by "a third-party evaluator with employee-level access" who could "stop a training run." Its central claim: "While safety cases seem valuable as a supplement to pacing, they are extremely flawed as a primary pacing mechanism." It is a blog post, not a bill: it names no enforcing body, cap size or lag length.

## What it would pace
The post argues about which mechanism should pace AI progress at companies. Its main reasons against relying on safety cases:
- "They are difficult to consistently enforce across companies," because the arguments are subjective and reviewers may differ.
- More standardised safety cases would reflect less of what risk staff actually think.
- The science of alignment and control safety cases is young.
- "Without government intervention, companies will likely have a hard time agreeing on evaluators."
- "Using safety cases as a primary pacing mechanism would likely cause massive algorithmic overhangs": progress from small experiments that could arrive all at once if a model is approved or the regime ends.

Its recommendation to companies: "Use an input-based pacing mechanism as the primary one, such as an AI R&D compute cap or AI R&D deployment lags," and have safety cases "gate specific training runs and deployments on top of the input-based pacing mechanism," built on company-wide "risk reports." On a government-mandated regime, the author says: "I’m somewhat less worried about the scenario where the California government mandates safety case based pacing" than about a federal one.

## How it compares
- [OpenAI](labs.html#labs-openai-preparedness-framework-no-v3-found-restru) said on Dec 22 that "every research job at OpenAI involving inference must be covered by an approved safety case before it can run." The post quotes this.
- [Westover and Sheffield](proposals.html#proposals-westover-sheffield-safety-case-based-pacing-is-n) made a similar case on Nov 30, warning of inconsistent judgments, and proposed stop-gaps such as a 6-month lag before AI research use.
- [Sam Marks](proposals.html#proposals-sam-marks-why-i-like-input-controls) argued on Dec 17 for "input controls" (compute caps and deployment lags). The post says it "basically" agrees with him.
- [AI Futures Project (Larsen and Dean)](proposals.html#proposals-ai-futures-project-larsen-dean-pacing-ai-via-com) proposed one concrete input cap: 15% of computing power for capabilities research.

## What to watch
- Whether OpenAI or other companies change how much weight safety cases carry in their pacing.
- Whether California takes up safety-case review or input caps.
- Whether the author later gives a cap size or lag length: the post sets neither.
