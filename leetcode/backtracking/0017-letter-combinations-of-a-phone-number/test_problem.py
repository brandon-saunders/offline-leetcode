from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


KEYS = dict(zip("23456789", ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")))


def check(digits, expected):
    actual = Solution().letterCombinations(digits)
    assert isinstance(actual, list)
    assert all(isinstance(word, str) for word in actual)
    assert len(actual) == len(set(actual)), "Repeated output strings"
    assert set(actual) == set(expected), repr(digits)


@pytest.mark.parametrize(("digits", "expected"), [
    param("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"], id="example-1"),
    param("2", ["a", "b", "c"], id="example-2"),
])
def test_examples(digits, expected):
    """Examples: "23" gives the 9 two-letter strings and "2" gives "a", "b", "c". Output order does not
    matter, but every string must appear exactly once.

    - Append a finished string only when its length equals len(digits). Appending partial strings adds "a", "b", "c" to the "23" output.
    - Build each string from a copy or by joining the path. Appending a shared list that you later pop leaves empty results.
    - Return a list of str, not a list of lists of characters.
    """
    check(digits, expected)


@pytest.mark.parametrize("digits", [
    param("7", id="four-letter-7", marks=hint("7 maps to 'pqrs', one of the two keys with 4 letters.")),
    param("9", id="four-letter-9", marks=hint("9 maps to 'wxyz', one of the two keys with 4 letters.")),
    param("22", id="repeated-digit", marks=hint("A repeated digit gives 3 * 3 = 9 strings, including 'aa'.")),
    param("79", id="two-four-letter-keys", marks=hint("Two 4-letter keys give 16 strings.")),
    param("97", id="order-matters", marks=hint("Digit order sets letter order: '97' gives 'wp', not 'pw'.")),
    param("2345", id="max-length", marks=hint("Four digits, the maximum length, give 3^4 = 81 strings.")),
    param("7777", id="max-length-four-letters", marks=hint("Four 4-letter keys give 4^4 = 256 strings, the largest output.")),
    param("9999", id="max-length-wxyz", marks=hint("Four 9s give 256 strings over 'wxyz'.")),
    param("2798", id="mixed-key-sizes", marks=hint("Mixing 3- and 4-letter keys gives 3 * 4 * 4 * 3 = 144 strings.")),
])
def test_key_lengths_and_maximum_input(digits):
    """Edge cases: the 4-letter keys 7 and 9, repeated digits, and inputs of the maximum length 4,
    compared against the Cartesian product of the key letters.

    - Check the key map: 7 is 'pqrs' and 9 is 'wxyz'. Giving every key 3 letters drops 's' and 'z'.
    - Loop over every letter of the key for each digit. A fixed range(3) gives 7 and 9 only 3 branches.
    """
    expected = {"".join(chars) for chars in product(*(KEYS[d] for d in digits))}
    check(digits, expected)


def test_all_one_and_two_digit_inputs():
    """Brute-force check: every 1- and 2-digit input from 2-9, compared against the Cartesian product of
    the key letters. The Message line shows the digits that broke.

    - A failure on a single digit usually means a wrong entry in the key map.
    - Two-digit failures with the right count but wrong strings mean the letters are combined in the wrong order.
    """
    for length in (1, 2):
        for digits_tuple in product(KEYS, repeat=length):
            digits = "".join(digits_tuple)
            expected = {"".join(chars) for chars in product(*(KEYS[d] for d in digits))}
            check(digits, expected)


def test_repeated_calls_do_not_share_results():
    """Edge case: one Solution instance answers "2" and then "9"; the first result must still be
    {"a", "b", "c"} after the second call.

    - Keep the result list local to the method call. A class-level or instance-level list collects strings from both calls.
    - Do not return a list that a later call mutates.
    """
    solver = Solution()
    first = solver.letterCombinations("2")
    second = solver.letterCombinations("9")
    assert set(first) == set("abc")
    assert set(second) == set("wxyz")


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
