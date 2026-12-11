# Pacing the Frontier: Who Is Pacing What

_New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what._

## Introduction

Since Dario Amodei’s public call to “pace the frontier” in September, a broad consensus was reached that this is a good idea --- but no particular pacing proposal has been adopted. Truthfully, the frontier was already being haphazardly paced, with several training runs paused ([OpenAI, Aug](https://virtualizationreview.com/articles/2026/08/21/openai-slows-frontier-ai-training-after-hugging-face-breach-adds-new-safeguards.aspx) and [Sept–Oct](https://winbuzzer.com/2026/10/24/openai-takes-its-most-advanced-ai-offline-for-training-xcxwbn/); [Anthropic's pretraining, to January](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)), model releases delayed ([Claude Mythos Preview](https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm); [GPT-6.1 Astra](https://www.aljazeera.com/economy/2026/9/29/openai-scraps-release-of-latest-ai-model-over-safety-concerns)), and the Commerce Department directing Anthropic to take two of its models offline in June for about 18 days ([CRS](https://www.everycrsreport.com/files/2026-07-31_IF13217_f173f382a81a70a361e3fcb013ab08058bb4106d.html)). Several labs are also experimenting with embedded evaluators as a kind of voluntary pacing reform that could become required.

State governments, attorney generals and Congress are also getting more involved. This post zooms out, to consider pacing efforts from eight groups of actors, each with their own incentives and unique abilities to pace the frontier:

1. US states
2. Frontier AI companies
3. Compute supply chain
4. The executive branch
5. Congress
6. Outside proposals
7. International
8. Verification
9. Online discourse

TLDR: Here is where things stand as of today (Dec 6, 2026) and the pacing levers each group holds:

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

**Browse it as a site: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## Sections

- [1. US states](tables/01-states.md) (41 rows)
- [2. Frontier AI companies](tables/02-labs.md) (10 rows)
- [3. Compute supply chain](tables/03-compute.md) (8 rows)
- [4. US executive branch, by agency](tables/04-executive.md) (54 rows)
- [5. Congress](tables/05-congress.md) (29 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (66 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)

## Latest changes

- Dec 6, 2026: Tracker moved from the Dec 6 Google Doc ("Who Is Pacing What? updated Dec 6") into this repository.

All changes: [data/changelog.yaml](data/changelog.yaml) and the commit history.

## How this is kept up to date

Last checked: **Dec 6, 2026** · 296 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The introduction is written by hand and is never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
