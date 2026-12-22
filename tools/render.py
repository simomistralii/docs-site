#!/usr/bin/env python3
"""Write the parts of the site that come from labs.json.

* the nav in mkdocs.yml (between "# nav:start" and "# nav:end");
* the lab cards on docs/index.md and the catalogue on docs/labs/index.md
  (between "<!-- labs:start -->" and "<!-- labs:end -->");
* docs/assets/map.svg, the map of how the labs relate.

Run it after editing labs.json or after tools/sync.py. With --check it writes nothing and
fails if any of those would change. Standard library only; the output is deterministic.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABS_FILE = ROOT / "labs.json"
LABS_DIR = ROOT / "docs" / "labs"

TOP_PAGES = [
    ("Home", "index.md"),
    ("Overview", "overview.md"),
    ("Getting started", "getting-started.md"),
]
ABOUT_PAGE = ("About this site", "about.md")

KIND_LABEL = {
    "depends": "depends on (declared in its package)",
    "planned": "planned, written up in its docs, not wired yet",
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def load() -> dict:
    return json.loads(LABS_FILE.read_text(encoding="utf-8"))


def lab_pages(repo: str) -> list[str]:
    """Imported pages of one lab, README first, then the rest in path order."""
    base = LABS_DIR / repo
    pages = sorted(p.relative_to(base).as_posix() for p in base.rglob("*.md") if "_files" not in p.parts)
    if "index.md" in pages:
        pages.remove("index.md")
        pages.insert(0, "index.md")
    return pages


# ------------------------------------------------------------------------- nav


def nav_yaml(data: dict) -> str:
    out = ["nav:"]
    for title, path in TOP_PAGES:
        out.append(f"  - {title}: {path}")
    out.append("  - Labs:")
    out.append("      - labs/index.md")
    for group in data["groups"]:
        out.append(f"      - {group['name']}:")
        for lab in data["labs"]:
            if lab["group"] != group["id"]:
                continue
            out.append(f"          - {lab['repo']}:")
            for page in lab_pages(lab["repo"]):
                out.append(f"              - labs/{lab['repo']}/{page}")
    out.append(f"  - {ABOUT_PAGE[0]}: {ABOUT_PAGE[1]}")
    return "\n".join(out)


def replace_block(text: str, start: str, end: str, body: str, where: str) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(text):
        raise SystemExit(f"{where}: markers {start!r} / {end!r} not found")
    return pattern.sub(lambda _m: f"{start}\n{body}\n{end}", text, count=1)


# ------------------------------------------------------------------------- cards


def cards_html(data: dict, prefix: str) -> str:
    """Card grid. prefix is the path from the page to docs/labs/."""
    rows = []
    for group in data["groups"]:
        labs = [lab for lab in data["labs"] if lab["group"] == group["id"]]
        rows.append(f'<h3 class="ss-group">{esc(group["name"])}</h3>')
        rows.append('<div class="ss-cards">')
        for lab in labs:
            repo = lab["repo"]
            rows.append(
                f'<a class="ss-card" href="{prefix}{repo}/index.html" style="--lab: {esc(lab["accent"])}">'
                f'<span class="ss-card__name">{esc(repo)}</span>'
                f'<span class="ss-card__tag">{esc(lab["tagline"])}</span>'
                f'<span class="ss-card__sum">{esc(lab["summary"])}</span>'
                "</a>"
            )
        rows.append("</div>")
    return "\n".join(rows)


def catalogue_md(data: dict) -> str:
    out = []
    for group in data["groups"]:
        out.append(f"## {group['name']}")
        out.append("")
        out.append("| Lab | What it is | Install | Pinned commit |")
        out.append("| --- | --- | --- | --- |")
        for lab in data["labs"]:
            if lab["group"] != group["id"]:
                continue
            repo, commit = lab["repo"], lab["commit"]
            install = f"`{lab['install']}`" + (f" ({lab['install_note']})" if lab.get("install_note") else "")
            src = f"https://github.com/{data['owner']}/{repo}/tree/{commit}"
            out.append(f"| [{repo}]({repo}/index.md) | {lab['summary']} | {install} | [`{commit[:7]}`]({src}) |")
        out.append("")
    return "\n".join(out).rstrip("\n")


def links_md(data: dict) -> str:
    owner = data["owner"]
    out = ["| From | To | Kind | Why |", "| --- | --- | --- | --- |"]
    for lab in data["labs"]:
        for link in lab.get("links", []):
            kind = "depends on" if link["kind"] == "depends" else "planned"
            src = f"https://github.com/{owner}/{lab['repo']}/tree/{lab['commit']}"
            out.append(
                f"| [{lab['repo']}](labs/{lab['repo']}/index.md) | [{link['to']}](labs/{link['to']}/index.md) "
                f"| {kind} | {lab['repo']} {link['why']} (at [`{lab['commit'][:7]}`]({src})) |"
            )
    return "\n".join(out)


def install_md(data: dict) -> str:
    out = ["| Lab | Install | Needs |", "| --- | --- | --- |"]
    for lab in data["labs"]:
        needs = lab.get("needs", "Python 3.10+")
        note = f" ({lab['install_note']})" if lab.get("install_note") else ""
        out.append(f"| [{lab['repo']}](labs/{lab['repo']}/index.md) | `{lab['install']}`{note} | {needs} |")
    return "\n".join(out)


# ------------------------------------------------------------------------- map


def map_svg(data: dict) -> str:
    groups = data["groups"]
    by_group = {g["id"]: [lab for lab in data["labs"] if lab["group"] == g["id"]] for g in groups}
    top, row_h, left = 96, 118, 250
    node_w, node_h, gap = 196, 56, 34
    widest = max((len(v) for v in by_group.values()), default=1)
    # Wide enough for the longest row, so no box is clipped at the right edge.
    W = max(1200, left + widest * node_w + (widest - 1) * gap + 40)
    H = top + row_h * len(groups) + 90
    pos: dict[str, tuple[float, float]] = {}
    for i, g in enumerate(groups):
        y = top + i * row_h + 30
        for j, lab in enumerate(by_group[g["id"]]):
            x = left + j * (node_w + gap)
            pos[lab["repo"]] = (x, y)

    title = "How the labs relate"
    links = [f"{lab['repo']} {link['why']}" for lab in data["labs"] for link in lab.get("links", [])]
    desc = f"{len(data['labs'])} labs in {len(groups)} groups, one row per group. " + "; ".join(links) + "."

    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
        f'<title id="t">{esc(title)}</title>',
        f'<desc id="d">{esc(desc)}</desc>',
        "<defs>",
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#05060f"/>'
        '<stop offset=".55" stop-color="#0a1033"/><stop offset="1" stop-color="#180b33"/></linearGradient>',
        '<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#252c63" stroke-width="1"/></pattern>',
        '<linearGradient id="ttl" x1="0" x2="1"><stop offset="0" stop-color="#5ef2ff"/><stop offset=".5" stop-color="#8b7bff"/><stop offset="1" stop-color="#ff5ec8"/></linearGradient>',
        '<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        '<path d="M0 0L10 5L0 10z" fill="#c9d1ff"/></marker>',
        "</defs>",
        "<style>"
        ".m{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace}"
        ".g{fill:#8f98d8;font-size:13px;letter-spacing:.14em}"
        ".n{fill:#eef1ff;font-size:16px;font-weight:700}"
        ".e{fill:none;stroke:#c9d1ff;stroke-width:1.6;opacity:.85}"
        ".e.planned{stroke-dasharray:6 6;opacity:.6}"
        ".e.live{stroke-dasharray:10 8;animation:flow 2.4s linear infinite}"
        ".l{fill:#aab2e6;font-size:12px}"
        "@keyframes flow{to{stroke-dashoffset:-36}}"
        "@media (prefers-reduced-motion:reduce){.e.live{animation:none;stroke-dasharray:none}}"
        "</style>",
        f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>',
        f'<rect width="{W}" height="{H}" rx="18" fill="url(#grid)" opacity=".55"/>',
        f'<text x="40" y="54" class="m" font-size="26" font-weight="700" fill="url(#ttl)">{esc(title.upper())}</text>',
    ]
    for i, g in enumerate(groups):
        y = top + i * row_h
        o.append(f'<line x1="40" y1="{y + 8}" x2="{W - 40}" y2="{y + 8}" stroke="#252c63" stroke-width="1"/>')
        o.append(f'<text x="40" y="{y + 64}" class="m g">{esc(g["name"].upper())}</text>')

    # edges first, so nodes sit on top
    for lab in data["labs"]:
        for link in lab.get("links", []):
            a, b = pos[lab["repo"]], pos[link["to"]]
            o.append(_edge(a, b, node_w, node_h, link["kind"]))

    for lab in data["labs"]:
        x, y = pos[lab["repo"]]
        acc = esc(lab["accent"])
        o.append(
            f'<g><rect x="{x}" y="{y}" width="{node_w}" height="{node_h}" rx="12" fill="#0b1030" stroke="{acc}" stroke-width="2"/>'
            f'<rect x="{x}" y="{y}" width="6" height="{node_h}" rx="3" fill="{acc}"/>'
            f'<text x="{x + node_w / 2 + 3}" y="{y + node_h / 2 + 6}" text-anchor="middle" class="m n">{esc(lab["repo"])}</text></g>'
        )

    ly = H - 36
    o.append(f'<path d="M40 {ly} H100" class="e"/><path d="M40 {ly} H100" class="e live" marker-end="url(#arrow)"/>')
    o.append(f'<text x="112" y="{ly + 4}" class="m l">{esc(KIND_LABEL["depends"])}</text>')
    o.append(f'<path d="M520 {ly} H580" class="e planned" marker-end="url(#arrow)"/>')
    o.append(f'<text x="592" y="{ly + 4}" class="m l">{esc(KIND_LABEL["planned"])}</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def _edge(a: tuple[float, float], b: tuple[float, float], w: float, h: float, kind: str) -> str:
    ax, ay = a
    bx, by = b
    if abs(ay - by) < 1:  # same row: arc below the nodes
        x1, x2 = ax + w / 2, bx + w / 2
        y = ay + h
        dip = 26 + abs(x2 - x1) * 0.06
        d = f"M{x1:.0f} {y:.0f} C{x1:.0f} {y + dip:.0f} {x2:.0f} {y + dip:.0f} {x2:.0f} {y + 2:.0f}"
        if abs(x2 - x1) <= w + 40:  # neighbours: straight line between facing sides
            if bx > ax:
                d = f"M{ax + w:.0f} {ay + h / 2:.0f} H{bx - 2:.0f}"
            else:
                d = f"M{ax:.0f} {ay + h / 2:.0f} H{bx + w + 2:.0f}"
    else:  # different rows: from the top or bottom edge, curved
        x1, x2 = ax + w / 2, bx + w / 2
        if by < ay:
            y1, y2 = ay, by + h + 2
        else:
            y1, y2 = ay + h, by - 2
        mid = (y1 + y2) / 2
        d = f"M{x1:.0f} {y1:.0f} C{x1:.0f} {mid:.0f} {x2:.0f} {mid:.0f} {x2:.0f} {y2:.0f}"
    if kind == "planned":
        return f'<path d="{d}" class="e planned" marker-end="url(#arrow)"/>'
    return f'<path d="{d}" class="e"/><path d="{d}" class="e live" marker-end="url(#arrow)"/>'


# ------------------------------------------------------------------------- main


def outputs(data: dict) -> dict[Path, str]:
    files: dict[Path, str] = {}
    mk = ROOT / "mkdocs.yml"
    files[mk] = replace_block(mk.read_text(encoding="utf-8"), "# nav:start", "# nav:end", nav_yaml(data), "mkdocs.yml")
    home = ROOT / "docs" / "index.md"
    files[home] = replace_block(
        home.read_text(encoding="utf-8"), "<!-- labs:start -->", "<!-- labs:end -->", cards_html(data, "labs/"), "docs/index.md"
    )
    cat = ROOT / "docs" / "labs" / "index.md"
    files[cat] = replace_block(
        cat.read_text(encoding="utf-8"), "<!-- labs:start -->", "<!-- labs:end -->", catalogue_md(data), "docs/labs/index.md"
    )
    ov = ROOT / "docs" / "overview.md"
    files[ov] = replace_block(
        ov.read_text(encoding="utf-8"), "<!-- links:start -->", "<!-- links:end -->", links_md(data), "docs/overview.md"
    )
    gs = ROOT / "docs" / "getting-started.md"
    files[gs] = replace_block(
        gs.read_text(encoding="utf-8"),
        "<!-- install:start -->",
        "<!-- install:end -->",
        install_md(data),
        "docs/getting-started.md",
    )
    files[ROOT / "docs" / "assets" / "map.svg"] = map_svg(data)
    return files


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="write nothing; fail if anything would change")
    args = ap.parse_args(argv)
    data = load()
    stale = []
    for path, text in outputs(data).items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != text:
            stale.append(path.relative_to(ROOT).as_posix())
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
    if args.check and stale:
        print("out of date, run python tools/render.py: " + ", ".join(stale), file=sys.stderr)
        return 1
    print("up to date" if not stale else "wrote " + ", ".join(stale))
    return 0


if __name__ == "__main__":
    sys.exit(main())
