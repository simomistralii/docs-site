# Changelog

## 0.1.0 (2026-12-20)

- First version: thirteen labs copied from their repositories at pinned commits,
  with a home page, an overview and map of how the labs relate, a getting-started
  path and an about page.
- `tools/sync.py` copies and checks the lab pages, `tools/render.py` writes the
  navigation, cards and map from `labs.json`, `tools/check_links.py` checks every
  link inside the built site, and `tools/vendor_mermaid.py` serves Mermaid from
  the site.
- CI: tests, lint, copy check, strict build, internal links; external links with
  lychee; CodeQL; deployment to GitHub Pages; a weekly report of labs that moved
  past their pin.
