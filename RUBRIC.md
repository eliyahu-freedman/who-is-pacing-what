# Megapaper scoring rubric (Who Is Pacing What? tracker)

Score each pacing proposal/bill on 10 criteria. Scores are 0, 1, 2, or "?" (the text is silent or you could not read the primary text). Silence on exit is itself a finding: use "?" not 0 when the text says nothing.

## Design (0–2)
- D1 Acts on AI-driven AI R&D: 2 = directly limits, delays or gates AI-automated AI R&D / recursive self-improvement (e.g. compute-share cap, internal-deployment waiting period, ban); 1 = indirect (reporting/monitoring of it, or a general capability limit that also catches it); 0 = does not touch it.
- D2 Independent of the lab: 2 = the trigger or pause decision is made by a body outside the lab (government, independent regulator, court); 1 = lab decides but with mandatory outside review/verification; 0 = lab self-assesses.
- D3 Verifiable without lab judgment: 2 = compliance checkable by outsiders from objective measures (compute, dates, logs) without trusting the lab's assessment; 1 = partly; 0 = rests on the lab's own judgment.
- D4 Hard to evade: 2 = covers affiliates, internal use, fine-tuning/RL, with enforceable penalties; 1 = some coverage with clear loopholes; 0 = voluntary or easily evaded.
- D5 Checks on the pacer: 2 = due process, judicial/independent review, sunset or anti-capture limits on whoever pulls the brake; 1 = some; 0 = none.
- D6 Exit and costs: 2 = explicit conditions for ending/resuming plus attention to the costs of pausing; 1 = partial; "?" if silent.
- D7 Low cost and legible: 2 = simple, cheap, easy to understand and implement; 1 = moderate; 0 = complex or expensive (e.g. a 100-page regime with new agencies).

## Readiness (0–2), as of today (Dec 11, 2026)
- R1 Binding status: 2 = binding / in force; 1 = introduced bill or formal proposal by an authority that could adopt it; 0 = research proposal, essay, or undrafted/unintroduced draft.
- R2 Political vehicle: 2 = an active vehicle likely to move (bill with momentum, executive authority ready); 1 = a vehicle exists but is stalled, minority-only, or early; 0 = none.
- R3 Time to start: 2 = could start within ~6 months of adoption; 1 = 6–24 months; 0 = more than 2 years or needs a treaty.

## Not scored
- stack_role: one or more of gauge (measures/reports), limit (sets the cap/threshold), brake (pauses/halts), referee (independent decider/verifier), exit (resumption rules).
- flags: antitrust_exposure (true if it requires lab-to-lab coordination that may raise antitrust issues), needs_china (true if it only works with Chinese participation).

## Evidence rule
Every numeric score needs a VERBATIM quote (≤40 words) from the PRIMARY text (the bill, the paper, the post itself) and its URL. Read the primary text (WebFetch, or curl/pdftotext for PDFs). If you cannot open the primary text, you may use a secondary source but mark "secondary": true, and prefer "?" over a guess. Never paraphrase inside "quote". "note" = one short plain sentence saying why that score (describe, don't praise or blame).
