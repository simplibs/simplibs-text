import re
import pytest
from simplibs.exception import ParamError
from simplibs.regex import Literal, RegexPattern
from simplibs.text.logic.remove import remove_lines_matching


def test_remove_lines_matching_removes_the_whole_line() -> None:
    assert remove_lines_matching("a\nx TODO y\nb\n", "TODO") == "a\nb\n"


@pytest.mark.parametrize(
    "text, expected",
    [("a\nTODO", "a"), ("a\nTODO\n", "a\n"), ("TODO\na", "a"), ("TODO\n", ""), ("TODO", "")],
)
def test_remove_lines_matching_keeps_the_final_newline_when_the_last_line_stays(text: str, expected: str) -> None:
    assert remove_lines_matching(text, "TODO") == expected


def test_remove_lines_matching_a_str_is_a_literal() -> None:
    assert remove_lines_matching("a.b\naxb\n", "a.b") == "axb\n"


def test_remove_lines_matching_a_compiled_pattern_works_line_by_line() -> None:
    assert remove_lines_matching("# a\nb # c\n#d\n", re.compile("^#")) == "b # c\n"


def test_remove_lines_matching_a_regex_tree_and_a_regex_pattern() -> None:
    assert remove_lines_matching("a\nb\n", Literal("a")) == "b\n"
    assert remove_lines_matching("a\nb\n", RegexPattern(Literal("b"))) == "a\n"


def test_remove_lines_matching_flags_apply_to_a_str() -> None:
    assert remove_lines_matching("a\nTodo\n", "todo", flags=re.IGNORECASE) == "a\n"


def test_remove_lines_matching_flags_with_a_compiled_pattern_are_refused() -> None:
    with pytest.raises(ParamError) as caught:
        remove_lines_matching("a", re.compile("a"), flags=re.IGNORECASE)
    assert caught.value.error_name == "TEXT_PATTERN_FLAGS_CONFLICT_ERROR"


def test_remove_lines_matching_a_match_cannot_span_lines() -> None:
    text = "a\nb\n"
    assert remove_lines_matching(text, re.compile("a\nb")) is text


def test_remove_lines_matching_an_empty_line_can_match() -> None:
    assert remove_lines_matching("a\n\nb\n", re.compile("^$")) == "a\nb\n"


def test_remove_lines_matching_nothing_matched_gives_the_very_same_text() -> None:
    text = "".join(["a", "\n", "b"])
    assert remove_lines_matching(text, "x") is text


def test_remove_lines_matching_every_line_removed_gives_an_empty_text() -> None:
    assert remove_lines_matching("a\na\n", "a") == ""


def test_remove_lines_matching_empty_text() -> None:
    assert remove_lines_matching("", "a") == ""
