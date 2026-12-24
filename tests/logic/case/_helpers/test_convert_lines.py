import pytest
from simplibs.text.logic.case._helpers import convert_lines


def _bars(words: list[str]) -> str:
    return "|".join(words)


def test_convert_lines_rewrites_every_line_from_its_words() -> None:
    assert convert_lines("my var\nother_name\n", _bars) == "my|var\nother|name\n"


def test_convert_lines_keeps_the_indentation() -> None:
    assert convert_lines("    my var\n\tother", _bars) == "    my|var\n\tother"


@pytest.mark.parametrize("line", ["", "   ", "---", "!!! ...", "\t"])
def test_convert_lines_a_line_without_words_is_kept_as_it_is(line: str) -> None:
    assert convert_lines(f"a b\n{line}\nc d", _bars) == f"a|b\n{line}\nc|d"


@pytest.mark.parametrize("text, expected", [("a b", "a|b"), ("a b\n", "a|b\n"), ("a b\n\n", "a|b\n\n")])
def test_convert_lines_keeps_the_final_newline_status(text: str, expected: str) -> None:
    assert convert_lines(text, _bars) == expected


def test_convert_lines_the_function_gets_the_words_of_a_line_only_for_lines_with_words() -> None:
    seen: list[list[str]] = []

    def remember(words: list[str]) -> str:
        seen.append(list(words))
        return " ".join(words)

    convert_lines("a-b\n\n!!!\nc", remember)

    assert seen == [["a", "b"], ["c"]]


def test_convert_lines_nothing_changed_gives_the_very_same_text() -> None:
    text = "".join(["a", "|", "b", "\n", "", "c"])
    assert convert_lines(text, _bars) is text


def test_convert_lines_empty_text() -> None:
    assert convert_lines("", _bars) == ""
