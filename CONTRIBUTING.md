# Contributing

Thanks for helping. Most changes belong in a lab, not here: every lab page on
this site is a copy of that lab's README or `docs/` at a pinned commit, so a fix
to a lab page goes to the lab's repository first, and reaches this site when its
pin moves.

## Setting up

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
mkdocs serve          # http://127.0.0.1:8000/docs-site/
```

## What to change where

| You want to | Change | Then run |
| --- | --- | --- |
| Fix text on a lab page | the lab's repository | `python tools/sync.py --bump <lab>` once it is merged there |
| Show a newer version of a lab | nothing | `python tools/sync.py --bump <lab>` |
| Add a lab | `labs.json` (repo, full commit SHA, group, tagline, accent, summary, install) | `python tools/sync.py`, then `python tools/render.py` |
| Change the home, overview, getting-started or about page | `docs/*.md` | `python tools/render.py` if you touched `labs.json` |
| Change the look | `docs/stylesheets/extra.css` | `mkdocs serve` |

Never edit files under `docs/labs/` by hand: CI copies them again from the
pinned commits and fails on any difference.

## Before opening a pull request

```bash
ruff check . && ruff format --check .
pytest
python tools/sync.py --check
python tools/render.py --check
python tools/vendor_mermaid.py --check
mkdocs build --strict
python tools/check_links.py site --base-path /docs-site/
```

CI runs the same steps.

## Writing the site's own pages

Keep them to what the labs already say, and link to the lab page for anything
more. A sentence on this site should never claim more than the lab's own
README does.
