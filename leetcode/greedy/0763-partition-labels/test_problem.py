from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('s', 'expected'), [
    param('ababcbacadefegdehijhklij', [9,7,8], id="example-1"),
    param('eccbbbbdec', [10], id="example-2"),
    param('ababcc', [4,2], id="two-parts"),
    param('a', [1], id="single-char"),
    param('abc', [1,1,1], id="all-distinct"),
    param('abac', [3,1], id="extend-by-repeat"),
    param('abca', [4], id="first-equals-last"),
    param('aabbcc', [2,2,2], id="runs"),
    param('a' * 500, [500], id="500-same"),
    param('abcdefghijklmnopqrstuvwxyz', [1] * 26, id="alphabet"),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the two LeetCode examples plus one letter, all distinct, runs, a part that
    grows because of a repeat, and the full alphabet. The result is the list of part sizes in order."""
    check(lambda: Solution().partitionLabels(s), expected, inputs={"s": s})


def test_against_all_legal_cut_positions():
    """Brute-force check: every string of length 1-7 over 'a', 'b', 'c', compared against cutting at every
    position where the left and right sides share no letter."""
    for n in range(1, 8):
        for chars in product('abc', repeat=n):
            s = ''.join(chars)
            # A boundary is legal exactly when its two sides share no letter.
            cuts = [0] + [i for i in range(1, n) if set(s[:i]).isdisjoint(s[i:])] + [n]
            expected = [b - a for a, b in zip(cuts, cuts[1:])]
            check(lambda: Solution().partitionLabels(s), expected, inputs={"s": s})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
