.DEFAULT_GOAL := help

.PHONY: help install test lint fmt typecheck check run

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*##' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*##"}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'

install:  ## Install all dependencies (including dev)
	uv sync

test:  ## Run tests with coverage
	uv run pytest

lint:  ## Lint with ruff
	uv run ruff check src/ tests/

fmt:  ## Format with ruff
	uv run ruff format src/ tests/

typecheck:  ## Type-check with mypy (strict)
	uv run mypy src/

check: lint typecheck test  ## Run lint + typecheck + tests (CI equivalent)

run:  ## Run example 1 via CLI (override ARGS to pass your own numbers)
	uv run python -m equal_sum_pairs $(or $(ARGS),6 4 12 10 22 54 32 42 21 11)
