import re
import pytest
from simplibs.exception import ParamError
from simplibs.regex import Literal, RegexPattern
from simplibs.text.logic.keep import keep_between


# ----------------------------------------------------------------------
# The basic use
# ----------------------------------------------------------------------

def test_keep_between_keeps_the_markers_by_default() -> None:
    assert keep_between("[a] x [b] y", "[", "]") == "[a]\n[b]"


def test_keep_between_can_leave_the_markers_out() -> None:
    assert keep_between("[a] x [b] y", "[", "]", include_markers=False) == "a\nb"


def test_keep_between_a_start_without_an_end_is_ignored() -> None:
    assert keep_between("[a] x [b", "[", "]") == "[a]"
    assert keep_between("[a", "[", "]") == ""


def test_keep_between_an_end_before_the_start_is_not_a_part() -> None:
    assert keep_between("] a [", "[", "]") == ""


@pytest.mark.parametrize("text", ["", "abc", "no markers here"])
def test_keep_between_no_markers_give_an_empty_text(text: str) -> None:
    assert keep_between(text, "[", "]") == ""


@pytest.mark.parametrize("separator, expected", [("\n", "[a]\n[b]"), ("|", "[a]|[b]"), ("", "[a][b]")])
def test_keep_between_joins_the_parts_with_the_separator(separator: str, expected: str) -> None:
    assert keep_between("[a] x [b]", "[", "]", separator=separator) == expected


def test_keep_between_an_empty_part_is_still_a_part() -> None:
    assert keep_between("[][]", "[", "]", include_markers=False, separator="|") == "|"


# ----------------------------------------------------------------------
# Nesting and equal markers
# ----------------------------------------------------------------------

def test_keep_between_does_not_nest() -> None:
    assert keep_between("[a[b]c]", "[", "]") == "[a[b]"


def test_keep_between_the_same_marker_opens_and_closes() -> None:
    assert keep_between("xAyAz", "A", "A") == "AyA"
    assert keep_between("xAyAz", "A", "A", include_markers=False) == "y"
    assert keep_between("AaAbA", "A", "A") == "AaA"


# ----------------------------------------------------------------------
# The four forms of a marker, and flags
# ----------------------------------------------------------------------

def test_keep_between_markers_may_be_regex_patterns() -> None:
    result = keep_between("a<b>c<d>e", re.compile("<"), re.compile(">"), include_markers=False)
    assert result == "b\nd"


def test_keep_between_markers_may_be_a_regex_tree_and_a_regex_pattern() -> None:
    assert keep_between("a<b>c", Literal("<"), RegexPattern(Literal(">")), include_markers=False) == "b"


def test_keep_between_flags_apply_to_both_markers() -> None:
    assert keep_between("x <A> y", "<a", ">", flags=re.IGNORECASE) == "<A>"


@pytest.mark.parametrize("which", ["start", "end"])
def test_keep_between_flags_with_a_compiled_marker_are_refused(which: str) -> None:
    markers = {"start": "[", "end": "]"}
    markers[which] = re.compile(re.escape(markers[which]), re.IGNORECASE)
    with pytest.raises(ParamError) as caught:
        keep_between("[a]", markers["start"], markers["end"], flags=re.IGNORECASE)
    assert caught.value.error_name == "TEXT_PATTERN_FLAGS_CONFLICT_ERROR"


def test_keep_between_the_end_marker_sees_the_text_before_the_start() -> None:
    # A lookbehind looks at the whole text, not from the search position
    end = re.compile(r"(?<=x)\]")
    assert keep_between("[a] [bx]", "[", end) == "[a] [bx]"


# ----------------------------------------------------------------------
# Markers that can match nothing
# ----------------------------------------------------------------------

def test_keep_between_empty_markers_per_line() -> None:
    result = keep_between("a\nb", re.compile("^", re.MULTILINE), re.compile("$", re.MULTILINE))
    assert result == "a\nb"


def test_keep_between_markers_that_match_nothing_always_finish() -> None:
    assert isinstance(keep_between("abc", re.compile(""), re.compile("")), str)
