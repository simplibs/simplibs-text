from .compile_pattern import compile_pattern
from .is_blank import is_blank
from .is_mark import is_mark
from .join_lines import join_lines
from .split_lines import split_lines


_DESIGN_NOTES = """
# Text Commons Sub-Package

## Purpose
Internal bricks shared by several domains of the text logic.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `compile_pattern` | Function | Turns a literal, a `re.Pattern`, a `Regex` tree or a `RegexPattern` into `re.Pattern`. |
| `is_blank` | Function | Checks that a line holds only whitespace. |
| `is_mark` | Function | Tells a combining mark (accent, vowel sign) from other characters. |
| `join_lines` | Function | Joins lines back into a text (inverse of `split_lines`). |
| `split_lines` | Function | Splits a text into lines and remembers its final newline. |
| `_validations` | Folder | The error cards of `compile_pattern`. |
"""
