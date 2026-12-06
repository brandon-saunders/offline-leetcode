from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('s', 'expected'), [
    param('()', True, id="example-1"),
    param('(*)', True, id="example-2"),
    param('(*))', True, id="example-3"),
    param('(', False, id="lone-open", marks=hint("An unmatched '(' with no star to close it is invalid.")),
    param(')', False, id="lone-close", marks=hint("A ')' with nothing before it is invalid.")),
    param('*', True, id="lone-star", marks=hint("A star can be the empty string, so this is valid.")),
    param(')(', False, id="close-before-open", marks=hint("The ')' comes first, so it can never be matched; order matters, not just counts.")),
    param('*(', False, id="star-before-open", marks=hint("A star cannot close a '(' that comes after it.")),
    param('*)', True, id="star-as-open", marks=hint("The star acts as '(' to match the ')'.")),
    param('((*)', True, id="star-as-close", marks=hint("The star acts as ')' to close the extra '('.")),
    param('())*', False, id="early-close", marks=hint("The second ')' has nothing to match; the later star cannot help.")),
    param('*' * 100, True, id="100-stars", marks=hint("All stars can be empty. Trying all 3^100 choices never finishes.")),
    param('(' * 50 + '*' * 50, True, id="50-open-50-stars", marks=hint("Each star closes one '('.")),
    param('*' * 50 + '(' * 50, False, id="50-stars-then-50-open", marks=hint("The stars come before every '(', so none of them can close one.")),
    param('(' * 51 + '*' * 49, False, id="51-open-49-stars", marks=hint("Two '(' are left with no star to close them.")),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the three LeetCode examples plus single characters, stars used as '(',
    ')', or empty, and 100-character strings. The result must be the bool True or False.

    - Track a range [low, high] of possible open counts. '(' raises both, ')' lowers both, '*' does low - 1 and high + 1.
    - Return False as soon as high < 0, and clamp low at 0. Without the clamp, low goes negative and star-before-open passes wrongly.
    - At the end, return low == 0, not high == 0.
    """
    assert Solution().checkValidString(s) is expected


def test_all_small_strings_against_explicit_states():
    """Brute-force check: every string of length 1-7 over '(', ')', '*', compared against tracking the full
    set of reachable open counts. The Message line shows the string that broke.

    - Clamp low with max(low, 0) after every character. Negative open counts are never allowed.
    - Counting stars and parentheses without regard to order gives wrong answers for strings like '*(' or ')*('.
    - Return a real bool; the test uses `is`.
    """
    for n in range(1, 8):
        for chars in product('()*', repeat=n):
            balances = {0}
            for char in chars:
                changes = (1,) if char == '(' else (-1,) if char == ')' else (-1,0,1)
                balances = {b + delta for b in balances for delta in changes if b + delta >= 0}
            s = ''.join(chars)
            assert Solution().checkValidString(s) is (0 in balances), s


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
