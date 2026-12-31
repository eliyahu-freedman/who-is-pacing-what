# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **Nikola Jurkovic, “Against safety case based pacing,” LessWrong** (Non-governmental proposals). Researcher Nikola Jurkovic argued on Dec 29 that AI companies' safety arguments should not be the main way to pace AI, and that caps on computing power or waiting periods for AI research should come first.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-jurkovic-against-safety-case-based-pacing)
- **Alek Westover, “Thoughts on Anthropic's Waiting Period Pilot,” LessWrong** (Non-governmental proposals). Researcher Alek Westover proposed on Dec 28 that AI companies' waiting periods before using new models should cover all work that makes AI more capable and apply to more models than Anthropic's pilot did.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-westover-thoughts-on-anthropic-waiting-period-pilot)
- **Google DeepMind: Frontier Safety Framework v3.1 (Apr 17), with Tracked Capability Levels.** (Frontier AI companies). Google DeepMind said on Dec 27 it has started adding safeguards to its latest Gemini models to block their use in weakening widely used encryption, and updated its usage policy to prohibit it.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-google-deepmind)
- **FY27 NDAA AI provisions, H.R.8800 / S.4784** (Congress). The Senate failed, 56 to 42, to end debate on taking up the fiscal 2027 defense bill, S.4784, on Dec 20; the bill lapses on Jan 3 if not enacted.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-fy27-ndaa-ai-provisions-h-r-8800-s-4784)
- **AI Risk Evaluation Act, S.2938 (Hawley, Blumenthal)** (Congress). The congressional record shows a Senate Homeland Security committee hearing on the AI Risk Evaluation Act, S.2938, on Sept 30, 2026; the bill had not moved since its introduction in Sept 2025.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-ai-risk-evaluation-act-s-2938-hawley-blumenthal)
- **RI, KY, NH, NM AGs (bipartisan): Suit in US District Court for RI vs OpenAI, Anthropic, Google/Alphabet, Meta, SpaceX…** (US states). The four states' request for a court order pausing high-risk AI asks for a fast-tracked hearing and is backed by 133 exhibits, including sworn statements from experts and former AI company staff.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-dec-16-2026-ri-ky-nh-nm-ags-high-risk-ai)
- **Export Controls Modernization Act of 2026, S.6088 (Cotton; Ricketts, Banks, Kennedy, McCormick, Schumer, Warren, Kim)** (Congress). Congress passed the Export Controls Modernization Act, S.6088, on Dec 20–21; it would require licenses for advanced AI chip exports to China and other countries of concern and now awaits the President.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-s6088-export-controls-modernization-act)
- **Senate Banking hearing, “Protecting America's AI Advantage: Oversight of U.S. Export Controls” (T. Scott)** (Congress). Commerce Secretary Lutnick told the Senate Banking Committee on Dec 17 that a rule requiring location software on AI chips was coming within weeks.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-senate-banking-hearing-protecting-america-s-ai-a)
- …and 19 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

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
- [4. US executive branch, by agency](tables/04-executive.md) (59 rows)
- [5. Congress](tables/05-congress.md) (43 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (74 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 31, 2026** · 327 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
