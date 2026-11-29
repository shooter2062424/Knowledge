"""Property tests for scripts/knowledge/autolink_keywords.py."""
from __future__ import annotations

import re
from pathlib import Path

import pytest
from hypothesis import assume, given, strategies as st

import autolink_keywords as al

WORD    = st.from_regex(r"[a-z]{3,8}", fullmatch=True)
KEYWORD = st.from_regex(r"[a-z]{6,10}", fullmatch=True)
CJK_KW  = st.text(alphabet=st.sampled_from(list("甲乙丙丁戊己庚辛壬癸")), min_size=3, max_size=5)


@given(KEYWORD, WORD, WORD)
def test_keyword_regex_matches_whole_ascii_words_only(keyword: str, left: str, right: str) -> None:
    """An ASCII keyword matches on its own but never inside a longer word."""
    pattern = al.keyword_regex(keyword)
    assert pattern.search(f"x {keyword} y")
    assert pattern.search(f"x {keyword.upper()} y")  # ASCII keywords are case-insensitive
    assert not pattern.search(f"{left}{keyword}")
    assert not pattern.search(f"{keyword}{right}")


@given(CJK_KW, st.text(alphabet=st.sampled_from(list("abc 中文")), max_size=10))
def test_keyword_regex_matches_cjk_as_substring(keyword: str, pad: str) -> None:
    """CJK keywords match anywhere, with no word-boundary requirement."""
    assert al.keyword_regex(keyword).search(pad + keyword + pad)


@given(st.text(alphabet=st.sampled_from(list("a.*+?()[]{}|^$-")), min_size=1, max_size=8))
def test_keyword_regex_escapes_metacharacters(keyword: str) -> None:
    """Regex metacharacters in a keyword are matched literally."""
    assert al.keyword_regex(keyword).search(f" {keyword} ")


LINE_KINDS = st.sampled_from(["prose", "code", "heading", "table", "source_heading", "link"])


def _build_doc(kinds: list[str], keyword: str) -> tuple[str, dict[int, str]]:
    """Build a markdown note with the keyword once per line, in varying contexts.

    Args:
        kinds: One line kind per output line.
        keyword: Word embedded in every line.

    Returns:
        ``(text, {line_index: kind})``. Code-block bodies are tagged ``code``.
    """
    lines: list[str] = []
    tags: dict[int, str] = {}
    skip = False
    for kind in kinds:
        if kind == "code":
            lines += ["```", f"{keyword} in code", "```"]
            tags[len(lines) - 2] = "code"
        elif kind == "heading":
            lines.append(f"## about {keyword}")
            tags[len(lines) - 1] = "heading"
        elif kind == "table":
            lines.append(f"| {keyword} | x |")
            tags[len(lines) - 1] = "table"
        elif kind == "source_heading":
            lines += ["## 來源", f"- {keyword} reference"]
            tags[len(lines) - 1] = "source"
            skip = True
        elif kind == "link":
            lines.append(f"see [{keyword}](http://x.y/{keyword}) and `{keyword}`")
            tags[len(lines) - 1] = "link"
        else:
            if skip:
                lines.append("## back to body")
                skip = False
            lines.append(f"plain {keyword} text")
            tags[len(lines) - 1] = "prose"
    return "\n".join(lines), tags


@given(st.lists(LINE_KINDS, min_size=1, max_size=8), KEYWORD)
def test_linkable_spans_are_ordered_in_bounds_and_avoid_protected_lines(kinds: list[str], keyword: str) -> None:
    """Spans are sorted, disjoint, inside the text, and never cover protected lines."""
    text, tags = _build_doc(kinds, keyword)
    spans = al.linkable_spans(text)
    assert all(0 <= a < b <= len(text) for a, b in spans)
    assert all(spans[i][1] <= spans[i + 1][0] for i in range(len(spans) - 1))

    offset = 0
    for idx, line in enumerate(text.split("\n")):
        start, end = offset, offset + len(line)
        offset = end + 1
        if tags.get(idx) in {"code", "heading", "table", "source"}:
            assert not any(a < end and b > start for a, b in spans), (idx, line)


