"""Tests for the __main__ CLI entry point."""

import pytest

from equal_sum_pairs.__main__ import main

EXPECTED_EXAMPLE_1 = (
    "Pairs : ( 4, 12) ( 6, 10) have sum : 16\n"
    "Pairs : ( 10, 22) ( 21, 11) have sum : 32\n"
    "Pairs : ( 12, 21) ( 22, 11) have sum : 33\n"
    "Pairs : ( 22, 21) ( 32, 11) have sum : 43\n"
    "Pairs : ( 32, 21) ( 42, 11) have sum : 53\n"
    "Pairs : ( 12, 42) ( 22, 32) have sum : 54\n"
    "Pairs : ( 10, 54) ( 22, 42) have sum : 64"
)


def test_cli_example_1(capsys) -> None:
    rc = main(["6", "4", "12", "10", "22", "54", "32", "42", "21", "11"])
    assert rc == 0
    assert capsys.readouterr().out.rstrip("\n") == EXPECTED_EXAMPLE_1


def test_cli_example_2(capsys) -> None:
    rc = main(["4", "23", "65", "67", "24", "12", "86"])
    assert rc == 0
    expected = "Pairs : ( 4, 86) ( 23, 67) have sum : 90"
    assert capsys.readouterr().out.rstrip("\n") == expected


def test_cli_no_args_exits_with_error(capsys) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main([])
    assert exc_info.value.code == 2
    assert "usage" in capsys.readouterr().err.lower()


def test_cli_non_integer_arg_exits_with_error(capsys) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["1", "two", "3"])
    assert exc_info.value.code == 2
    assert "invalid int value" in capsys.readouterr().err


def test_cli_no_matching_pairs_no_output(capsys) -> None:
    rc = main(["1", "2"])
    assert rc == 0
    assert capsys.readouterr().out == ""
