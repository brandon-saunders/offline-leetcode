from itertools import product
from math import comb

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def is_balanced(text):
    balance = 0
    for char in text:
        balance += 1 if char == '(' else -1
        if balance < 0:
            return False
    return balance == 0


def all_balanced(n):
    return sorted(''.join(chars) for chars in product('()', repeat=2 * n) if is_balanced(chars))


@pytest.mark.parametrize(('n', 'expected'), [
    param(3, {'((()))', '(()())', '(())()', '()(())', '()()()'}, id="example-1"),
    param(1, {'()'}, id="example-2"),
])
def test_official_examples(n, expected):
    """Examples: n = 3 gives the five strings ((())), (()()), (())(), ()(()), ()()() and n = 1 gives ().
    Order does not matter, but there must be no duplicates."""

    def valid(actual):
        assert len(actual) == len(expected), f"expected {len(expected)} strings, got {len(actual)}"
        assert set(actual) == expected, "the set of strings does not match"
        return True

    check(lambda: Solution().generateParenthesis(n), sorted(expected),
          inputs={"n": n}, valid=valid, note="any order, no duplicates")


@pytest.mark.parametrize('n', range(1, 9))
def test_all_supported_sizes(n):
    """Brute-force check: for each n from 1 to 8, the result must be a list of distinct balanced strings of
    length 2n, with the Catalan number C(n) of them (1430 at n = 8). For n <= 5 it must equal the set of
    all balanced strings found by trying every string of '(' and ')'."""
    expected = all_balanced(n)

    def valid(actual):
        assert isinstance(actual, list), "the result must be a list"
        assert all(isinstance(text, str) for text in actual), "every item must be a str"
        assert len(actual) == len(set(actual)), "the result contains duplicates"
        catalan = comb(2 * n, n) // (n + 1)
        assert len(actual) == catalan, f"expected {catalan} strings, got {len(actual)}"
        for text in actual:
            assert len(text) == 2 * n, f"{text!r} does not have length {2 * n}"
            assert set(text) <= {'(', ')'}, f"{text!r} contains characters other than '(' and ')'"
            assert is_balanced(text), f"{text!r} is not balanced"
        if n <= 5:
            assert set(actual) == set(expected), "the set of strings does not match"
        return True

    check(lambda: Solution().generateParenthesis(n), expected,
          inputs={"n": n}, valid=valid, note="any order, no duplicates")


def test_repeated_calls_do_not_leak_state():
    """Edge case: one Solution object called with n = 2 and then n = 1; the second call must return
    exactly ['()']."""
    solver = Solution()
    check(lambda: solver.generateParenthesis(2), ['(())', '()()'], inputs={"n": 2},
          valid=lambda actual: set(actual) == {'(())', '()()'}, note="any order")
    check(lambda: solver.generateParenthesis(1), ['()'], inputs={"n": 1})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
