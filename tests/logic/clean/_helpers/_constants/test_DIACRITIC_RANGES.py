from simplibs.text.logic.clean._helpers._constants import DIACRITIC_RANGES


def test_DIACRITIC_RANGES_are_ordered_and_do_not_overlap() -> None:
    previous_end = -1
    for first, last in DIACRITIC_RANGES:
        assert previous_end < first <= last
        previous_end = last
