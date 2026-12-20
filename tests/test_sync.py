from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import sync

SHA = "a" * 40


@pytest.fixture()
def lab_repo(tmp_path: Path) -> Path:
    src = tmp_path / "src" / "demo-lab"
    (src / "docs" / "assets").mkdir(parents=True)
    (src / "docs" / "sub").mkdir()
    (src / "src" / "demo").mkdir(parents=True)
    (src / "LICENSE").write_text("MIT\n")
    (src / "logo.png").write_bytes(b"\x89PNG")
    (src / "docs" / "assets" / "banner.svg").write_text("<svg/>")
    (src / "docs" / "assets" / "dark.svg").write_text("<svg/>")
    (src / "docs" / "data.json").write_text("{}")
    (src / "README.md").write_text(
        '<div align="center">\n\n'
        '<img src="docs/assets/banner.svg" alt="banner">\n'
        '<picture><source srcset="docs/assets/dark.svg 1x"><img src="logo.png"></picture>\n'
        "</div>\n\n"
        "# demo-lab\n\n"
        "See [the guide](docs/guide.md#install), [the licence](LICENSE), [the code](src/demo),\n"
        "[the data](docs/data.json), [a section](#usage) and [another lab](https://github.com/simomistralii/other-lab).\n"
        "Unknown repo: [x](https://github.com/simomistralii/not-a-lab). Root: [root](/docs/guide.md).\n"
        '<a href="docs/guide.md">guide in html</a> <a href="https://github.com/simomistralii/other-lab/">other</a>\n\n'
        "Inline `[not a link](docs/guide.md)` stays.\n\n"
        "```md\n[in a fence](docs/guide.md)\n```\n\n"
        "[ref]: docs/sub/deep.md\n"
    )
    (src / "docs" / "guide.md").write_text(
        "# The guide\n\n## Install\n\nBack to [README](../README.md). ![b](assets/banner.svg)\n"
    )
    (src / "docs" / "index.md").write_text("# Docs index\n")
    (src / "docs" / "sub" / "deep.md").write_text("Deep page with [guide](../guide.md) and [up](../../../elsewhere).\n")
    return src


def run_import(src: Path, out: Path) -> dict[str, str]:
    lab = sync.Lab("demo-lab", SHA, "simomistralii")
    files = sync.import_lab(lab, src, out, {"demo-lab", "other-lab"})
    return {f: (out / "demo-lab" / f).read_text(errors="replace") for f in files}


def test_pages_and_images_land_where_expected(lab_repo: Path, tmp_path: Path) -> None:
    pages = run_import(lab_repo, tmp_path / "out")
    assert set(pages) == {
        "index.md",
        "guide.md",
        "docs-index.md",  # docs/index.md must not collide with the README
        "sub/deep.md",
        "assets/banner.svg",
        "assets/dark.svg",
        "_files/logo.png",
    }


def test_links_are_rewritten(lab_repo: Path, tmp_path: Path) -> None:
    readme = run_import(lab_repo, tmp_path / "out")["index.md"]
    blob = f"https://github.com/simomistralii/demo-lab/blob/{SHA}"
    tree = f"https://github.com/simomistralii/demo-lab/tree/{SHA}"
    assert "[the guide](guide.md#install)" in readme
    assert f"[the licence]({blob}/LICENSE)" in readme
    assert f"[the code]({tree}/src/demo)" in readme
    assert f"[the data]({blob}/docs/data.json)" in readme
    assert "[a section](#usage)" in readme
    assert "[another lab](../other-lab/index.md)" in readme
    assert "[x](https://github.com/simomistralii/not-a-lab)" in readme
    assert "[root](guide.md)" in readme
    # raw HTML names the built .html page, Markdown names the .md source
    assert '<a href="guide.html">' in readme
    assert '<a href="../other-lab/index.html">' in readme
    assert 'src="assets/banner.svg"' in readme
    assert 'srcset="assets/dark.svg 1x"' in readme
    assert 'src="_files/logo.png"' in readme
    assert "[ref]: sub/deep.md" in readme


def test_code_is_left_alone(lab_repo: Path, tmp_path: Path) -> None:
    readme = run_import(lab_repo, tmp_path / "out")["index.md"]
    assert "`[not a link](docs/guide.md)`" in readme
    assert "[in a fence](docs/guide.md)" in readme


def test_html_blocks_render_markdown(lab_repo: Path, tmp_path: Path) -> None:
    readme = run_import(lab_repo, tmp_path / "out")["index.md"]
    assert '<div align="center" markdown="1">' in readme


def test_front_matter_and_source_note(lab_repo: Path, tmp_path: Path) -> None:
    pages = run_import(lab_repo, tmp_path / "out")
    assert pages["index.md"].startswith('---\ntitle: "demo-lab"\nlab: "demo-lab"\n')
    assert 'title: "The guide"' in pages["guide.md"]
    assert f"/blob/{SHA}/docs/guide.md" in pages["guide.md"]
    assert "This page is a copy" in pages["guide.md"]
    assert 'title: "deep"' in pages["sub/deep.md"]


def test_relative_links_from_nested_pages(lab_repo: Path, tmp_path: Path) -> None:
    pages = run_import(lab_repo, tmp_path / "out")
    assert "[README](index.md)" in pages["guide.md"]
    assert "![b](assets/banner.svg)" in pages["guide.md"]
    assert "[guide](../guide.md)" in pages["sub/deep.md"]
    assert "[up](https://github.com/simomistralii/demo-lab)" in pages["sub/deep.md"]


def test_import_is_deterministic(lab_repo: Path, tmp_path: Path) -> None:
    a = run_import(lab_repo, tmp_path / "a")
    b = run_import(lab_repo, tmp_path / "b")
    assert a == b
    assert sync.deep_equal(tmp_path / "a", tmp_path / "b") == []


def test_deep_equal_reports_differences(tmp_path: Path) -> None:
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    (tmp_path / "a" / "x.md").write_text("one")
    (tmp_path / "b" / "x.md").write_text("two")
    (tmp_path / "a" / "only.md").write_text("")
    diffs = sync.deep_equal(tmp_path / "a", tmp_path / "b")
    assert "differs: x.md" in diffs
    assert "only in the committed site: only.md" in diffs


def test_labs_json_pins_are_full_shas() -> None:
    data, labs = sync.load_labs()
    assert labs, "labs.json lists no labs"
    names = [lab.repo for lab in labs]
    assert len(names) == len(set(names))
    groups = {g["id"] for g in data["groups"]}
    for entry in data["labs"]:
        assert entry["group"] in groups
        for link in entry.get("links", []):
            assert link["to"] in names
            assert link["kind"] in {"depends", "planned"}


def test_committed_pages_exist_for_every_lab() -> None:
    _data, labs = sync.load_labs()
    for lab in labs:
        page = sync.OUT_DIR / lab.repo / "index.md"
        assert page.is_file(), f"run python tools/sync.py: {page} is missing"
        assert f'commit: "{lab.commit}"' in page.read_text()
