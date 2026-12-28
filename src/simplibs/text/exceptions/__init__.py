from .SimplibsTextError import SimplibsTextError


_DESIGN_NOTES = """
# exceptions — the Mark of simplibs-text

## Purpose
The one exception class the library defines. It is the lowest layer: every other
folder may import it, and it imports nothing.

## Internal Components Registry

| Component           | Type  | Description                                  |
| :------------------ | :---- | :------------------------------------------- |
| `SimplibsTextError` | Class | Marks every exception raised by the library. |
"""
