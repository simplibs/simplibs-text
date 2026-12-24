import pytest
from simplibs.text.logic.clean._helpers import is_latin_or_greek_letter


@pytest.mark.parametrize("character", ["a", "Z", "\u0142", "\u03b1", "\u03a9"])
def test_is_latin_or_greek_letter_true(character: str) -> None:
    assert is_latin_or_greek_letter(character) is True


@pytest.mark.parametrize("character", ["=", "1", " ", "\u0438", "\u05d0", "\u0301"])
def test_is_latin_or_greek_letter_false(character: str) -> None:
    assert is_latin_or_greek_letter(character) is False
