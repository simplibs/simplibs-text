import unicodedata
from simplibs.validate import validate_call
# Outers
from ...exceptions import SimplibsTextError
from .._commons import is_mark
# Inners
from ._helpers import is_diacritic_mark, is_latin_or_greek_letter


@validate_call(exception=SimplibsTextError)
def remove_diacritics(text: str) -> str:
    """Remove accents and other diacritical marks from Latin and Greek letters (`č` -> `c`, `é` -> `e`).

    Args:
        text: The text.

    Returns:
        The text without diacritics; the same text if there were none. Letters of
        other scripts (`й`, `ё`) and signs (`≠`) stay as they are.
    """

    # 1. Plain ASCII has no accents
    if text.isascii():
        return text

    # 2. Go character by character; `strippable` says that the last base character was a Latin or Greek letter
    pieces: list[str] = []
    strippable = False
    for char in text:

        # 2.1 A mark that stands alone (decomposed form) goes only with such a letter
        if is_diacritic_mark(char):
            if not strippable:
                pieces.append(char)
            continue

        # 2.2 Other marks belong to the same base character and change nothing
        if is_mark(char):
            pieces.append(char)
            continue

        # 2.3 A base character, possibly written together with its accent
        decomposed = unicodedata.normalize("NFD", char)
        strippable = is_latin_or_greek_letter(decomposed[0])
        if strippable and any(is_diacritic_mark(part) for part in decomposed):
            char = unicodedata.normalize(
                "NFC", "".join(part for part in decomposed if not is_diacritic_mark(part))
            )
        pieces.append(char)

    # 3. Nothing removed — the very same text back
    result = "".join(pieces)
    return text if result == text else result


_DESIGN_NOTES = """
# remove_diacritics — `Příliš žluťoučký` -> `Prilis zlutoucky`

## Purpose
Search keys, slugs, file names, comparisons that should not depend on accents.

## Letters Without a Decomposition
`ł`, `ø`, `đ`, `ß` and `æ` are not "a letter plus an accent" in Unicode, so they
stay as they are. Turning them into `l`, `o`, `d`, `ss`, `ae` is transliteration,
a different and language-dependent job.

## Only Latin and Greek
A mark is removed only when it sits on a Latin or Greek letter. `й`, `ё` and `≠`
have the same kind of mark in Unicode, but it makes them another letter or sign.
A mark with no letter before it stays.

## Other Scripts
Only the dedicated combining-accent blocks are removed (see `is_diacritic_mark`),
so the vowel signs of Devanagari or Thai are not damaged.

## Only Accented Letters Are Touched
Each character is looked at on its own. A character that has no diacritic in its
decomposition is left exactly as it is, even when Unicode would write it in
another form (the Devanagari `क़` is `क` + a nukta, which is not an accent and
is not recomposed by NFC). Normalizing the whole text first would change such
characters and break the promise "the same text if there were none".

## Both Forms of the Input
`é` written as one character and `e` + a combining accent both give `e`.
"""
