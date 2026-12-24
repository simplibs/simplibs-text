from typing import Any
import pytest
from simplibs.actions import create_action
import simplibs.text.actions as actions


# A log record would carry the processed text. The refusal of an argument is never logged, so calling an action
# with a wrong value proves nothing: the test looks for the logging layer around `act` itself.
def _is_logged(action_class: type) -> bool:
    """Walk the wrappers of `act` and look for the one of `log_this`."""
    layer: Any = vars(action_class)["act"]
    while layer is not None:
        if getattr(layer, "_is_log_this_wrapper", False):
            return True
        layer = getattr(layer, "__wrapped__", None)
    return False


def _echo(text: str) -> str:
    return text


def test_the_search_finds_the_logging_layer_where_there_is_one() -> None:
    # Without this, a renamed marker would make the test below pass for ever
    logged = create_action(_echo, main_param="text", class_name="Logged", use_logging=True)
    assert _is_logged(logged)


@pytest.mark.parametrize("name", sorted(actions.__all__))
def test_no_action_of_the_library_logs(name: str) -> None:
    assert not _is_logged(getattr(actions, name))
