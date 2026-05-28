"""Output formatting for equal-sum pair groups."""

from .algorithm import EqualSumGroups


def format_groups(groups: EqualSumGroups) -> str:
    """Render equal-sum groups into the spec output format.

    Each line has the form::

        Pairs : ( a, b) ( c, d) have sum : N

    An empty mapping returns an empty string.

    Parameters
    ----------
    groups:
        Mapping returned by :func:`~equal_sum_pairs.algorithm.find_equal_sum_pairs`.

    Returns
    -------
    A newline-joined string, one line per sum group.
    """
    lines: list[str] = []
    for total, pairs in groups.items():
        pairs_str = " ".join(f"( {a}, {b})" for a, b in pairs)
        lines.append(f"Pairs : {pairs_str} have sum : {total}")
    return "\n".join(lines)
