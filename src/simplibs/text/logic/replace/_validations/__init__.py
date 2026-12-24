from .raise_invalid_callback_result_error import raise_invalid_callback_result_error


_DESIGN_NOTES = """
# Replace Validations Sub-Package

## Purpose
The error card shared by `map_lines` and `replace_matches`.

## Internal Components Registry

| Component | Type | Description |
| :-------- | :--- | :---------- |
| `raise_invalid_callback_result_error` | Function | Raises `ParamError` when a caller's function returns something but a `str`. |
"""
