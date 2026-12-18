#!/usr/bin/env python3
"""UoT static site generator.

Reads Jinja2 templates + JSON translations and writes plain HTML to _site/.
Run: python3 build.py

Auto-discovers pages from src/templates/pages/*.html, so adding a new page
is just: create the template, add its route to routes.json, add its strings
to en.json and sw.json. No change to this file.
"""
import os
import json
import shutil
from pathlib import Path
from xml.sax.saxutils import escape
from jinja2 import Environment, FileSystemLoader, select_autoescape


ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "_site"
DOMAIN = "uot.ac.tz"
BASE = os.environ.get("SITE_BASE", "").rstrip("/")  # "" for production, "/uot-website" for Pages

# Desired navigation and sitemap order. Any newly added page template
# not listed here is appended alphabetically after these.
NAV_ORDER = [
    "home", "about", "programmes", "case", "give",
    "brick", "news", "partners", "contact",
]


def load_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def page_url(route, lang, routes):
    slug = routes[route][lang]
    if lang == "en":
        return f"/{slug}.html" if slug else "/"
    return f"/sw/{slug}.html" if slug else "/sw/"


def build_sitemap(routes, pages, domain):
    """Generate sitemap.xml from routes.json — only for pages that exist."""
    priorities = {
        "home": "1.0", "case": "0.9", "give": "0.9",
        "about": "0.8", "programmes": "0.8", "brick": "0.8",
        "contact": "0.7", "news": "0.6", "partners": "0.6",
    }

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]

    for route in pages:
        en = f"https://{domain}{page_url(route, 'en', routes)}"
        sw = f"https://{domain}{page_url(route, 'sw', routes)}"
        prio = priorities.get(route, "0.5")
        for loc in (en, sw):
            lines.append("  <url>")
            lines.append(f"    <loc>{escape(loc)}</loc>")
            lines.append(f'    <xhtml:link rel="alternate" hreflang="en" href="{escape(en)}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="sw" href="{escape(sw)}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{escape(en)}"/>')
            lines.append(f"    <priority>{prio}</priority>")
            lines.append("  </url>")

    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    # ---------- Auto-discover built pages, preserving NAV_ORDER first ----------
    discovered = sorted(p.stem for p in (SRC / "templates" / "pages").glob("*.html"))
    PAGES = [p for p in NAV_ORDER if p in discovered]
    PAGES += [p for p in discovered if p not in NAV_ORDER]
    print(f"  pages: {', '.join(PAGES)}")

    env = Environment(
        loader=FileSystemLoader(SRC / "templates"),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )

    routes = load_json("src/content/routes.json")
    translations = {lang: load_json(f"src/content/{lang}.json")
                    for lang in ("en", "sw")}
    projects = load_json("src/content/projects.json")
    news = load_json("src/content/news.json")

    # ---------- Render every existing page in every language ----------
    for lang in ("en", "sw"):
        t = translations[lang]
        other = "sw" if lang == "en" else "en"

        for page in PAGES:
            tmpl = env.get_template(f"pages/{page}.html")

            ctx = {
                "lang": lang,
                "other_lang": other,
                "page": page,
                "t": t,
                "nav": [{"route": r} for r in PAGES],
                "base": BASE,
                "url": lambda r, _l=lang: BASE + page_url(r, _l, routes),
                "lang_swap_url": BASE + page_url(page, other, routes),
                "canonical": f"https://{DOMAIN}{page_url(page, lang, routes)}",
                "alt_en": f"https://{DOMAIN}{page_url(page, 'en', routes)}",
                "alt_sw": f"https://{DOMAIN}{page_url(page, 'sw', routes)}",
                "projects": projects,
                "news": news,
                "meta": {
                    "title": t.get(f"title_{page}", t["site_name"]),
                    "description": t.get(f"desc_{page}", ""),
                },
            }

            html = tmpl.render(**ctx)
            slug = routes[page][lang]
            if lang == "en":
                out = OUT / (f"{slug}.html" if slug else "index.html")
            else:
                out = OUT / "sw" / (f"{slug}.html" if slug else "index.html")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(html, encoding="utf-8")
            print(f"  {out.relative_to(ROOT)}")

    # ---------- Generate sitemap from built pages only ----------
    (OUT / "sitemap.xml").write_text(
        build_sitemap(routes, PAGES, DOMAIN), encoding="utf-8"
    )
    print(f"  {OUT / 'sitemap.xml'}")

    # ---------- Copy static assets ----------
    shutil.copytree(SRC / "static", OUT, dirs_exist_ok=True)

    # ---------- Copy root-level files ----------
    for name in ["404.html", "robots.txt", ".htaccess", ".nojekyll"]:
        f = ROOT / name
        if f.exists():
            shutil.copy(f, OUT / name)
            print(f"  {OUT / name}")

    print("✓ build complete")


if __name__ == "__main__":
    build()
