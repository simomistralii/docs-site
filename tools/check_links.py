#!/usr/bin/env python3
"""Check every link and image inside a built site.

    python tools/check_links.py site

Reads every .html file under the folder, and for each href, src and srcset that stays inside
the site (no scheme, not starting with //) checks that the file exists and, when the link has
a #fragment and points at an HTML page, that the page has an element with that id. Links that
leave the site are left to lychee. Standard library only.
"""

from __future__ import annotations

import argparse
import posixpath
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKIP_SCHEMES = ("http:", "https:", "mailto:", "tel:", "data:", "javascript:", "ftp:")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.refs: list[tuple[str, str, int]] = []  # (attribute, url, line)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        line = self.getpos()[0]
        for name, value in attrs:
            if value is None:
                continue
            if name in ("id", "name") and (name == "id" or tag == "a"):
                self.ids.add(value)
            if name in ("href", "src") and tag not in ("base",):
                if tag == "link" and name == "href":
                    rel = dict(attrs).get("rel") or ""
                    if "canonical" in rel or "alternate" in rel:
                        continue
                self.refs.append((name, value, line))
            elif name == "srcset":
                for item in value.split(","):
                    bits = item.strip().split()
                    if bits:
                        self.refs.append(("srcset", bits[0], line))


def parse(path: Path, cache: dict[Path, PageParser]) -> PageParser:
    if path not in cache:
        p = PageParser()
        p.feed(path.read_text(encoding="utf-8", errors="replace"))
        cache[path] = p
    return cache[path]


def check_site(site: Path, base_path: str = "") -> list[str]:
    site = site.resolve()
    cache: dict[Path, PageParser] = {}
    errors: list[str] = []
    pages = sorted(site.rglob("*.html"))
    for page in pages:
        rel_page = page.relative_to(site).as_posix()
        parser = parse(page, cache)
        for attr, url, line in parser.refs:
            u = url.strip()
            if not u or u.lower().startswith(SKIP_SCHEMES) or u.startswith("//"):
                continue
            parts = urlsplit(u)
            frag = unquote(parts.fragment)
            path = unquote(parts.path)
            if not path:
                target = page
            elif base_path and path.startswith(base_path):
                target = site / path[len(base_path) :]
                if path.endswith("/") or target.is_dir():
                    target = target / "index.html"
            elif path.startswith("/"):
                errors.append(f"{rel_page}:{line}: {attr}={url!r} is absolute; the site is served from a sub-path")
                continue
            else:
                joined = posixpath.normpath(posixpath.join(posixpath.dirname(rel_page), path))
                if joined.startswith(".."):
                    errors.append(f"{rel_page}:{line}: {attr}={url!r} leaves the site")
                    continue
                target = site / joined
                if path.endswith("/") or target.is_dir():
                    target = target / "index.html"
            if not target.is_file():
                errors.append(f"{rel_page}:{line}: {attr}={url!r} points at a missing file")
                continue
            if frag and target.suffix == ".html":
                if frag not in parse(target, cache).ids:
                    errors.append(f"{rel_page}:{line}: {attr}={url!r}: no element with id {frag!r}")
    return errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("site", type=Path, help="the folder mkdocs build wrote")
    ap.add_argument(
        "--base-path",
        default="",
        help="path the site is served under, such as /docs-site/; absolute links under it are checked as site links",
    )
    args = ap.parse_args(argv)
    if not args.site.is_dir():
        print(f"{args.site} is not a folder", file=sys.stderr)
        return 2
    base = args.base_path
    if base and not base.endswith("/"):
        base += "/"
    errors = check_site(args.site, base)
    for e in errors:
        print(e, file=sys.stderr)
    n = len(list(args.site.rglob("*.html")))
    print(f"{n} pages checked, {len(errors)} broken link(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
