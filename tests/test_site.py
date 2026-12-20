from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import unittest
ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(); self.path=path; self.ids=[]; self.refs=[]; self.lang=None; self.headings=0; self.links=[]; self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="html": self.lang=a.get("lang")
        if tag=="h1": self.headings+=1
        if "id" in a: self.ids.append(a["id"])
        for k in ("href","src"):
            if k in a: self.refs.append(a[k])
        if tag=="a": self.links.append(a.get("href",""))
        if tag=="img": assert "alt" in a
class SiteTests(unittest.TestCase):
    def pages(self): return [Page(ROOT/"index.html"),Page(ROOT/"es/index.html")]
    def test_languages(self): self.assertEqual([p.lang for p in self.pages()],["en","es"])
    def test_one_heading(self):
        for p in self.pages(): self.assertEqual(p.headings,1)
    def test_unique_ids(self):
        for p in self.pages(): self.assertEqual(len(p.ids),len(set(p.ids)))
    def test_local_references(self):
        for p in self.pages():
            for ref in p.refs:
                u=urlsplit(ref)
                if u.scheme or u.netloc: continue
                target=(p.path.parent/u.path).resolve() if u.path else p.path
                if target.is_dir(): target=target/"index.html"
                self.assertTrue(target.is_file(),ref)
                if u.fragment: self.assertIn(u.fragment,Page(target).ids)
    def test_project_links(self):
        for p in self.pages():
            self.assertEqual(sum(x.endswith("/demo/") for x in p.links),3)
            self.assertEqual(sum(x.startswith("https://github.com/alejandrodevstudio-cyber/") for x in p.links),6)
    def test_metrics(self):
        for p in self.pages():
            self.assertIn("955",p.path.read_text(encoding="utf-8"))
            self.assertEqual(sum([40,162,181,86,334,152]),955)

    def test_real_previews(self):
        for p in self.pages():
            for name in ("data", "ai", "game"):
                self.assertEqual(sum(r.endswith(f"assets/{name}-preview.webp") for r in p.refs), 1)
                asset = ROOT / "assets" / f"{name}-preview.webp"
                self.assertLess(asset.stat().st_size, 150_000)
                self.assertEqual(asset.read_bytes()[8:12], b"WEBP")

    def test_cv_downloads(self):
        for p, lang in zip(self.pages(), ("EN", "ES")):
            filename = f"Alejandro_Mengual_CV_{lang}_2026.pdf"
            href = ("../" if lang == "ES" else "") + "assets/cv/" + filename
            self.assertEqual(p.links.count(href), 2)
            self.assertEqual(sum(x.endswith(".pdf") for x in p.links), 2)
            self.assertEqual((ROOT / "assets/cv" / filename).read_bytes()[:5], b"%PDF-")
