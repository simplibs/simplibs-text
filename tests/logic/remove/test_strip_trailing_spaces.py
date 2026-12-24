import pytest
from simplibs.text.logic.remove import strip_trailing_spaces


@pytest.mark.parametrize(
    "text, expected",
    [
        ("a  \nb\t\n", "a\nb\n"),
        ("a \t \n", "a\n"),
        ("  a  \n", "  a\n"),
        ("a\n   \nb", "a\n\nb"),
        ("a  ", "a"),
        ("   ", ""),
    ],
    ids=["spaces-and-tab", "mixed", "leading-stays", "blank-line-emptied", "no-final-newline", "only-spaces"],
)
def test_strip_trailing_spaces_removes_spaces_and_tabs_at_line_ends(text: str, expected: str) -> None:
    assert strip_trailing_spaces(text) == expected


@pytest.mark.parametrize("character", ["\x0b", "\x0c", "\u00a0", "\u2003", "\u200b"])
def test_strip_trailing_spaces_other_whitespace_is_content(character: str) -> None:
    # `str.rstrip` would remove these too
    text = f"a{character}\n"
    assert strip_trailing_spaces(text) == text


def test_strip_trailing_spaces_stops_at_another_whitespace_character() -> None:
    assert strip_trailing_spaces("a \u00a0 \n") == "a \u00a0\n"


def test_strip_trailing_spaces_a_carriage_return_protects_the_spaces_before_it() -> None:
    # `\r` ends the line here; readers normalize `\r\n` earlier
    text = "a  \r\n"
    assert strip_trailing_spaces(text) == text


@pytest.mark.parametrize("text", ["a\n", "a\nb", "  a\n  b\n", "", "\n\n"])
def test_strip_trailing_spaces_nothing_to_strip_gives_the_very_same_text(text: str) -> None:
    probe = "".join(list(text))
    assert strip_trailing_spaces(probe) is probe


@pytest.mark.parametrize("text", ["a  \nb \t\n", "  \n  ", "x"])
def test_strip_trailing_spaces_is_idempotent(text: str) -> None:
    once = strip_trailing_spaces(text)
    assert strip_trailing_spaces(once) == once
