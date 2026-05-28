# CLAUDE.md

## Project

Python coding challenge: find all unique pairs in an unsorted integer array that share their sum with at least one other pair.

## Layout

```
src/equal_sum_pairs/
    __init__.py      # public API: find_equal_sum_pairs, format_groups
    algorithm.py     # core logic
    formatter.py     # output formatting
    __main__.py      # CLI (argparse)
tests/
    test_algorithm.py
    test_cli.py      # subprocess-based end-to-end tests
```

## Commands

```bash
make check      # lint + typecheck + tests (run this before committing)
make test       # pytest with coverage
make typecheck  # mypy --strict
make lint       # ruff check
make fmt        # ruff format
make run        # CLI with example 1
```

## Key conventions

- Python 3.12+; use `type` aliases (`type Pair = tuple[int, int]`), not `TypeAlias`
- mypy strict — all functions need full annotations; no `Any`
- ruff line length 88; `ANN` rules apply to `src/`, not `tests/`
- Tests import from the installed package, not `src.` directly
