from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('s', 'expected'), [
    param('ababcbacadefegdehijhklij', [9,7,8], id="example-1"),
    param('eccbbbbdec', [10], id="example-2"),
    param('ababcc', [4,2], id="two-parts", marks=hint("'abab' ends where the last 'b' is, then 'cc' is its own part.")),
    param('a', [1], id="single-char", marks=hint("One letter is one part of size 1.")),
    param('abc', [1,1,1], id="all-distinct", marks=hint("Each letter appears once, so every letter is its own part.")),
    param('abac', [3,1], id="extend-by-repeat", marks=hint("The second 'a' at index 2 extends the first part to 'aba'.")),
    param('abca', [4], id="first-equals-last", marks=hint("The first and last letters match, so the whole string is one part.")),
    param('aabbcc', [2,2,2], id="runs", marks=hint("Each run of one letter is its own part.")),
    param('a' * 500, [500], id="500-same", marks=hint("One letter repeated: a single part of size 500.")),
    param('abcdefghijklmnopqrstuvwxyz', [1] * 26, id="alphabet", marks=hint("26 distinct letters give 26 parts of size 1.")),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the two LeetCode examples plus one letter, all distinct, runs, a part that
    grows because of a repeat, and the full alphabet. The result is the list of part sizes in order.

    - Record the last index of every letter first. Then extend end = max(end, last[c]) while scanning, and cut when i == end.
    - Part size is end - start + 1. Then set start = i + 1 for the next part; an off-by-one here shifts every later size.
    - Return sizes, not the parts themselves or their end indices.
    """
    assert Solution().partitionLabels(s) == expected


def test_against_all_legal_cut_positions():
    """Brute-force check: every string of length 1-7 over 'a', 'b', 'c', compared against cutting at every
    position where the left and right sides share no letter. The Message line shows the string.

    - Cut only when i equals the farthest last occurrence seen so far in this part, not the last occurrence of s[i] alone.
    - Strings that end with a part of size 1 catch code that never appends the final part.
    """
    for n in range(1, 8):
        for chars in product('abc', repeat=n):
            s = ''.join(chars)
            # A boundary is legal exactly when its two sides share no letter.
            cuts = [0] + [i for i in range(1, n) if set(s[:i]).isdisjoint(s[i:])] + [n]
            expected = [b - a for a, b in zip(cuts, cuts[1:])]
            assert Solution().partitionLabels(s) == expected, s


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
