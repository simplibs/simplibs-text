import os
import textwrap
from simplibs.validate import validate_call
# Outers
from ...exceptions import SimplibsTextError
from .._commons import is_blank, split_lines


@validate_call(exception=SimplibsTextError)
def dedent(text: str) -> str:
    """Remove the indentation that every non-blank line has in common.

    Args:
        text: The text.

    Returns:
        The text moved to the left, with whitespace-only lines made empty; the
        same text if the lines have no indentation in common.
    """

    # 1. The indentation of every line that has something on it
    lines, _ = split_lines(text)
    leads = [line[:len(line) - len(line.lstrip(" \t"))] for line in lines if not is_blank(line)]

    # 2. Nothing in common — the very same text back
    if not os.path.commonprefix(leads):
        return text

    # 3. The standard library does the move
    return textwrap.dedent(text)


_DESIGN_NOTES = """
# dedent — Move a Block to the Left

## Purpose
A function body cut out of a class is indented by four spaces; after this it
starts in the first column.

## Whitespace-Only Lines
`textwrap.dedent` turns them into empty lines and ignores them when looking for
the common indentation. That happens only when something is
moved: with no common indentation the text is returned before `textwrap` sees it.

## Tabs and Spaces
They are different characters: a line with a tab and a line with spaces have
no common indentation, and nothing is removed.
"""
