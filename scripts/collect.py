"""Collect candidate items for the daily agent from fixed sources (sources.yaml).

usage:
  python scripts/collect.py --inbox ../who-is-pacing-what-inbox            # daily: from each watermark
  python scripts/collect.py --inbox ../inbox --since 2026-01-01 --until 2026-03-31   # backfill a window
  python scripts/collect.py --inbox ../inbox --recall                      # only the must-have check
  python scripts/collect.py --inbox ../inbox --only lesswrong --since 2026-11-08 --until 2026-11-12

What it does (adapted from The Safety Stack pipeline; see the header of sources.yaml):
  1. Reads every feed, runs every concept-group term as a LessWrong / EA Forum search and as an
     arXiv abstract search, for items dated in the window.
  2. Keeps items whose title or text matches a pacing term. For matching newsletter and forum
     posts it also follows their links and keeps linked works whose nearby text matches a term.
  3. Adds the URLs in the inbox's manual_sources.yaml (and follows their links).
  4. Marks each candidate: `new`, `in_tracker` (with the data files citing it), `in_leads`, or
     `seen` (reported by an earlier run). Tracker works cited outside the Proposals section that
     other posts link to are listed separately: they may deserve their own row.
  5. Checks the inbox's must_have.yaml: works that must appear in a given data file.
  6. Writes <inbox>/collect/<today>.json and .md, updates <inbox>/collect/seen.json and, unless a
     window was given, the per-source watermarks in <inbox>/collect/coverage.json. A source that
     fails keeps its old watermark and is listed under "Failed", so the next run retries it.

Nothing here edits the tracker. The agent reads the .md and decides: row, lead, or dismiss.
"""
from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import html
import json
import re
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

import requests
import yaml

ROOT = Path(__file__).resolve().parent.parent
UA = "who-is-pacing-what collector (+https://github.com/eliyahu-freedman/who-is-pacing-what)"
BROWSER_UA = "Mozilla/5.0 (compatible; who-is-pacing-what collector)"
LOOKBACK_DAYS = 3          # re-read a little before each watermark: late indexing, karma that grows
DEFAULT_START_DAYS = 7     # a source with no watermark starts this many days back
CONTEXT = 400              # characters of text around a link that must contain a term
TRACKING_PARAMS = re.compile(r"^(utm_.*|fbclid|gclid|ref|ref_src|source|s|r|triedRedirect|publication_id|post_id|isFreemail)$")
TODAY = dt.date.today()


# ---------------------------------------------------------------- URLs

