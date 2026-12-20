#!/usr/bin/env python3
"""Import each lab's README and docs into this site, at the commit pinned in labs.json.

The site never writes its own version of a lab's documentation. For every lab it takes
README.md and every Markdown file under docs/ from the pinned commit, copies the images
those pages show, and rewrites links so that they work on the site:

* a link to another imported page or image becomes a relative link on the site;
* a link to anything else in the lab's repository (code, LICENSE, CHANGELOG.md, a JSON
  file) becomes a link to that file on GitHub, at the pinned commit;
* a link to the root of another lab's repository becomes a link to that lab's page here.

The text itself is not changed, apart from a short note at the top of each page that names
the repository, the file and the commit it came from.

Usage:
    python tools/sync.py                 import every lab at its pinned commit
    python tools/sync.py --check         re-import into a temporary folder and fail on any difference
    python tools/sync.py --status        list labs whose default branch has moved past the pin
    python tools/sync.py --bump [LAB..]  move pins to the current default branch, then import
    python tools/sync.py --from DIR      use clones already in DIR/<lab> (at the pinned commit)

Only the standard library and git are needed.
"""

from __future__ import annotations

import argparse
import filecmp
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABS_FILE = ROOT / "labs.json"
OUT_DIR = ROOT / "docs" / "labs"

IMAGE_EXT = {".svg", ".png", ".gif", ".jpg", ".jpeg", ".webp"}
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})")
# "](target "title")" anywhere outside code: covers links, images and images inside links.
MD_TARGET = re.compile(r"\]\(\s*(<[^>\n]+>|[^)\s]+)((?:\s+\"[^\"\n]*\")?)\s*\)")
# "[label]: target" reference definitions
MD_REFDEF = re.compile(r"^(\s{0,3}\[[^\]\n]+\]:\s*)(<[^>\n]+>|\S+)(.*)$")
HTML_ATTR = re.compile(r"(\b(?:src|href|srcset)\s*=\s*)(\"[^\"]*\"|'[^']*')", re.IGNORECASE)
INLINE_CODE = re.compile(r"(`+)(?:(?!\1).)+?\1")
# Python-Markdown keeps a raw HTML block verbatim; markdown="1" lets the Markdown inside it render,
# as GitHub does when the block has blank lines in it.
MD_IN_HTML_TAG = re.compile(r"<(div|p|details)\b(?![^>]*\bmarkdown=)([^>]*)>", re.IGNORECASE)


class SyncError(Exception):
    pass


@dataclass
class Lab:
    repo: str
    commit: str
    owner: str
    raw: dict = field(default_factory=dict)

    @property
    def url(self) -> str:
        return f"https://github.com/{self.owner}/{self.repo}"

    def blob(self, path: str, is_dir: bool = False) -> str:
        kind = "tree" if is_dir else "blob"
        return f"{self.url}/{kind}/{self.commit}/{path}" if path else f"{self.url}/tree/{self.commit}"


