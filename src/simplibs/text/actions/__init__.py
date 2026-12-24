from .remove import (
    RemoveSpans,
    RemoveMatches,
    RemoveLinesMatching,
    RemoveEmptyLines,
    StripTrailingSpaces,
    SqueezeBlankLines,
    TrimBlankEdges,
    Dedent,
)
from .keep import (
    KeepMatches,
    KeepLinesMatching,
    KeepLineRange,
    KeepBetween,
)
from .replace import (
    ReplaceMatches,
    MapLines,
)
from .decorate import (
    AddLineNumbers,
    Indent,
    Truncate,
    Wrap,
)
from .clean import (
    NormalizeUnicode,
    RemoveDiacritics,
    KeepAscii,
    RemovePunctuation,
    ReplacePunctuation,
    RemoveSymbols,
    RemoveNonAlphanumeric,
)
from .case import (
    SplitWords,
    ToSnakeCase,
    ToKebabCase,
    ToCamelCase,
    ToPascalCase,
)


__all__ = [
    # remove — take something away
    "RemoveSpans",
    "RemoveMatches",
    "RemoveLinesMatching",
    "RemoveEmptyLines",
    "StripTrailingSpaces",
    "SqueezeBlankLines",
    "TrimBlankEdges",
    "Dedent",
    # keep — keep only a chosen part
    "KeepMatches",
    "KeepLinesMatching",
    "KeepLineRange",
    "KeepBetween",
    # replace — change parts of the text
    "ReplaceMatches",
    "MapLines",
    # decorate — add to or reshape the text
    "AddLineNumbers",
    "Indent",
    "Truncate",
    "Wrap",
    # clean — characters of the text
    "NormalizeUnicode",
    "RemoveDiacritics",
    "KeepAscii",
    "RemovePunctuation",
    "ReplacePunctuation",
    "RemoveSymbols",
    "RemoveNonAlphanumeric",
    # case — naming styles
    "SplitWords",
    "ToSnakeCase",
    "ToKebabCase",
    "ToCamelCase",
    "ToPascalCase",
]


_DESIGN_NOTES = """
# Text Actions Sub-Package

## Purpose
The functions of the library as `Action`s: constructed once with their options,
then called with the text and chainable with `>>`, `&` and `|`.

```python
pipeline = (
    RemoveMatches(pattern="# TODO")
    >> KeepLineRange(start=10, end=60)
    >> AddLineNumbers(start=10)
    >> Truncate(max_lines=40)
)
```

## One Direction Only
Every action takes the TEXT as its main input; the pattern, the limit or the
prefix is configuration. `file` offers a second direction for writers because it
has two things to carry (a path and a content). Here there is one thing to carry,
so a mirrored variant (`RemoveMatchesFrom(text=...)(pattern)`) would have no use.

## What Is Not Here
* **`cleanup_whitespace`, `compact`:** the ready-made chains are `CLEANUP_WHITESPACE`
  and `COMPACT` in `simplibs.text.presets`.
* **Helpers** such as `split_lines` or `compile_pattern`: internal, not steps.

## `SplitWords` Returns a List
The only action whose result is not a text. It ends a text pipeline; whatever
follows must accept a `list[str]`.

## Async
All are synchronous actions; in an async pipeline they run through the usual
`acall` path of `simplibs-actions`.

## Domain Folder: `__all__`
This package defines `__all__` (the public actions), like `rules/` in the sibling
libraries; the sub-packages below export by plain imports.

## Internal Components Registry

| Sub-package | Kind    | Actions                                                                   |
| :---------- | :------ | :------------------------------------------------------------------------ |
| `remove` | Actions | `RemoveSpans`, `RemoveMatches`, `RemoveLinesMatching`, `RemoveEmptyLines`, `StripTrailingSpaces`, `SqueezeBlankLines`, `TrimBlankEdges`, `Dedent` |
| `keep` | Actions | `KeepMatches`, `KeepLinesMatching`, `KeepLineRange`, `KeepBetween` |
| `replace` | Actions | `ReplaceMatches`, `MapLines` |
| `decorate` | Actions | `AddLineNumbers`, `Indent`, `Truncate`, `Wrap` |
| `clean` | Actions | `NormalizeUnicode`, `RemoveDiacritics`, `KeepAscii`, `RemovePunctuation`, `ReplacePunctuation`, `RemoveSymbols`, `RemoveNonAlphanumeric` |
| `case` | Actions | `SplitWords`, `ToSnakeCase`, `ToKebabCase`, `ToCamelCase`, `ToPascalCase` |

## Logging
Every action is created with `use_logging=False`. A log record would carry the
processed text, which may be private; logging is the application's decision.
"""
