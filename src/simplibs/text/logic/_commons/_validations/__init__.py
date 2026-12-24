from .raise_pattern_compile_error import raise_pattern_compile_error
from .raise_pattern_flags_conflict_error import raise_pattern_flags_conflict_error


_DESIGN_NOTES = """
# Text Pattern Validations Sub-Package

## Purpose
The error cards raised while a pattern is compiled.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `raise_pattern_compile_error` | Function | Raises `ParamError` when a pattern cannot be compiled. |
| `raise_pattern_flags_conflict_error` | Function | Raises `ParamError` when flags come with a compiled pattern. |
"""
