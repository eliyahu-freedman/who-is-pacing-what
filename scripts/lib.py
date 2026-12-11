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
    return {
        "sections": sections,
        "summary": load_yaml(data / "summary.yaml"),
        "sources": sources,
        "changelog": load_yaml(data / "changelog.yaml") or [],
        "meta": load_yaml(data / "meta.yaml"),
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
