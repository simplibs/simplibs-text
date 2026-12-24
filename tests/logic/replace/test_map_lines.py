from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.text.logic.replace import map_lines


def test_map_lines_applies_the_function_to_every_line() -> None:
    assert map_lines("a\nb\n", str.upper) == "A\nB\n"


@pytest.mark.parametrize("text, expected", [("a\nb", "A\nB"), ("a\nb\n", "A\nB\n"), ("a", "A"), ("a\n", "A\n")])
def test_map_lines_keeps_the_final_newline_status(text: str, expected: str) -> None:
    assert map_lines(text, str.upper) == expected


def test_map_lines_the_function_gets_lines_without_their_newline() -> None:
    seen: list[str] = []

    def remember(line: str) -> str:
        seen.append(line)
        return line

    map_lines("a\n\nb\n", remember)

    assert seen == ["a", "", "b"]


def test_map_lines_a_carriage_return_stays_on_the_line() -> None:
    seen: list[str] = []

    def remember(line: str) -> str:
        seen.append(line)
        return line

    map_lines("a\r\nb\r\n", remember)

    assert seen == ["a\r", "b\r"]


def test_map_lines_the_empty_text_calls_the_function_never() -> None:
    calls: list[str] = []
    assert map_lines("", calls.append) == ""
    assert calls == []


def test_map_lines_a_single_newline_is_one_empty_line() -> None:
    assert map_lines("\n", lambda line: "x") == "x\n"


def test_map_lines_returning_the_empty_text_leaves_an_empty_line() -> None:
    assert map_lines("a\nb\n", lambda line: "" if line == "a" else line) == "\nb\n"


def test_map_lines_a_result_with_a_newline_becomes_more_lines() -> None:
    assert map_lines("a\n", lambda line: line + "\nX") == "a\nX\n"


def test_map_lines_nothing_changed_gives_the_very_same_text() -> None:
    text = "".join(["a", "\n", "b"])
    assert map_lines(text, lambda line: line) is text


@pytest.mark.parametrize("bad_result", [None, 5, ["x"], b"x"])
def test_map_lines_a_function_returning_no_text_is_refused(bad_result: Any) -> None:
    with pytest.raises(ParamError) as caught:
        map_lines("a\nb\n", lambda line: bad_result)
    assert caught.value.error_name == "TEXT_CALLBACK_RESULT_INVALID_ERROR"


def test_map_lines_an_error_in_the_function_is_not_hidden() -> None:
    def boom(line: str) -> str:
        raise KeyError("boom")

    with pytest.raises(KeyError):
        map_lines("a", boom)
