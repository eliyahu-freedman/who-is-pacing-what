"""Validate the tracker data. Run on every pull request (and locally before one).

usage:
  python scripts/check.py                 # schema checks only
  python scripts/check.py --base origin/main   # also check what changed since base

Exit codes: 0 ok · 1 errors (never merge) · 2 needs the maintainer's review (deletions or
edits to content/); CI lets 2 through only when the PR has the label maintainer-approved.

Rules for every row that is new or whose cells/levers changed since base:
  * it has `sources`: at least one with tier P, or two tier-S sources on different sites
  * every source has url, tier, quote, accessed; the quote is on the page, checked live,
    or else in the excerpt file that scripts/fetch_source.py wrote
  * last_checked is set to a date in the PR, and data/changelog.yaml has an entry for its id
"""
import argparse
import datetime as dt
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlparse

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from lib import LEVERS, ROOT, SYMBOLS, all_rows, excerpt_path, load_all, norm  # noqa: E402

ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
STATUSES = {"In force", "Enacted, not yet in effect", "Voluntary commitment", "Introduced bill",
            "Draft or announced bill", "Vetoed or failed", "Proposal", "Statement or commentary",
            "Investigation or lawsuit", "Report or hearing", "Research",
            "Government request or guidance", "Passed, not yet law"}
errors, warnings, review = [], [], []


def err(m):
    errors.append(m)


