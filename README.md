# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **Microsoft: “Humanist AI” code (Sept 14): human control as a red line. Covers MAI models only; Azure…** (Frontier AI companies). On Dec 8 Microsoft asked Congress to pass AI safety legislation in the first half of 2027, including government testing of the most advanced models and legal power to halt or delay their release.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-microsoft-humanist-ai-code-sept-14-human-control)
- **RSI Safety Act of 2026, H.R.11157 (Gottheimer, Moran)** (Congress). The RSI Safety Act, H.R.11157, introduced Nov 24, would require large AI companies to report every quarter on how much of their AI research is done by AI.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-hr11157-rsi-safety-act)
- **American AI Security Act, H.R.10981 (Gottheimer, Lawler)** (Congress). The American AI Security Act, H.R.10981, introduced Nov 10, would bar release of covered AI models until the National Security Agency has tested them.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-hr10981-american-ai-security-act)
- **AI Threat Output and Monitoring Incident Containment Act, H.R.9965 (Maloy, Jacobs)** (Congress). H.R.9965, introduced Jul 27, would require the largest AI companies to take part in Energy Department testing for nuclear and loss-of-control risks.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-hr9965-ai-threat-output-monitoring-incident-containment-act)
- **AI Incident Reporting Act, H.R.9477 (Moran)** (Congress). The AI Incident Reporting Act, H.R.9477, introduced Jun 25, would require AI companies to report serious AI incidents to the Commerce Department within seven days.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-hr9477-ai-incident-reporting-act)
- **AI Security and Innovation Act, H.R.9363 (Obernolte, Foushee, Babin, Mann, Franklin)** (Congress). The AI Security and Innovation Act, H.R.9363, introduced Jun 18, would set up a federal AI testing center that works through voluntary agreements.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-hr9363-ai-security-and-innovation-act)
- **Future of Artificial Intelligence Innovation Act of 2026, S.3952 (Young, Cantwell, Blackburn, Hickenlooper)** (Congress). The Future of Artificial Intelligence Innovation Act, S.3952, introduced Feb 26, would write the federal AI testing center into law with voluntary standards.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-s3952-future-of-ai-innovation-act)
- **CA: AB 1, ASSURE Act (Bauer-Kahan)** (US states). California AB 1, the ASSURE Act, was introduced on Dec 7.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-ca-ab-1-assure-act-bauer-kahan)
- …and 56 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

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
- [5. Congress](tables/05-congress.md) (35 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (66 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 12, 2026** · 304 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