def norm_url(u: str) -> str:
    """A comparison key for a URL: same work, same key."""
    u = html.unescape(u.strip()).rstrip(").,;'\"»”>")
    try:
        p = urllib.parse.urlsplit(u)
    except ValueError:
        return u.lower()
    host = (p.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    path = re.sub(r"/+$", "", p.path or "")
    m = re.search(r"(\d{4}\.\d{4,5})(v\d+)?", path) if host.endswith("arxiv.org") else None
    if m:
        return "arxiv:" + m.group(1)
    if host in {"lesswrong.com", "alignmentforum.org", "forum.effectivealtruism.org", "greaterwrong.com"}:
        m = re.match(r"^/posts/([A-Za-z0-9]{17})", path)
        if m:
            return "fm:" + m.group(1)
    if host.endswith(".substack.com") or "/p/" in path:
        q = ""
    else:
        q = urllib.parse.urlencode(sorted((k, v) for k, v in urllib.parse.parse_qsl(p.query)
                                          if not TRACKING_PARAMS.match(k)))
    if path.endswith(("/index.html", "/index.htm")):
        path = path.rsplit("/", 1)[0]
    return host + path + ("?" + q if q else "")


URL_RE = re.compile(r"https?://[^\s<>\"'\)\]]+")


def tracker_index() -> dict[str, set[str]]:
    """Every URL in data/ -> the data files that cite it."""
    idx: dict[str, set[str]] = {}
    for p in sorted((ROOT / "data").rglob("*.yaml")):
        rel = str(p.relative_to(ROOT / "data"))
        for u in URL_RE.findall(p.read_text(encoding="utf-8")):
            idx.setdefault(norm_url(u), set()).add(rel)
    return idx


def leads_index(inbox: Path) -> dict[str, str]:
    idx: dict[str, str] = {}
    p = inbox / "leads.yaml"
    if not p.exists():
        return idx
    leads = yaml.safe_load(p.read_text(encoding="utf-8")) or []
    for lead in leads if isinstance(leads, list) else leads.get("leads", []):
        if not isinstance(lead, dict):
            continue
        for u in URL_RE.findall(json.dumps(lead, ensure_ascii=False)):
            idx.setdefault(norm_url(u), str(lead.get("id", "?")))
    return idx


# ---------------------------------------------------------------- matching

class Matcher:
    def __init__(self, groups: list[dict]):
        self.groups = groups
        self.res = [(g["id"], re.compile("|".join(r"\b" + re.sub(r"(\\ |\\-|-)+", r"[\\s\\-]+", re.escape(t)) + r"\b"
                                                     for t in g["terms"]), re.I)) for g in groups]

    def __call__(self, text: str) -> list[str]:
        return [gid for gid, rx in self.res if rx.search(text or "")]

    def terms(self, only: list[str] | None = None) -> list[tuple[str, str]]:
        return [(g["id"], t) for g in self.groups if not only or g["id"] in only for t in g["terms"]]


def strip_tags(s: str) -> str:
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", s or "")
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", s))).strip()


A_RE = re.compile(r"(?is)<a\b[^>]*?href\s*=\s*[\"']([^\"']+)[\"'][^>]*>(.*?)</a>")


def follow_links(body_html: str, source_url: str, match: Matcher, skip_hosts: set[str]) -> list[dict]:
    """Links in a post whose anchor or nearby text matches a pacing term."""
    own = (urllib.parse.urlsplit(source_url).hostname or "").removeprefix("www.")
    out: dict[str, dict] = {}
    for m in A_RE.finditer(body_html or ""):
        href = html.unescape(m.group(1)).strip()
        if not href.startswith("http"):
            continue
        host = (urllib.parse.urlsplit(href).hostname or "").lower().removeprefix("www.")
        if not host or host == own or any(host == h or host.endswith("." + h) for h in skip_hosts):
            continue
        if re.search(r"/(subscribe|account|signin|login|share|comments?|tag|tags|author|about)(/|$)|\.(png|jpe?g|gif|svg|mp[34])$",
                     href, re.I):
            continue
        anchor = strip_tags(m.group(2))
        raw = body_html[max(0, m.start() - CONTEXT): m.end() + CONTEXT]
        raw = re.sub(r"^[^<]*?>", "", raw)        # drop a tag cut off at the start
        raw = re.sub(r"<[^>]*$", "", raw)         # and at the end
        ctx = strip_tags(raw)
        groups = match(anchor + " " + ctx)
        if not groups:
            continue
        k = norm_url(href)
        if k not in out:
            out[k] = {"url": href, "anchor": anchor[:160], "context": ctx[:300], "groups": groups}
    return list(out.values())


# ---------------------------------------------------------------- sources

def http_post(url: str, payload, tries: int = 4) -> requests.Response:
    """POST with backoff on 429 (EA Forum rate-limits bursts)."""
    for i in range(tries):
        r = requests.post(url, json=payload, headers={"User-Agent": UA}, timeout=30)
        if r.status_code != 429 or i == tries - 1:
            return r
        time.sleep(int(r.headers.get("Retry-After") or 0) or 10 * 2 ** i)
    return r


def http_get(url: str, **kw) -> requests.Response:
    last = None
    for ua in (UA, BROWSER_UA):
        for attempt in range(3):  # arXiv's API times out under load; back off and retry
            try:
                r = requests.get(url, headers={"User-Agent": ua}, timeout=60, **kw)
                break
            except (requests.Timeout, requests.ConnectionError):
                if attempt == 2:
                    raise
                time.sleep(15 * (attempt + 1))
        if r.status_code not in (403, 406, 429):
            return r
        last = r
        time.sleep(1)
    return last


def parse_date(s: str | None) -> dt.date | None:
    if not s:
        return None
    s = s.strip()
    try:
        return email.utils.parsedate_to_datetime(s).date()
    except (TypeError, ValueError, IndexError):
        pass
    try:
        return dt.date.fromisoformat(s[:10])
    except ValueError:
        return None


def child_text(el, *names) -> str:
    """Text of the first child whose local name is one of `names` (namespaces ignored)."""
    for n in names:
        for c in el:
            tag = c.tag.split("}")[-1]
            if tag == n:
                if tag == "link" and c.get("href"):
                    if c.get("rel", "alternate") != "alternate":
                        continue
                    return c.get("href")
                if c.text and c.text.strip():
                    return c.text
    return ""


def read_feed(feed: dict, start: dt.date, end: dt.date, match: Matcher, skip: set[str]) -> list[dict]:
    r = http_get(feed["url"])
    r.raise_for_status()
    root = ET.fromstring(r.content)
    items = [e for e in root.iter() if e.tag.split("}")[-1] in ("item", "entry")]
    out = []
    for it in items:
        title = strip_tags(child_text(it, "title"))
        link = child_text(it, "link").strip()
        date = parse_date(child_text(it, "pubDate", "published", "updated", "date"))
        if not link or not date or not (start <= date <= end):
            continue
        if feed.get("include_re") and not re.search(feed["include_re"], link):
            continue
        body = child_text(it, "encoded", "content") or child_text(it, "description", "summary")
        groups = match(title + " " + strip_tags(body))
        if not groups:
            continue
        cand = {"source": f"feed:{feed['id']}", "kind": "post", "url": link, "title": title,
                "date": date.isoformat(), "groups": groups}
        if feed.get("follow_links"):
            cand["links"] = follow_links(body, link, match, skip)
        out.append(cand)
    return out


def ms(d: dt.date) -> int:
    return int(dt.datetime(d.year, d.month, d.day, tzinfo=dt.timezone.utc).timestamp() * 1000)


def read_forum(forum: dict, start: dt.date, end: dt.date, match: Matcher, skip: set[str]) -> list[dict]:
    base = forum["base"]
    found: dict[str, dict] = {}
    # The backend honours one date bound only (The Safety Stack, collect.forums, D-SWEEP1): send the
    # lower bound, drop anything after `end` here.
    # One page of 100 covers a few days; long windows (a backfill) page further.
    max_pages = 1 if (end - start).days <= 31 else 5
    hits_by_term = []
    for gid, term in match.terms():
        for page in range(max_pages):
            params = {"query": term, "hitsPerPage": 100, "page": page,
                      "numericFilters": [f"publicDateMs>={ms(start)}", f"baseScore>={forum.get('min_karma', 0)}"]}
            r = http_post(f"{base}/api/search", [{"indexName": "posts", "params": params}])
            r.raise_for_status()
            res = r.json()[0]
            hits_by_term += res.get("hits", [])
            if page + 1 >= res.get("nbPages", 1):
                break
            time.sleep(forum.get("delay", 0.5))
        time.sleep(forum.get("delay", 0.5))
    for h in hits_by_term:
        date = parse_date(h.get("postedAt"))
        if not date or not (start <= date <= end) or (h.get("baseScore") or 0) < forum.get("min_karma", 0):
            continue
        # Forum search is loose: require the term (or any pacing term) in the title or text.
        groups = match((h.get("title") or "") + " " + (h.get("body") or "")[:20000])
        if not groups:
            continue
        pid = h["_id"]
        c = found.setdefault(pid, {
            "source": f"forum:{forum['id']}", "kind": "post",
            "url": f"{base}/posts/{pid}/{h.get('slug', '')}", "title": h.get("title", ""),
            "date": date.isoformat(), "author": h.get("authorDisplayName"), "karma": h.get("baseScore"),
            "groups": groups})
        c["karma"] = max(c.get("karma") or 0, h.get("baseScore") or 0)
    if forum.get("follow_links"):
        for pid, c in found.items():
            q = '{post(input:{selector:{_id:"%s"}}){result{htmlBody}}}' % pid
            try:
                r = http_post(f"{base}/graphql", {"query": q})
                body = (((r.json().get("data") or {}).get("post") or {}).get("result") or {}).get("htmlBody") or ""
            except (requests.RequestException, ValueError):
                body = ""
                c["note"] = "could not read the post body to follow its links"
            c["links"] = follow_links(body, c["url"], match, skip)
            time.sleep(forum.get("delay", 0.5))
    return list(found.values())


def read_arxiv(cfg: dict, start: dt.date, end: dt.date, match: Matcher) -> list[dict]:
    cats = " OR ".join(f"cat:{c}" for c in cfg.get("categories", []))
    window = f"submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]"
    ns = {"a": "http://www.w3.org/2005/Atom"}
    found: dict[str, dict] = {}
    for gid, term in match.terms(cfg.get("groups")):
        q = f'abs:"{term}" AND ({cats}) AND {window}'
        r = http_get("https://export.arxiv.org/api/query", params={
            "search_query": q, "start": 0, "max_results": cfg.get("max_per_query", 50),
            "sortBy": "submittedDate", "sortOrder": "descending"})
        r.raise_for_status()
        for e in ET.fromstring(r.content).findall("a:entry", ns):
            url = (e.findtext("a:id", "", ns) or "").strip()
            title = re.sub(r"\s+", " ", e.findtext("a:title", "", ns) or "").strip()
            summary = e.findtext("a:summary", "", ns) or ""
            date = parse_date(e.findtext("a:published", "", ns))
            groups = match(title + " " + summary)
            if not url or not groups:
                continue
            found.setdefault(norm_url(url), {
                "source": "arxiv", "kind": "paper", "url": url, "title": title,
                "date": date.isoformat() if date else None,
                "author": ", ".join(a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)[:4]),
                "groups": groups})
        time.sleep(3)  # arXiv asks for 3 s between API calls
    return list(found.values())


