# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **Frontier Model Visibility Act, S.5953 (Banks, Kim)** (Congress). Senators Banks and Kim introduced S.5953 on Dec 14; it would let the Commerce Department order a risky AI activity, including training, stopped for up to 30 days at a time.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-s5953-frontier-model-visibility-act)
- **Moratorium on AI Data Centers Act, S.5889 (Hawley)** (Congress). Added Senator Hawley's S.5889, introduced Dec 9, which would pause building or upgrading large AI data centers for a year unless household utility bills are protected.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-s5889-moratorium-on-ai-data-centers-act)
- **Anthropic: RSP v3.0 (Feb 24; v3.4 Jul 8, still current Dec 6) drops the unilateral pause commitment…** (Frontier AI companies). On Dec 15 Anthropic urged lawmakers to pass laws in 2027 that place independent evaluators inside AI companies and let governments seek court orders to restrict dangerous models.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-anthropic-rsp-v3-0-feb-24-v3-4-jul-8-still-curre)
- **G20 (US presidency): US urges members not to create new AI oversight bodies; Doral Declaration (Miami summit…** (International). G20 leaders meeting in Miami adopted the Doral Declaration on Dec 15, embracing rapid AI development and leaving AI governance to each country, with no new international body.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/international.html#international-g20-us-presidency)
- **Gov. Newsom, CA: EO N-16-26** (US states). On Dec 11 Governor Newsom ordered California agencies to prepare ways to measure AI-driven AI research and guidance for emergency shutdowns of AI models, ready for bills now before the Legislature.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-dec-11-2026-gov-newsom-ca-eo-n-16-26)
- **IAPS (O'Brien, Rosen, Kraprayoon, Labrador, Mittelsteadt, Covino, Haykel), “A Break-Glass Plan to Halt and Secure the American AI…** (Non-governmental proposals). Added a Dec 15 report from the Institute for AI Policy and Strategy on how the US government could halt frontier AI development in an emergency and restart it in stages.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-iaps-break-glass-plan-halt-secure-frontier)
- **Working Group on AI Pause Feasibility (organizers Fithian & Holliday, UC Berkeley), “The Feasibility of a Hardwired Pause of…** (Non-governmental proposals). Added the Oct 9 report by a Berkeley-led working group that studies a pause of at least ten years on frontier AI training, enforced by halting production of chips that can train AI.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-hardwired-pause-working-group-feasibility)
- **OpenAI: Preparedness Framework; no v3 found. Restructuring conditions (Oct 2025): safety…** (Frontier AI companies). On Dec 14 OpenAI said it is not pursuing full recursive self-improvement, in which AI builds its successors without human review, and will work toward shared industry rules on pacing.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-openai-preparedness-framework-no-v3-found-restru)
- …and 73 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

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

- [1. US states](tables/01-states.md) (44 rows)
- [2. Frontier AI companies](tables/02-labs.md) (10 rows)
- [3. Compute supply chain](tables/03-compute.md) (8 rows)
- [4. US executive branch, by agency](tables/04-executive.md) (58 rows)
- [5. Congress](tables/05-congress.md) (38 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (69 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 16, 2026** · 315 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
