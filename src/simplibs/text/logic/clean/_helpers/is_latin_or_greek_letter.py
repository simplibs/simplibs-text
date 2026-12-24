import unicodedata


def is_latin_or_greek_letter(character: str) -> bool:
    """Check whether a character is a letter of the Latin or the Greek script.

    Args:
        character: One character without its marks.

    Returns:
        True for a letter whose Unicode name says Latin or Greek.
    """

    # 1. A sign such as `=` is not a letter, whatever its name says
    if not unicodedata.category(character).startswith("L"):
        return False

    # 2. The script is a part of the character's Unicode name
    name = unicodedata.name(character, "")
    return "LATIN" in name or "GREEK" in name


_DESIGN_NOTES = """
# is_latin_or_greek_letter — Where an Accent Is Only an Accent

## Purpose
Decides which letters `remove_diacritics` may strip.

## Why the Script Matters
In Latin and Greek text the marks are accents. Elsewhere the same code points make
a different letter (Cyrillic `й` is `и` + a breve) or a different sign (`≠` is `=`
+ a stroke), and removing them would change the meaning.
"""
