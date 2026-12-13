"""Generate everything public from data/ and content/:
README.md, tables/*.md (readable on GitHub), and the site in docs/:
index.html (landing), one page per section, sources.html, changes.html, about.html, data.json,
and proposals.csv (one row per pacing proposal: bills, drafts, designs and asks; read by the team Google Sheet via IMPORTDATA).

usage: python scripts/build.py
Never edit the generated files by hand: CI rebuilds and fails if they differ.
"""
import csv
import datetime as dt
import html
import io
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from lib import LEVER_NAMES, LEVERS, ROOT, format_data, load_all  # noqa: E402

SITE = "https://eliyahu-freedman.github.io/who-is-pacing-what/"
REPO = "https://github.com/eliyahu-freedman/who-is-pacing-what"
SOURCE_GROUPS = ["states", "labs", "compute", "executive", "congress", "proposals",
                 "international", "courts", "verification", "discourse"]
SOURCE_GROUP_NAMES = {"states": "US states", "labs": "Frontier AI companies", "compute": "Compute supply chain",
                      "executive": "US executive branch", "congress": "Congress", "proposals": "Non-governmental proposals",
                      "international": "International", "courts": "Courts (see US states and US executive branch)",
                      "verification": "Verification technology", "discourse": "Online discourse"}
NEW_WINDOW_DAYS = 14
NEW_MAX = 8
NEW_PRIORITY = ["06-", "05-", "02-", "01-", "07-", "04-", "03-", "08-", "09-"]
LINK = re.compile(r"(\[(P|S)\]\s*)?\[([^\]]+)\]\((https?://[^)\s]+)\)")


def fmt_date(iso):
    d = dt.date.fromisoformat(str(iso))
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def page_of(section):
    return section["file"][3:].replace(".yaml", ".html")


ACTOR_COLS = {"state", "lab", "firm", "agency", "actor", "jurisdiction or forum", "group"}


def clip(text, n=110):
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text or "")
    if len(plain) <= n:
        return plain
    cut = plain[:n].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "…"


def row_title(t, r):
    """Short label for a row: actor + what (for actor-first tables), else the first non-date column."""
    cols = [c for c in t["columns"] if c.lower() != "date"]
    first = r["cells"][cols[0]]
    if (cols[0].lower() in ACTOR_COLS or len(first) < 12) and len(cols) > 1:
        return clip(f"{first}: {clip(r['cells'][cols[1]], 90)}", 130)
    return clip(first, 130)


DATE_AT_START = re.compile(r"^((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.? \d{1,2}, \d{4})")


def row_date(t, r):
    for c in t["columns"]:
        if c.lower() == "date":
            return r["cells"][c]
    for c in t["columns"]:  # e.g. "Date and next step": "Dec 7, 2026, first day of ..."
        if c.lower().startswith("date"):
            m = DATE_AT_START.match(r["cells"][c] or "")
            if m:
                return m.group(1)
    return ""


def row_blurb(t, r):
    """A one-line detail for cards: the first substantive column that isn't the title or a date."""
    title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", row_title(t, r))
    for c in t["columns"][1:]:
        v = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", r["cells"].get(c) or "")
        if c.lower() == "date" or len(v) < 25 or v[:40] in title or re.match(r"(?i)none (named|found|recorded)", v):
            continue
        return clip(v, 200)
    return ""


def footnotes(d):
    """row id -> list of {url|None, tier, label, check, note} from the row's own sources and
    the appendix entries that point at it."""
    out = {}
    for s in d["sections"]:
        for t in s["tables"]:
            for r in t["rows"]:
                for src in r.get("sources") or []:
                    out.setdefault(r["id"], []).append({
                        "url": src["url"], "tier": src["tier"],
                        "label": re.sub(r"^www\.", "", src["url"].split("/")[2]),
                        "check": f"Quote checked {src.get('accessed', '')}", "note": src.get("quote", "")})
    for key in SOURCE_GROUPS:
        for e in (d["sources"].get(key) or {}).get("rows", []):
            links = LINK.findall(e["source"] or "")
            if not links:
                # older entries use "[S] Outlet (date) — https://url ; [S] Other — https://url"
                links = [("", t, re.sub(r"\s*\(.*?\)\s*$", "", lab).strip(" ;"), u)
                         for t, lab, u in re.findall(r"\[(P|S)\]\s*([^—\[]+?)\s*—\s*(https?://\S+?)(?=\s*;|\s*$|\s+\[)", e["source"] or "")]
            tier0 = (re.match(r"\s*\\?\[(P|S)\\?\]", e["source"] or "") or [None, ""])[1]
            for rid in e.get("for") or []:
                if links:
                    for _, tier, label, url in links:
                        out.setdefault(rid, []).append({"url": url, "tier": tier or tier0, "label": label,
                                                        "check": e["check"], "note": e["notes"]})
                else:
                    out.setdefault(rid, []).append({"url": None, "tier": tier0,
                                                    "label": re.sub(r"^\s*\[(P|S)\]\s*", "", e["source"] or ""),
                                                    "check": e["check"], "note": e["notes"]})
    # drop exact duplicate urls per row, keep order
    for rid, fns in out.items():
        seen, keep = set(), []
        for f in fns:
            k = f["url"] or f["label"]
            if k not in seen:
                seen.add(k)
                keep.append(f)
        out[rid] = keep
    return out


