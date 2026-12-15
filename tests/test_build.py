"""Verify build.py produces every expected output file."""
from pathlib import Path
import pytest

EXPECTED_EN = [
    "index.html", "about.html", "programmes.html",
    "case-for-support.html", "invest.html", "buy-a-brick.html",
    "news.html", "partners.html", "contact.html",
]
EXPECTED_SW = [
    "sw/index.html", "sw/kuhusu.html", "sw/programu.html",
    "sw/kwa-nini-uwekeze.html", "sw/toa-mchango.html",
    "sw/nunua-toofali.html", "sw/habari.html",
    "sw/washirika.html", "sw/wasiliana.html",
]
REQUIRED_ROOT = [
    "404.html", "robots.txt", "sitemap.xml",
    "styles/tokens.css", "styles/base.css",
    "scripts/main.js", "scripts/donate.js",
]

def test_expected_html_files(build_site):
    for name in EXPECTED_EN + EXPECTED_SW:
        p = build_site / name
        assert p.exists(), f"missing {name}"
        assert p.stat().st_size > 500, f"{name} is suspiciously small"

def test_required_root_files(build_site):
    for name in REQUIRED_ROOT:
        assert (build_site / name).exists(), f"missing {name}"

def test_no_unrendered_template_markers(build_site):
    """If Jinja failed to render, {{ or {% will appear in output."""
    for p in build_site.rglob("*.html"):
        text = p.read_text(encoding="utf-8")
        assert "{{" not in text, f"unrendered {{{{ in {p.name}"
        assert "{%" not in text, f"unrendered {{% in {p.name}"