def load_labs(path: Path = LABS_FILE) -> tuple[dict, list[Lab]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    owner = data["owner"]
    labs = []
    for entry in data["labs"]:
        if not re.fullmatch(r"[0-9a-f]{40}", entry["commit"]):
            raise SyncError(f"{entry['repo']}: commit must be a full 40-character SHA")
        labs.append(Lab(entry["repo"], entry["commit"], owner, entry))
    return data, labs


# ---------------------------------------------------------------------------- git


def git(*args: str, cwd: Path | None = None) -> str:
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        raise SyncError(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def checkout(lab: Lab, dest: Path) -> Path:
    """Fetch exactly the pinned commit into dest (no history, no tags)."""
    dest.mkdir(parents=True, exist_ok=True)
    git("init", "-q", cwd=dest)
    git("fetch", "-q", "--depth", "1", f"{lab.url}.git", lab.commit, cwd=dest)
    git("-c", "advice.detachedHead=false", "checkout", "-q", "FETCH_HEAD", cwd=dest)
    head = git("rev-parse", "HEAD", cwd=dest).strip()
    if head != lab.commit:
        raise SyncError(f"{lab.repo}: fetched {head}, expected {lab.commit}")
    return dest


def remote_head(lab: Lab) -> str:
    out = git("ls-remote", f"{lab.url}.git", "HEAD")
    return out.split()[0]


# ---------------------------------------------------------------------------- paths


def page_sources(src: Path) -> list[str]:
    """Repository paths of the Markdown files the site imports for one lab."""
    paths = []
    if (src / "README.md").is_file():
        paths.append("README.md")
    docs = src / "docs"
    if docs.is_dir():
        for p in sorted(docs.rglob("*.md")):
            if p.is_file() and not p.is_symlink():
                paths.append(p.relative_to(src).as_posix())
    if not paths:
        raise SyncError(f"{src.name}: no README.md and no docs/*.md")
    return paths


def site_path(repo_path: str, taken: set[str]) -> str:
    """Where a repository file lands inside docs/labs/<lab>/."""
    if repo_path == "README.md":
        out = "index.md"
    elif repo_path.startswith("docs/"):
        out = repo_path[len("docs/") :]
        name = posixpath.basename(out)
        # MkDocs treats README.md as a folder index; index.md at the top is the lab's README.
        if name.lower() == "readme.md" or out == "index.md":
            out = posixpath.join(posixpath.dirname(out), "docs-" + name.lower())
    else:
        out = posixpath.join("_files", repo_path)
    base, n = out, 2
    while out in taken:
        stem, ext = posixpath.splitext(base)
        out = f"{stem}-{n}{ext}"
        n += 1
    taken.add(out)
    return out


def relpath(target: str, start_file: str) -> str:
    return posixpath.relpath(target, posixpath.dirname(start_file) or ".")


# ---------------------------------------------------------------------------- rewriting


@dataclass
class Context:
    lab: Lab
    src: Path
    lab_names: set[str]
    mapping: dict[str, str]  # repo path -> site path (pages and images)
    images: set[str] = field(default_factory=set)  # repo paths of images to copy


def split_target(url: str) -> tuple[str, str]:
    """Split "path?query#frag" into the path and the rest."""
    m = re.match(r"^([^#?]*)(.*)$", url)
    assert m
    return m.group(1), m.group(2)


def lab_root_link(url: str, ctx: Context) -> str | None:
    m = re.fullmatch(
        rf"https?://github\.com/{re.escape(ctx.lab.owner)}/([A-Za-z0-9._-]+?)(?:\.git)?/?(#.*)?",
        url,
    )
    if m and m.group(1) in ctx.lab_names:
        return m.group(1)
    return None


def rewrite_url(url: str, from_repo: str, ctx: Context, from_site: str, in_html: bool = False) -> str:
    """Return the URL to use on the site for a link written in repository file from_repo.

    MkDocs turns links to .md pages into links to .html pages, but only in Markdown. In raw
    HTML (in_html) the link has to name the .html page itself.
    """
    if not url or url.startswith("#"):
        return url
    if SCHEME.match(url) or url.startswith("//"):
        other = lab_root_link(url, ctx)
        if other is not None:
            page = "index.html" if in_html else "index.md"
            return relpath(f"../{other}/{page}", from_site) if other != ctx.lab.repo else relpath(page, from_site)
        return url
    path, rest = split_target(url)
    if not path:
        return url
    if path.startswith("/"):
        repo_path = posixpath.normpath(path.lstrip("/"))
    else:
        repo_path = posixpath.normpath(posixpath.join(posixpath.dirname(from_repo), path))
    if repo_path in (".", ""):
        return ctx.lab.blob("") + rest
    if repo_path.startswith("../") or repo_path == "..":
        # GitHub resolves ../ above the repository root to the repository's own pages; send readers there.
        return ctx.lab.url
    full = ctx.src / repo_path
    if repo_path in ctx.mapping:
        target = ctx.mapping[repo_path]
        if in_html and target.endswith(".md"):
            target = target[:-3] + ".html"
        return relpath(target, from_site) + rest
    if full.is_file() and full.suffix.lower() in IMAGE_EXT and not full.is_symlink():
        ctx.images.add(repo_path)
        target = site_path(repo_path, set(ctx.mapping.values()))
        ctx.mapping[repo_path] = target
        return relpath(target, from_site) + rest
    return ctx.lab.blob(repo_path, is_dir=full.is_dir()) + rest


def rewrite_srcset(value: str, from_repo: str, ctx: Context, from_site: str) -> str:
    parts = []
    for item in value.split(","):
        bits = item.strip().split(None, 1)
        if not bits:
            continue
        bits[0] = rewrite_url(bits[0], from_repo, ctx, from_site, in_html=True)
        parts.append(" ".join(bits))
    return ", ".join(parts)


def rewrite_line(line: str, from_repo: str, ctx: Context, from_site: str) -> str:
    def md_sub(m: re.Match[str]) -> str:
        target = m.group(1)
        bracketed = target.startswith("<")
        inner = target[1:-1] if bracketed else target
        new = rewrite_url(inner, from_repo, ctx, from_site)
        new = f"<{new}>" if bracketed else new
        return f"]({new}{m.group(2)})"

    def attr_sub(m: re.Match[str]) -> str:
        quote = m.group(2)[0]
        value = m.group(2)[1:-1]
        name = m.group(1).split("=")[0].strip().lower()
        if name == "srcset":
            new = rewrite_srcset(value, from_repo, ctx, from_site)
        else:
            new = rewrite_url(value, from_repo, ctx, from_site, in_html=True)
        return f"{m.group(1)}{quote}{new}{quote}"

    refdef = MD_REFDEF.match(line)
    if refdef:
        target = refdef.group(2)
        bracketed = target.startswith("<")
        inner = target[1:-1] if bracketed else target
        new = rewrite_url(inner, from_repo, ctx, from_site)
        return refdef.group(1) + (f"<{new}>" if bracketed else new) + refdef.group(3)

    # Leave inline code alone: split it out, rewrite the rest, put it back.
    out, last = [], 0
    for m in INLINE_CODE.finditer(line):
        out.append(_rewrite_plain(line[last : m.start()], md_sub, attr_sub))
        out.append(m.group(0))
        last = m.end()
    out.append(_rewrite_plain(line[last:], md_sub, attr_sub))
    return "".join(out)


def _rewrite_plain(text: str, md_sub, attr_sub) -> str:  # type: ignore[no-untyped-def]
    text = MD_TARGET.sub(md_sub, text)
    text = HTML_ATTR.sub(attr_sub, text)
    text = MD_IN_HTML_TAG.sub(lambda m: f'<{m.group(1)}{m.group(2)} markdown="1">', text)
    return text


def split_front_matter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[4:end], text[end + 5 :]
    return "", text


def first_heading(text: str) -> str | None:
    in_fence = None
    for line in text.splitlines():
        f = FENCE.match(line)
        if f:
            marker = f.group(2)[0] * 3
            in_fence = None if in_fence and line.strip().startswith(in_fence) else (in_fence or marker)
            continue
        if in_fence:
            continue
        m = re.match(r"^#\s+(.+?)\s*#*\s*$", line)
        if m:
            title = re.sub(r"<[^>]+>", "", m.group(1))
            title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title)
            title = title.replace("`", "").replace("*", "").strip()
            return title or None
    return None


def yaml_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def convert_page(repo_path: str, ctx: Context) -> str:
    text = (ctx.src / repo_path).read_text(encoding="utf-8")
    text = text.replace("\r\n", "\n")
    front, body = split_front_matter(text)
    from_site = ctx.mapping[repo_path]
    lines, in_fence = [], None
    for line in body.split("\n"):
        f = FENCE.match(line)
        if f:
            marker = f.group(2)
            if in_fence is None:
                in_fence = marker
            elif line.strip().startswith(in_fence[0] * len(in_fence)) and line.strip().strip(in_fence[0]) == "":
                in_fence = None
            lines.append(line)
            continue
        lines.append(line if in_fence else rewrite_line(line, repo_path, ctx, from_site))
    body = "\n".join(lines)

    if repo_path == "README.md":
        title = ctx.lab.repo
    else:
        title = first_heading(body) or posixpath.splitext(posixpath.basename(repo_path))[0]
    source = ctx.lab.blob(repo_path)
    short = ctx.lab.commit[:7]
    header = [
        "---",
        f"title: {yaml_str(title)}",
        f"lab: {yaml_str(ctx.lab.repo)}",
        f"source: {yaml_str(source)}",
        f"commit: {yaml_str(ctx.lab.commit)}",
        "---",
        "",
        '<div class="lab-source" markdown="0">'
        f'Imported from <a href="{source}"><code>{ctx.lab.owner}/{ctx.lab.repo}/{repo_path}</code></a> '
        f'at commit <a href="{ctx.lab.blob("")}"><code>{short}</code></a>. '
        "This page is a copy: the repository is the source of truth.</div>",
        "",
    ]
    # Any front matter the source had was written for another tool; the site's own replaces it.
    del front
    return "\n".join(header) + body.rstrip("\n") + "\n"


def import_lab(lab: Lab, src: Path, out: Path, lab_names: set[str]) -> list[str]:
    """Write one lab's pages and images into out/<lab>/. Returns the site paths written."""
    pages = page_sources(src)
    taken: set[str] = set()
    mapping = {p: site_path(p, taken) for p in pages}
    ctx = Context(lab, src, lab_names, mapping)
    rendered = {p: convert_page(p, ctx) for p in pages}
    dest = out / lab.repo
    if dest.exists():
        shutil.rmtree(dest)
    written = []
    for repo_path, text in rendered.items():
        target = dest / mapping[repo_path]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        written.append(mapping[repo_path])
    for repo_path in sorted(ctx.images):
        target = dest / mapping[repo_path]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src / repo_path, target)
        written.append(mapping[repo_path])
    return sorted(written)


