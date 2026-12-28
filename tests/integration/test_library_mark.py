# The mark is worth a test of behaviour: what is really raised can be caught as `SimplibsTextError`.
# The refused arguments of the functions are in `test_argument_validation.py`.
import asyncio
import re
from typing import Any

import pytest
from simplibs.exception import ParamError, ValidationError

import simplibs.text.actions as actions
from simplibs.text import (
    SimplibsTextError, add_line_numbers, keep_line_range, map_lines, remove_matches, remove_spans,
    replace_matches, truncate,
)

# The options an action needs to be built.
REQUIRED: dict[str, dict[str, Any]] = {
    "RemoveSpans": {"spans": [(0, 1)]},
    "RemoveMatches": {"pattern": "a"},
    "RemoveLinesMatching": {"pattern": "a"},
    "KeepMatches": {"pattern": "a"},
    "KeepLinesMatching": {"pattern": "a"},
    "KeepBetween": {"start": "[", "end": "]"},
    "ReplaceMatches": {"pattern": "a", "replacement": "b"},
    "MapLines": {"func": str.upper},
}

# One call per card, with the built-in the card also is.
CARDS = {
    "pattern cannot be compiled": (lambda: remove_matches("a", "a", flags=re.LOCALE), ValueError),
    "flags with a compiled pattern": (lambda: remove_matches("a", re.compile("a"), flags=re.I), ValueError),
    "span outside the text": (lambda: remove_spans("a", [(0, 9)]), ValueError),
    "range runs backwards": (lambda: keep_line_range("a", 2, 1), ValueError),
    "no limit": (lambda: truncate("a"), ValueError),
    "template cannot be filled": (lambda: add_line_numbers("a", template="{nope}"), ValueError),
    "map_lines result": (lambda: map_lines("a", lambda line: None), TypeError),
    "replace_matches result": (lambda: replace_matches("a", "a", lambda match: None), TypeError),
}


@pytest.mark.parametrize("name", sorted(actions.__all__))
def test_refused_data_of_an_action_carries_the_mark(name: str) -> None:
    action = getattr(actions, name)(**REQUIRED.get(name, {}))

    with pytest.raises(SimplibsTextError) as caught:
        action(5)

    assert isinstance(caught.value, ValidationError)


@pytest.mark.parametrize("name", sorted(actions.__all__))
def test_refused_data_of_an_awaited_action_carries_the_mark(name: str) -> None:
    action = getattr(actions, name)(**REQUIRED.get(name, {}))

    with pytest.raises(SimplibsTextError):
        asyncio.run(action.acall(5))


def test_a_refused_option_of_an_action_carries_the_mark() -> None:
    with pytest.raises(SimplibsTextError):
        actions.Wrap(width=0)


def test_refused_data_inside_a_pipeline_carries_the_mark() -> None:
    pipeline = actions.Dedent() >> actions.TrimBlankEdges()

    with pytest.raises(SimplibsTextError):
        pipeline(5)


@pytest.mark.parametrize("name", sorted(CARDS))
def test_every_card_carries_the_mark(name: str) -> None:
    call, builtin = CARDS[name]

    with pytest.raises(SimplibsTextError) as caught:
        call()

    assert isinstance(caught.value, ParamError)
    assert isinstance(caught.value, builtin)


def test_an_error_of_the_callers_function_stays_what_it_is() -> None:
    def fail(line: str) -> str:
        raise KeyError(line)

    with pytest.raises(KeyError) as caught:
        map_lines("a", fail)

    assert not isinstance(caught.value, SimplibsTextError)


def test_a_missing_option_is_a_plain_type_error_of_python() -> None:
    with pytest.raises(TypeError) as caught:
        actions.RemoveMatches()("a")

    assert not isinstance(caught.value, SimplibsTextError)
