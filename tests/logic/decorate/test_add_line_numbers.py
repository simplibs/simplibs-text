import pytest
from simplibs.exception import ParamError
from simplibs.text.logic.decorate import add_line_numbers


def test_add_line_numbers_numbers_every_line_from_one() -> None:
    assert add_line_numbers("a\nb\nc\n") == "1: a\n2: b\n3: c\n"


@pytest.mark.parametrize("text, expected", [("a", "1: a"), ("a\n", "1: a\n"), ("a\nb", "1: a\n2: b")])
def test_add_line_numbers_keeps_the_final_newline_status(text: str, expected: str) -> None:
    assert add_line_numbers(text) == expected


def test_add_line_numbers_blank_lines_are_numbered_too() -> None:
    assert add_line_numbers("a\n\nb") == "1: a\n2: \n3: b"


def test_add_line_numbers_an_empty_text_stays_empty() -> None:
    assert add_line_numbers("") == ""


def test_add_line_numbers_a_single_newline_is_one_empty_line() -> None:
    assert add_line_numbers("\n") == "1: \n"


def test_add_line_numbers_the_numbers_are_right_aligned_to_the_last_one() -> None:
    result = add_line_numbers("\n".join(["x"] * 10)).split("\n")
    assert result[0] == " 1: x"
    assert result[8] == " 9: x"
    assert result[9] == "10: x"


def test_add_line_numbers_start_sets_the_first_number() -> None:
    assert add_line_numbers("a\nb", start=9) == " 9: a\n10: b"
    assert add_line_numbers("a\nb", start=0) == "0: a\n1: b"


def test_add_line_numbers_an_explicit_width_is_used() -> None:
    assert add_line_numbers("a", width=4) == "   1: a"


def test_add_line_numbers_a_width_that_is_too_small_does_not_cut_the_number() -> None:
    assert add_line_numbers("\n".join(["x"] * 10), width=1).split("\n")[9] == "10: x"


@pytest.mark.parametrize(
    "template, expected",
    [
        ("{number}| {line}", "1| a\n2| b"),
        ("{line} #{number}", "a #1\nb #2"),
        ("{number:0{width}d} {line}", "1 a\n2 b"),
        ("{line}", "a\nb"),
        ("{{{number}}} {line}", "{1} a\n{2} b"),
    ],
    ids=["after-bar", "after-line", "zero-padded", "no-number", "literal-braces"],
)
def test_add_line_numbers_a_custom_template(template: str, expected: str) -> None:
    assert add_line_numbers("a\nb", template=template) == expected


def test_add_line_numbers_braces_in_the_text_are_just_text() -> None:
    assert add_line_numbers("{x} {0}\n") == "1: {x} {0}\n"


@pytest.mark.parametrize("template", ["{foo}", "{0}", "{number.x}", "{", "{number:z}"])
def test_add_line_numbers_a_template_that_cannot_be_filled_in_is_refused(template: str) -> None:
    with pytest.raises(ParamError) as caught:
        add_line_numbers("a\nb", template=template)
    assert caught.value.error_name == "TEXT_TEMPLATE_INVALID_ERROR"


@pytest.mark.parametrize("text", ["", "a"])
def test_add_line_numbers_a_bad_template_is_refused_even_for_a_short_or_empty_text(text: str) -> None:
    # The template is tried before the text is looked at
    with pytest.raises(ParamError) as caught:
        add_line_numbers(text, template="{foo}")
    assert caught.value.error_name == "TEXT_TEMPLATE_INVALID_ERROR"


def test_add_line_numbers_reports_a_text_index_in_the_template() -> None:
    # `{line[x]}` is a `TypeError` inside `format`
    with pytest.raises(ParamError) as caught:
        add_line_numbers("a", template="{line[x]}")
    assert caught.value.error_name == "TEXT_TEMPLATE_INVALID_ERROR"
