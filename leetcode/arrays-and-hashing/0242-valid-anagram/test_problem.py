from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("s", "t", "expected"), [
    param("anagram", "nagaram", True, id="example-1"), param("rat", "car", False, id="example-2"),
    param("a", "a", True, id="same-letter"),
    param("a", "b", False, id="different-letter"),
    param("a", "aa", False, id="different-length"),
    param("aab", "abb", False, id="same-letters-different-counts"),
    param("ab", "ba", True, id="swapped"),
    param("abc", "abd", False, id="one-letter-differs"),
    param("zzzz", "zzzz", True, id="repeated-z"),
])
def test_examples_and_multiplicities(s, t, expected):
    """Examples and edge cases: the two LeetCode examples plus one-letter strings, different lengths,
    same letters with different counts, and repeated letters. The result must be the bool True or False."""
    check_anagram(s, t, expected)


def check_anagram(s, t, expected):
    check(lambda: Solution().isAnagram(s, t), expected, inputs={"s": s, "t": t})


def test_exhaustive_small_strings():
    """Brute-force check: every pair of strings of length 1-4 over "ab", compared against
    sorted(s) == sorted(t)."""
    words = ["".join(chars) for n in range(1, 5) for chars in product("ab", repeat=n)]
    for s in words:
        for t in words:
            check_anagram(s, t, sorted(s) == sorted(t))


def test_maximum_length():
    """Performance: 50,000-letter strings (the limit). 25,000 a's then 25,000 b's against "ba" repeated is
    True; 50,000 a's against 49,999 a's and one b is False."""
    check_anagram("a" * 25000 + "b" * 25000, "ba" * 25000, True)
    check_anagram("a" * 50000, "a" * 49999 + "b", False)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
