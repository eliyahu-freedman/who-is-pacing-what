# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **Anthropic: RSP v3.0 (Feb 24; v3.4 Jul 8, still current Dec 6) drops the unilateral pause commitment…** (Frontier AI companies). On Dec 10 Anthropic said the risk from AI models helping build their successors is now "uncertain" rather than "low," and that training of its next model stays delayed until January.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-anthropic-rsp-v3-0-feb-24-v3-4-jul-8-still-curre)
- **OpenAI: Preparedness Framework; no v3 found. Restructuring conditions (Oct 2025): safety…** (Frontier AI companies). OpenAI released GPT-6.3 Astra on Dec 11, saying it reaches the same risk levels as its previous model, including its high level for AI that can improve itself.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-openai-preparedness-framework-no-v3-found-restru)
- **White House (ONCD): NSPM-19, “Strengthening American Cybersecurity in the Era of Super Intelligence”…** (US executive branch, by agency). On Dec 11 President Trump signed NSPM-19, ordering civilian agencies to use advanced AI to find and fix weaknesses in their computer systems on set deadlines.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/executive.html#executive-white-house-nspm-19)
- **White House: Reported “safe-harbour” memo (Bloomberg; Yahoo News): agencies spend 12 months…** (US executive branch, by agency). A White House memo dated Dec 7 reportedly gives agencies 12 months to encourage companies to share cyber threats voluntarily, with less legal risk for good-faith reports.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/executive.html#executive-white-house-dec-7-2026)
- **NIST: Draft SI Risk Management Framework 2.0, successor to AI RMF 1.0: “voluntary guidelines”…** (US executive branch, by agency). On Dec 9 the National Institute of Standards and Technology released a draft update of its voluntary AI risk management framework; comments are due Feb 8, 2027.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/executive.html#executive-nist-dec-9-2026)
- **State: Rubio year-end press conference: “preliminary discussion with China about AI”; not “on…** (US executive branch, by agency). On Dec 9 Secretary of State Rubio said talks with China on superintelligence were only preliminary and no agreement on specifics was near.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/executive.html#executive-state-dec-9-2026)
- **Defense Production Act (statute): P.L. 119-103 §2004 had moved the DPA §717(a) sunset to Dec 11, 2026. H.R. 1520 (stopgap…** (US executive branch, by agency). A stopgap funding law signed Dec 12 extends most Defense Production Act powers to Sept 30, 2027 instead of letting them lapse.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/executive.html#executive-defense-production-act-statute)
- **Commerce / BIS; DOJ: Criminal probe of Megaspeed (Singapore) confirmed; Megaspeed and six affiliates on the…** (US executive branch, by agency). On Dec 8 the Justice Department unsealed new charges against three people accused of sending servers with Nvidia chips to China for Megaspeed and its customers.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/executive.html#executive-commerce-bis-doj)
- …and 64 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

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
- [4. US executive branch, by agency](tables/04-executive.md) (58 rows)
- [5. Congress](tables/05-congress.md) (35 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (66 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 13, 2026** · 308 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
