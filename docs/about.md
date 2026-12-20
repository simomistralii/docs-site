---
title: About this site
---

# About this site

This site gathers the documentation of every lab in one place. It writes almost nothing of its own: the lab pages are copies of each lab's README and `docs/` folder, and the few pages written here (home, overview, getting started) only link to and summarise what the labs already say.

## Pinned commits

[`labs.json`](https://github.com/simomistralii/docs-site/blob/main/labs.json) lists every lab with one full commit SHA. `tools/sync.py` fetches exactly that commit and copies:

- `README.md`, which becomes the lab's first page;
- every Markdown file under `docs/`;
- every image those pages show.

It then rewrites links so they work here: a link to another copied page stays on the site, a link to anything else in the lab (code, `LICENSE`, a changelog, a data file) goes to that file on GitHub at the pinned commit, and a link to another lab's repository goes to that lab's page on this site. The text is not changed. Each copied page starts with a line naming the file and the commit it came from.

## Checks

Every push and pull request runs these, and the site is only deployed when they pass:

- `python tools/sync.py --check` fetches every pinned commit again and fails if any copied file differs, so the copies cannot drift from their source by hand-editing.
- `python tools/render.py --check` fails if the navigation, the lab cards or the map are out of date with `labs.json`.
- `mkdocs build --strict` fails on any broken link between pages or missing anchor that MkDocs can see.
- `python tools/check_links.py site` reads every built page and fails on any link or image inside the site that points at a missing file or a missing anchor, including links in raw HTML that MkDocs does not check.
- A separate job checks the links that leave the site with [lychee](https://github.com/lycheeverse/lychee), on every push to `main` and once a week.

## Refreshing

When a lab changes, its page here does not change until its pin moves:

```bash
python tools/sync.py --status      # which labs have moved past their pin
python tools/sync.py --bump        # move every pin to the lab's default branch and copy again
python tools/sync.py --bump np-lab # or just one lab
python tools/render.py             # update navigation, cards and map
```

A scheduled workflow runs `--status` every week and writes the result to the run summary.

## No outside scripts

The site loads no fonts, scripts or styles from other servers. The diagram library ([Mermaid](https://mermaid.js.org/), MIT licensed) is served from this site, checked against the npm registry's published hash. Copied pages keep their own badges, which are images served by GitHub and shields.io.

## Licence

The site's own files are MIT licensed. Each lab is MIT licensed in its own repository; the copied pages carry that lab's licence.
