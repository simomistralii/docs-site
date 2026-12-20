## What changes

## Checks

- [ ] No hand edits under `docs/labs/` (they are copies; change the lab, then move its pin)
- [ ] `pytest`, `python tools/sync.py --check` and `python tools/render.py --check` pass
- [ ] `mkdocs build --strict` and `python tools/check_links.py site --base-path /docs-site/` pass
