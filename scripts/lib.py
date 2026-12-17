"""Shared helpers: load the tracker data, normalise text for quote checks."""
import hashlib
import html
import re
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
EXCERPTS = ROOT / "sources" / "excerpts"

LEVERS = ["compute_cap", "training_gate", "deployment_limit", "internal_ai_rd",
          "evals_audits", "incident_reports", "halt_pause", "chips_data_centers"]
LEVER_NAMES = ["Compute cap", "Training gate", "Deployment limit", "Internal AI R&D",
               "Evals or audits", "Incident reports", "Halt or pause", "Chips and data centers"]
SYMBOLS = {"●", "◐", "○", "✕"}


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_all(root=ROOT):
    """Return dict with sections (ordered), summary, sources, changelog, meta."""
    data = root / "data"
    sections = [load_yaml(p) | {"file": p.name} for p in sorted(data.glob("[0-9][0-9]-*.yaml"))]
    sources = {p.stem: load_yaml(p) for p in sorted((data / "sources").glob("*.yaml"))}
    analyses = {}
    for p in sorted((data / "analyses").glob("*.md")) if (data / "analyses").exists() else []:
        text = p.read_text(encoding="utf-8")
        meta, body = {}, text
        if text.startswith("---\n"):
            head, body = text[4:].split("\n---\n", 1)
            meta = yaml.safe_load(head) or {}
        analyses[p.stem] = {"meta": meta, "body": body.strip()}
    explainers = {}
    for p in sorted((data / "explainers").glob("*.md")) if (data / "explainers").exists() else []:
        text = p.read_text(encoding="utf-8")
        meta, body = {}, text
        if text.startswith("---\n"):
            head, body = text[4:].split("\n---\n", 1)
            meta = yaml.safe_load(head) or {}
        explainers[p.stem] = {"meta": meta, "body": body.strip()}
    opt = lambda name: load_yaml(data / name) if (data / name).exists() else []
    content = root / "content"
    return {
        "sections": sections,
        "summary": load_yaml(data / "summary.yaml"),
        "sources": sources,
        "changelog": load_yaml(data / "changelog.yaml") or [],
        "meta": load_yaml(data / "meta.yaml"),
        "events": opt("events.yaml") or [],
        "incidents": opt("incidents.yaml") or [],
        "designs": opt("designs.yaml") or [],
        "endorsements": opt("endorsements.yaml") or [],
        "bill_coverage": opt("bill_coverage.yaml") or [],
        "glossary": opt("glossary.yaml") or [],
        "builder": opt("builder.yaml") or {},
        "estimates": opt("estimates.yaml") or [],
        "context": opt("context.yaml") or [],
        "scores": opt("scores.yaml") or [],
        "analyses": analyses,
        "explainers": explainers,
        "levers": load_yaml(content / "levers.yaml") if (content / "levers.yaml").exists() else [],
        "verdict": (content / "verdict.md").read_text().strip() if (content / "verdict.md").exists() else "",
    }


def all_rows(d):
    """Yield (where, row) for every record that carries an id."""
    for s in d["sections"]:
        for t in s["tables"]:
            for r in t["rows"]:
                yield f'{s["file"]}:{t["id"]}', r
    for key, s in d["sources"].items():
        for r in s["rows"]:
            yield f"sources/{key}.yaml", r


def norm(s):
    """Normalise for quote matching: unicode, quotes, dashes, whitespace, case."""
    s = html.unescape(s)
    s = unicodedata.normalize("NFKC", s)
    s = s.translate(str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"',
                                   "–": "-", "—": "-", "−": "-", " ": " ",
                                   "…": "..."}))
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def html_to_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    return html.unescape(raw)


def excerpt_path(url):
    return EXCERPTS / (hashlib.sha1(url.encode()).hexdigest()[:16] + ".yaml")


class _Dumper(yaml.SafeDumper):
    pass


def _roundtrips(s, style):
    class D(yaml.SafeDumper):
        pass
    D.add_representer(str, lambda d, x: d.represent_scalar("tag:yaml.org,2002:str", x, style=style))
    try:
        return yaml.safe_load(yaml.dump({"k": s}, Dumper=D, width=100, allow_unicode=True))["k"] == s
    except yaml.YAMLError:
        return False


def _str(d, s):
    """Readable block styles only when they reload to the identical string (stable output)."""
    style = "|" if "\n" in s else (">" if len(s) > 80 else None)
    if style and not _roundtrips(s, style):
        style = None
    return d.represent_scalar("tag:yaml.org,2002:str", s, style=style)


_Dumper.add_representer(str, _str)


def dump(o):
    """Canonical YAML for data files, so diffs show only real changes."""
    return yaml.dump(o, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


def format_data(root=ROOT):
    """Rewrite every data file in canonical form. Comments at the top are kept."""
    for p in [x for x in (root / "data").glob("*.yaml")] + list((root / "data" / "sources").glob("*.yaml")) \
            + list((root / "sources" / "excerpts").glob("*.yaml")):
        text = p.read_text(encoding="utf-8")
        head = ""
        for l in text.splitlines():
            if l.startswith("#"):
                head += l + "\n"
            else:
                break
        body = dump(yaml.safe_load(text))
        if head + body != text:
            p.write_text(head + body, encoding="utf-8")
