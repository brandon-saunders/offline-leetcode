from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('s', 'expected'), [
    param('()', True, id="example-1"),
    param('()[]{}', True, id="example-2"),
    param('(]', False, id="example-3"),
    param('([])', True, id="example-4"),
    param('([)]', False, id="example-5"),
    param('(', False, id="single-open", marks=hint("An opener that never closes leaves the stack non-empty, so the answer is False.")),
    param(')', False, id="single-close", marks=hint("A closer with an empty stack is invalid; check for an empty stack before popping.")),
    param('(((', False, id="only-openers", marks=hint("Three unclosed openers: the stack must be empty at the end for True.")),
    param('}{', False, id="close-before-open", marks=hint("The right pair in the wrong order: '}' comes first with nothing to match.")),
    param('{[()]}[]', True, id="nested-then-sibling", marks=hint("Three levels of nesting followed by a separate pair; every closer matches the most recent opener.")),
    param('(()', False, id="one-unclosed", marks=hint("Two openers and one closer: one '(' is left on the stack.")),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the five LeetCode examples plus lone openers and closers, a closer
    before its opener, deep nesting, and an unclosed opener. The result must be the bool True or False.

    - Push openers. On a closer, return False if the stack is empty or its top is not the matching opener.
    - After the loop, return True only if the stack is empty; leftover openers mean the string is invalid.
    - Counting each bracket type separately accepts '([)]'; the order of closing matters, so use a stack.
    """
    assert Solution().isValid(s) is expected


def test_small_strings_against_pair_reduction():
    """Brute-force check: every string of length 1-5 over the six bracket characters, compared against
    repeatedly deleting adjacent '()', '[]' and '{}' pairs. The Message line shows the string.

    - Odd-length strings are never valid; an unmatched opener must leave the stack non-empty.
    - Map each closer to its opener with a dict like {')': '(', ']': '[', '}': '{'} and check the top before popping.
    - Return a real bool; the test uses `is True` / `is False`, so returning the stack or None fails.
    """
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
            assert solver.isValid(text) is (reduced == ''), text


def test_maximum_length():
    """Performance: 10,000-character strings: 5000 '(' then 5000 ')' (True), the same with the last ')'
    swapped for ']' (False), and '()[]{}' repeated with a '()[]' tail (True).

    - Repeatedly replacing '()' pairs in the string is O(n^2); one pass with a stack is O(n).
    - A mismatch at the very last character must still return False; do not stop checking early.
    """
    solver = Solution()
    assert solver.isValid('(' * 5000 + ')' * 5000) is True
    assert solver.isValid('(' * 5000 + ')' * 4999 + ']') is False
    assert solver.isValid('()[]{}' * 1666 + '()[]') is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
