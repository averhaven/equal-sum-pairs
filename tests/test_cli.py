"""End-to-end tests for the equal_sum_pairs CLI."""

import subprocess
import sys

EXAMPLE_1 = ["6", "4", "12", "10", "22", "54", "32", "42", "21", "11"]
EXAMPLE_2 = ["4", "23", "65", "67", "24", "12", "86"]

EXPECTED_EXAMPLE_1 = (
    "Pairs : ( 4, 12) ( 6, 10) have sum : 16\n"
    "Pairs : ( 10, 22) ( 21, 11) have sum : 32\n"
    "Pairs : ( 12, 21) ( 22, 11) have sum : 33\n"
    "Pairs : ( 22, 21) ( 32, 11) have sum : 43\n"
    "Pairs : ( 32, 21) ( 42, 11) have sum : 53\n"
    "Pairs : ( 12, 42) ( 22, 32) have sum : 54\n"
    "Pairs : ( 10, 54) ( 22, 42) have sum : 64"
)


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "equal_sum_pairs", *args],
        capture_output=True,
        text=True,
    )


def test_cli_example_1() -> None:
    result = run(*EXAMPLE_1)
    assert result.returncode == 0
    assert result.stdout.rstrip("\n") == EXPECTED_EXAMPLE_1


def test_cli_example_2() -> None:
    result = run(*EXAMPLE_2)
    assert result.returncode == 0
    assert result.stdout.rstrip("\n") == "Pairs : ( 4, 86) ( 23, 67) have sum : 90"


def test_cli_no_args_exits_with_error() -> None:
    result = run()
    assert result.returncode == 2
    assert "usage" in result.stderr.lower()


def test_cli_non_integer_arg_exits_with_error() -> None:
    result = run("1", "two", "3")
    assert result.returncode == 2
    assert "invalid int value" in result.stderr


def test_cli_no_matching_pairs_no_output() -> None:
    result = run("1", "2")
    assert result.returncode == 0
    assert result.stdout == ""
