from .convert_lines import convert_lines
from .extract_words import extract_words
from .starts_new_word import starts_new_word


_DESIGN_NOTES = """
# Case Internal Helpers Sub-Package

## Purpose
Helpers of `split_words` and of the four case conversions.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `convert_lines` | Function | Rewrites each line as one identifier built from its words. |
| `extract_words` | Function | Walks through a text and collects its words. |
| `starts_new_word` | Function | Decides whether a word begins inside a run of letters and digits. |

## Layering
`starts_new_word` <- `extract_words` <- `convert_lines`. Nothing here imports the
functions above the folder.
"""
