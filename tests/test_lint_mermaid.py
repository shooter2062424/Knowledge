"""Property tests for scripts/knowledge/lint_mermaid.py."""
from __future__ import annotations

from pathlib import Path

import pytest
from hypothesis import given, strategies as st

import lint_mermaid as lm

# Label text that may contain the special characters but never a quote or bracket.
SPECIAL_TEXT = st.text(
    alphabet=st.sampled_from(list("abcXYZ 中文0123()/:,<>%")),
    min_size=1,
    max_size=20,
)
SAFE_TEXT    = st.text(alphabet=st.sampled_from(list("abcXYZ 中文0123")), min_size=1, max_size=20)


def _write(tmp_path_factory: pytest.TempPathFactory, body: str) -> str:
    """Write a markdown file holding one mermaid block.

    Args:
        tmp_path_factory: Pytest factory for a fresh directory.
        body: Mermaid source lines.

    Returns:
        Path of the markdown file as a string.
    """
    path = tmp_path_factory.mktemp("mm") / "n.md"
    path.write_text(f"# t\n\n```mermaid\n{body}\n```\n", encoding="utf-8")
    return str(path)


@given(label_a=SPECIAL_TEXT, label_b=SPECIAL_TEXT)
def test_quoted_labels_never_flagged(label_a: str, label_b: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """Double-quoted labels pass no matter which special characters they hold."""
    body = f'flowchart TD\n    N1["{label_a}"] --> N2["{label_b}"]'
    assert lm.check_file(_write(tmp_path_factory, body)) == []


@given(label=SAFE_TEXT)
def test_plain_unquoted_labels_pass(label: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """Unquoted labels without special characters are fine."""
    body = f"flowchart TD\n    N1[{label}] --> N2[ok]"
    assert lm.check_file(_write(tmp_path_factory, body)) == []


@given(prefix=SAFE_TEXT, bad=st.sampled_from(list("/:,<>")), suffix=SAFE_TEXT)
def test_unquoted_special_characters_flagged(
    prefix: str, bad: str, suffix: str, tmp_path_factory: pytest.TempPathFactory
) -> None:
    """An unquoted label with one of / : , < > is reported."""
    body = f"flowchart TD\n    N1[{prefix.strip() or 'a'}{bad}{suffix}] --> N2[ok]"
    kinds = [kind for _, kind, _ in lm.check_file(_write(tmp_path_factory, body))]
    assert "UNQUOTED-SPECIAL" in kinds


@given(label=SAFE_TEXT)
def test_br_outside_quotes_flagged_and_inside_allowed(label: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """<br/> is only allowed inside a quoted label."""
    inside  = f'flowchart TD\n    N1["{label}<br/>{label}"] --> N2["ok"]'
    outside = f"flowchart TD\n    N1[{label}<br/>{label}] --> N2[ok]"
    assert lm.check_file(_write(tmp_path_factory, inside)) == []
    kinds = [kind for _, kind, _ in lm.check_file(_write(tmp_path_factory, outside))]
    assert "BR-OUTSIDE-QUOTES" in kinds


@given(body=st.text(alphabet=st.sampled_from(list("abc[]()<>/:,\"\n ")), max_size=80))
def test_check_file_never_raises_and_is_deterministic(body: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """Arbitrary mermaid text never crashes the linter and gives the same answer twice."""
    path = _write(tmp_path_factory, "flowchart TD\n" + body)
    assert lm.check_file(path) == lm.check_file(path)


@given(text=st.text(alphabet="abc/()", min_size=1, max_size=15))
def test_non_flowchart_diagrams_are_skipped(text: str, tmp_path_factory: pytest.TempPathFactory) -> None:
    """Diagram types with their own label syntax are never linted."""
    body = f"sequenceDiagram\n    A->>B: {text}[x/y]"
    assert lm.check_file(_write(tmp_path_factory, body)) == []


def test_missing_file_yields_no_problems(tmp_path: Path) -> None:
    """An unreadable path is treated as clean, not an error."""
    assert lm.check_file(str(tmp_path / "absent.md")) == []


@given(names=st.lists(st.from_regex(r"[a-z]{1,6}", fullmatch=True), min_size=1, max_size=6, unique=True))
def test_iter_md_skips_hidden_and_git_dirs(names: list[str], tmp_path_factory: pytest.TempPathFactory) -> None:
    """Markdown under .git or any dot directory is never visited; others are."""
    root = tmp_path_factory.mktemp("tree")
    for name in names:
        (root / f"{name}.md").write_text("x", encoding="utf-8")
    for hidden in (".git", ".obsidian", ".claude"):
        (root / hidden).mkdir()
        (root / hidden / "h.md").write_text("x", encoding="utf-8")
    found = {Path(p).name for p in lm.iter_md(str(root))}
    assert found == {f"{n}.md" for n in names}
