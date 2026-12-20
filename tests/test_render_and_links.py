from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import check_links
import render
import vendor_mermaid


def test_render_is_up_to_date() -> None:
    assert render.main(["--check"]) == 0


def test_render_is_deterministic() -> None:
    data = render.load()
    assert render.map_svg(data) == render.map_svg(data)
    assert render.nav_yaml(data) == render.nav_yaml(data)


def test_map_names_every_lab_and_respects_reduced_motion() -> None:
    data = render.load()
    svg = render.map_svg(data)
    for lab in data["labs"]:
        assert f">{lab['repo']}</text>" in svg
    assert "prefers-reduced-motion" in svg
    assert "<script" not in svg


def test_vendored_mermaid_matches_lock() -> None:
    assert vendor_mermaid.main(["--check"]) == 0


def _page(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"<html><body>{body}</body></html>")


def test_link_checker_finds_missing_files_and_anchors(tmp_path: Path) -> None:
    _page(tmp_path / "index.html", '<h2 id="top">t</h2><a href="a/page.html#here">ok</a><a href="#top">self</a>')
    _page(
        tmp_path / "a" / "page.html",
        '<p id="here"></p><a href="../missing.html">x</a><a href="../index.html#nope">y</a>'
        '<img src="../img.svg"><img srcset="../img.svg 1x, ../gone.svg 2x"><a href="https://example.org/x">ext</a>',
    )
    (tmp_path / "img.svg").write_text("<svg/>")
    errors = check_links.check_site(tmp_path)
    assert len(errors) == 3, errors
    assert any("missing.html" in e for e in errors)
    assert any("'nope'" in e for e in errors)
    assert any("gone.svg" in e for e in errors)


def test_link_checker_base_path(tmp_path: Path) -> None:
    _page(tmp_path / "index.html", '<a href="/docs-site/a.html">a</a><a href="/elsewhere.html">b</a>')
    _page(tmp_path / "a.html", "")
    errors = check_links.check_site(tmp_path, "/docs-site/")
    assert len(errors) == 1 and "/elsewhere.html" in errors[0]
