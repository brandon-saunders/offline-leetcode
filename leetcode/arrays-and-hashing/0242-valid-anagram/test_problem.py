from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("s", "t", "expected"), [
    param("anagram", "nagaram", True, id="example-1"), param("rat", "car", False, id="example-2"),
    param("a", "a", True, id="same-letter", marks=hint("A one-letter string is an anagram of itself.")),
    param("a", "b", False, id="different-letter", marks=hint("Same length, different letters.")),
    param("a", "aa", False, id="different-length", marks=hint("Same set of letters but different lengths, so not an anagram.")),
    param("aab", "abb", False, id="same-letters-different-counts", marks=hint("Same letters and length, but a and b appear a different number of times.")),
    param("ab", "ba", True, id="swapped", marks=hint("Reordering the letters keeps it an anagram.")),
    param("abc", "abd", False, id="one-letter-differs", marks=hint("Only the last letter differs.")),
    param("zzzz", "zzzz", True, id="repeated-z", marks=hint("z is the last letter; a 26-slot count must index it with ord(c) - ord(\"a\") = 25.")),
])
def test_examples_and_multiplicities(s, t, expected):
    """Examples and edge cases: the two LeetCode examples plus one-letter strings, different lengths,
    same letters with different counts, and repeated letters. The result must be the bool True or False.

    - Compare letter counts, not letter sets; set(s) == set(t) says "aab" and "abb" match.
    - Return False early when len(s) != len(t), or check that no count is left over after the second pass.
    - Return a bool, not the Counter or the leftover count.
    """
    assert Solution().isAnagram(s, t) is expected


def test_exhaustive_small_strings():
    """Brute-force check: every pair of strings of length 1-4 over "ab", compared against
    sorted(s) == sorted(t). The Message line shows (s, t).

    - Pairs of different lengths must be False even when one string's letters all appear in the other.
    - When decrementing counts for t, a count that drops below 0 means t has an extra letter.
    """
    words = ["".join(chars) for n in range(1, 5) for chars in product("ab", repeat=n)]
    for s in words:
        for t in words:
            assert Solution().isAnagram(s, t) is (sorted(s) == sorted(t)), repr((s, t))


def test_maximum_length():
    """Performance: 50,000-letter strings (the limit). 25,000 a's then 25,000 b's against "ba" repeated is
    True; 50,000 a's against 49,999 a's and one b is False.

    - Counting is O(n) and sorting is O(n log n); both pass. Removing each letter from a list with list.remove is O(n^2).
    - The second pair differs only in the last letter; the count check must cover every letter.
    """
    assert Solution().isAnagram("a" * 25000 + "b" * 25000, "ba" * 25000) is True
    assert Solution().isAnagram("a" * 50000, "a" * 49999 + "b") is False


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
