from itertools import product

import pytest

from problem import Solution


KEYS = dict(zip("23456789", ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")))


def check(digits, expected):
    actual = Solution().letterCombinations(digits)
    assert isinstance(actual, list)
    assert all(isinstance(word, str) for word in actual)
    assert len(actual) == len(set(actual)), "Repeated output strings"
    assert set(actual) == set(expected)


@pytest.mark.parametrize(("digits", "expected"), [
    ("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
    ("2", ["a", "b", "c"]),
])
def test_examples(digits, expected):
    check(digits, expected)


@pytest.mark.parametrize("digits", ["7", "9", "22", "79", "97", "2345", "7777", "9999", "2798"])
def test_key_lengths_and_maximum_input(digits):
    expected = {"".join(chars) for chars in product(*(KEYS[d] for d in digits))}
    check(digits, expected)


def test_all_one_and_two_digit_inputs():
    for length in (1, 2):
        for digits_tuple in product(KEYS, repeat=length):
            digits = "".join(digits_tuple)
            expected = {"".join(chars) for chars in product(*(KEYS[d] for d in digits))}
            check(digits, expected)


def test_repeated_calls_do_not_share_results():
    solver = Solution()
    first = solver.letterCombinations("2")
    second = solver.letterCombinations("9")
    assert set(first) == set("abc")
    assert set(second) == set("wxyz")


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