def all_table_rows(d):
    for s in d["sections"]:
        for t in s["tables"]:
            if t.get("kind") != "levers":
                for r in t["rows"]:
                    yield s, t, r


def whats_new(d):
    """Changelog entries and newly added rows near the latest sweep, best first."""
    last = dt.date.fromisoformat(str(d["meta"]["last_sweep"]))
    rows = {r["id"]: (s, t, r) for s, t, r in all_table_rows(d)}
    items, seen = [], set()
    for e in d["changelog"]:
        rid = e.get("row")
        if e.get("kind") == "correction":
            continue  # source or wording fixes stay off the front page (they're on changes.html)
        if rid in rows and (last - dt.date.fromisoformat(str(e["date"]))).days <= NEW_WINDOW_DAYS:
            if rid not in seen:
                seen.add(rid)
                is_new = str(rows[rid][2].get("added", "")) == str(e["date"]) or \
                    str(e["change"]).startswith(("Added", rows[rid][2].get("headline", "")[:12] or "\0"))
                items.append({"row": rid, "date": str(e["date"]), "change": e["change"],
                              "status": "new" if is_new else "updated"})
    added = [(str(r.get("added")), s, t, r) for s, t, r in rows.values() if r.get("added")]
    if added:
        newest = max(a[0] for a in added)
        cutoff = dt.date.fromisoformat(newest) - dt.timedelta(days=NEW_WINDOW_DAYS)
        recent = [a for a in added if dt.date.fromisoformat(a[0]) >= cutoff and a[3]["id"] not in seen]
        recent.sort(key=lambda a: (-dt.date.fromisoformat(a[0]).toordinal(),
                                   next(i for i, p in enumerate(NEW_PRIORITY) if a[1]["file"].startswith(p)),
                                   a[1]["tables"].index(a[2]), a[2]["rows"].index(a[3])))
        # newest first, then mix sections (round-robin in NEW_PRIORITY order)
        buckets = {}
        for a in recent:
            buckets.setdefault((a[0], a[1]["file"]), []).append(a)
        order = sorted(buckets, key=lambda k: (-dt.date.fromisoformat(k[0]).toordinal(),
                                               next(i for i, p in enumerate(NEW_PRIORITY) if k[1].startswith(p))))
        for date in sorted({k[0] for k in order}, reverse=True):
            queues = [buckets[k] for k in order if k[0] == date]
            while any(queues):
                for q in queues:
                    if q:
                        iso, s, t, r = q.pop(0)
                        items.append({"row": r["id"], "date": iso, "change": None, "status": "new"})
    total = len(items)
    return items[:NEW_MAX], total


def picks(d):
    p = ROOT / "content" / "picks.yaml"
    data = yaml.safe_load(p.read_text()) if p.exists() else None
    return [x for x in (data or []) if x.get("row")]


def lede_text(d):
    p = ROOT / "content" / "lede.md"
    return p.read_text().replace("{{as_of}}", fmt_date(d["meta"]["last_sweep"])) if p.exists() else ""


def intro_text(d):
    return (ROOT / "content" / "intro.md").read_text().replace("{{as_of}}", fmt_date(d["meta"]["last_sweep"]))


# ---------------------------------------------------------------- markdown output

