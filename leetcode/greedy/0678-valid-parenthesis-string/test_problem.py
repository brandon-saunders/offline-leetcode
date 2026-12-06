from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('s', 'expected'), [
    param('()', True, id="example-1"),
    param('(*)', True, id="example-2"),
    param('(*))', True, id="example-3"),
    param('(', False, id="lone-open"),
    param(')', False, id="lone-close"),
    param('*', True, id="lone-star"),
    param(')(', False, id="close-before-open"),
    param('*(', False, id="star-before-open"),
    param('*)', True, id="star-as-open"),
    param('((*)', True, id="star-as-close"),
    param('())*', False, id="early-close"),
    param('*' * 100, True, id="100-stars"),
    param('(' * 50 + '*' * 50, True, id="50-open-50-stars"),
    param('*' * 50 + '(' * 50, False, id="50-stars-then-50-open"),
    param('(' * 51 + '*' * 49, False, id="51-open-49-stars"),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the three LeetCode examples plus single characters, stars used as '(',
    ')', or empty, and 100-character strings. The result must be the bool True or False."""
    check(lambda: Solution().checkValidString(s), expected, inputs={"s": s})


def test_all_small_strings_against_explicit_states():
    """Brute-force check: every string of length 1-7 over '(', ')', '*', compared against tracking the full
    set of reachable open counts."""
    for n in range(1, 8):
        for chars in product('()*', repeat=n):
            balances = {0}
            for char in chars:
                changes = (1,) if char == '(' else (-1,) if char == ')' else (-1,0,1)
                balances = {b + delta for b in balances for delta in changes if b + delta >= 0}
            s = ''.join(chars)
            check(lambda: Solution().checkValidString(s), 0 in balances, inputs={"s": s})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
