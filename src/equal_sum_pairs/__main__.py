"""CLI entry point.

Usage
-----
    python -m equal_sum_pairs <num1> <num2> ...
    uv run python -m equal_sum_pairs 6 4 12 10 22 54 32 42 21 11
"""

import argparse
import sys

from .algorithm import find_equal_sum_pairs
from .formatter import format_groups


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="equal_sum_pairs",
        description="Print all unique pairs in an array that share their sum.",
        epilog="Example: %(prog)s 6 4 12 10 22 54 32 42 21 11",
    )
    parser.add_argument(
        "numbers",
        nargs="+",
        type=int,
        metavar="N",
        help="integers to search for equal-sum pairs",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Parse *argv* (defaults to ``sys.argv[1:]``), run the algorithm, print output.

    Returns an exit code: 0 on success, non-zero on error.
    """
    parser = build_parser()
    args = parser.parse_args(argv)

    result = format_groups(find_equal_sum_pairs(args.numbers))
    if result:
        print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
