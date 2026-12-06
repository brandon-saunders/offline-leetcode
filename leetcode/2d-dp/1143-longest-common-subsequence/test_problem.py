from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("text1", "text2", "expected"), [
    param("abcde", "ace", 3, id="example-1"),
    param("abc", "abc", 3, id="example-2"),
    param("abc", "def", 0, id="example-3"),
    param("a", "a", 1, id="single-char-match"),
    param("a", "b", 0, id="single-char-mismatch"),
    param("abc", "cba", 1, id="reversed"),
    param("aaaa", "aa", 2, id="repeated-letters"),
    param("abcbdab", "bdcaba", 4, id="textbook-case"),
    param("a" * 1000, "a" * 1000, 1000, id="max-length-equal"),
    param("a" * 1000, "b" * 1000, 0, id="max-length-disjoint"),
    param("a" * 1000, "a", 1, id="long-vs-one-letter"),
    param("a", "a" * 1000, 1, id="one-letter-vs-long"),
])
def test_examples_and_boundaries(text1, text2, expected):
    """Examples and edge cases: the three LeetCode examples, one-letter strings, reversed and repeated
    letters, and 1000-letter strings."""
    check(lambda: Solution().longestCommonSubsequence(text1, text2), expected,
          inputs={"text1": text1, "text2": text2})


def test_enumerate_subsequences():
    """Brute-force check: 130 random pairs of strings over "abc" with lengths 1-8, compared against
    trying every subsequence of text1 and checking whether it appears in text2 in order."""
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
        check(lambda: Solution().longestCommonSubsequence(first, second), expected,
              inputs={"text1": first, "text2": second})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
