import pytest
from simplibs.text.logic.remove import dedent


@pytest.mark.parametrize(
    "text, expected",
    [
        ("    a\n    b", "a\nb"),
        ("    a\n      b", "a\n  b"),
        ("  a\n  b\n", "a\nb\n"),
        ("\ta\n\tb", "a\nb"),
        ("  a\n\n  b", "a\n\nb"),
    ],
    ids=["same", "deeper-line", "final-newline", "tabs", "blank-line-ignored"],
)
def test_dedent_removes_the_common_indentation(text: str, expected: str) -> None:
    assert dedent(text) == expected


def test_dedent_whitespace_only_lines_become_empty() -> None:
    assert dedent("  a\n   \n  b") == "a\n\nb"


def test_dedent_a_tab_and_spaces_have_no_common_indentation() -> None:
    assert dedent("\ta\n    b") == "\ta\n    b"


@pytest.mark.parametrize("text", ["", "a", "a\nb\n", "\n"])
def test_dedent_a_flush_left_text_is_unchanged(text: str) -> None:
    assert dedent(text) == text


@pytest.mark.parametrize("text", ["a\n   \n", "a\n  b\n \t \n", "   ", "\ta\n  b\n  \n"])
def test_dedent_with_nothing_in_common_returns_the_same_text(text: str) -> None:
    assert dedent(text) is text
