# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **Gov. Newsom, CA: EO N-16-26** (US states). On Dec 11 Governor Newsom ordered California agencies to prepare ways to measure AI-driven AI research and guidance for emergency shutdowns of AI models, ready for bills now before the Legislature.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-dec-11-2026-gov-newsom-ca-eo-n-16-26)
- **IAPS (O'Brien, Rosen, Kraprayoon, Labrador, Mittelsteadt, Covino, Haykel), “A Break-Glass Plan to Halt and Secure the American AI…** (Non-governmental proposals). Added a Dec 15 report from the Institute for AI Policy and Strategy on how the US government could halt frontier AI development in an emergency and restart it in stages.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-iaps-break-glass-plan-halt-secure-frontier)
- **Working Group on AI Pause Feasibility (organizers Fithian & Holliday, UC Berkeley), “The Feasibility of a Hardwired Pause of…** (Non-governmental proposals). Added the Oct 9 report by a Berkeley-led working group that studies a pause of at least ten years on frontier AI training, enforced by halting production of chips that can train AI.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-hardwired-pause-working-group-feasibility)
- **OpenAI: Preparedness Framework; no v3 found. Restructuring conditions (Oct 2025): safety…** (Frontier AI companies). On Dec 14 OpenAI said it is not pursuing full recursive self-improvement, in which AI builds its successors without human review, and will work toward shared industry rules on pacing.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-openai-preparedness-framework-no-v3-found-restru)
- **Dean Ball, “Is insurance the answer?” (guest essay on OpenAI's site; “the author’s own views”)** (Non-governmental proposals). In a Dec 14 essay, Dean Ball proposed that AI companies carry insurance against losing control of AI systems they test internally, so that uninsurable risks would slow development.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-dean-ball-is-insurance-the-answer)
- **AI Plan fact sheet (Slotkin)** (Congress). On Dec 7 Senator Elissa Slotkin released an AI plan calling for an immediate pause on frontier AI development, on new data centers until states set rules, and on top chip sales to China.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-slotkin-ai-plan-frontier-pause)
- **Joint select committee on AI (Slotkin)** (Congress). On Dec 10 the incoming Senate Democratic caucus voted to create Senator Slotkin's proposed joint House-Senate committee on AI; it still needs Senate Republicans and the House.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-joint-select-committee-on-ai-slotkin)
- **NY: Responsible Data Center Development Act, S10642/A11560** (US states). New York's bill for a one-year pause on data-center permits, passed in June, was sent to Governor Hochul on Dec 11.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/states.html#states-ny-responsible-data-center-development-act-s1064)
- …and 70 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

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
- [5. Congress](tables/05-congress.md) (36 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (69 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 15, 2026** · 313 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
