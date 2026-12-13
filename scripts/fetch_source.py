"""Fetch a source, confirm each quote is on it, and save a short excerpt as evidence.

usage:
  python scripts/fetch_source.py URL "quote one" ["quote two" ...]
  python scripts/fetch_source.py URL --from-file page.txt|page.pdf|page.html "quote" ...

--from-file is for pages the script cannot fetch itself (403s, paywalls, PDFs you
downloaded another way). The file must be the page as published, not a summary.

Writes sources/excerpts/<hash>.yaml with ~300 characters around each found quote.
Exits 1 if any quote is not found: then the quote is wrong, and the row may not use it.
"""
import argparse
import datetime as dt
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import requests
import yaml

sys.path.insert(0, str(Path(__file__).parent))
from lib import dump, excerpt_path, html_to_text, norm  # noqa: E402

UA = "who-is-pacing-what source checker (+https://github.com/eliyahu-freedman/who-is-pacing-what)"
CONTEXT = 150


def pdf_text(data: bytes) -> str:
    if not shutil.which("pdftotext"):
        try:
            import io
            from pypdf import PdfReader
            return "\n".join((pg.extract_text() or "") for pg in PdfReader(io.BytesIO(data)).pages)
        except ImportError:
            sys.exit("no PDF reader: install poppler-utils (pdftotext) or pip install pypdf")
    with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
        f.write(data)
        f.flush()
        return subprocess.run(["pdftotext", "-layout", f.name, "-"], capture_output=True,
                              text=True, check=True).stdout


def get_text(url=None, path=None):
    if path:
        p = Path(path)
        raw = p.read_bytes()
        if p.suffix.lower() == ".pdf":
            return pdf_text(raw), "file"
        txt = raw.decode("utf-8", "replace")
        return (html_to_text(txt) if p.suffix.lower() in (".html", ".htm") else txt), "file"
    r = requests.get(url, headers={"User-Agent": UA}, timeout=40)
    r.raise_for_status()
    ctype = r.headers.get("content-type", "").lower()
    if "pdf" in ctype or url.lower().endswith(".pdf"):
        return pdf_text(r.content), "script"
    # requests falls back to ISO-8859-1 when no charset is declared; prefer UTF-8
    text = r.content.decode("utf-8", "replace") if "charset" not in ctype else r.text
    if any(k in ctype for k in ("csv", "json", "yaml", "plain")) or url.lower().split("?")[0].endswith((".csv", ".json", ".yaml", ".txt")):
        return text, "script"  # not HTML: don't strip <...>
    return html_to_text(text), "script"


def find(text_norm, quote):
    q = norm(quote)
    i = text_norm.find(q)
    if i < 0:
        return None
    a, b = max(0, i - CONTEXT), min(len(text_norm), i + len(q) + CONTEXT)
    return text_norm[a:b]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("quotes", nargs="+")
    ap.add_argument("--from-file")
    a = ap.parse_args()

    try:
        text, how = get_text(a.url, a.from_file)
    except requests.RequestException as e:
        sys.exit(f"could not fetch {a.url}: {e}\n"
                 "Save the page another way (e.g. curl -L -o page.html URL, or a downloaded PDF) "
                 "and rerun with --from-file.")
    tn = norm(text)
    if len(tn) < 200:
        sys.exit(f"page text too short ({len(tn)} chars): probably blocked or a script-only page")

    out = excerpt_path(a.url)
    rec = yaml.safe_load(out.read_text()) if out.exists() else {"url": a.url, "quotes": {}}
    rec.update({"fetched": dt.date.today().isoformat(), "fetched_by": how,
                "page_sha256": hashlib.sha256(tn.encode()).hexdigest()})
    missing = []
    for q in a.quotes:
        ex = find(tn, q)
        if ex is None:
            missing.append(q)
        else:
            rec["quotes"][q] = ex
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(dump(rec))
    for q in a.quotes:
        print(("MISSING  " if q in missing else "found    ") + q[:100])
    print(f"excerpt file: {out.relative_to(Path.cwd()) if out.is_relative_to(Path.cwd()) else out}")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
