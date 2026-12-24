from typing import Any
import re
import re
import pytest
from simplibs.regex import DIGIT, NAMED_GROUP, Literal, RegexPattern
from simplibs.text.annotations._helpers import is_pattern


@pytest.mark.parametrize("value", ["a", " ", "  ", "a.b", "(", "\\d+", "\n", "příliš"])
def test_is_pattern_accepts_a_non_empty_text(value: str) -> None:
    assert is_pattern(value) is True


def test_is_pattern_rejects_the_empty_text() -> None:
    assert is_pattern("") is False


@pytest.mark.parametrize("source", ["a", "", "a|b", "[0-9]+"])
def test_is_pattern_accepts_a_compiled_pattern(source: str) -> None:
    assert is_pattern(re.compile(source)) is True


def test_is_pattern_accepts_a_regex_tree() -> None:
    assert is_pattern(Literal("a") + DIGIT) is True


def test_is_pattern_accepts_a_regex_pattern() -> None:
    assert is_pattern(RegexPattern(Literal("a"))) is True


def test_is_pattern_accepts_a_lazy_regex_pattern_without_compiling_it() -> None:
    # The predicate asks only what the value is, so a tree that cannot compile does not raise here
    broken = NAMED_GROUP(DIGIT, "a") + NAMED_GROUP(DIGIT, "a")
    assert is_pattern(RegexPattern(broken, lazy=True)) is True


@pytest.mark.parametrize(
    "value",
    [None, 1, 1.5, True, b"a", ["a"], ("a",), {"a"}, {"a": 1}, object(), str],
)
def test_is_pattern_rejects_other_types_without_raising(value: Any) -> None:
    assert is_pattern(value) is False


def test_is_pattern_refuses_a_bytes_pattern() -> None:
    assert is_pattern(re.compile(b"a")) is False