def schema(d):
    ids = {}
    for where, r in all_rows(d):
        rid = r.get("id")
        if not rid or not re.match(r"^[a-z0-9-]+$", rid):
            err(f"{where}: bad or missing id {rid!r}")
            continue
        if rid in ids:
            err(f"{where}: duplicate id {rid} (also in {ids[rid]})")
        ids[rid] = where
        if "last_checked" in r and not ISO.match(str(r["last_checked"])):
            err(f"{rid}: last_checked must be YYYY-MM-DD")
        for s in r.get("sources", []) or []:
            for k in ("url", "tier", "quote", "accessed"):
                if not s.get(k):
                    err(f"{rid}: source missing {k}")
            if s.get("tier") not in ("P", "S"):
                err(f"{rid}: source tier must be P or S")
            if s.get("accessed") and not ISO.match(str(s["accessed"])):
                err(f"{rid}: source accessed must be YYYY-MM-DD")
    for s in d["sections"]:
        for t in s["tables"]:
            if t.get("kind") == "levers":
                for r in t["rows"]:
                    for k, v in (r.get("levers") or {}).items():
                        if k not in LEVERS:
                            err(f"{r['id']}: unknown lever {k}")
                        if v not in SYMBOLS:
                            err(f"{r['id']}: lever {k} has {v!r}; use ● ◐ ○ ✕ or leave it out")
                    if not r.get("name"):
                        err(f"{r['id']}: lever row needs a name")
            else:
                cols = t.get("columns") or []
                for r in t["rows"]:
                    if not r.get("headline") or not r.get("summary"):
                        err(f"{r['id']}: needs a plain-English headline (6-12 words) and one-sentence summary")
                    bad = [a for a in (r.get("actions") or []) if a not in LEVERS]
                    if bad:
                        err(f"{r['id']}: unknown actions {bad}")
                    if r.get("status") not in STATUSES:
                        err(f"{r['id']}: status must be one of {sorted(STATUSES)}")
                    if r.get("date_iso") and not re.match(r"^\d{4}(-\d{2}(-\d{2})?)?$", str(r["date_iso"])):
                        err(f"{r['id']}: date_iso must be YYYY, YYYY-MM or YYYY-MM-DD")
                    b = r.get("bill")
                    if b is not None and (not isinstance(b, dict) or not b.get("numbers")):
                        err(f"{r['id']}: bill needs numbers")
                    if list((r.get("cells") or {}).keys()) != cols:
                        err(f"{r['id']}: cells must have exactly the table's columns, in order: {cols}")
    table_ids = {r["id"] for s in d["sections"] for t in s["tables"] if t.get("kind") != "levers"
                 for r in t["rows"]}
    for key, grp in d["sources"].items():
        for e in grp["rows"]:
            for rid in e.get("for") or []:
                if rid not in table_ids:
                    err(f"sources/{key}.yaml {e.get('id')}: for: {rid} is not a table row id")
    lanes = {"labs", "federal", "states", "international"}
    kinds = {"training_pause", "release_withheld", "release_limited", "government_directive",
             "government_request", "data_center_pause"}
    when = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
    for i, ev in enumerate(d["events"]):
        tag = f"events.yaml #{i + 1} ({ev.get('actor')})"
        if not when.match(str(ev.get("start", ""))) or (ev.get("end") and not when.match(str(ev["end"]))):
            err(f"{tag}: start/end must be YYYY-MM-DD or YYYY-MM")
        if ev.get("lane") not in lanes:
            err(f"{tag}: lane must be one of {sorted(lanes)}")
        if ev.get("kind") not in kinds:
            err(f"{tag}: kind must be one of {sorted(kinds)}")
        if ev.get("row") not in table_ids:
            err(f"{tag}: row {ev.get('row')} is not a table row id")
        if not ev.get("summary"):
            err(f"{tag}: needs a summary")
        if not ev.get("plain_actor") or not ev.get("plain_summary"):
            err(f"{tag}: needs plain_actor and plain_summary (everyday words, for the front page)")
    for i, inc in enumerate(d["incidents"]):
        tag = f"incidents.yaml #{i + 1} ({inc.get('label')})"
        if not when.match(str(inc.get("start", ""))) or (inc.get("end") and not when.match(str(inc["end"]))):
            err(f"{tag}: start/end must be YYYY-MM-DD or YYYY-MM")
        for k in ("label", "plain_actor", "plain_summary", "nightingale_url", "primary_url", "quote", "level"):
            if not inc.get(k):
                err(f"{tag}: needs {k}")
        for u in ("nightingale_url", "primary_url"):
            if inc.get(u) and not str(inc[u]).startswith("https://"):
                err(f"{tag}: {u} must be an https URL")
        for r in inc.get("related_rows") or []:
            if r not in table_ids:
                err(f"{tag}: related row {r} is not a table row id")
    crit = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10", "D11", "R1", "R2", "R3"]
    seen_scores = set()
    for sc in d["scores"]:
        rid = sc.get("row")
        if rid not in table_ids:
            err(f"scores.yaml: row {rid} is not a table row id")
        if rid in seen_scores:
            err(f"scores.yaml: {rid} scored twice")
        seen_scores.add(rid)
        for c in crit:
            x = (sc.get("scores") or {}).get(c)
            if not x or x.get("score") not in (0, 1, 2, "?"):
                err(f"scores.yaml {rid}: {c} needs score 0, 1, 2 or '?'")
            elif x["score"] != "?" and not (x.get("quote") and x.get("url")):
                err(f"scores.yaml {rid}: {c} scored {x['score']} needs a quote and url")
    dkeys = {x.get("key") for x in d["designs"]}
    bstat = {"statute", "notice", "power_only", "disclosure_only", "none"}
    for x in d["designs"]:
        for b in x.get("bills") or []:
            if b.get("status") not in bstat:
                err(f"designs.yaml {x.get('key')}: bill status must be one of {sorted(bstat)}")
    stances = {"proposes", "models", "power_only", "disclosure_only", "against"}
    etypes = {"lab", "congress", "state_bill", "gov_report", "research", "writer", "advocacy"}
    for i, x in enumerate(d["endorsements"]):
        tag = f"endorsements.yaml #{i + 1} ({x.get('who')})"
        if x.get("design") not in dkeys:
            err(f"{tag}: unknown design {x.get('design')}")
        if x.get("stance") not in stances:
            err(f"{tag}: stance must be one of {sorted(stances)}")
        if x.get("type") not in etypes:
            err(f"{tag}: type must be one of {sorted(etypes)}")
        if not str(x.get("url", "")).startswith("http"):
            err(f"{tag}: needs a source url")
        if not when.match(str(x.get("date", ""))):
            err(f"{tag}: date must be YYYY-MM-DD or YYYY-MM")
        if x.get("row") and x["row"] not in table_ids:
            err(f"{tag}: row {x['row']} is not a table row id")
    b = d.get("builder") or {}
    qkeys = {q["key"] for q in b.get("questions", [])}
    for pr in b.get("presets", []):
        for k in (pr.get("values") or {}):
            if k not in qkeys:
                err(f"builder.yaml preset {pr.get('key')}: unknown question {k}")
        if pr.get("row") and pr["row"] not in table_ids:
            err(f"builder.yaml preset {pr.get('key')}: row {pr['row']} is not a table row id")
    for q in b.get("questions", []):
        if q.get("design") and q["design"] not in dkeys:
            err(f"builder.yaml question {q['key']}: unknown design {q['design']}")
    for i, x in enumerate(d.get("estimates") or []):
        if not (x.get("quote") and str(x.get("url", "")).startswith("http")):
            err(f"estimates.yaml #{i + 1}: needs a verbatim quote and url")
    roles = {"start", "background", "for", "against", "model", "origin", "law"}
    for x in d.get("designs") or []:
        for i, r in enumerate(x.get("reading") or []):
            if r.get("role") not in roles or not r.get("title") or not r.get("by") or not str(r.get("url", "")).startswith("http"):
                err(f"designs.yaml {x['key']} reading #{i + 1}: needs role ({'/'.join(sorted(roles))}), title, by and url")
    for k, x in (d.get("explainers") or {}).items():
        if k != "theories" and k not in dkeys:
            err(f"data/explainers/{k}.md: file name must be a design key or 'theories'")
        if not x["body"] or not x["meta"].get("written"):
            err(f"data/explainers/{k}.md: needs front matter with written: YYYY-MM-DD and a body")
    for aid, a in d["analyses"].items():
        if aid not in table_ids:
            err(f"data/analyses/{aid}.md: file name must be a table row id")
        if not a["body"] or not a["meta"].get("written"):
            err(f"data/analyses/{aid}.md: needs front matter with written: YYYY-MM-DD and a body")
    for e in d["changelog"]:
        if not ISO.match(str(e.get("date", ""))) or not e.get("change"):
            err(f"changelog entry needs date and change: {e}")
        if e.get("kind", "news") not in ("news", "correction"):
            err(f"changelog kind must be news or correction: {e}")
    if not ISO.match(str(d["meta"].get("last_sweep", ""))):
        err("data/meta.yaml: last_sweep must be YYYY-MM-DD")
    return ids


