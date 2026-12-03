from itertools import product
from math import comb

import pytest

from problem import Solution


def is_balanced(text):
    balance = 0
    for char in text:
        balance += 1 if char == '(' else -1
        if balance < 0:
            return False
    return balance == 0


@pytest.mark.parametrize(('n', 'expected'), [
    (3, {'((()))', '(()())', '(())()', '()(())', '()()()'}),
    (1, {'()'}),
])
def test_official_examples(n, expected):
    actual = Solution().generateParenthesis(n)
    assert len(actual) == len(expected)
    assert set(actual) == expected


@pytest.mark.parametrize('n', range(1, 9))
def test_all_supported_sizes(n):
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
    solver = Solution()
    assert set(solver.generateParenthesis(2)) == {'(())', '()()'}
    assert solver.generateParenthesis(1) == ['()']


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
