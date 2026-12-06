from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("s", "expected"), [
    param("abc", 3, id="example-1"),
    param("aaa", 6, id="example-2"),
    param("a", 1, id="single-char"),
    param("aa", 3, id="even-pair"),
    param("ab", 2, id="two-distinct"),
    param("abba", 6, id="even-palindrome"),
    param("ababa", 9, id="nested-odd"),
    param("abcba", 7, id="odd-palindrome"),
    param("abcdefghijklmnopqrstuvwxyz", 26, id="all-distinct"),
    param("a" * 1000, 500500, id="max-all-same"),
])
def test_examples_and_centers(s, expected):
    """Examples and edge cases: the two LeetCode examples plus single characters, even and odd
    palindromes, all-distinct letters, and 1,000 equal characters."""
    check(lambda: Solution().countSubstrings(s), expected, inputs={"s": s})


def brute_count(s):
    return sum(s[left:right] == s[left:right][::-1]
               for left in range(len(s)) for right in range(left + 1, len(s) + 1))


@pytest.mark.parametrize("length", range(1, 9))
def test_binary_strings(length):
    """Brute-force check: every string over 'ab' of one length (1-8), compared against counting every
    substring that equals its reverse."""
    for letters in product("ab", repeat=length):
        s = "".join(letters)
        check(lambda: Solution().countSubstrings(s), brute_count(s), inputs={"s": s})


@pytest.mark.parametrize("seed", range(80))
def test_generated_substrings(seed):
    """Brute-force check: one seeded random string of 1-30 characters over 'abcd', compared against
    counting every substring that equals its reverse."""
    rng = Random(seed)
    s = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 30)))
    check(lambda: Solution().countSubstrings(s), brute_count(s), inputs={"s": s})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
