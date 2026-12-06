from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


KEYS = dict(zip("23456789", ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")))


def check_case(digits, expected, solver=None, also=None):
    expected = sorted(expected)
    solver = solver or Solution()

    def valid(actual):
        assert isinstance(actual, list), "the answer must be a list"
        assert all(isinstance(word, str) for word in actual), "every combination must be a str"
        assert len(actual) == len(set(actual)), "a string appears more than once"
        missing = sorted(set(expected) - set(actual))
        extra = sorted(set(actual) - set(expected))
        assert not missing, f"missing strings: {missing[:10]}"
        assert not extra, f"strings that should not be there: {extra[:10]}"
        if also:
            also()
        return True

    return check(lambda: solver.letterCombinations(digits), expected,
                 inputs={"digits": digits}, valid=valid, note="any order")


@pytest.mark.parametrize(("digits", "expected"), [
    param("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"], id="example-1"),
    param("2", ["a", "b", "c"], id="example-2"),
])
def test_examples(digits, expected):
    """Examples: "23" gives the 9 two-letter strings and "2" gives "a", "b", "c". Output order does not
    matter, but every string must appear exactly once."""
    check_case(digits, expected)


@pytest.mark.parametrize("digits", [
    param("7", id="four-letter-7"),
    param("9", id="four-letter-9"),
    param("22", id="repeated-digit"),
    param("79", id="two-four-letter-keys"),
    param("97", id="order-matters"),
    param("2345", id="max-length"),
    param("7777", id="max-length-four-letters"),
    param("9999", id="max-length-wxyz"),
    param("2798", id="mixed-key-sizes"),
])
def test_key_lengths_and_maximum_input(digits):
    """Edge cases: the 4-letter keys 7 and 9, repeated digits, and inputs of the maximum length 4,
    compared against the Cartesian product of the key letters."""
    expected = {"".join(chars) for chars in product(*(KEYS[d] for d in digits))}
    check_case(digits, expected)


def test_all_one_and_two_digit_inputs():
    """Brute-force check: every 1- and 2-digit input from 2-9, compared against the Cartesian product of
    the key letters."""
    for length in (1, 2):
        for digits_tuple in product(KEYS, repeat=length):
            digits = "".join(digits_tuple)
            expected = {"".join(chars) for chars in product(*(KEYS[d] for d in digits))}
            check_case(digits, expected)


def test_repeated_calls_do_not_share_results():
    """Edge case: one Solution instance answers "2" and then "9"; the first result must still be
    {"a", "b", "c"} after the second call."""
    solver = Solution()
    first = check_case("2", "abc", solver)

    def first_unchanged():
        assert set(first) == set("abc"), f"the first call's result changed to {first!r} after the second call"

    check_case("9", "wxyz", solver, also=first_unchanged)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
