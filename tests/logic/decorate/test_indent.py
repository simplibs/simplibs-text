import pytest
from simplibs.text.logic.decorate import indent
from simplibs.text.logic.remove import dedent


def test_indent_default_is_four_spaces() -> None:
    assert indent("a\nb") == "    a\n    b"


@pytest.mark.parametrize(
    "prefix, expected",
    [(2, "  a\n  b"), (1, " a\n b"), ("> ", "> a\n> b"), ("\t", "\ta\n\tb"), ("# ", "# a\n# b")],
)
def test_indent_a_number_means_spaces_and_a_text_is_used_as_it_is(prefix: int | str, expected: str) -> None:
    assert indent("a\nb", prefix) == expected


def test_indent_blank_lines_are_left_as_they_are() -> None:
    assert indent("a\n\n  \nb", 2) == "  a\n\n  \n  b"


@pytest.mark.parametrize("text, expected", [("a", "  a"), ("a\n", "  a\n"), ("a\n\n", "  a\n\n")])
def test_indent_keeps_the_final_newline_status(text: str, expected: str) -> None:
    assert indent(text, 2) == expected


def test_indent_adds_to_an_existing_indentation() -> None:
    assert indent("  a", 2) == "    a"


@pytest.mark.parametrize("prefix", [0, ""])
def test_indent_nothing_to_add_gives_the_very_same_text(prefix: int | str) -> None:
    text = "".join(["a", "\n", "b"])
    assert indent(text, prefix) is text


@pytest.mark.parametrize("text", ["", "\n", "\n\n", "  \n"])
def test_indent_a_text_of_blank_lines_is_unchanged(text: str) -> None:
    assert indent(text, 4) == text


@pytest.mark.parametrize("text", ["a\nb", "  a\nb", "a\n\n  b\n", "a\n\tb", "x\n\n\ny"])
@pytest.mark.parametrize("prefix", [2, 4, "\t", "  "])
def test_indent_is_undone_by_dedent_when_a_line_is_flush_left(text: str, prefix: int | str) -> None:
    # The common margin is exactly what `indent` added
    assert dedent(indent(text, prefix)) == text


def test_indent_dedent_also_removes_the_indentation_the_text_had_when_every_line_has_one() -> None:
    assert dedent(indent("  a\n  b", 2)) == "a\nb"
