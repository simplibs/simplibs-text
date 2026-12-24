from .has_category import has_category
from .is_diacritic_mark import is_diacritic_mark
from .is_latin_or_greek_letter import is_latin_or_greek_letter


_DESIGN_NOTES = """
# Clean Internal Helpers Sub-Package

## Purpose
Shared helper functions used internally by the clean functions.

## Internal Components Registry

| Component          | Type     | Description                                                        |
| :----------------- | :------- | :----------------------------------------------------------------- |
| `has_category`     | Function | Checks a character's Unicode general category.                     |
| `is_diacritic_mark`| Function | Checks that a character is a combining diacritical mark.           |
| `is_latin_or_greek_letter` | Function | Checks that a letter is of the Latin or Greek script. |
| `_constants` | Folder | The Unicode blocks of the accents. |
"""
