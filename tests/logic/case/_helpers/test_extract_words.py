import pytest
from simplibs.text.logic.case._helpers import extract_words


@pytest.mark.parametrize(
    "text, expected",
    [
        ("my_var-name", ["my", "var", "name"]),
        ("HTTPServer2Go", ["HTTP", "Server2", "Go"]),
        ("getUserIDs", ["get", "User", "IDs"]),
        ("a\nb", ["a", "b"]),
        ("", []),
        ("--- !", []),
    ],
)
def test_extract_words_collects_the_words(text: str, expected: list) -> None:
    assert extract_words(text) == expected
