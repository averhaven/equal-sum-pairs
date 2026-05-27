# equal-sum-pairs

Find and print all unique pairs in an unsorted integer array that share their sum with at least one other pair.

## Problem

Given an array `A[]`, print every group of pairs that have the same sum:

```
Input:  [6, 4, 12, 10, 22, 54, 32, 42, 21, 11]

Output:
Pairs : ( 4, 12) ( 6, 10) have sum : 16
Pairs : ( 10, 22) ( 21, 11) have sum : 32
Pairs : ( 12, 21) ( 22, 11) have sum : 33
Pairs : ( 22, 21) ( 32, 11) have sum : 43
Pairs : ( 32, 21) ( 42, 11) have sum : 53
Pairs : ( 12, 42) ( 22, 32) have sum : 54
Pairs : ( 10, 54) ( 22, 42) have sum : 64
```

## Algorithm

All pairs are enumerated once with `itertools.combinations` (O(n²) time and space — unavoidable for exhaustive enumeration). Pairs are deduplicated by canonical `(min, max)` key so arrays with repeated values are handled correctly. Groups are then filtered to those with ≥ 2 pairs and sorted by sum; pairs within each group are sorted by their first element.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Setup

```bash
uv sync
```

## Usage

```bash
# Example 1
uv run python -m equal_sum_pairs 6 4 12 10 22 54 32 42 21 11

# Example 2
uv run python -m equal_sum_pairs 4 23 65 67 24 12 86
```

## Development

Common tasks are available via `make`:

```bash
make install    # uv sync
make test       # pytest with coverage
make typecheck  # mypy (strict)
make lint       # ruff check
make fmt        # ruff format
make check      # lint + typecheck + test (CI equivalent)
make run        # run example 1  (override: make run ARGS="4 23 65 67 24 12 86")
```

Or call the tools directly:

```bash
uv run pytest
uv run mypy src/
uv run ruff check src/ tests/
uv run ruff format src/ tests/
```
