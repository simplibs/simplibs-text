class SimplibsTextError(Exception):
    """Marks every exception raised by simplibs-text."""


_DESIGN_NOTES = """
# SimplibsTextError — Whose Error Is This

## Purpose
The error cards and the validation errors look alike whichever library raised
them. With this mark one `except SimplibsTextError` catches what comes from
`simplibs-text`, and the caller need not know what the library is built on.

## Who Passes It
* every card: `exception=(SimplibsTextError, ValueError)` (or `TypeError`);
* every `@validate_call`: `exception=SimplibsTextError`;
* every `create_action`: the same, also where the action would take it over from
  the wrapped function.

## Only `Exception`
It inherits from nothing else and holds nothing but its docstring. Each card
names its own built-in, so `except ValueError` keeps working.

## What It Does Not Catch
A missing or extra argument is a plain `TypeError` of Python. An error raised
inside a function of the caller (`map_lines`, `replace_matches`) stays what it
is, and so does an error `simplibs-regex` raises for a `RegexPattern` of the
caller that it compiles late (`lazy=True`).
"""
