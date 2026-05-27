"""Core algorithm for finding and formatting pairs with equal sums.

Complexity
----------
- Time:  O(n²) — exhaustive pair enumeration is unavoidable.
- Space: O(n²) — each of the O(n²) pairs is stored.

Assumptions
-----------
The algorithm handles arrays with duplicate *values* by deduplicating pairs
on their canonical (min, max) key, so every logical pair is counted at most
once regardless of how many times those values appear in the input.
"""

from collections import defaultdict
from itertools import combinations

type Pair = tuple[int, int]
type EqualSumGroups = dict[int, list[Pair]]


def find_equal_sum_pairs(numbers: list[int]) -> EqualSumGroups:
    """Return all sums shared by two or more distinct pairs.

    Parameters
    ----------
    numbers:
        Input array of integers. May contain duplicate values; value-level
        pair deduplication is applied automatically.

    Returns
    -------
    An ordered mapping of ``sum → [pairs]`` where:

    * Only sums with **at least two** distinct pairs are included.
    * Groups are ordered by sum (ascending).
    * Within each group, pairs are ordered by their first element (ascending).
    * Within each pair, elements appear in original-array order (lower-index
      element first), which is guaranteed by :func:`itertools.combinations`.

    Examples
    --------
    >>> find_equal_sum_pairs([6, 4, 12, 10, 22, 54, 32, 42, 21, 11])
    {16: [(4, 12), (6, 10)], 32: [(10, 22), (21, 11)], ...}
    """
    sum_to_pairs: dict[int, list[Pair]] = defaultdict(list)
    seen: set[tuple[int, int]] = set()

    for a, b in combinations(numbers, 2):
        canonical: tuple[int, int] = (min(a, b), max(a, b))
        if canonical in seen:
            continue
        seen.add(canonical)
        sum_to_pairs[a + b].append((a, b))

    return {
        total: sorted(pairs, key=lambda p: p[0])
        for total, pairs in sorted(sum_to_pairs.items())
        if len(pairs) >= 2
    }


def format_groups(groups: EqualSumGroups) -> str:
    """Render equal-sum groups into the spec output format.

    Each line has the form::

        Pairs : ( a, b) ( c, d) have sum : N

    An empty mapping returns an empty string.

    Parameters
    ----------
    groups:
        Mapping returned by :func:`find_equal_sum_pairs`.

    Returns
    -------
    A newline-joined string, one line per sum group.
    """
    lines: list[str] = []
    for total, pairs in groups.items():
        pairs_str = " ".join(f"( {a}, {b})" for a, b in pairs)
        lines.append(f"Pairs : {pairs_str} have sum : {total}")
    return "\n".join(lines)


def equal_sum_pairs(numbers: list[int]) -> str:
    """Find all unique pairs with equal sums and return the formatted result.

    Convenience wrapper around :func:`find_equal_sum_pairs` and
    :func:`format_groups`.

    Parameters
    ----------
    numbers:
        Input array of integers.

    Returns
    -------
    A newline-joined string, one line per sum group, or an empty string if
    no two pairs share a sum.
    """
    return format_groups(find_equal_sum_pairs(numbers))
