from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('s', 'expected'), [
    param('()', True, id="example-1"),
    param('()[]{}', True, id="example-2"),
    param('(]', False, id="example-3"),
    param('([])', True, id="example-4"),
    param('([)]', False, id="example-5"),
    param('(', False, id="single-open"),
    param(')', False, id="single-close"),
    param('(((', False, id="only-openers"),
    param('}{', False, id="close-before-open"),
    param('{[()]}[]', True, id="nested-then-sibling"),
    param('(()', False, id="one-unclosed"),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the five LeetCode examples plus lone openers and closers, a closer
    before its opener, deep nesting, and an unclosed opener. The result must be the bool True or False."""
    check(lambda: Solution().isValid(s), expected, inputs={"s": s})


def test_small_strings_against_pair_reduction():
    """Brute-force check: every string of length 1-5 over the six bracket characters, compared against
    repeatedly deleting adjacent '()', '[]' and '{}' pairs."""
    # Independent oracle: repeatedly remove adjacent matched pairs.
    solver = Solution()
    for length in range(1, 6):
        for chars in product('()[]{}', repeat=length):
            text = ''.join(chars)
            reduced = text
            while True:
                after = reduced.replace('()', '').replace('[]', '').replace('{}', '')
                if after == reduced:
                    break
                reduced = after
            check(lambda: solver.isValid(text), reduced == '', inputs={"s": text})


def test_maximum_length():
    """Performance: 10,000-character strings: 5000 '(' then 5000 ')' (True), the same with the last ')'
    swapped for ']' (False), and '()[]{}' repeated with a '()[]' tail (True)."""
    solver = Solution()
    for s, expected in [
        ('(' * 5000 + ')' * 5000, True),
        ('(' * 5000 + ')' * 4999 + ']', False),
        ('()[]{}' * 1666 + '()[]', True),
    ]:
        check(lambda: solver.isValid(s), expected, inputs={"s": s})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
