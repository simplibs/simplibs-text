# Outers
from ..._commons import is_mark
# Inners
from .starts_new_word import starts_new_word


def extract_words(text: str) -> list[str]:
    """Walk through a text and collect its words.

    Args:
        text: The text, already checked to be a str.

    Returns:
        The words in their original letter case; no empty words.
    """

    # 1. Walk through the characters; anything that is not a letter or a digit separates words
    words: list[str] = []
    current: list[str] = []
    for index, char in enumerate(text):

        # 1.1 A combining mark belongs to the letter before it; with no word open, it is dropped
        if is_mark(char):
            if current:
                current.append(char)
            continue

        if not char.isalnum():
            if current:
                words.append("".join(current))
                current = []
            continue

        # 1.2 Inside a run a capital may start a new word (fooBar, HTMLParser)
        if current and starts_new_word(text, index):
            words.append("".join(current))
            current = []
        current.append(char)

    # 2. The last word
    if current:
        words.append("".join(current))

    return words


_DESIGN_NOTES = """
# extract_words — One Walk Through the Characters

## Purpose
The logic of `split_words`, without the check of the argument. `split_words`
and `convert_lines` both use it.

## Any Script
`isalnum`, `isupper` and `islower` are Unicode-aware, so `"příliš žlutý"` and
`"PříšerněŽlutý"` split as expected. A script without letter case (Chinese) forms
one word per run.

## Combining Marks
A mark is part of the word it follows, so `"हिंदी"` is one word, and a text with
accents written as separate characters (`e` + `´`, as file names from some
systems are) gives the same words as the same text with composed letters.
"""
