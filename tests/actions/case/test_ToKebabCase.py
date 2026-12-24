from typing import Any
from simplibs.actions.testing import assert_action
from simplibs.exception import ValidationError
from simplibs.text.actions import ToKebabCase
from simplibs.text.logic.case import to_kebab_case

SAMPLES = ['myVarName', 'my var', '']


def test_to_kebab_case_contract(subtests: Any) -> None:
    assert_action(
        subtests,
        ToKebabCase(),
        valid_values=SAMPLES,
        expected_outputs=['my-var-name', 'my-var', ''],
        invalid_values=[5, None, b"x"],
        expected_exception_type=ValidationError,
        expected_input_type=str,
        expected_output_type=str,
        verbose=False,
    )


def test_to_kebab_case_gives_what_the_function_gives() -> None:
    action = ToKebabCase()

    for text in SAMPLES:
        assert action(text) == to_kebab_case(text)
