
### `docs/ARCHITECTURE.md`

```markdown
# Architecture

## Why multi-page

The site was originally a single-page app (hash routing, runtime i18n).
It was replaced because:

1. **SEO.** Hash URLs (`/#/about`) are invisible to Google. Multi-page
   produces real URLs (`/about.html`, `/sw/kuhusu.html`) with individual
   `<title>`, `<meta description>`, `<h1>`, and `hreflang` alternates.
2. **No-JS resilience.** A multi-page site works with JavaScript disabled.
   A hash-routed SPA shows nothing without JS.
3. **Simpler.** The build script is 90 lines. The router is gone. The i18n
   dictionary is a JSON file the browser never sees.

## How the build works

`build.py` reads:

- `src/templates/` — Jinja2 templates
- `src/content/*.json` — strings, routes, projects, news
- `src/static/` — CSS, JS, images

It writes `_site/` — plain HTML, CSS, JS. No runtime dependencies.
No server-side rendering. No framework.

