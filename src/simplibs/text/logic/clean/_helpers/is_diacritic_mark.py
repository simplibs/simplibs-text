# Inners
from ._constants import DIACRITIC_RANGES


def is_diacritic_mark(character: str) -> bool:
    """Check whether a character is a combining diacritical mark (an accent, a caron, ...).

    Args:
        character: One character.

    Returns:
        True for the marks in the Combining Diacritical Marks blocks.
    """

    # 1. A mark is recognized by the block it sits in
    code = ord(character)
    return any(low <= code <= high for low, high in DIACRITIC_RANGES)


_DESIGN_NOTES = """
# is_diacritic_mark — Only the Accents

## Why Not "Every Combining Mark"
Unicode category `Mn` also holds the vowel signs of Devanagari, Thai, Arabic
points and more. They are not accents on Latin letters: they carry the vowels
of their scripts. Removing them would destroy those texts. Only the dedicated
Combining Diacritical Marks blocks are taken.
"""
