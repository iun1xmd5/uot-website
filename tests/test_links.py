"""Every internal link on every page must point at a file that exists."""
import re
from pathlib import Path

HREF_RE = re.compile(r'href="(/[^"#?]+)"')

def test_internal_links_resolve(build_site):
    broken = []
    for page in build_site.rglob("*.html"):
        for href in HREF_RE.findall(page.read_text(encoding="utf-8")):
            target = build_site / href.lstrip("/")
            if not target.exists():
                broken.append((page.relative_to(build_site), href))
    assert not broken, f"broken links:\n" + "\n".join(
        f"  {p} → {h}" for p, h in broken
    )
