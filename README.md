# Who Is Pacing What?

New pacing proposals are being published everyday. Here is a guide to keep track of who is pacing what.

**Browse the tracker: https://eliyahu-freedman.github.io/who-is-pacing-what/**

## New

- **Independent AI Examiner Act, S.6004 (Kelly)** (Congress). Senator Mark Kelly introduced S.6004 on Dec 16; it would station Commerce Department examiners inside the largest AI companies and let them pause a model's training or internal use, with longer pauses needing a court.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-s6004-independent-ai-examiner-act)
- **Sam Marks (leads Anthropic's Scalable Oversight team; “personal views”), “Why I like input controls for pacing AI development,”…** (Non-governmental proposals). Anthropic researcher Sam Marks published a personal post on Dec 17 arguing for limits on computing power for AI research and waiting periods before new models are used to build AI.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/proposals.html#proposals-sam-marks-why-i-like-input-controls)
- **Industry-wide: White House Accord on Super Intelligence (“Joint Commitment on Frontier…** (Frontier AI companies). President Trump said on Dec 16 that Amazon and Microsoft may also sign the White House accord on superintelligence and make the same commitments as the six original signers.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-industry-wide)
- **Amazon / AWS: Largest cloud; Anthropic's main host.** (Compute supply chain). Trump said on Dec 16 that Amazon may sign the White House accord; Amazon said the accord builds on how it already works.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/compute.html#compute-amazon-aws-largest-cloud-anthropic-s-main-host)
- **Microsoft / Azure: Cloud; Foundry hosts OpenAI, Anthropic, Meta and xAI models.** (Compute supply chain). Trump said on Dec 16 that Microsoft may sign the White House accord; Microsoft said it is committed to carrying it out.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/compute.html#compute-microsoft-azure)
- **NVIDIA: Designs the chips behind over 60% of global AI compute (Epoch). Trains open-weight models…** (Compute supply chain). NVIDIA told a House committee on Dec 10 that cloud providers abroad will get its newest Vera Rubin systems only on lease, with NVIDIA keeping ownership and inspecting sites.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/compute.html#compute-nvidia-designs-the-chips-behind-over-60-of-globa)
- **International AI Safety Act, H.R.11406 (Liccardo, Kiley, Moran, Ansari)** (Congress). Representatives Liccardo, Kiley, Moran and Ansari introduced H.R.11406 on Dec 14; it would have the State Department seek talks with China on AI testing, outside audits and incident reporting, plus an AI hotline.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/congress.html#congress-hr11406-international-ai-safety-act)
- **Google DeepMind: Frontier Safety Framework v3.1 (Apr 17), with Tracked Capability Levels.** (Frontier AI companies). Google DeepMind released its Gemini Titanium cyber-defense model on Dec 16 only to vetted organizations, such as infrastructure operators and allied governments.. [More](https://eliyahu-freedman.github.io/who-is-pacing-what/labs.html#labs-google-deepmind)
- …and 82 more: [what changed](https://eliyahu-freedman.github.io/who-is-pacing-what/changes.html)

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
- [5. Congress](tables/05-congress.md) (40 rows)
- [6. Non-governmental proposals](tables/06-proposals.md) (70 rows)
- [7. International](tables/07-international.md) (26 rows)
- [8. Verification technology](tables/08-verification.md) (26 rows)
- [9. Online discourse: the most-read posts, Oct 15 – Dec 6](tables/09-discourse.md) (36 rows)
- [Sources](tables/sources.md)
- [Why this tracker (introduction)](content/intro.md)

## How this is kept up to date

Last checked: **Dec 18, 2026** · 319 rows.

An AI agent (Claude) checks for new pacing measures every day and opens a pull request. A change is merged automatically only if every new or changed row cites a primary source (or two independent secondary ones) and each cited quote is found on the source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a human. The lede, introduction and picks are written by hand and never edited by the agent.

Spotted an error or a missing measure? Open an issue with a link to the source.

## Reuse

Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).
