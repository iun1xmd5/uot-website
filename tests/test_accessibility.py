"""Structural accessibility checks — catches common regressions."""
from html.parser import HTMLParser

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1_count = 0
        self.img_missing_alt = 0
        self.html_lang = None

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "h1":
            self.h1_count += 1
        if tag == "img" and "alt" not in d:
            self.img_missing_alt += 1
        if tag == "html":
            self.html_lang = d.get("lang")

def test_one_h1_per_page(build_site):
    for p in build_site.rglob("*.html"):
        a = Audit()
        a.feed(p.read_text(encoding="utf-8"))
        assert a.h1_count == 1, f"{p.name}: {a.h1_count} <h1> elements"

def test_images_have_alt(build_site):
    for p in build_site.rglob("*.html"):
        a = Audit()
        a.feed(p.read_text(encoding="utf-8"))
        assert a.img_missing_alt == 0, f"{p.name}: {a.img_missing_alt} <img> without alt"

def test_html_lang(build_site):
    for p in build_site.rglob("*.html"):
        a = Audit()
        a.feed(p.read_text(encoding="utf-8"))
        assert a.html_lang in ("en", "sw"), f"{p.name}: lang={a.html_lang!r}"
