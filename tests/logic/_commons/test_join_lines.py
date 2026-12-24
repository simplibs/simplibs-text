import pytest
from simplibs.text.logic._commons import join_lines


@pytest.mark.parametrize(
    "lines, has_end, expected",
    [
        (["a"], False, "a"),
        (["a"], True, "a\n"),
        (["a", "b"], False, "a\nb"),
        (["a", "b"], True, "a\nb\n"),
        (["a", "", "b"], False, "a\n\nb"),
    ],
)
def test_join_lines_joins_with_newlines_and_closes_on_request(lines: list, has_end: bool, expected: str) -> None:
    assert join_lines(lines, has_end) == expected


@pytest.mark.parametrize("has_end", [True, False])
def test_join_lines_no_lines_give_an_empty_text(has_end: bool) -> None:
    assert join_lines([], has_end) == ""


@pytest.mark.parametrize(
    "lines, has_end, expected",
    [
        ([""], False, ""),
        ([""], True, "\n"),
        (["", ""], False, "\n"),
        (["", ""], True, "\n\n"),
    ],
)
def test_join_lines_empty_lines_are_lines(lines: list, has_end: bool, expected: str) -> None:
    assert join_lines(lines, has_end) == expected


def test_join_lines_does_not_look_inside_the_lines() -> None:
    assert join_lines(["a\nb", "c"], True) == "a\nb\nc\n"
