from typing import Final


DIACRITIC_RANGES: Final = (
    (0x0300, 0x036F),  # Combining Diacritical Marks
    (0x1AB0, 0x1AFF),  # Combining Diacritical Marks Extended
    (0x1DC0, 0x1DFF),  # Combining Diacritical Marks Supplement
    (0x20D0, 0x20FF),  # Combining Diacritical Marks for Symbols
    (0xFE20, 0xFE2F),  # Combining Half Marks
)
"""Code point ranges `(first, last)` of the Unicode blocks that hold combining diacritical marks."""


_DESIGN_NOTES = """
# DIACRITIC_RANGES — Where the Accents Live

## Purpose
Read by `is_diacritic_mark`. Why blocks and not the category `Mn` is explained there.
"""
