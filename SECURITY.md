# Security

## Reporting

Please use GitHub's private vulnerability reporting on this repository
(Security → Report a vulnerability). Do not open a public issue for a
vulnerability. A vulnerability in one of the labs belongs in that lab's own
repository.

## What this site promises

* It is static: HTML, CSS, images and two scripts (Material for MkDocs' own
  bundle and Mermaid), all served from the site itself. It loads no fonts,
  scripts or styles from other servers, sets no cookies and has no analytics.
* Copied lab pages keep their badges, which are images from GitHub and
  shields.io; opening such a page asks those servers for the images.
* Mermaid is vendored from the npm registry tarball after checking the
  registry's sha512 integrity, and CI checks the sha256 of the vendored files
  on every run (`python tools/vendor_mermaid.py --check`).
* Every copied page comes from the commit pinned in `labs.json`, and CI fails
  if the committed copy differs from a fresh copy of that commit
  (`python tools/sync.py --check`).
* The build tools are pinned in `requirements.txt`, and the GitHub Actions
  workflows run with read-only permissions except the deploy job, which can
  only write to GitHub Pages.

## What it does not promise

* The site does not check what the labs say. A copied page is exactly as
  correct as the lab's own README or docs at the pinned commit.
* Links that leave the site are checked for being reachable (with lychee,
  on pushes to `main` and weekly), not for what they serve.
