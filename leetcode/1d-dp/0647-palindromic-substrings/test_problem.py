from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("s", "expected"), [
    param("abc", 3, id="example-1"),
    param("aaa", 6, id="example-2"),
    param("a", 1, id="single-char", marks=hint("One character is one palindrome.")),
    param("aa", 3, id="even-pair", marks=hint("'a', 'a', and 'aa'. The 'aa' needs the even center (i, i + 1).")),
    param("ab", 2, id="two-distinct", marks=hint("Only the two single characters.")),
    param("abba", 6, id="even-palindrome", marks=hint("4 singles, 'bb', and 'abba'.")),
    param("ababa", 9, id="nested-odd", marks=hint("5 singles, 'aba' twice, 'bab', and 'ababa'.")),
    param("abcba", 7, id="odd-palindrome", marks=hint("5 singles, 'bcb', and 'abcba'.")),
    param("abcdefghijklmnopqrstuvwxyz", 26, id="all-distinct", marks=hint("No repeats, so only the 26 single characters.")),
    param("a" * 1000, 500500, id="max-all-same", marks=hint("Every substring is a palindrome: 1000 * 1001 / 2. O(n^3) is too slow here.")),
])
def test_examples_and_centers(s, expected):
    """Examples and edge cases: the two LeetCode examples plus single characters, even and odd
    palindromes, all-distinct letters, and 1,000 equal characters.

    - Expand from both centers at every index: (i, i) and (i, i + 1). Missing the even center fails 'aa' and 'abba'.
    - Count every successful expansion step, not just the longest palindrome per center.
    - Count substrings by position: 'aba' appearing twice in 'ababa' counts twice.
    - Checking every substring with a reversed slice is O(n^3) and is slow on 'a' * 1000.
    """
    assert Solution().countSubstrings(s) == expected


def brute_count(s):
    return sum(s[left:right] == s[left:right][::-1]
               for left in range(len(s)) for right in range(left + 1, len(s) + 1))


@pytest.mark.parametrize("length", range(1, 9))
def test_binary_strings(length):
    """Brute-force check: every string over 'ab' of one length (1-8), compared against counting every
    substring that equals its reverse. The Message line shows the string.

    - Even-length palindromes like 'abba' and 'bb' are the usual miss.
    - The expansion must stop at the string edges: left >= 0 and right < len(s).
    """
    for letters in product("ab", repeat=length):
        s = "".join(letters)
        assert Solution().countSubstrings(s) == brute_count(s), s


@pytest.mark.parametrize("seed", range(80))
def test_generated_substrings(seed):
    """Brute-force check: one seeded random string of 1-30 characters over 'abcd', compared against
    counting every substring that equals its reverse. The Message line shows the string.

    - Stop expanding a center at the first mismatch; continuing past it counts non-palindromes.
    - Check both center types and that each center starts with its own count, not a carried-over value.
    """
    rng = Random(seed)
    s = "".join(rng.choice("abcd") for _ in range(rng.randint(1, 30)))
    assert Solution().countSubstrings(s) == brute_count(s), s


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
