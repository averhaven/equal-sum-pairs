"""Tests for the equal-sum-pairs algorithm and formatter."""

import pytest

from equal_sum_pairs import equal_sum_pairs, find_equal_sum_pairs, format_groups

# ---------------------------------------------------------------------------
# Spec fixtures
# ---------------------------------------------------------------------------

EXAMPLE_1 = [6, 4, 12, 10, 22, 54, 32, 42, 21, 11]
EXAMPLE_2 = [4, 23, 65, 67, 24, 12, 86]

EXPECTED_OUTPUT_1 = (
    "Pairs : ( 4, 12) ( 6, 10) have sum : 16\n"
    "Pairs : ( 10, 22) ( 21, 11) have sum : 32\n"
    "Pairs : ( 12, 21) ( 22, 11) have sum : 33\n"
    "Pairs : ( 22, 21) ( 32, 11) have sum : 43\n"
    "Pairs : ( 32, 21) ( 42, 11) have sum : 53\n"
    "Pairs : ( 12, 42) ( 22, 32) have sum : 54\n"
    "Pairs : ( 10, 54) ( 22, 42) have sum : 64"
)

EXPECTED_OUTPUT_2 = "Pairs : ( 4, 86) ( 23, 67) have sum : 90"


# ---------------------------------------------------------------------------
# Spec compliance
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        (EXAMPLE_1, EXPECTED_OUTPUT_1),
        (EXAMPLE_2, EXPECTED_OUTPUT_2),
    ],
    ids=["example-1", "example-2"],
)
def test_output_matches_spec(numbers: list[int], expected: str) -> None:
    """Both provided examples must produce exactly the documented output."""
    assert format_groups(find_equal_sum_pairs(numbers)) == expected
    assert equal_sum_pairs(numbers) == expected  # convenience wrapper agrees


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------


def test_empty_array() -> None:
    assert find_equal_sum_pairs([]) == {}


def test_single_element() -> None:
    assert find_equal_sum_pairs([42]) == {}


def test_two_elements_only_one_pair() -> None:
    # One pair cannot equal itself, so no output.
    assert find_equal_sum_pairs([1, 2]) == {}


def test_format_groups_empty() -> None:
    assert format_groups({}) == ""


# ---------------------------------------------------------------------------
# Ordering invariants
# ---------------------------------------------------------------------------


def test_groups_sorted_by_sum() -> None:
    groups = find_equal_sum_pairs(EXAMPLE_1)
    sums = list(groups.keys())
    assert sums == sorted(sums)


def test_pairs_within_group_sorted_by_first_element() -> None:
    groups = find_equal_sum_pairs(EXAMPLE_1)
    for total, pairs in groups.items():
        first_elements = [p[0] for p in pairs]
        assert first_elements == sorted(first_elements), (
            f"Pairs for sum {total} are not sorted by first element: {pairs}"
        )


def test_all_groups_have_at_least_two_pairs() -> None:
    groups = find_equal_sum_pairs(EXAMPLE_1)
    assert all(len(pairs) >= 2 for pairs in groups.values())


# ---------------------------------------------------------------------------
# Duplicate-value deduplication
# ---------------------------------------------------------------------------


def test_duplicate_values_no_double_counting() -> None:
    # [1, 1, 2, 3]: combinations yield (1,1), (1,2), (1,3), (1,2), (1,3), (2,3).
    # After dedup: (1,1) sum=2, (1,2) sum=3, (1,3) sum=4, (2,3) sum=5 — all unique sums.
    # No sum group has ≥ 2 pairs, so result is empty.
    assert find_equal_sum_pairs([1, 1, 2, 3]) == {}


def test_duplicate_values_correct_grouping() -> None:
    # [1, 3, 1, 3]: deduped pairs are (1,3) sum=4, (1,1) sum=2, (3,3) sum=6.
    # No group has ≥ 2 pairs.
    assert find_equal_sum_pairs([1, 3, 1, 3]) == {}


def test_duplicate_values_with_valid_group() -> None:
    # [2, 2, 3, 5]: deduped pairs: (2,2)=4, (2,3)=5, (2,5)=7, (3,5)=8.
    # No pair group — all unique sums.
    # Try [1, 2, 3, 4, 1]: deduped pairs from unique values behave like [1,2,3,4].
    # (1,4)=5, (2,3)=5 → both sum to 5, so one group.
    result = find_equal_sum_pairs([1, 2, 3, 4, 1])
    assert 5 in result
    assert len(result[5]) == 2  # (1,4) and (2,3)
    # Ensure (1,4) appears only once despite two '1's in the input.
    assert result[5].count((1, 4)) == 1
