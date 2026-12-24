import simplibs.text as text_package
import simplibs.text.actions as actions_package
import simplibs.text.presets as presets_package

ANNOTATIONS = {"LineNumber", "Pattern", "Replacement", "Span", "UnicodeForm"}
RECIPES = {"cleanup_whitespace", "compact"}
FUNCTIONS = {
    "add_line_numbers", "dedent", "indent", "keep_ascii", "keep_between", "keep_line_range",
    "keep_lines_matching", "keep_matches", "map_lines", "normalize_unicode", "remove_diacritics",
    "remove_empty_lines", "remove_lines_matching", "remove_matches", "remove_non_alphanumeric",
    "remove_punctuation", "remove_spans", "remove_symbols", "replace_matches", "replace_punctuation",
    "split_words", "squeeze_blank_lines", "strip_trailing_spaces", "to_camel_case", "to_kebab_case",
    "to_pascal_case", "to_snake_case", "trim_blank_edges", "truncate", "wrap",
}


def _action_name(function_name: str) -> str:
    return "".join(part.capitalize() for part in function_name.split("_"))


def test_every_root_function_is_documented() -> None:
    for name in FUNCTIONS | RECIPES:
        assert getattr(text_package, name).__doc__, name


def test_the_actions_package_has_one_action_for_every_function_except_the_recipes() -> None:
    assert set(actions_package.__all__) == {_action_name(name) for name in FUNCTIONS}
    assert len(actions_package.__all__) == 30


def test_every_action_is_exported_under_its_own_name() -> None:
    for name in actions_package.__all__:
        assert getattr(actions_package, name).__name__ == name


def test_the_presets_package_has_one_chain_for_every_recipe() -> None:
    assert set(presets_package.__all__) == {name.upper() for name in RECIPES}