def md_cell(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def md_table(header, rows):
    out = ["| " + " | ".join(md_cell(h) for h in header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(md_cell(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def lever_rows(t):
    return [[r["name"]] + [(r.get("levers") or {}).get(k, "") for k in LEVERS] for r in t["rows"]]


def fn_md(fns):
    parts = [f"[{i}]({f['url']})" if f["url"] else f"[{i}] {f['label']}" for i, f in enumerate(fns, 1)]
    return (" Sources: " + " ".join(parts)) if parts else ""


def section_md(s, fns):
    out = [f"# {s['order']}. {s['title']}", ""]
    notes = list(enumerate(s.get("notes") or []))
    done = set()
    for t in s["tables"]:
        if t.get("title"):
            out += [f"## {t['title']}", ""]
        if t.get("kind") == "levers":
            out += [md_table([t["row_label"]] + LEVER_NAMES, lever_rows(t)), ""]
            if s.get("lever_legend"):
                out += [s["lever_legend"], ""]
        else:
            rows = []
            for r in t["rows"]:
                vals = list(r["cells"].values())
                vals[-1] = (vals[-1] or "") + fn_md(fns.get(r["id"], []))
                rows.append(vals)
            out += [md_table(t["columns"], rows), ""]
        for i, n in notes:
            if i not in done and n.get("under") == t.get("title"):
                out += [n["text"], ""]
                done.add(i)
    out += [n["text"] + "\n" for i, n in notes if i not in done]
    return "\n".join(out)


def sources_md(d):
    out = ["# Sources", "",
           "How each row was checked, by group. **[P]** primary source, **[S]** secondary. The same "
           "sources appear as numbered links at the end of each row in the section tables.", ""]
    for key in SOURCE_GROUPS:
        s = d["sources"].get(key)
        if s:
            out += [f"## {s['group']}", "",
                    md_table(s["columns"], [[r["measure"], r["source"], r["check"], r["notes"]]
                                            for r in s["rows"]]), ""]
    return "\n".join(out)


def readme(d, fns, new, total_new):
    rows = {r["id"]: (s, t, r) for s, t, r in all_table_rows(d)}
    summ = d["summary"]
    out = [f"# Who Is Pacing What?", "", lede_text(d).strip(), "",
           f"**Browse the tracker: {SITE}**", "", "## New", ""]
    for it in new:
        s, t, r = rows[it["row"]]
        what = it["change"] or f"Added in the {fmt_date(it['date'])} update"
        out.append(f"- **{row_title(t, r)}** ({s['title']}). {what}. "
                   f"[More]({SITE}{page_of(s)}#{r['id']})")
    if total_new > len(new):
        out.append(f"- …and {total_new - len(new)} more: [what changed]({SITE}changes.html)")
    pk = picks(d)
    if pk:
        out += ["", "## Our picks", ""]
        for p in pk:
            if p["row"] in rows:
                s, t, r = rows[p["row"]]
                out.append(f"- **{row_title(t, r)}**. {p.get('blurb', '').strip()} "
                           f"[More]({SITE}{page_of(s)}#{r['id']})")
    out += ["", "## Who holds which pacing levers", "",
            md_table(summ["columns"], [[r["group"]] + [(r.get("levers") or {}).get(k, "") for k in LEVERS]
                                       for r in summ["rows"]]), "", summ["legend"], "",
            "## The full tracker", ""]
    for s in d["sections"]:
        n = sum(len(t["rows"]) for t in s["tables"] if t.get("kind") != "levers")
        out.append(f"- [{s['order']}. {s['title']}](tables/{s['file'].replace('.yaml', '.md')}) ({n} rows)")
    nrows = sum(1 for _ in all_table_rows(d))
    out += ["- [Sources](tables/sources.md)", "- [Why this tracker (introduction)](content/intro.md)", "",
            "## How this is kept up to date", "",
            f"Last checked: **{fmt_date(d['meta']['last_sweep'])}** · {nrows} rows.", "",
            "An AI agent (Claude) checks for new pacing measures every day and opens a pull request. "
            "A change is merged automatically only if every new or changed row cites a primary "
            "source (or two independent secondary ones) and each cited quote is found on the "
            "source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a "
            "human. The lede, introduction and picks are written by hand and never edited by the agent.", "",
            "Spotted an error or a missing measure? Open an issue with a link to the source.", "",
            "## Reuse", "",
            "Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). "
            "Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).", ""]
    return "\n".join(out)


# ---------------------------------------------------------------- site

def site_payload(d, fns, new, total_new):
    sections = []
    for s in d["sections"]:
        s2 = {k: v for k, v in s.items() if k != "file"}
        s2["page"] = page_of(s)
        s2["tables"] = []
        for t in s["tables"]:
            t2 = dict(t)
            if t.get("kind") != "levers":
                t2["rows"] = [dict(r, fn=[{k: f[k] for k in ("url", "tier", "label")} for f in fns.get(r["id"], [])], title=row_title(t, r), date=row_date(t, r), blurb=row_blurb(t, r))
                              for r in t["rows"]]
            s2["tables"].append(t2)
        sections.append(s2)
    return {
        "as_of": fmt_date(d["meta"]["last_sweep"]),
        "lede": lede_text(d),
        "intro": intro_text(d),
        "summary": d["summary"],
        "levers": LEVERS,
        "lever_names": LEVER_NAMES,
        "sections": sections,
        "new": new, "new_total": total_new,
        "picks": picks(d),
        "sources": [dict(d["sources"][k], group=SOURCE_GROUP_NAMES.get(k, d["sources"][k]["group"]))
                    for k in SOURCE_GROUPS if k in d["sources"]],
        "changelog": d["changelog"],
        "repo": REPO,
        "verdict": d["verdict"],
        "lever_defs": {l["key"]: l for l in d["levers"]},
        "events": d["events"],
        "scores": scores_payload(d),
        "stats": stats(d),
        "analysed": sorted(d["analyses"]),
        "designs": d["designs"],
        "endorsements": d["endorsements"],
        "bill_coverage": d["bill_coverage"],
        "glossary": d["glossary"],
        "builder": d["builder"],
        "scope": (ROOT / "content" / "scope.md").read_text() if (ROOT / "content" / "scope.md").exists() else "",
        "estimates": d["estimates"],
        "ticker": ticker(d),
    }


CRIT = [("D1", "Acts on AI-driven AI research"), ("D2", "Independent of the company"),
        ("D3", "Checkable without the company's own judgment"), ("D4", "Hard to get around"),
        ("D5", "Checks on whoever pulls the brake"), ("D6", "Has a defined exit"),
        ("D7", "Legible, with low side costs"), ("D8", "Real slowdown"), ("D9", "Overhang and leakage"),
        ("D10", "Side effects"), ("D11", "Enforcement and teeth"), ("R1", "Binding status"),
        ("R2", "Political vehicle"), ("R3", "In time")]
DESIGN_KEYS = {c for c, _ in CRIT if c.startswith("D")}
READY_KEYS = {"R1", "R2", "R3"}
RUBRIC_VERSION = "2"
DESIGN_MAX = 2 * len(DESIGN_KEYS)


def scores_payload(d):
    rows = {r["id"]: (s, t, r) for s, t, r in all_table_rows(d)}
    out = []
    for sc in d["scores"]:
        if sc["row"] not in rows:
            continue
        s, t, r = rows[sc["row"]]
        vals = sc["scores"]
        num = lambda keys: sum(v["score"] for k, v in vals.items() if k in keys and isinstance(v["score"], int))
        out.append({**sc, "title": row_title(t, r), "section": s["title"], "page": page_of(s),
                    "design": num(DESIGN_KEYS),
                    "readiness": num(READY_KEYS),
                    "unknown": sum(1 for v in vals.values() if v["score"] == "?")})
    out.sort(key=lambda x: (-x["design"], -x["readiness"], x["title"]))
    return {"criteria": CRIT, "items": out, "version": RUBRIC_VERSION, "design_max": DESIGN_MAX, "readiness_max": 6}


def stats(d):
    ev = d["events"]
    labs = [e for e in ev if e["lane"] == "labs"]
    gov = [e for e in ev if e["lane"] in ("federal", "international")]
    dc = [e for e in ev if e["kind"] == "data_center_pause"]
    state_rows = next(t for s in d["sections"] if s["file"].startswith("01-") for t in s["tables"]
                      if t.get("kind") != "levers")["rows"]
    enacted = sum(1 for r in state_rows if r["cells"].get("Stage", "").lower().startswith("enacted"))
    pending_states = sum(1 for r in state_rows if not re.match(r"(?i)enacted|vetoed|stricken", r["cells"].get("Stage", "")))
    congress = sum(len(t["rows"]) for s in d["sections"] if s["file"].startswith("05-") for t in s["tables"]
                   if t.get("kind") != "levers")
    proposals = sum(len(t["rows"]) for s in d["sections"] if s["file"].startswith("06-") for t in s["tables"]
                    if t.get("kind") != "levers")
    return {"lab_actions": len(labs), "lab_pauses": sum(1 for e in labs if e["kind"] == "training_pause"),
            "gov_actions": len(gov), "data_center_pauses": len(dc), "state_laws_enacted": enacted,
            "state_bills_pending": pending_states, "congress_items": congress, "proposals": proposals,
            "rows": sum(1 for _ in all_table_rows(d))}


def ticker(d, limit=40):
    """Latest verified news for the ticker, the Latest page and the RSS feed (newest first),
    plus dated figures from other trackers (data/context.yaml)."""
    rows = {r["id"]: (s, t, r) for s, t, r in all_table_rows(d)}
    items, seen = [], set()
    for e in d["changelog"]:
        if e.get("kind") == "correction" or e.get("row") not in rows:
            continue
        s, t, r = rows[e["row"]]
        key = (e["row"], str(e["date"]))
        if key in seen:
            continue
        seen.add(key)
        items.append({"date": str(e["date"]), "text": e["change"], "row": e["row"], "page": page_of(s),
                      "headline": r.get("headline") or row_title(t, r), "section": s["title"], "type": "tracker"})
    for ev in d["events"]:
        if ev.get("row") in rows and len(str(ev.get("start", ""))) == 10:
            s, t, r = rows[ev["row"]]
            items.append({"date": str(ev["start"]), "text": f"{ev.get('plain_actor', ev['actor'])}: {ev.get('plain_summary', ev['summary'])}",
                          "row": ev["row"], "page": page_of(s), "headline": ev.get("plain_actor", ev["actor"]),
                          "section": s["title"], "type": "event"})
    # one item per row per date; newest first
    uniq = {}
    for it in sorted(items, key=lambda x: (x["date"], x["type"] == "tracker"), reverse=True):
        uniq.setdefault((it["row"], it["date"]), it)
    news = sorted(uniq.values(), key=lambda x: x["date"], reverse=True)[:limit]
    ctx = [c for c in d.get("context", []) if c.get("label") and str(c.get("url", "")).startswith("http")]
    return {"news": news, "context": ctx}


def write_feed(payload):
    """RSS 2.0 feed of the latest tracker news."""
    from email.utils import format_datetime
    items = []
    for it in payload["ticker"]["news"]:
        when = dt.datetime.fromisoformat(it["date"] + "T12:00:00+00:00")
        link = f"{SITE}{it['page']}#{it['row']}"
        items.append(
            "<item><title>{t}</title><link>{l}</link><guid isPermaLink=\"false\">{g}</guid>"
            "<pubDate>{p}</pubDate><description>{d}</description><category>{c}</category></item>".format(
                t=html.escape(it["headline"]), l=html.escape(link), g=html.escape(it["row"] + "@" + it["date"]),
                p=format_datetime(when), d=html.escape(it["text"]), c=html.escape(it["section"])))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
           "<title>Who Is Pacing What? Latest</title>"
           f"<link>{SITE}</link><description>Verified updates on efforts to slow down or limit frontier AI.</description>"
           # deterministic: the newest item's date, so rebuilding gives identical output
           f"<lastBuildDate>{format_datetime(dt.datetime.fromisoformat((payload['ticker']['news'][0]['date'] if payload['ticker']['news'] else '2026-12-06') + 'T12:00:00+00:00'))}</lastBuildDate>"
           + "".join(items) + "</channel></rss>\n")
    (ROOT / "docs" / "feed.xml").write_text(xml)


# Tables that hold proposals, the type label each row gets, and which statuses count as a proposal (None = every row).
PROPOSAL_TABLES = [
    ("proposals-t1", "Non-governmental: domestic design", None),
    ("proposals-t2", "Non-governmental: international / treaty design", None),
    ("proposals-t3", "Non-governmental: civil-society ask", None),
    ("congress-t1", "US Congress bill or draft", {"Introduced bill", "Draft or announced bill", "Proposal"}),
    ("states-t1", "US state bill", None),
    ("international-t1", "Foreign or international measure", {"Introduced bill", "Draft or announced bill", "Proposal",
                                                               "Vetoed or failed", "Enacted, not yet in effect"}),
    ("discourse-t1", "Online post with a proposal", {"Proposal"}),
]


def split_trailing_paren(text):
    """'MONITOR Act, S.5856 (Schiff)' -> ('MONITOR Act, S.5856', 'Schiff')."""
    m = re.match(r"^(.*\S)\s*\(([^()]*)\)$", text or "")
    return (m.group(1), m.group(2)) if m else ((text or "").strip(), "")


def proposal_fields(tid, r):
    """(title, authors / source, status text) for one tracker row."""
    c = r.get("cells", {})
    if tid == "congress-t1":
        title, who = split_trailing_paren(c.get("Bill (sponsors)", ""))
        return title, who, c.get("Status") or r.get("status", "")
    if tid == "states-t1":
        return c.get("Measure", ""), c.get("State", "") + " legislature", "; ".join(
            x for x in [c.get("Stage", ""), c.get("Date and next step", "")] if x)
    if tid == "international-t1":
        title, who = split_trailing_paren(c.get("Measure", ""))
        where = c.get("Jurisdiction or forum", "")
        return title, f"{where}: {who}" if who else where, c.get("Status") or r.get("status", "")
    if tid == "discourse-t1":
        m = re.match(r"^“(.+?)”\s*\((.*)\)$", c.get("Post (author, venue)", ""))
        return (m.group(1), m.group(2), r.get("status", "")) if m else (r.get("headline", ""), c.get("Post (author, venue)", ""), r.get("status", ""))
    who, title, venue = split_citation(c.get("Proposal") or c.get("Group") or "")
    who = re.sub(r"\s*\[[PS]\]$", "", who)
    if venue:
        who = (f"{who}, {venue}" if who.endswith(")") else f"{who} ({venue})") if who else venue
    return title or r.get("headline", ""), who, r.get("status", "")


def split_citation(cell):
    """'Authors, “Title,” Venue' -> (authors, title, venue); no quoted title -> (cell, '', '')."""
    m = re.match(r"^(.+?),\s*“(.+?)[,.]?”\s*,?\s*(.*)$", cell or "")
    if not m:
        return (cell or "").strip(), "", ""
    return m.group(1).strip(), m.group(2).strip(), m.group(3).strip().strip("()")


STOP = {"with", "from", "that", "this", "into", "their", "would", "should", "about", "after", "under", "pacing",
        "frontier", "artificial", "intelligence", "legislature", "project", "proposal", "proposals", "three",
        "papers", "economics", "draft", "first", "state", "states", "bill", "act", "and", "the", "for", "of"}


def best_link(r, title, who, primary=None):
    """The row's own source when several rows share one footnote list: the scored primary URL if any,
    else the footnote whose label or URL names the row's authors or bill number; official sites, then primary-tier, first."""
    if primary:
        return primary
    fns = [f for f in r.get("fn") or [] if f.get("url")]
    if not fns:
        return ""
    text = f"{title} {who}"
    toks = {t.lower() for t in re.findall(r"[A-Za-z][A-Za-z\-]{3,}", text)} - STOP
    nums = {re.sub(r"[^0-9a-z]", "", n.lower()) for n in re.findall(r"\b(?:[A-Z]{1,3}\.?\s?)+\d{3,5}\b|\b\d{4}\.\d{5}\b", text)}
    def score(f):
        lab = (f.get("label", "") + " " + f["url"]).lower()
        flat = re.sub(r"[^0-9a-z]", "", lab)
        sc = 3 * sum(1 for t in toks if t in lab) + 4 * sum(1 for n in nums if n and n in flat)
        sc += 1 if f.get("tier") == "P" else 0
        host = f["url"].split("/")[2].lower() if f["url"].count("/") >= 2 else ""
        sc += 4 if re.search(r"\.gov$|\.gov\.|legislature|leginfo|capitol\.|parliament\.uk|europa\.eu|\.go\.jp", host) else 0
        sc -= 2 if re.search(r"linkpost|republication|archive|tracker|mirror|via |\bapi\b|/api/", lab) else 0
        return sc
    return max(fns, key=score)["url"]  # max keeps the first of equal scores


def write_proposals_csv(payload):
    """docs/proposals.csv: one row per pacing proposal across the tracker (bills, drafts, designs, asks),
    newest first, stable id first so sheet notes can key on it."""
    tables = {t.get("id"): (sec, t) for sec in payload["sections"] for t in sec["tables"]}
    primary = {it["row"]: it.get("primary_url") for it in (payload.get("scores") or {}).get("items", []) if it.get("primary_url")}
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["id", "Type", "Title", "Authors / source", "Date", "Link", "TL;DR", "Status", "Tracker entry", "Added"])
    rows = []
    for tid, kind, keep in PROPOSAL_TABLES:
        if tid not in tables:
            continue
        sec, t = tables[tid]
        for r in t["rows"]:
            if keep is not None and r.get("status") not in keep:
                continue
            title, who, status = proposal_fields(tid, r)
            title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)  # markdown link -> its text
            head = (r.get("headline") or "").rstrip(".")
            tldr = " ".join(x for x in [head + "." if head else "", r.get("summary") or ""] if x).strip()
            # an international row's "who" starts with the jurisdiction, which every outlet mentions
            link = best_link(r, title, (who.split(": ", 1)[1] if ": " in who else "") if tid == "international-t1" else who, primary.get(r["id"]))
            rows.append([r["id"], kind, title, who, r.get("date_iso") or r.get("cells", {}).get("Date", ""), link,
                         tldr, status, f"{SITE}{sec['page']}#{r['id']}", r.get("added", "")])
    def norm(t):
        return re.sub(r"[^a-z0-9]", "", t.lower())
    designs = {norm(x[2]) for x in rows if not x[1].startswith("Online post")}
    # an online post that is already listed as a design is not listed twice
    uniq = [x for x in rows if not (x[1].startswith("Online post") and norm(x[2]) in designs)]
    rows = sorted(uniq, key=lambda x: x[4] or "", reverse=True)
    w.writerows(rows)
    (ROOT / "docs" / "proposals.csv").write_text(out.getvalue())


def write_pages(payload):
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    for old in docs.glob("*.html"):
        old.unlink()
    (docs / "data.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1))
    tpl = (ROOT / "scripts" / "site_template.html").read_text()
    pages = [("index.html", "home", "Who Is Pacing What? A tracker of AI pacing measures"),
             ("sources.html", "sources", "Sources · Who Is Pacing What?"),
             ("changes.html", "changes", "What changed · Who Is Pacing What?"),
             ("about.html", "about", "Why this tracker · Who Is Pacing What?")]
    pages += [("top-proposals.html", "top", "Top proposals · Who Is Pacing What?"),
              ("designs.html", "designs", "Who supports what · Who Is Pacing What?"),
              ("happened.html", "happened", "What has happened · Who Is Pacing What?"),
              ("tracker.html", "tracker", "The full tracker · Who Is Pacing What?"),
              ("builder.html", "builder", "Design a pacing proposal · Who Is Pacing What?"),
              ("latest.html", "latest", "Latest · Who Is Pacing What?")]
    pages += [(s["page"], "section:" + s["page"], f"{s['order']}. {s['title']} · Who Is Pacing What?")
              for s in payload["sections"]]
    titles = {r["id"]: r["title"] for s in payload["sections"] for t in s["tables"] if t.get("kind") != "levers"
              for r in t["rows"]}
    def atitle(aid):
        return "Analysis: " + clip(titles.get(aid, aid), 90) + " · Who Is Pacing What?"
    pages += [(f"analysis/{aid}.html", "analysis:" + aid, atitle(aid)) for aid in payload["analysed"]]
    adir = docs / "analysis"
    adir.mkdir(exist_ok=True)
    for old in adir.glob("*.html"):
        old.unlink()
    for fname, page, title in pages:
        base = "../" if "/" in fname else ""
        html_ = (tpl.replace("{{page}}", page).replace("{{title}}", html.escape(title))
                 .replace("{{base}}", base).replace("{{as_of}}", html.escape(payload["as_of"])))
        (docs / fname).write_text(html_)
    return len(pages)


def main():
    format_data()
    d = load_all()
    fns = footnotes(d)
    new, total_new = whats_new(d)
    tdir = ROOT / "tables"
    tdir.mkdir(exist_ok=True)
    for old in tdir.glob("*.md"):
        old.unlink()
    for s in d["sections"]:
        (tdir / s["file"].replace(".yaml", ".md")).write_text(section_md(s, fns))
    (tdir / "sources.md").write_text(sources_md(d))
    (ROOT / "README.md").write_text(readme(d, fns, new, total_new))
    payload = site_payload(d, fns, new, total_new)
    n = write_pages(payload)
    write_feed(payload)
    write_proposals_csv(payload)
    (ROOT / "docs" / "analyses.json").write_text(json.dumps(d["analyses"], ensure_ascii=False, indent=1))
    print(f"built README.md, {len(d['sections']) + 1} tables, {n} pages")


if __name__ == "__main__":
    main()
