"""Generate everything public from data/ and content/:
README.md, tables/*.md (readable on GitHub), docs/index.html + docs/data.json (the site).

usage: python scripts/build.py
Never edit the generated files by hand: CI rebuilds and fails if they differ.
"""
import html
import json

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib import LEVER_NAMES, LEVERS, ROOT, format_data, load_all  # noqa: E402

SITE = "https://eliyahu-freedman.github.io/who-is-pacing-what/"
REPO = "https://github.com/eliyahu-freedman/who-is-pacing-what"
SOURCE_GROUPS = ["states", "labs", "compute", "executive", "congress", "proposals",
                 "international", "courts", "verification"]


def fmt_date(iso):
    import datetime as dt
    d = dt.date.fromisoformat(str(iso))
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def md_cell(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


def md_table(header, rows):
    out = ["| " + " | ".join(md_cell(h) for h in header) + " |",
           "|" + "---|" * len(header)]
    out += ["| " + " | ".join(md_cell(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def lever_rows(t):
    return [[r["name"]] + [(r.get("levers") or {}).get(k, "") for k in LEVERS] for r in t["rows"]]


def section_md(s):
    out = [f"# {s['order']}. {s['title']}", ""]
    notes_done = set()
    for t in s["tables"]:
        if t.get("title"):
            out += [f"## {t['title']}", ""]
        for i, n in enumerate(s.get("notes") or []):
            if n.get("under") == t.get("title") and i not in notes_done and t.get("kind") != "levers":
                out += [n["text"], ""]
                notes_done.add(i)
        if t.get("kind") == "levers":
            out += [md_table([t["row_label"]] + LEVER_NAMES, lever_rows(t)), ""]
            if s.get("lever_legend"):
                out += [s["lever_legend"], ""]
        else:
            out += [md_table(t["columns"], [list(r["cells"].values()) for r in t["rows"]]), ""]
        for i, n in enumerate(s.get("notes") or []):
            if n.get("under") == t.get("title") and i not in notes_done:
                out += [n["text"], ""]
                notes_done.add(i)
    for i, n in enumerate(s.get("notes") or []):
        if i not in notes_done:
            out += [n["text"], ""]
    return "\n".join(out)


def sources_md(d):
    out = ["# Sources", "",
           "Source checks for each row, by group. **[P]** primary source, **[S]** secondary. "
           "Rows added or changed by the daily update also carry their own sources and quotes "
           "in `data/`.", ""]
    for key in SOURCE_GROUPS:
        s = d["sources"].get(key)
        if not s:
            continue
        out += [f"## {s['group']}", "",
                md_table(s["columns"], [[r["measure"], r["source"], r["check"], r["notes"]]
                                        for r in s["rows"]]), ""]
    return "\n".join(out)


def intro_text(d):
    return (ROOT / "content" / "intro.md").read_text().replace("{{as_of}}", fmt_date(d["meta"]["last_sweep"]))


def readme(d, files):
    intro = intro_text(d)
    summ = d["summary"]
    rows = [[r["group"]] + [(r.get("levers") or {}).get(k, "") for k in LEVERS] for r in summ["rows"]]
    nrows = sum(len(t["rows"]) for s in d["sections"] for t in s["tables"] if t.get("kind") != "levers")
    out = [intro.rstrip(), "", md_table(summ["columns"], rows), "", summ["legend"], "",
           f"**Browse it as a site: {SITE}**", "",
           "## Sections", ""]
    for s, f in files:
        n = sum(len(t["rows"]) for t in s["tables"] if t.get("kind") != "levers")
        out.append(f"- [{s['order']}. {s['title']}](tables/{f}) ({n} rows)")
    out += ["- [Sources](tables/sources.md)", "", "## Latest changes", ""]
    for e in d["changelog"][:15]:
        out.append(f"- {fmt_date(e['date'])}: {e['change']}")
    out += ["", "All changes: [data/changelog.yaml](data/changelog.yaml) and the commit history.", "",
            "## How this is kept up to date", "",
            f"Last checked: **{fmt_date(d['meta']['last_sweep'])}** · {nrows} rows.", "",
            "An AI agent (Claude) checks for new pacing measures every day and opens a pull request. "
            "A change is merged automatically only if every new or changed row cites a primary "
            "source (or two independent secondary ones) and each cited quote is found on the "
            "source page by `scripts/check.py`. Deletions and leads it cannot confirm wait for a "
            "human. The introduction is written by hand and is never edited by the agent.", "",
            "Spotted an error or a missing measure? Open an issue with a link to the source.", "",
            "## Reuse", "",
            "Data and text: [CC BY 4.0](LICENSE). Scripts: MIT ([LICENSE-CODE](LICENSE-CODE)). "
            "Machine-readable: [docs/data.json](docs/data.json) and the YAML files in [data/](data/).", ""]
    return "\n".join(out)


def site_payload(d):
    return {
        "as_of": fmt_date(d["meta"]["last_sweep"]),
        "intro": intro_text(d),
        "summary": d["summary"],
        "levers": LEVERS,
        "lever_names": LEVER_NAMES,
        "sections": [{k: v for k, v in s.items() if k != "file"} for s in d["sections"]],
        "sources": [d["sources"][k] for k in SOURCE_GROUPS if k in d["sources"]],
        "changelog": d["changelog"],
        "repo": REPO,
    }


def main():
    format_data()
    d = load_all()
    tdir = ROOT / "tables"
    tdir.mkdir(exist_ok=True)
    for old in tdir.glob("*.md"):
        old.unlink()
    files = []
    for s in d["sections"]:
        f = s["file"].replace(".yaml", ".md")
        (tdir / f).write_text(section_md(s))
        files.append((s, f))
    (tdir / "sources.md").write_text(sources_md(d))
    (ROOT / "README.md").write_text(readme(d, files))

    payload = site_payload(d)
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / "data.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1))
    tpl = (ROOT / "scripts" / "site_template.html").read_text()
    blob = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    page = tpl.replace("/*DATA*/null", blob).replace("{{as_of}}", html.escape(payload["as_of"]))
    (docs / "index.html").write_text(page)
    print(f"built README.md, {len(files) + 1} tables, docs/index.html")


if __name__ == "__main__":
    main()