def read_manual(inbox: Path, match: Matcher, skip: set[str]) -> list[dict]:
    p = inbox / "manual_sources.yaml"
    entries = (yaml.safe_load(p.read_text(encoding="utf-8")) or []) if p.exists() else []
    out = []
    for e in entries:
        if not isinstance(e, dict) or not e.get("url") or e.get("done"):
            continue
        c = {"source": "manual", "kind": "manual", "url": e["url"], "title": e.get("note", ""),
             "date": str(e.get("added", "")), "groups": [], "by": e.get("by")}
        if e.get("follow_links", True):
            try:
                r = http_get(e["url"])
                c["links"] = follow_links(r.text, e["url"], match, skip)
                c["groups"] = match(strip_tags(r.text)[:50000])
            except requests.RequestException as ex:
                c["note"] = f"could not fetch: {type(ex).__name__}"
        out.append(c)
    return out


# ---------------------------------------------------------------- recall

def recall(inbox: Path) -> list[dict]:
    """must_have.yaml: [{title, url_prefix, in: [data file, ...]}]. Each must be cited in one of them."""
    p = inbox / "must_have.yaml"
    items = (yaml.safe_load(p.read_text(encoding="utf-8")) or []) if p.exists() else []
    idx = tracker_index()
    out = []
    for it in items:
        prefix = norm_url(it["url_prefix"])
        files = sorted({f for k, fs in idx.items() if k.startswith(prefix) for f in fs})
        ok = any(f in files for f in it["in"])
        out.append({"title": it["title"], "url_prefix": it["url_prefix"], "required_in": it["in"],
                    "found_in": files, "ok": ok})
    return out


