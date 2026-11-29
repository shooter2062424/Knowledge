"""Property tests for scripts/knowledge/build_source_index.py."""
from __future__ import annotations

import re
from pathlib import Path

import pytest
from hypothesis import given, strategies as st

import build_source_index as bsi

YT_ID    = st.from_regex(r"[A-Za-z0-9_-]{11}", fullmatch=True)
ARXIV_ID = st.from_regex(r"\d{4}\.\d{4,5}", fullmatch=True)
# Titles may hold pipes, which must be escaped in the markdown table.
TITLE    = st.text(alphabet=st.sampled_from(list("abc 中文|XYZ")), min_size=1, max_size=15).map(str.strip).filter(bool)


def _make_tree(root: Path, notes: dict[str, tuple[str, list[str], list[str]]]) -> None:
    """Create note files under ``root``.

    Args:
        root: Directory to fill.
        notes: Map of relative path to ``(title, youtube ids, arxiv ids)``.
    """
    for rel, (title, yts, axs) in notes.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        body = [f"# {title}", ""]
        body += [f"https://youtu.be/{v}" for v in yts]
        body += [f"https://arxiv.org/abs/{a}" for a in axs]
        path.write_text("\n".join(body), encoding="utf-8")


NOTES = st.dictionaries(
    keys=st.from_regex(r"knowledge/[a-z]{1,5}/[a-z]{1,8}\.md", fullmatch=True),
    values=st.tuples(TITLE, st.lists(YT_ID, max_size=3), st.lists(ARXIV_ID, max_size=3)),
    max_size=6,
)


@given(notes=NOTES)
def test_collect_finds_exactly_the_ids_written(notes: dict, tmp_path_factory: pytest.TempPathFactory) -> None:
    """Every id written into a note is indexed once per note, and notes without ids are skipped."""
    root = tmp_path_factory.mktemp("idx")
    _make_tree(root, notes)
    rows = {r["path"]: r for r in bsi.collect(str(root))}
    for rel, (_title, yts, axs) in notes.items():
        if yts or axs:
            assert rows[rel]["yt"] == sorted(set(yts))
            assert rows[rel]["arxiv"] == sorted(set(axs))
        else:
            assert rel not in rows


@given(video=YT_ID, name=st.sampled_from(sorted(bsi.SKIP_TOP)))
def test_collect_skips_top_level_index_files(video: str, name: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """README, SCHEDULES, CLAUDE and the index itself are never indexed."""
    root = tmp_path_factory.mktemp("idx")
    _make_tree(root, {name: ("t", [video], [])})
    assert bsi.collect(str(root)) == []


@given(video=YT_ID, folder=st.sampled_from(sorted(bsi.SKIP_DIRS)))
def test_collect_skips_non_note_directories(video: str, folder: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """research/, scripts/ and similar folders never enter the index."""
    root = tmp_path_factory.mktemp("idx")
    _make_tree(root, {f"{folder}/x.md": ("t", [video], [])})
    assert bsi.collect(str(root)) == []


@given(video=YT_ID)
def test_collect_ignores_hidden_directories(video: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """Dot directories such as .obsidian are not scanned."""
    root = tmp_path_factory.mktemp("idx")
    _make_tree(root, {".obsidian/x.md": ("t", [video], []), ".git/y.md": ("t", [video], [])})
    assert bsi.collect(str(root)) == []


@given(notes=NOTES)
def test_render_is_deterministic_and_counts_match(notes: dict, tmp_path_factory: pytest.TempPathFactory) -> None:
    """Rendering twice is identical and the header counts equal the table rows."""
    root = tmp_path_factory.mktemp("idx")
    _make_tree(root, notes)
    rows = bsi.collect(str(root))
    first, second = bsi.render(rows), bsi.render(rows)
    assert first == second

    n_yt = sum(len(r["yt"]) for r in rows)
    n_ax = sum(len(r["arxiv"]) for r in rows)
    assert f"**{n_yt} 個 YouTube video id**" in first
    assert f"**{n_ax} 個 arXiv 編號**" in first
    assert f"涵蓋 **{len(rows)} 篇**" in first
    assert len(re.findall(r"^\| `[A-Za-z0-9_-]{11}` \|", first, re.M)) == n_yt
    assert len(re.findall(r"^\| `\d{4}\.\d{4,5}` \|", first, re.M)) == n_ax


@given(notes=NOTES)
def test_render_rows_are_sorted_and_titles_escaped(notes: dict, tmp_path_factory: pytest.TempPathFactory) -> None:
    """YouTube rows sort case-insensitively and no title leaks an unescaped pipe."""
    root = tmp_path_factory.mktemp("idx")
    _make_tree(root, notes)
    text = bsi.render(bsi.collect(str(root)))
    yt_rows = re.findall(r"^\| `([A-Za-z0-9_-]{11})` \| (.*) \| \[", text, re.M)
    ids = [v for v, _ in yt_rows]
    assert ids == sorted(ids, key=str.lower)
    for _vid, title in yt_rows:
        assert not re.search(r"(?<!\\)\|", title)


@given(rows=st.just([]))
def test_render_handles_empty_input(rows: list) -> None:
    """An empty index still renders a valid document with zero counts."""
    text = bsi.render(rows)
    assert "**0 個 YouTube video id**" in text and "**0 個 arXiv 編號**" in text