def write_pins(data: dict) -> None:
    LABS_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sync_all(labs: list[Lab], out: Path, clones: Path | None) -> None:
    names = {lab.repo for lab in labs}
    out.mkdir(parents=True, exist_ok=True)
    for stale in out.iterdir():
        if stale.is_dir() and stale.name not in names:
            shutil.rmtree(stale)
    with tempfile.TemporaryDirectory(prefix="docs-site-") as tmp:
        for lab in labs:
            if clones is not None:
                src = clones / lab.repo
                head = git("rev-parse", "HEAD", cwd=src).strip()
                if head != lab.commit:
                    raise SyncError(f"{lab.repo}: clone in {src} is at {head}, labs.json pins {lab.commit}")
            else:
                src = checkout(lab, Path(tmp) / lab.repo)
            files = import_lab(lab, src, out, names)
            print(f"{lab.repo:15} {lab.commit[:7]}  {len(files)} files")


def compare_dirs(a: Path, b: Path) -> list[str]:
    diffs = []
    cmp = filecmp.dircmp(a, b)

    def walk(c: filecmp.dircmp, prefix: str) -> None:
        for name in c.left_only:
            diffs.append(f"only in the committed site: {prefix}{name}")
        for name in c.right_only:
            diffs.append(f"missing from the committed site: {prefix}{name}")
        for name in c.diff_files:
            diffs.append(f"differs: {prefix}{name}")
        for name in c.funny_files:
            diffs.append(f"cannot compare: {prefix}{name}")
        for name, sub in c.subdirs.items():
            walk(sub, f"{prefix}{name}/")

    walk(cmp, "")
    # dircmp compares shallowly by stat signature; confirm byte for byte.
    return diffs


