<div align="center">

<img src="docs/assets/map.svg" alt="How the simomistralii labs relate: one row per group, arrows for declared dependencies and dashed arrows for planned links" width="100%">

# docs-site

**One place to read every lab.**

[![CI](https://github.com/simomistralii/docs-site/actions/workflows/ci.yml/badge.svg)](https://github.com/simomistralii/docs-site/actions/workflows/ci.yml)
[![Pages](https://github.com/simomistralii/docs-site/actions/workflows/pages.yml/badge.svg)](https://github.com/simomistralii/docs-site/actions/workflows/pages.yml)
[![External links](https://github.com/simomistralii/docs-site/actions/workflows/links.yml/badge.svg)](https://github.com/simomistralii/docs-site/actions/workflows/links.yml)
[![CodeQL](https://github.com/simomistralii/docs-site/actions/workflows/codeql.yml/badge.svg)](https://github.com/simomistralii/docs-site/actions/workflows/codeql.yml)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**[simomistralii.github.io/docs-site](https://simomistralii.github.io/docs-site/)**

</div>

This repository builds the documentation site for the [simomistralii](https://github.com/simomistralii) labs, from np-lab to orchestra-lab. The site has a home page, an overview of how the labs fit together, a getting-started path, and every lab's README and `docs/` folder.

It writes almost nothing of its own. Every lab page is a **copy** of the lab's own files at a commit pinned in [`labs.json`](labs.json), so the site never says more than the labs do, and CI fails if a copy differs from its source.

## How it works

```text
labs.json ──► tools/sync.py ──► docs/labs/<lab>/   (README + docs/*.md + images, links rewritten)
          └─► tools/render.py ─► nav in mkdocs.yml, lab cards, catalogue, docs/assets/map.svg
mkdocs build --strict ──► site/ ──► tools/check_links.py ──► GitHub Pages
```

- **`tools/sync.py`** fetches each lab at its pinned commit and copies `README.md`, every Markdown file under `docs/`, and every image those pages show. It rewrites links: links between copied pages stay on the site, links to anything else in the lab go to GitHub at the pinned commit, and links to another lab's repository go to that lab's page here. The text itself is not changed; each page gets one line naming its source file and commit.
- **`tools/render.py`** writes the navigation, the home page cards, the catalogue, the links table and the map from `labs.json`. The taglines, summaries and install lines in `labs.json` are the ones on the profile README.
- **`tools/check_links.py`** reads every built page and fails on any link or image inside the site that points at a missing file or anchor, including links in raw HTML, which MkDocs does not check.
- **`tools/vendor_mermaid.py`** serves Mermaid from the site instead of a CDN, after checking the npm tarball against the registry's sha512.

The map draws a solid arrow only where a lab's package declares another lab as a dependency (explorerlab on chainlab; indexer-lab on registry-lab and rpc-mesh; orchestra-lab on those three), and a dashed arrow where a lab's docs describe a link that is not wired yet.

## Use it

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
mkdocs serve                         # http://127.0.0.1:8000/docs-site/

python tools/sync.py --status        # which labs moved past their pin
python tools/sync.py --bump          # move every pin and copy again (or --bump np-lab)
python tools/render.py               # navigation, cards and map
```

## Checks

| Check | Where |
| --- | --- |
| Lint (ruff) and unit tests (pytest) | CI on every push and pull request |
| Copies match their pinned commits: `tools/sync.py --check` | CI, and again before every deploy |
| Navigation, cards and map match `labs.json`: `tools/render.py --check` | CI |
| Vendored Mermaid matches its recorded sha256 | CI, and before every deploy |
| `mkdocs build --strict` and `tools/check_links.py` | CI, and before every deploy |
| Links that leave the site, with lychee | pushes to `main` and every Monday |
| Labs whose default branch moved past the pin | every Monday, in the run summary |
| CodeQL (Python and Actions) | pushes, pull requests and weekly |

## What it does not do

- It does not check what the labs say. A lab page is exactly as right as that lab's README or docs at the pinned commit.
- It does not follow the labs automatically. A lab's page changes only when its pin moves, and moving a pin is a pull request.
- Only `README.md` and `docs/` are copied. Other files a lab links to (code, changelogs, data files) are linked on GitHub at the pinned commit.
- GitHub-flavoured Markdown is rendered by Python-Markdown here, so a page can look slightly different from GitHub. Mermaid diagrams, GitHub alerts, tables and two-space nested lists are handled; the link check catches anything that breaks a link.
- Material for MkDocs has announced its end of life for May 2027; the build is pinned and keeps working, and moving to its successor is a later change.

## Licence

MIT, see [LICENSE](LICENSE). Each lab is MIT licensed in its own repository. Mermaid is MIT licensed; its licence is in [`docs/assets/vendor/mermaid/LICENSE`](docs/assets/vendor/mermaid/LICENSE).
