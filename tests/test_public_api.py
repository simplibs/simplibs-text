import importlib
from pathlib import Path

import pytest

PACKAGE_NAME = "text"  # the part after `simplibs.`, filled in by the generator

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

# The public names, written out by hand and grouped by what they are. Adding or removing one is a decision.
EXPECTED: set[str] = {
    # remove
    "remove_spans",
    "remove_matches",
    "remove_lines_matching",
    "remove_empty_lines",
    "strip_trailing_spaces",
    "squeeze_blank_lines",
    "trim_blank_edges",
    "dedent",
    # keep
    "keep_matches",
    "keep_lines_matching",
    "keep_line_range",
    "keep_between",
    # replace
    "replace_matches",
    "map_lines",
    # decorate
    "add_line_numbers",
    "indent",
    "truncate",
    "wrap",
    # clean
    "normalize_unicode",
    "remove_diacritics",
    "keep_ascii",
    "remove_punctuation",
    "replace_punctuation",
    "remove_symbols",
    "remove_non_alphanumeric",
    # case
    "split_words",
    "to_snake_case",
    "to_kebab_case",
    "to_camel_case",
    "to_pascal_case",
    # recipes
    "cleanup_whitespace",
    "compact",
    # annotations
    "LineNumber",
    "Pattern",
    "Replacement",
    "Span",
    "UnicodeForm",
    # exceptions
    "SimplibsTextError",
}

# The sub-packages of the root: besides the public names the package shows only these.
SUBPACKAGES: set[str] = {"actions", "annotations", "exceptions", "logic", "presets"}

# The functions of the root.
CALLABLES: tuple[str, ...] = (
    "remove_spans",
    "remove_matches",
    "remove_lines_matching",
    "remove_empty_lines",
    "strip_trailing_spaces",
    "squeeze_blank_lines",
    "trim_blank_edges",
    "dedent",
    "keep_matches",
    "keep_lines_matching",
    "keep_line_range",
    "keep_between",
    "replace_matches",
    "map_lines",
    "add_line_numbers",
    "indent",
    "truncate",
    "wrap",
    "normalize_unicode",
    "remove_diacritics",
    "keep_ascii",
    "remove_punctuation",
    "replace_punctuation",
    "remove_symbols",
    "remove_non_alphanumeric",
    "split_words",
    "to_snake_case",
    "to_kebab_case",
    "to_camel_case",
    "to_pascal_case",
    "cleanup_whitespace",
    "compact",
)

# The sub-packages that have an `__all__` of their own.
DOMAINS: dict[str, set[str]] = {
    "actions": {
        "RemoveSpans",
        "RemoveMatches",
        "RemoveLinesMatching",
        "RemoveEmptyLines",
        "StripTrailingSpaces",
        "SqueezeBlankLines",
        "TrimBlankEdges",
        "Dedent",
        "KeepMatches",
        "KeepLinesMatching",
        "KeepLineRange",
        "KeepBetween",
        "ReplaceMatches",
        "MapLines",
        "AddLineNumbers",
        "Indent",
        "Truncate",
        "Wrap",
        "NormalizeUnicode",
        "RemoveDiacritics",
        "KeepAscii",
        "RemovePunctuation",
        "ReplacePunctuation",
        "RemoveSymbols",
        "RemoveNonAlphanumeric",
        "SplitWords",
        "ToSnakeCase",
        "ToKebabCase",
        "ToCamelCase",
        "ToPascalCase",
    },
    "presets": {"CLEANUP_WHITESPACE", "COMPACT"},
}

# The names of the root that are the very objects of a sub-package.
ORIGINS: dict[str, str] = {
    "remove_spans": "logic.remove",
    "remove_matches": "logic.remove",
    "remove_lines_matching": "logic.remove",
    "remove_empty_lines": "logic.remove",
    "strip_trailing_spaces": "logic.remove",
    "squeeze_blank_lines": "logic.remove",
    "trim_blank_edges": "logic.remove",
    "dedent": "logic.remove",
    "keep_matches": "logic.keep",
    "keep_lines_matching": "logic.keep",
    "keep_line_range": "logic.keep",
    "keep_between": "logic.keep",
    "replace_matches": "logic.replace",
    "map_lines": "logic.replace",
    "add_line_numbers": "logic.decorate",
    "indent": "logic.decorate",
    "truncate": "logic.decorate",
    "wrap": "logic.decorate",
    "normalize_unicode": "logic.clean",
    "remove_diacritics": "logic.clean",
    "keep_ascii": "logic.clean",
    "remove_punctuation": "logic.clean",
    "replace_punctuation": "logic.clean",
    "remove_symbols": "logic.clean",
    "remove_non_alphanumeric": "logic.clean",
    "split_words": "logic.case",
    "to_snake_case": "logic.case",
    "to_kebab_case": "logic.case",
    "to_camel_case": "logic.case",
    "to_pascal_case": "logic.case",
    "cleanup_whitespace": "logic.recipes",
    "compact": "logic.recipes",
    "LineNumber": "annotations",
    "Pattern": "annotations",
    "Replacement": "annotations",
    "Span": "annotations",
    "UnicodeForm": "annotations",
    "SimplibsTextError": "exceptions",
}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_the_names_of_a_domain_are_not_in_the_root(domain: str) -> None:
    assert not DOMAINS[domain] & set(package.__all__)