# ---------------------------------------------------------------- main

def window_for(sid: str, coverage: dict, since: dt.date | None) -> dt.date:
    if since:
        return since
    if sid in coverage:
        return dt.date.fromisoformat(coverage[sid]) - dt.timedelta(days=LOOKBACK_DAYS)
    return TODAY - dt.timedelta(days=DEFAULT_START_DAYS)


def mark(cands: list[dict], tidx: dict, lidx: dict, seen: dict) -> None:
    def status(u: str) -> dict:
        k = norm_url(u)
        if k in tidx:
            return {"status": "in_tracker", "cited_in": sorted(tidx[k])}
        if k in lidx:
            return {"status": "in_leads", "lead": lidx[k]}
        if k in seen:
            return {"status": "seen", "first_seen": seen[k]}
        return {"status": "new"}
    for c in cands:
        c.update(status(c["url"]))
        for link in c.get("links", []):
            link.update(status(link["url"]))


def write_md(path: Path, cands: list[dict], rec: list[dict], failed: list[str], windows: dict) -> int:
    L = [f"# Collector run {TODAY}", ""]
    L += ["## Recall check (must_have.yaml)", ""]
    for r in rec:
        mark_ = "OK" if r["ok"] else "MISSING"
        L.append(f"- **{mark_}** {r['title']}: must be in {', '.join(r['required_in'])}; "
                 f"found in {', '.join(r['found_in']) or 'nothing'}")
    if not rec:
        L.append("- (no must_have.yaml entries)")
    L += ["", "## Failed sources (watermark not advanced; retry next run)", ""]
    L += [f"- {f}" for f in failed] or ["- none"]

    def line(c, indent=""):
        extra = " · ".join(x for x in [c.get("author") or "", f"karma {c['karma']}" if c.get("karma") else "",
                                        c.get("date") or "", ",".join(c.get("groups", []))] if x)
        return f"{indent}- [{c.get('title') or c.get('anchor') or c['url']}]({c['url']}) ({extra}) `{c['source'] if 'source' in c else 'link'}`"

    new_items = [c for c in cands if c["status"] == "new"]
    linked: dict[str, dict] = {}
    for c in cands:
        for link in c.get("links", []):
            k = norm_url(link["url"])
            e = linked.setdefault(k, dict(link, linked_from=[]))
            e["linked_from"].append(c["url"])
    new_links = [e for e in linked.values() if e["status"] == "new"]
    elsewhere = [e for e in linked.values() if e["status"] == "in_tracker"
                 and not any(f.startswith("06-proposals") or f == "sources/proposals.yaml" for f in e["cited_in"])]
    L += ["", f"## New items ({len(new_items)})", ""]
    L += [line(c) for c in sorted(new_items, key=lambda c: c.get("date") or "", reverse=True)] or ["- none"]
    L += ["", f"## New linked works ({len(new_links)}): works that matching posts link to", ""]
    for e in sorted(new_links, key=lambda e: -len(e["linked_from"])):
        L.append(f"- [{e['anchor'] or e['url']}]({e['url']}) ({len(e['linked_from'])} linking post(s); "
                 f"{','.join(e['groups'])})")
        L.append(f"  - context: “{e['context'][:220]}”")
        L.append(f"  - from: {', '.join(e['linked_from'][:3])}")
    if not new_links:
        L.append("- none")
    L += ["", f"## Linked works in the tracker only outside Proposals ({len(elsewhere)}): own row?", ""]
    for e in elsewhere:
        L.append(f"- [{e['anchor'] or e['url']}]({e['url']}) cited in {', '.join(e['cited_in'])}; "
                 f"linked from {len(e['linked_from'])} post(s)")
    if not elsewhere:
        L.append("- none")
    known = [c for c in cands if c["status"] != "new"]
    L += ["", f"## Already known ({len(known)})", ""]
    L += [f"- {c['url']} ({c['status']}{': ' + ', '.join(c['cited_in']) if c.get('cited_in') else ''}"
          f"{': ' + c['lead'] if c.get('lead') else ''})" for c in known] or ["- none"]
    L += ["", "## Windows swept", ""] + [f"- {k}: {a} to {b}" for k, (a, b) in sorted(windows.items())]
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    return len(new_items) + len(new_links)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--inbox", required=True, type=Path)
    ap.add_argument("--since", type=dt.date.fromisoformat, help="window start (overrides watermarks)")
    ap.add_argument("--until", type=dt.date.fromisoformat, default=TODAY)
    ap.add_argument("--only", help="comma list of source ids (feed ids, lesswrong, ea-forum, arxiv, manual)")
    ap.add_argument("--recall", action="store_true", help="only run the must-have check")
    ap.add_argument("--out", help="name for the output files (default: today's date)")
    a = ap.parse_args()

    cfg = yaml.safe_load((ROOT / "sources.yaml").read_text(encoding="utf-8"))
    inbox = a.inbox.resolve()
    rec = recall(inbox)
    if a.recall:
        for r in rec:
            print(("OK      " if r["ok"] else "MISSING ") + r["title"] + "  found in: " + (", ".join(r["found_in"]) or "nothing"))
        return 0 if all(r["ok"] for r in rec) else 1

    match = Matcher(cfg["concept_groups"])
    skip = set(cfg.get("skip_link_hosts", []))
    outdir = inbox / "collect"
    outdir.mkdir(exist_ok=True)
    cov_p, seen_p = outdir / "coverage.json", outdir / "seen.json"
    coverage = json.loads(cov_p.read_text()) if cov_p.exists() else {}
    seen = json.loads(seen_p.read_text()) if seen_p.exists() else {}
    only = set(a.only.split(",")) if a.only else None

    jobs = [(f"feed:{f['id']}", lambda s, f=f: read_feed(f, s, a.until, match, skip)) for f in cfg.get("feeds", [])]
    jobs += [(f"forum:{f['id']}", lambda s, f=f: read_forum(f, s, a.until, match, skip)) for f in cfg.get("forums", [])]
    if cfg.get("arxiv"):
        jobs.append(("arxiv", lambda s: read_arxiv(cfg["arxiv"], s, a.until, match)))

    cands, failed, windows = [], [], {}
    for sid, fn in jobs:
        if only and sid.split(":")[-1] not in only and sid not in only:
            continue
        start = window_for(sid, coverage, a.since)
        try:
            got = fn(start)
        except Exception as ex:  # one bad source never stops the run
            failed.append(f"{sid}: {type(ex).__name__}: {str(ex)[:160]}")
            print("FAILED", sid, ex, file=sys.stderr)
            continue
        windows[sid] = (start.isoformat(), a.until.isoformat())
        print(f"{sid}: {len(got)} matching item(s) from {start}", file=sys.stderr)
        cands += got
        if not a.since and a.until == TODAY:
            coverage[sid] = TODAY.isoformat()
    if not only or "manual" in only:
        cands += read_manual(inbox, match, skip)

    # one candidate per work (the first source wins; others noted)
    merged: dict[str, dict] = {}
    for c in cands:
        k = norm_url(c["url"])
        if k in merged:
            merged[k].setdefault("also_from", []).append(c["source"])
            merged[k]["links"] = merged[k].get("links", []) + c.get("links", [])
        else:
            merged[k] = c
    cands = list(merged.values())
    mark(cands, tracker_index(), leads_index(inbox), seen)

    name = a.out or (TODAY.isoformat() if not a.since else f"backfill-{a.since}-{a.until}")
    (outdir / f"{name}.json").write_text(json.dumps({"run": TODAY.isoformat(), "windows": windows,
                                                     "failed": failed, "recall": rec, "candidates": cands},
                                                    indent=1, ensure_ascii=False), encoding="utf-8")
    n_new = write_md(outdir / f"{name}.md", cands, rec, failed, windows)
    for c in cands:
        for u in [c["url"]] + [link["url"] for link in c.get("links", [])]:
            seen.setdefault(norm_url(u), TODAY.isoformat())
    seen_p.write_text(json.dumps(seen, indent=0, sort_keys=True), encoding="utf-8")
    cov_p.write_text(json.dumps(coverage, indent=1, sort_keys=True), encoding="utf-8")
    print(f"{len(cands)} candidates, {n_new} new; recall "
          f"{sum(r['ok'] for r in rec)}/{len(rec)}; failed {len(failed)} -> {outdir / (name + '.md')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
