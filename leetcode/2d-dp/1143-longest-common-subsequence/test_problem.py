from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("text1", "text2", "expected"), [
    param("abcde", "ace", 3, id="example-1"),
    param("abc", "abc", 3, id="example-2"),
    param("abc", "def", 0, id="example-3"),
    param("a", "a", 1, id="single-char-match", marks=hint("Two equal one-letter strings share that letter, so the LCS is 1.")),
    param("a", "b", 0, id="single-char-mismatch", marks=hint("Two different letters share nothing, so the LCS is 0.")),
    param("abc", "cba", 1, id="reversed", marks=hint("Order matters: a reversed string keeps only one letter in order.")),
    param("aaaa", "aa", 2, id="repeated-letters", marks=hint("Each letter of the shorter string can be matched once, so the LCS is capped at 2.")),
    param("abcbdab", "bdcaba", 4, id="textbook-case", marks=hint("Several LCSs of length 4 exist (bcba, bdab); a greedy first-match picks a shorter one.")),
    param("a" * 1000, "a" * 1000, 1000, id="max-length-equal", marks=hint("Two equal 1000-letter strings: the whole string is the LCS. Needs the O(m * n) table, not recursion over subsets.")),
    param("a" * 1000, "b" * 1000, 0, id="max-length-disjoint", marks=hint("No shared letters at full length; every cell takes the max branch.")),
    param("a" * 1000, "a", 1, id="long-vs-one-letter", marks=hint("The single letter matches once, not 1000 times.")),
    param("a", "a" * 1000, 1, id="one-letter-vs-long", marks=hint("Same as the case above with the arguments swapped; the answer must not depend on which string is longer.")),
])
def test_examples_and_boundaries(text1, text2, expected):
    """Examples and edge cases: the three LeetCode examples, one-letter strings, reversed and repeated
    letters, and 1000-letter strings.

    - On a match take dp[i - 1][j - 1] + 1 (the diagonal), not dp[i - 1][j] + 1, or one letter gets matched twice.
    - On a mismatch take max(dp[i - 1][j], dp[i][j - 1]); dropping either branch undercounts.
    - Size the table (len + 1) x (len + 1) with row and column 0 as zeros; if you swap the strings to save space, swap both.
    - Plain recursion without memoization is exponential and times out on the 1000-letter cases.
    """
    assert Solution().longestCommonSubsequence(text1, text2) == expected


def test_enumerate_subsequences():
    """Brute-force check: 130 random pairs of strings over "abc" with lengths 1-8, compared against
    trying every subsequence of text1 and checking whether it appears in text2 in order. The failure
    line shows the pair that broke.

    - On a match use the diagonal, dp[i - 1][j - 1] + 1. The left or upper cell + 1 lets one letter match twice; the fixed cases can miss this.
    - A single-row version must save the old diagonal value before overwriting it.
    - Run the failing pair in the -d debug block; the strings are short enough to fill the table by hand.
    """
    rng = Random(1143)
    for _ in range(130):
        first = "".join(rng.choices("abc", k=rng.randint(1, 8)))
        second = "".join(rng.choices("abc", k=rng.randint(1, 8)))
        expected = 0
        for mask in range(1 << len(first)):
            candidate = "".join(c for i, c in enumerate(first) if mask & (1 << i))
            remaining = iter(second)
            if all(any(c == other for other in remaining) for c in candidate):
                expected = max(expected, len(candidate))
        assert Solution().longestCommonSubsequence(first, second) == expected, repr((first, second))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