@given(st.lists(LINE_KINDS, min_size=1, max_size=8), KEYWORD, st.from_regex(r"[a-z]{4,9}", fullmatch=True))
def test_link_note_strips_back_to_original_text(kinds: list[str], keyword: str, target: str) -> None:
    """Removing the inserted wikilinks gives the original text, with at most one link per target."""
    assume(target != "self")
    text, _ = _build_doc(kinds, keyword)
    out, inserted = al.link_note("self", text, {keyword: target})
    restored = re.sub(r"\[\[" + re.escape(target) + r"\|([^\]]*)\]\]", r"\1", out)
    assert restored == text
    assert len(inserted) <= 1
    assert out.count(f"[[{target}|") == len(inserted)


@given(st.lists(LINE_KINDS, min_size=1, max_size=8), KEYWORD)
def test_link_note_is_idempotent(kinds: list[str], keyword: str) -> None:
    """Running the linker on its own output changes nothing."""
    text, _ = _build_doc(kinds, keyword)
    once, _ = al.link_note("self", text, {keyword: "target"})
    twice, again = al.link_note("self", once, {keyword: "target"})
    assert twice == once and again == []


@given(st.lists(LINE_KINDS, min_size=1, max_size=8), KEYWORD)
def test_link_note_never_links_to_itself(kinds: list[str], keyword: str) -> None:
    """A note is never linked to its own slug."""
    text, _ = _build_doc(kinds, keyword)
    out, inserted = al.link_note("self", text, {keyword: "self"})
    assert out == text and inserted == []


@given(st.lists(LINE_KINDS, min_size=1, max_size=8), KEYWORD)
def test_link_note_leaves_protected_lines_untouched(kinds: list[str], keyword: str) -> None:
    """Code, headings, tables and source sections keep their exact text."""
    text, tags = _build_doc(kinds, keyword)
    out, _ = al.link_note("self", text, {keyword: "target"})
    before, after = text.split("\n"), out.split("\n")
    assert len(before) == len(after)
    for idx, kind in tags.items():
        if kind in {"code", "heading", "table", "source", "link"}:
            assert before[idx] == after[idx], (kind, before[idx])


@given(
    kw=KEYWORD,
    other=st.from_regex(r"[a-z]{4,9}", fullmatch=True),
    extra=st.lists(KEYWORD, max_size=3, unique=True),
)
def test_build_keywords_only_returns_valid_keywords(
    kw: str, other: str, extra: list[str], tmp_path_factory: pytest.TempPathFactory
) -> None:
    """Surviving keywords are long enough, non-generic, in the owner's heading, and unique."""
    assume(kw not in extra and other != "owner")
    root = tmp_path_factory.mktemp("notes")
    owner = root / "owner.md"
    owner.write_text(f"# {kw}\n\nbody {kw}\n", encoding="utf-8")
    bystander = root / f"{other}.md"
    bystander.write_text("# unrelated\n\nnothing here\n", encoding="utf-8")
    notes = {"owner": owner, other: bystander}

    final, report = al.build_keywords({"owner": [kw, "ai", "xy", *extra], "ghost": [kw]}, notes, max_docs=5)

    assert final.get(kw if not kw.isascii() else kw.lower()) == "owner"
    for keyword, slug in final.items():
        assert slug in notes
        assert keyword.lower() not in al.GENERIC
        assert len(keyword) >= 3
    assert "xy" not in final and "ai" not in final
    assert any(line.startswith("short: xy") for line in report)
    assert any(line.startswith("generic: ai") for line in report)


@given(keyword=KEYWORD)
def test_build_keywords_drops_ambiguous_and_too_common(keyword: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """A keyword claimed by two notes, or found in too many others, is dropped."""
    root = tmp_path_factory.mktemp("notes")
    paths: dict[str, Path] = {}
    for name in ("one", "two", "three"):
        paths[name] = root / f"{name}.md"
        paths[name].write_text(f"# {keyword}\n\n{keyword}\n", encoding="utf-8")

    final, _ = al.build_keywords({"one": [keyword], "two": [keyword]}, paths, max_docs=5)
    assert keyword not in final  # ambiguous: two owners

    final, report = al.build_keywords({"one": [keyword]}, paths, max_docs=1)
    assert keyword not in final  # appears in 2 other notes, limit 1
    assert any(line.startswith("too-common") for line in report)
