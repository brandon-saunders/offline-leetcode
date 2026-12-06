from itertools import product
from math import comb

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def is_balanced(text):
    balance = 0
    for char in text:
        balance += 1 if char == '(' else -1
        if balance < 0:
            return False
    return balance == 0


@pytest.mark.parametrize(('n', 'expected'), [
    param(3, {'((()))', '(()())', '(())()', '()(())', '()()()'}, id="example-1"),
    param(1, {'()'}, id="example-2"),
])
def test_official_examples(n, expected):
    """Examples: n = 3 gives the five strings ((())), (()()), (())(), ()(()), ()()() and n = 1 gives ().
    Order does not matter, but there must be no duplicates.

    - Add '(' while opened < n and ')' while closed < opened. Allowing ')' when closed == opened creates invalid strings.
    - Save the string only when its length is 2 * n.
    - If you build with a shared list, append ''.join(path) and pop after each recursive call, or results will be empty or repeated.
    """
    actual = Solution().generateParenthesis(n)
    assert len(actual) == len(expected)
    assert set(actual) == expected


@pytest.mark.parametrize('n', range(1, 9))
def test_all_supported_sizes(n):
    """Brute-force check: for each n from 1 to 8, the result must be a list of distinct balanced strings of
    length 2n, with the Catalan number C(n) of them (1430 at n = 8). For n <= 5 it must equal the set of
    all balanced strings found by trying every string of '(' and ')'.

    - A count below C(n) means valid branches are pruned. Check the opened < n and closed < opened conditions.
    - Duplicates come from inserting '()' into smaller results; build left to right by backtracking instead.
    - Return a list of str, not a set or a list of character lists.
    """
    actual = Solution().generateParenthesis(n)
    assert isinstance(actual, list)
    assert all(isinstance(text, str) for text in actual)
    assert len(actual) == len(set(actual)) == comb(2 * n, n) // (n + 1)
    for text in actual:
        assert len(text) == 2 * n
        assert set(text) <= {'(', ')'}
        assert is_balanced(text)
    if n <= 5:
        expected = {''.join(chars) for chars in product('()', repeat=2 * n)
                    if is_balanced(chars)}
        assert set(actual) == expected


def test_repeated_calls_do_not_leak_state():
    """Edge case: one Solution object called with n = 2 and then n = 1; the second call must return
    exactly ['()'].

    - Do not keep the result list on self or as a default argument; create a new list in each call.
    - Results left over from the n = 2 call show up here as extra strings.
    """
    solver = Solution()
    assert set(solver.generateParenthesis(2)) == {'(())', '()()'}
    assert solver.generateParenthesis(1) == ['()']


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
