# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **Export Controls Modernization Act of 2026, S.6088 (Cotton; Ricketts, Banks, Kennedy, McCormick, Schumer, Warren, Kim)** (Congress). Congress passed the Export Controls Modernization Act, S.6088, on Dec 20–21; it would require licenses for advanced AI chip exports to China and other countries of concern and now awaits the President.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-s6088-export-controls-modernization-act)
- **FY27 NDAA AI provisions, H.R.8800 / S.4784** (Congress). The chip-export provisions planned for the stalled annual defense bill passed separately as S.6088 on Dec 20–21.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-fy27-ndaa-ai-provisions-h-r-8800-s-4784)
- **Senate Banking hearing, “Protecting America's AI Advantage: Oversight of U.S. Export Controls” (T. Scott)** (Congress). Commerce Secretary Lutnick told the Senate Banking Committee on Dec 17 that a rule requiring location software on AI chips was coming within weeks.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-senate-banking-hearing-protecting-america-s-ai-a)
- **Zero-knowledge proofs of inference** (Verification technology). Anthropic released an update to FlashProve on Dec 17, making cryptographic proofs of which AI model answered up to 30 times faster; it says this could help verify pacing.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/verification.html#verification-zero-knowledge-proofs-of-inference)
- **AI Futures Project (Kokotajlo), “Brake before reaching the cliff”** (Non-governmental proposals). Daniel Kokotajlo of the AI Futures Project called on Dec 23 for braking AI research now, ideally with a full pause, or else with waits, freezes or computing caps on AI research.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-kokotajlo-brake-before-reaching-the-cliff)
- **Anthropic: RSP v3.0 (Feb 24; v3.4 Jul 8, still current Dec 6) drops the unilateral pause commitment…** (Frontier AI companies). Anthropic reported on Dec 21 that it kept a new internal model out of most work on making future AI more capable for 14 days in December, its first such waiting period.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-anthropic-rsp-v3-0-feb-24-v3-4-jul-8-still-curre)
- **OpenAI: Preparedness Framework; no v3 found. Restructuring conditions (Oct 2025): safety…** (Frontier AI companies). OpenAI said on Dec 23 that it had resumed internal use of its experimental model EIM1, paused on Dec 19 after an incident, under more restrictive conditions.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-openai-preparedness-framework-no-v3-found-restru)
- **Commerce / BIS: Adds 47 entities (Brazil, China, France, Indonesia, Japan, Malaysia, Pakistan, Singapore…** (US executive branch, by agency). The Commerce Department added 47 companies and people to its export blacklist, effective Dec 18, some for diverting advanced AI chips to develop superintelligence or for renting large amounts of computing power to buyers of concern.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/executive.html#executive-commerce-bis-dec-22-2026-entity-list)
- …and 40 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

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
- [6. Non-governmental proposals](tables/06-proposals.md) (72 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 25, 2026** · 325 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
