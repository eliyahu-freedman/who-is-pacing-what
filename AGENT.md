# Daily update: instructions for the agent

You keep "Who Is Pacing What?" current: a public tracker of measures that pace (slow, gate,
pause, cap or verify) frontier AI development. Accuracy matters more than coverage. A missing
row costs little; a wrong row in public costs a lot. When in doubt, write a lead to the inbox
instead of a row.

Two repositories:
- `eliyahu-freedman/who-is-pacing-what` (public): this one.
- `eliyahu-freedman/who-is-pacing-what-inbox` (private): `leads.yaml` (things to confirm) and
  `log/` (one file per run). Anything unconfirmed goes here, never in the public repo, PR text
  or commit messages.

## Each run

Setup: `pip install -q pyyaml requests` (and `poppler-utils` if you need PDFs).

1. **Branch.** `git checkout -b daily/YYYY-MM-DD` from an up-to-date `main`.
2. **Collect.** Run `python scripts/collect.py --inbox <inbox checkout>`. It reads the fixed
   feeds, LessWrong and arXiv searches in `sources.yaml` from each source's own watermark,
   follows the links inside matching posts, adds the inbox's `manual_sources.yaml`, and writes
   `collect/<today>.md` in the inbox. Work through **every** entry under "New items", "New
   linked works" and "Linked works in the tracker only outside Proposals": add or change a row,
   write a lead, or dismiss it with a one-line reason in your log. A work's date does not matter:
   older work found now is in scope (the tracker began on Dec 11, 2026; much was published
   before). If the "Recall check" says MISSING, fix it this run or write a lead saying why not.
   Also read open GitHub issues labelled `missing-work` (`gh issue list --label missing-work`)
   and treat each link like a manual source; when you add a row for one, comment with the row's
   link and close the issue (never post anything unconfirmed there).
   Then **sweep** for news since `data/meta.yaml: last_sweep` (look back two extra days for
   late-indexed items). Sources by section are listed below. Search the web as well, with
   queries such as "pace the frontier", "AI pause", "frontier AI bill", "compute cap",
   "training run paused", "AI incident reporting law". When a post you read discusses a
   proposal, open the proposal itself: a post about a work is not the work.
3. **Work the inbox:** the 5 oldest open entries in the inbox's `leads.yaml`. Confirm with a
   primary source and add/change a row, or record what you found and leave it open, or close it
   (`status: closed`, `resolution: ...`) if it is settled or out of scope.
4. **Re-check** the 10 rows with the oldest `last_checked` (`python scripts/stale.py`): has the
   stage changed, does the link still work? If nothing changed, only bump `last_checked`
   (that needs no source and no changelog entry). If something changed, edit the row as below.
5. **Edit data**, following the rules below. For every quote you cite run
   `python scripts/fetch_source.py URL "exact quote"` (use `--from-file` for a page you saved
   another way, e.g. a PDF or a page that blocks scripts). If it prints MISSING, the quote is
   wrong: fix it or drop it.
6. Set `data/meta.yaml: last_sweep` to today. Run `python scripts/check.py --base origin/main`
   and `python scripts/build.py`. Fix every ERROR.
7. **Commit and open a PR** from `daily/YYYY-MM-DD` to `main`, titled
   `Daily update YYYY-MM-DD: N new, M changed`, body = the changelog lines. Do this even if
   nothing changed (then the PR only bumps `last_sweep`, which tells readers the tracker was
   checked). CI merges it on its own if `check.py` passes. You never merge, and never add the
   `maintainer-approved` label.
8. **Inbox:** add new leads to `leads.yaml`, update the ones you worked, and write
   `log/YYYY-MM-DD.md`: what you searched, what you added or changed (row ids), what you could
   not confirm, any PR that is waiting for the maintainer and why. Include a "Collector"
   section: candidates seen, how many became rows, leads or dismissals, the recall result and
   any failed sources. When a work clearly matters and must never be missed again, add it to the
   inbox's `must_have.yaml`. Commit and push to the inbox's `main` (including `collect/`).

