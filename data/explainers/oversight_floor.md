---
written: '2026-12-17'
model: Claude Opus 5.5
basis: the tracker's design entry and the sources listed under Read more
---

## The idea in brief
As AI systems take on more of the work of AI research, this rule sets a minimum level of human supervision over that work. The strongest form bans AI from improving AI without people directing and approving it. Weaker forms require a set level of oversight, measured on a scale.

## Where the idea came from
In March 2024 scientists from China and the West, meeting in Beijing at the International Dialogues on AI Safety, agreed a red line: "No AI system should be able to copy or improve itself without explicit human approval and assistance."[^idais] In 2025 Apollo Research pointed out that the riskiest use, AI doing AI research inside the companies, is where governance "appears absent".[^apollo]

## How it would work
The bills in the tracker take three approaches:
- **A blanket duty.** California's AB 1 requires a company to "Maintain active and continuous human oversight of the frontier model, including during the frontier model's research, development, assessment, use, and release."
- **Graded levels.** The SAFE AI Act draft requires "specified levels of meaningful human oversight", rated on a scale. One factor in the scale is whether "the volume and velocity of outputs permit a human supervisor to substantively assess, understand, or verify each distinct automated action."
- **Reporting only.** California's SB 27 sets no floor. It requires companies to report how much computing power their AI uses "without human direction or approval for that specific activity".[^bills]

See [the bill details](designs.html#oversight_floor).

## The technical side
Research on "AI control" asks how a small amount of trusted human work, plus weaker AI models that can be trusted, can watch over a stronger model that may not be trustworthy.[^control] This is the main body of work on how oversight could keep up when AI works faster than people can read.

## What it would slow, and what it would not
It acts only on the [AI-improving-AI view](explain/theories.html) of risk. Its effect on speed depends on how strict it is. A rule that every action must be checked by a person would slow AI research a great deal. A rule that only requires "monitoring" may slow it hardly at all.

## The main objections
- **People can't keep up.** Studies of human review of government algorithms find that "people are unable to perform the desired oversight functions."[^green]
- **Rubber stamps.** The EU’s data protection supervisor describes "meaningful" oversight as "active involvement that improves the quality of the decisions taken by the system". A rule that does not require this may get only a formal sign-off.[^edps]
- **Hard to check from outside.** An inspector would need to see how a company's AI systems are actually run day to day, which is why some proposals pair this with outside evaluators working inside the company. The Cambridge group in the tracker proposes embedded auditors and monitoring that can shut systems down (see [Who supports what](designs.html#oversight_floor)).

[^idais]: International Dialogues on AI Safety, ["IDAIS-Beijing, 2024"](https://idais.ai/dialogue/idais-beijing/), Mar 2024.
[^apollo]: Stix and others (Apollo Research), ["AI Behind Closed Doors"](https://arxiv.org/abs/2504.12170), Apr 16, 2025.
[^bills]: AB 1 §22757.12.3(b)(2); [SAFE AI Act discussion draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf) §203(b)(2) and §501(e); SB 27 §22757.20.
[^control]: Greenblatt, Shlegeris, Sachan and Roger, ["AI Control: Improving Safety Despite Intentional Subversion"](https://arxiv.org/abs/2312.06942), Dec 2023.
[^green]: Ben Green, ["The Flaws of Policies Requiring Human Oversight of Government Algorithms"](https://arxiv.org/abs/2109.05067), Computer Law & Security Review, 2022.
[^edps]: European Data Protection Supervisor, ["TechDispatch #2/2025: Human Oversight of Automated Decision-Making"](https://www.edps.europa.eu/data-protection/our-work/publications/techdispatch/2025-09-23-techdispatch-22025-human-oversight-automated-making_en), Sep 23, 2025.
