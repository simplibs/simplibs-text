from simplibs.validate import validate_call
# Outers
from ...exceptions import SimplibsTextError
# Inners
from ._helpers import extract_words


@validate_call(exception=SimplibsTextError)
def split_words(text: str) -> list[str]:
    """Split a text or an identifier into its words.

    Understands spaces, `snake_case`, `kebab-case`, `camelCase`, `PascalCase`
    and acronyms (`HTMLParser` -> `HTML`, `Parser`).

    Args:
        text: The text.

    Returns:
        The words in their original letter case; no empty words.
    """

    # 1. The walk itself is a helper, shared with the case conversions
    return extract_words(text)


_DESIGN_NOTES = """
# split_words — the Common Ground of All Naming Styles

## Purpose
The public way to take the words out of a text, so a caller with their own style
(Title Case, `CONSTANT_CASE`) can put them together.

## Examples
`"my_var-name"`, `"myVarName"`, `"MyVarName"`, `"my var name"` -> `["my", "var", "name"]`.
`"HTTPServer2Go"` -> `["HTTP", "Server2", "Go"]`. `"don't"` -> `["don", "t"]`.

## A Validated Shell
The walk lives in `extract_words`. The argument is checked here, once; the case
conversions call the helper directly, line by line, without a second check.

## Returns a List
It is the one function of this package that does not return a text. It is still a
fine pipeline step.
"""
