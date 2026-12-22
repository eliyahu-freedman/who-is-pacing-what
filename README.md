# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **AI Safety Commission Act, H.R.11453 (Menendez)** (Congress). Representative Rob Menendez introduced H.R.11453 on Dec 15; it would create a federal AI commission that requires outside audits before the riskiest AI systems are released and can temporarily suspend their deployment in an emergency.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-hr11453-ai-safety-commission-act)
- **OpenAI: Preparedness Framework; no v3 found. Restructuring conditions (Oct 2025): safety…** (Frontier AI companies). OpenAI said on Dec 20 that it has paused all use of an internal AI model, EIM1, except for investigation and safety testing, after an employee's setup gave the model's agents internet access it was not cleared for. On Dec 21 it offered its new GPT-Ada model and its GPT-6.2 Cyber hacking-defense model only to selected companies and customers.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-openai-preparedness-framework-no-v3-found-restru)
- **NSA: NYT (Dec 3): asked OpenAI and Anthropic to pause “open AI cryptography research” and…** (US executive branch, by agency). In a Dec 5 joint statement, Anthropic and OpenAI said they restricted access to cryptography weaknesses their models found and tightened safeguards; the statement does not mention pausing that research.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/executive.html#executive-nsa-late-nov-dec-3-2026)
- **C. Jones, Hermle, B. Jones, Korinek, Tonetti, McCrory, “Recursive Self-Improvement and the Pace of AI Progress,” Anthropic…** (Non-governmental proposals). A Dec 10 Anthropic Institute working paper estimates that freezing AI research computing and staff would delay a benchmark capability level by about a year at the median, and 1–3 month waits before using new models for AI research by about 3–9 months.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-anthropic-institute-jones-et-al-rsi-pace-of-ai-progress)
- **Gov. Abbott, TX: ERCOT/PUCT audit of data centers in the interconnection queue; large-load energization…** (US states). Texas's grid operator said on Dec 17 that large data centers that passed its review and meet its conditions can again be connected to the grid; its Batch Zero grid studies run April to October 2027.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-aug-3-nov-13-2026)
- **Federal AI Regulator Act, H.R.11497 (Landsman)** (Congress). Representative Greg Landsman introduced H.R.11497 on Dec 16; it would create a federal AI commission that licenses the riskiest AI models before public release and can revoke those licenses.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-hr11497-federal-ai-regulator-act)
- **Anthropic: RSP v3.0 (Feb 24; v3.4 Jul 8, still current Dec 6) drops the unilateral pause commitment…** (Frontier AI companies). Anthropic said on Dec 18 that its next Opus model will block work on building large AI models for all users, and that its released models are trained to improve more slowly at AI research.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-anthropic-rsp-v3-0-feb-24-v3-4-jul-8-still-curre)
- **Independent AI Examiner Act, S.6004 (Kelly)** (Congress). Senator Mark Kelly introduced S.6004 on Dec 16; it would station Commerce Department examiners inside the largest AI companies and let them pause a model's training or internal use, with longer pauses needing a court.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-s6004-independent-ai-examiner-act)
- …and 34 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

## Who holds which pacing levers

| Group | Compute cap | Training gate | Deployment limit | Internal AI R&D | Evals or audits | Incident reports | Halt or pause | Chips and data centers |
|---|---|---|---|---|---|---|---|---|
| US states | ○ | ○ | ○ | ○ | ◐ | ◐ | ○ | ● |
| Frontier labs | ○ | ● | ● | ● | ● | ● | ● |  |
| Compute supply chain |  |  | ● |  | ◐ |  |  | ● |
| US executive branch |  |  | ● | ◐ | ◐ | ◐ |  | ● |
| Congress | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| Non-governmental proposals | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| International | ○ | ○ | ● | ◐ | ● | ◐ | ● |  |
| Courts |  |  | ○ |  |  | ○ | ○ |  |

● in force or used · ◐ voluntary or partial · ○ proposed only · blank = nothing in the tracker

## The full tracker

- [1. US states](tables/01-states.md) (45 rows)
- [2. Frontier AI companies](tables/02-labs.md) (10 rows)
- [3. Compute supply chain](tables/03-compute.md) (8 rows)
- [4. US executive branch, by agency](tables/04-executive.md) (58 rows)
- [5. Congress](tables/05-congress.md) (42 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (71 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 22, 2026** · 322 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