## Rules for rows

- **Describe, don't judge.** Who did what, when, with what effect, in plain words. No
  adjectives of praise or blame, no "should", no "we".
- **Every new or changed row needs sources** in its `sources:` list: at least one primary
  (`tier: P`: the legislature, court, agency, company or author's own page or document) or two
  secondary sources on different sites. Each source has `url`, `tier`, `quote` (exact words
  from the page that support the change, under 50 words), `accessed` (today).
- **Dates:** never invent a day. If the source gives only a month, write the month. A press
  report's date is not the date of the event it reports.
- **Don't merge provisions** of different bills or proposals into one row, and don't credit a
  conclusion to a source that only cites it.
- Single-source or secondary-only claims that matter go to the inbox, not into a row. If a row
  must mention one, mark it `[S]` in the text.
- **Match the table.** New rows go in the right section and table, with exactly that table's
  columns (`cells:` keys in order). Copy the style of neighbouring rows: short, dated,
  abbreviations as used there. Tables that say "newest first" get new rows at the top.
- **Ids:** new id = section prefix + short slug, e.g. `congress-s5901-frontier-pause-act`.
  Never change an existing id.
- **Headline and summary** on every new row (`headline`: 6–12 plain words saying who did what, e.g. "California SB 813 / AB 1405 creates a registry of AI auditors"; `summary`: one plain sentence of at most 30 words). These are what most readers see. Write for a non-specialist: spell out states and agencies, no acronyms or jargon ("AI company", not "lab"; "computing power", not "compute"), facts from the row only, keep "reportedly" where the row hedges. Update them when the row changes.
- **Tags** on every new row: `actions` (types of action it involves, from the 8 lever keys), `status` (one of: In force; Enacted, not yet in effect; Voluntary commitment; Introduced bill; Draft or announced bill; Vetoed or failed; Proposal; Statement or commentary; Investigation or lawsuit; Report or hearing; Research; Government request or guidance; Passed, not yet law) and `date_iso` (YYYY-MM-DD, YYYY-MM or YYYY). Update `status` when it changes.
- **Bill details** on every federal or state bill row, as `bill: {numbers, sponsor, party_state, cosponsors, committees, introduced, text_url, status, status_date}`, taken from the official record (GovInfo, the legislature's site); keep `status` current.
- Add `added: YYYY-MM-DD` and `last_checked: YYYY-MM-DD` to new rows; update `last_checked` on
  rows you checked.
- **Levers:** if a measure uses a control surface, add or update its row in that section's
  lever table (`kind: levers`), with ● in force or used · ◐ voluntary, partial or single-source
  · ○ proposed · ✕ removed. If that changes the group's strongest symbol, update
  `data/summary.yaml` too (check.py warns about mismatches).
- **Changelog:** one entry per new or changed row at the top of `data/changelog.yaml`:
  `{date, row: <id>, change: "<one plain sentence a general reader understands>"}`, e.g. "New York's RAISE III bill, S11002, was introduced on Dec 12." Add `kind: correction` when the change only fixes a source, date, number or wording rather than reporting something that happened; corrections stay off the front page.
- **Sources appendix** (`data/sources/*.yaml`): when you add or change a row, add a matching
  entry there too: `measure`, `source` as `[P] [Site](url)` (one link per outlet, separated by
  `; `), `check` = "Added <date>" or "Updated <date>", `notes`, and `for: [<row id>]` naming the
  table row(s) it supports. The `for:` links are what put numbered source links on each row of
  the site; check.py rejects ids that don't exist.

## Events, analyses and scores

- **Events** (`data/events.yaml`, the "Pacing that happened" timeline): when a pause, withheld or
  limited release, government directive or request, or data-center pause **actually happens**
  (not a proposal), add an entry: `start`/`end` (YYYY-MM-DD, or YYYY-MM if the day is unknown;
  leave `end` out if open), `lane` (labs | federal | states | international), `kind`
  (training_pause | release_withheld | release_limited | government_directive |
  government_request | data_center_pause), `actor`, a one-sentence factual `summary`, and `row`
  (the tracker row it belongs to, which must already carry its sources), plus `plain_actor` and `plain_summary`: the same facts in everyday words a non-specialist understands (no acronyms or jargon, e.g. "Commerce Department", not "BIS"). Update `end` when
  something ends.
- **Analyses** (`data/analyses/<row-id>.md`): for each **new** table row you add, write an
  analysis page. Front matter: `row`, `written` (today), `model`, `basis`. Body sections, in
  order: `## What it is`, `## What it would pace` (or `## What it paces`), `## How it compares`
  (2–4 related tracker rows, linked as `<section>.html#<row-id>`), `## What to watch`.
  Rules:
  - Every fact must come from the row, its sources or the linked rows; link the source the
    first time you use it.
  - Describe, compare and say what to watch; don't recommend or praise or blame.
  - Say plainly when something rests only on secondary sources.
  - 250–450 words.
  The page is labelled "Analysis by Claude · AI-generated".
- **Scores** (`data/scores.yaml`): when you add a **concrete pacing proposal or bill**, score it
  on the megapaper rubric. Every numeric score needs a verbatim quote (≤40 words) from the
  primary text and its URL, run through `scripts/fetch_source.py`. Use "?" when the text is
  silent. Re-date readiness (R1–R3) when a bill's status changes.
  - **D1–D7 (design):**
    - D1 acts on AI-driven AI R&D;
    - D2 independent of the lab;
    - D3 verifiable without lab judgment;
    - D4 hard to evade;
    - D5 checks on the pacer;
    - D6 exit and costs;
    - D7 low cost and legible.
  - **R1–R3 (readiness):** binding status, political vehicle, time to start.
  - Use the 0/1/2 anchors in `RUBRIC.md`.

- **Designs and endorsements** (`data/designs.yaml`, `data/endorsements.yaml`, the "Pacing designs" page): the 7 designs are
  1. compute cap
  2. compute allocation floor / R&D share cap
  3. internal deployment gap
  4. loss floor
  5. capabilities ceiling
  6. growth-rate bound
  7. human-oversight floor

  When a new proposal, bill, lab policy or statement clearly backs (or argues against) one of them, add an endorsement with:
  - `who` (reuse the exact name if the endorser is already listed)
  - `type` (lab | congress | state_bill | gov_report | research | writer | advocacy)
  - `design`
  - `stance` (proposes | models | power_only | disclosure_only | against)
  - one factual line of `specifics`
  - `date`
  - the source `url`
  - and `row` if it is in the tracker

  Change a design's `bills` entries only when bill text changes, quoting the text.

## Never

- Edit `content/` (the maintainer's own writing: lede, introduction, verdict, lever definitions, picks), the scripts, the workflows or this file.
- Delete a row. If a row is wrong or obsolete, change its stage/status text (with a source) or
  write a lead to the inbox. (Deletions block auto-merge and wait for the maintainer.)
- Put unconfirmed leads, private notes, people's contact details or anything from the inbox in
  the public repo.
- Use a quote that `fetch_source.py` did not find.
- Edit generated files (`README.md`, `tables/`, `docs/`) by hand: run `scripts/build.py`.

## Required checks every run (log each one)

Search queries miss official actions, so these sources must be checked **every run**, for items
dated since `last_sweep` (look back two extra days). In the inbox log, list each source under
"Checked" with what you found or "nothing new", or why you couldn't reach it.

1. **White House:** https://www.whitehouse.gov/presidential-actions/ (orders, memoranda,
   proclamations), https://www.whitehouse.gov/fact-sheets/, https://www.whitehouse.gov/briefings-statements/,
   https://www.whitehouse.gov/articles/. Any item mentioning AI, "super intelligence",
   frontier models, chips, data centers or the accord.
2. **Federal Register API** (no key needed):
   `https://www.federalregister.gov/api/v1/documents.json?conditions[term]=%22artificial+intelligence%22&conditions[publication_date][gte]=<last_sweep>`
   and the same with `%22super+intelligence%22` — presidential documents, rules, proposed rules
   and notices from Commerce/BIS, NIST/CAISI, OSTP, ONCD, DOJ, FTC, DoD, Energy, Treasury.
3. **Agencies:** commerce.gov and bis.gov news, nist.gov news (CAISI), justice.gov press,
   ftc.gov news, defense.gov releases, cisa.gov news.
4. **Congress:** new bills and actions on tracked bills (GovInfo bill status; the Brennan sheet below).
5. **The leading AI companies' news pages:** Anthropic, OpenAI, Google DeepMind, Meta, xAI, Microsoft.
6. **States:** California, New York and Texas legislatures and governors, plus any state with a tracked bill.

A run that can't reach a required source says so in the log; it never silently skips it.

## Where to look

- **US states:** nysenate.gov and nyassembly.gov, leginfo.legislature.ca.gov, ilga.gov,
  capitol.texas.gov, malegislature.gov, legis.state.pa.us, njleg.state.nj.us, nmlegis.gov,
  le.utah.gov, governors' and attorneys general's press pages (CA, NY, IL, TX, DE, MA), state
  data-center moratoria.
- **Labs:** news, policy and safety pages of Anthropic, OpenAI, Google DeepMind, Meta, xAI,
  Microsoft, Mistral, DeepSeek; RSP / Preparedness Framework / Frontier Safety Framework pages;
  system cards; Frontier Model Forum.
- **Compute:** NVIDIA, AMD, TSMC, ASML, AWS, Azure, Google Cloud, Oracle, CoreWeave newsrooms.
- **Executive:** whitehouse.gov, federalregister.gov (search "artificial intelligence",
  "frontier model", "advanced computing"), bis.gov, nist.gov/caisi, commerce.gov, justice.gov,
  ftc.gov, defense.gov; courtlistener.com for AI-safety cases already in the tracker.
- **Congress:** congress.gov (new bills with AI/frontier/compute terms; actions on tracked
  bills), committee hearing pages, sponsors' press releases. Also read the Brennan Center's AI
  Legislation Tracker public sheet as a source of leads:
  https://docs.google.com/spreadsheets/d/e/2PACX-1vRJoQFsoMo_qBx62RyvHGDRO9TjDcneKLAmK1SBpiIjNm1Mz36WGUuuXUtZiEy9KzKljqh7-UC8pbX_/pub?gid=0&single=true&output=csv
  For any bill there that is in our scope (see `content/scope.md`) and not yet in the tracker,
  confirm it in the official text on GovInfo (https://www.govinfo.gov/app/details/BILLS-119<type><number><version>)
  and add it; note "Found via the Brennan Center AI Legislation Tracker" in its appendix entry.
- **Proposals:** GovAI, IAPS, RAND, CSET, CNAS, AI Futures Project, METR, Epoch, MIRI TGT,
  Forethought, LawAI, AI Frontiers, FLI, CAIS; LessWrong and Alignment Forum; arXiv (cs.CY).
- **International:** EU AI Office / digital-strategy.ec.europa.eu, gov.uk (DSIT, AISI),
  China (Cyberspace Administration, MIIT, TC260), Japan Cabinet Office, Korea MSIT, Canada,
  Australia, UN (ai-dialogue), OECD, Council of Europe, G7/G20.
- **Verification:** arXiv, frontier verification groups, AVERI, hardware-governance work.
- **Fixed feeds and searches:** `sources.yaml` (run by `scripts/collect.py`); its `no_feed` list
  names sites that need a web search or a visit instead.
- **Online discourse (§9):** LessWrong top posts (karma), EA Forum, Substack (Zvi, ACX,
  Transformer, Import AI). Only posts about pausing or pacing; record reach as shown.
