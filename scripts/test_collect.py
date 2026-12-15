"""Offline tests for scripts/collect.py (no network). Run: python scripts/test_collect.py"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import collect  # noqa: E402

GROUPS = [{"id": "pause", "levers": ["halt_pause"], "terms": ["AI pause", "hardwired pause"]},
          {"id": "compute", "levers": ["compute_cap"], "terms": ["inference-only chips"]}]

# Shaped like the start of Krueger's LessWrong post (Nov 10, 2026), which links the report.
KRUEGER = ('<p>The working group\'s new report, <a href="https://hardwired-pause.ai/">The Feasibility of a '
           'Hardwired Pause of Frontier AI Training</a>, argues for a hardwired pause.</p>'
           '<p>Unrelated: <a href="https://twitter.com/someone">my twitter</a> and '
           '<a href="https://example.org/recipes">a recipe</a> I like.</p>'
           '<p>See also <a href="https://www.lesswrong.com/posts/abc">my other post</a>.</p>')


class NormUrl(unittest.TestCase):
    def test_same_work_same_key(self):
        n = collect.norm_url
        self.assertEqual(n("https://arxiv.org/abs/2511.10783v2"), n("https://arxiv.org/pdf/2511.10783"))
        self.assertEqual(n("http://arxiv.org/abs/2612.07852v1"), "arxiv:2612.07852")
        self.assertEqual(n("https://www.lesswrong.com/posts/jT272BNHFzgAR5u2m/hardwired-pause-should"),
                         n("https://lesswrong.com/posts/jT272BNHFzgAR5u2m"))
        self.assertEqual(n("https://hardwired-pause.ai/"), n("https://hardwired-pause.ai"))
        self.assertEqual(n("https://x.substack.com/p/post?utm_source=a&r=1"), n("https://x.substack.com/p/post"))
        self.assertEqual(n("https://site.org/a?id=3&utm_medium=email"), "site.org/a?id=3")
        self.assertNotEqual(n("https://site.org/a?id=3"), n("https://site.org/a?id=4"))


class Matching(unittest.TestCase):
    def test_terms_flexible_whitespace_and_hyphens(self):
        m = collect.Matcher(GROUPS)
        self.assertEqual(m("A Hardwired  Pause plan"), ["pause"])
        self.assertEqual(m("use inference only chips"), ["compute"])
        self.assertEqual(m("a pausing story"), [])

    def test_follow_links_finds_the_report_and_skips_noise(self):
        m = collect.Matcher(GROUPS)
        links = collect.follow_links(KRUEGER, "https://www.lesswrong.com/posts/jT272BNHFzgAR5u2m/x", m,
                                     {"twitter.com"})
        urls = [x["url"] for x in links]
        self.assertIn("https://hardwired-pause.ai/", urls)
        self.assertNotIn("https://twitter.com/someone", urls)          # skipped host
        self.assertFalse(any("lesswrong.com" in u for u in urls))      # the post's own site


class Recall(unittest.TestCase):
    def test_reports_wrong_section(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "must_have.yaml").write_text(
                "- title: Hardwired Pause report\n  url_prefix: https://hardwired-pause.ai/\n"
                "  in: [no-such-file.yaml]\n", encoding="utf-8")
            r = collect.recall(Path(d))[0]
            self.assertFalse(r["ok"])
            self.assertTrue(r["found_in"])  # the tracker cites it somewhere


class Marking(unittest.TestCase):
    def test_status(self):
        c = [{"url": "https://hardwired-pause.ai/paper.html", "links": [{"url": "https://new.example/x"}]},
             {"url": "https://lead.example/a"}, {"url": "https://seen.example/b"}]
        tidx = {collect.norm_url("https://hardwired-pause.ai/paper.html"): {"06-proposals.yaml"}}
        lidx = {collect.norm_url("https://lead.example/a"): "L001"}
        seen = {collect.norm_url("https://seen.example/b"): "2026-12-01"}
        collect.mark(c, tidx, lidx, seen)
        self.assertEqual([x["status"] for x in c], ["in_tracker", "in_leads", "seen"])
        self.assertEqual(c[0]["links"][0]["status"], "new")


if __name__ == "__main__":
    unittest.main()
