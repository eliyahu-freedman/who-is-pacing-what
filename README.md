# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **CA: AB 1, ASSURE Act (Bauer-Kahan)** (US states). Added CA AB 1 (ASSURE Act, Bauer-Kahan), introduced Dec 7.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-ca-ab-1-assure-act-bauer-kahan)
- **CA: Keeping Human Control of AI Act (Becker; co-sponsored by AG Bonta)** (US states). Added CA Keeping Human Control of AI Act (Becker, co-sponsored by AG Bonta), introduced Dec 7.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-ca-keeping-human-control-of-ai-act-becker)
- **ME: LD 307, data-center moratorium** (US states). Maine LD 307 veto override confirmed failed on the Legislature's site (House vote Apr 29).. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-me-ld-307-data-center-moratorium)
- **Alabama AG Marshall: Subpoena to OpenAI over the Hugging Face incident** (US states). Alabama AG subpoena to OpenAI confirmed by the AG's Aug 24 release; no longer single-source.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-aug-24-2026-alabama-ag-marshall)
- **Gov. Abbott, TX: ERCOT/PUCT audit of data centers in the interconnection queue; large-load energization…** (US states). ERCOT published the Batch Zero eligibility verification report Dec 10 (234 of 252 large loads qualified).. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-aug-3-nov-13-2026)
- **Gould & Bostock, “A 60-day waiting period would delay ASI by only 126 days,” LessWrong** (Non-governmental proposals). Added in the Dec 6, 2026 update. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-gould-bostock-a-60-day-waiting-period-would-dela)
- **MONITOR Act, S.5856 (Schiff)** (Congress). Added in the Dec 6, 2026 update. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-monitor-act-s-5856-schiff)
- **DeepSeek: Risk-management framework (Dec 3), the first from a Chinese developer: three tiers per…** (Frontier AI companies). Added in the Dec 6, 2026 update. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-deepseek-risk-management-framework-dec-3-the-fir)
- …and 51 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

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

- [1. US states](tables/01-states.md) (43 rows)
- [2. Frontier AI companies](tables/02-labs.md) (10 rows)
- [3. Compute supply chain](tables/03-compute.md) (8 rows)
- [4. US executive branch, by agency](tables/04-executive.md) (54 rows)
- [5. Congress](tables/05-congress.md) (29 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (66 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 11, 2026** · 298 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
