from typing import Any, get_args, get_origin
import pytest
from simplibs.rules import IsTyping
from simplibs.text.annotations import Span


@pytest.mark.parametrize("value", [(0, 0), (0, 5), (3, 3), (10, 20)])
def test_span_accepts_a_pair_of_integers(value: tuple) -> None:
    assert IsTyping(Span).is_valid(value)


@pytest.mark.parametrize("value", [(-1, 5), (5, 2), (0, 10**9)])
def test_span_does_not_judge_whether_it_fits_a_text(value: tuple) -> None:
    # The type checks the shape only; `remove_spans` decides whether it fits
    assert IsTyping(Span).is_valid(value)


@pytest.mark.parametrize("value", [(1,), (1, 2, 3), (), ("a", 2), (1, "b"), (1.5, 2), 5, "ab", None])
def test_span_rejects_everything_else(value: Any) -> None:
    assert not IsTyping(Span).is_valid(value)


def test_span_is_a_plain_pair_of_integers() -> None:
    assert get_origin(Span) is tuple
    assert get_args(Span) == (int, int)
