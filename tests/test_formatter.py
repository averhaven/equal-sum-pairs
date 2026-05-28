"""Tests for the format_groups formatter."""

from equal_sum_pairs import format_groups


def test_format_groups_empty() -> None:
    assert format_groups({}) == ""


def test_format_groups_single_group() -> None:
    groups = {16: [(4, 12), (6, 10)]}
    assert format_groups(groups) == "Pairs : ( 4, 12) ( 6, 10) have sum : 16"


def test_format_groups_multiple_groups() -> None:
    groups = {
        16: [(4, 12), (6, 10)],
        32: [(10, 22), (21, 11)],
    }
    expected = (
        "Pairs : ( 4, 12) ( 6, 10) have sum : 16\n"
        "Pairs : ( 10, 22) ( 21, 11) have sum : 32"
    )
    assert format_groups(groups) == expected