def summary_consistency(d):
    rank = {"✕": 0, "○": 1, "◐": 2, "●": 3}
    tables = {s["group"]: t for s in d["sections"] for t in s["tables"]
              if t.get("kind") == "levers" and s.get("group")}
    for r in d["summary"]["rows"]:
        t = tables.get(r["group"])
        if not t:
            continue
        for k in LEVERS:
            vals = [x["levers"][k] for x in t["rows"] if (x.get("levers") or {}).get(k)]
            best = max(vals, key=rank.get) if vals else ""
            if best != (r.get("levers") or {}).get(k, ""):
                warnings.append(f"summary row {r['group']} / {k}: summary has "
                                f"{(r.get('levers') or {}).get(k) or 'blank'}, its table's strongest is {best or 'blank'}")


def load_base(ref):
    tmp = Path(tempfile.mkdtemp())
    files = subprocess.run(["git", "ls-tree", "-r", "--name-only", ref, "data", "content"],
                           cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    for f in files:
        p = tmp / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(subprocess.run(["git", "show", f"{ref}:{f}"], cwd=ROOT,
                                     capture_output=True, check=True).stdout)
    return tmp


def fingerprint(r):
    return yaml.safe_dump({k: r.get(k) for k in ("cells", "levers", "name", "measure", "source",
                                                  "check", "notes")}, sort_keys=True, allow_unicode=True)


_page_cache = {}


def quote_ok(src):
    from fetch_source import get_text
    q = norm(src["quote"])
    if src["url"] not in _page_cache:
        try:
            _page_cache[src["url"]] = norm(get_text(src["url"])[0])
        except Exception:
            _page_cache[src["url"]] = ""
    if q and q in _page_cache[src["url"]]:
        return "live"
    ex = excerpt_path(src["url"])
    if ex.exists():
        rec = yaml.safe_load(ex.read_text()) or {}
        for quote, text in (rec.get("quotes") or {}).items():
            if norm(quote) == q and q in norm(text):
                return "excerpt"
    return None


def changes(d, base_root, live):
    base = load_all(base_root)
    old = {r["id"]: r for _, r in all_rows(base) if r.get("id")}
    new = {r["id"]: r for _, r in all_rows(d) if r.get("id")}
    for rid in old.keys() - new.keys():
        review.append(f"row deleted: {rid}")
    if subprocess.run(["diff", "-rq", str(base_root / "content"), str(ROOT / "content")],
                      capture_output=True).returncode:
        review.append("content/ changed (the maintainer's own writing): needs their review")
    logged = {e.get("row") for e in d["changelog"]} | {
        x for e in d["changelog"] for x in (e.get("rows") or [])}
    changed = [rid for rid in new if rid not in old or fingerprint(new[rid]) != fingerprint(old[rid])]
    appendix = {r["id"] for grp in d["sources"].values() for r in grp["rows"]}
    for rid in [x for x in changed if x in appendix]:
        # appendix entries are themselves the sources: they need a link and a row to point at
        e = new[rid]
        if not re.search(r"\]\(https?://", e.get("source") or ""):
            err(f"{rid}: new/changed source entry needs at least one [Outlet](url) link")
        if not e.get("for"):
            err(f"{rid}: new/changed source entry needs for: [row ids]")
    def words(t):
        return re.findall(r"[\w'’-]+", (t or "").lower())

    def copy_edit(a, b):
        """True if every cell of b only removes words from a (no new claims)."""
        if a is None or set((a.get("cells") or {})) != set((b.get("cells") or {})):
            return False
        for k, v in (b.get("cells") or {}).items():
            old_w = words(a["cells"].get(k))
            for w in words(v):
                if w in old_w:
                    old_w.remove(w)
                else:
                    return False
        return (a.get("levers"), a.get("name")) == (b.get("levers"), b.get("name"))

    edits = [x for x in changed if x not in appendix and copy_edit(old.get(x), new[x])]
    if edits:
        print(f"{len(edits)} rows only had words removed (copy edits, no new source needed)")
    for rid in [x for x in changed if x not in appendix and x not in edits]:
        r = new[rid]
        srcs = r.get("sources") or []
        p = [s for s in srcs if s.get("tier") == "P"]
        s_domains = {urlparse(s.get("url", "")).netloc for s in srcs if s.get("tier") == "S"}
        if not p and len(s_domains) < 2:
            err(f"{rid}: new/changed row needs a tier-P source or two tier-S sources on different sites")
        if rid not in logged:
            err(f"{rid}: new/changed row needs an entry in data/changelog.yaml (row: {rid})")
        old_srcs = {(s.get("url"), s.get("quote")) for s in (old.get(rid, {}).get("sources") or [])}
        for s in srcs:
            if (s.get("url"), s.get("quote")) in old_srcs or not s.get("quote"):
                continue
            how = quote_ok(s) if live else ("skipped" if excerpt_path(s["url"]).exists() else None)
            if not how:
                err(f"{rid}: quote not found at {s['url']}: {s['quote'][:80]!r} "
                    f"(run scripts/fetch_source.py on it)")
    old_q = {(sc.get("row"), c, (x or {}).get("url"), (x or {}).get("quote"))
             for sc in base["scores"] for c, x in (sc.get("scores") or {}).items()}
    nq = 0
    for sc in d["scores"]:
        for c, x in (sc.get("scores") or {}).items():
            if x and x.get("score") != "?" and (sc.get("row"), c, x.get("url"), x.get("quote")) not in old_q:
                nq += 1
                how = quote_ok(x) if live else ("skipped" if excerpt_path(x["url"]).exists() else None)
                if not how:
                    err(f"scores.yaml {sc.get('row')} {c}: quote not found at {x['url']}: {x['quote'][:70]!r}")
    print(f"{len(changed)} rows new or changed since base; {nq} new score quotes")
    return changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base")
    ap.add_argument("--no-live", action="store_true", help="don't refetch pages (offline)")
    a = ap.parse_args()
    d = load_all()
    schema(d)
    summary_consistency(d)
    if a.base:
        changes(d, load_base(a.base), not a.no_live)
    for w in warnings:
        print("warning:", w)
    for r in review:
        print("NEEDS REVIEW:", r)
    for e in errors:
        print("ERROR:", e)
    if errors:
        sys.exit(1)
    if review and os.environ.get("MAINTAINER_APPROVED") != "1":
        sys.exit(2)
    print("ok")


if __name__ == "__main__":
    main()