def deep_equal(a: Path, b: Path) -> list[str]:
    diffs = compare_dirs(a, b)
    for root, _dirs, files in os.walk(a):
        for name in files:
            p = Path(root) / name
            rel = p.relative_to(a)
            q = b / rel
            if q.is_file() and p.read_bytes() != q.read_bytes():
                msg = f"differs: {rel.as_posix()}"
                if msg not in diffs:
                    diffs.append(msg)
    return sorted(diffs)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="fail if docs/labs differs from a fresh import")
    mode.add_argument("--status", action="store_true", help="list labs whose default branch moved past the pin")
    mode.add_argument("--bump", nargs="*", metavar="LAB", help="move pins (all labs if none named), then import")
    ap.add_argument("--from", dest="clones", type=Path, help="folder holding clones at the pinned commits")
    args = ap.parse_args(argv)

    try:
        data, labs = load_labs()
        if args.status:
            moved = 0
            print("| lab | pinned | default branch |")
            print("| --- | --- | --- |")
            for lab in labs:
                head = remote_head(lab)
                state = "same" if head == lab.commit else f"`{head[:7]}` (newer)"
                moved += head != lab.commit
                print(f"| {lab.repo} | `{lab.commit[:7]}` | {state} |")
            print(f"\n{moved} of {len(labs)} labs have moved past their pin.")
            return 0
        if args.bump is not None:
            wanted = set(args.bump) or {lab.repo for lab in labs}
            unknown = wanted - {lab.repo for lab in labs}
            if unknown:
                raise SyncError(f"unknown lab(s): {', '.join(sorted(unknown))}")
            for entry, lab in zip(data["labs"], labs, strict=True):
                if lab.repo in wanted:
                    head = remote_head(lab)
                    if head != lab.commit:
                        print(f"{lab.repo}: {lab.commit[:7]} -> {head[:7]}")
                    entry["commit"] = lab.commit = head
            write_pins(data)
        if args.check:
            with tempfile.TemporaryDirectory(prefix="docs-site-check-") as tmp:
                fresh = Path(tmp) / "labs"
                sync_all(labs, fresh, args.clones)
                diffs = []
                for lab in labs:
                    diffs += [f"{lab.repo}: {d}" for d in deep_equal(OUT_DIR / lab.repo, fresh / lab.repo)]
                known = {lab.repo for lab in labs}
                diffs += [f"not a lab in labs.json: {p.name}" for p in OUT_DIR.iterdir() if p.is_dir() and p.name not in known]
            if diffs:
                print("docs/labs does not match the pinned commits. Run: python tools/sync.py", file=sys.stderr)
                for d in diffs:
                    print("  " + d, file=sys.stderr)
                return 1
            print("docs/labs matches the pinned commits.")
            return 0
        sync_all(labs, OUT_DIR, args.clones)
        return 0
    except SyncError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
