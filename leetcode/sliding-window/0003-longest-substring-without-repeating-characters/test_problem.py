from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("args", "expected"), [
    param(('abcabcbb',), 3, id="example-1"),
    param(('bbbbb',), 1, id="example-2"),
    param(('pwwkew',), 3, id="example-3"),
    param(('',), 0, id="empty", marks=hint("An empty string has no characters, so the longest window is 0.")),
    param(('abba',), 2, id="abba", marks=hint("When the second 'a' repeats, left is already past the first 'a'; left = max(left, last['a'] + 1) must not move left back.")),
    param(('dvdf',), 3, id="dvdf", marks=hint("On the second 'd', left moves to index 1 (just past the first 'd'), not to the current index 2; the answer is 'vdf'.")),
    param(('a A!a',), 4, id="mixed-case-and-symbols", marks=hint("'a', ' ', 'A' and '!' are four different characters; case matters and spaces count.")),
    param((' ',), 1, id="single-space", marks=hint("A lone space is a valid character, so the answer is 1, not 0.")),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the three LeetCode examples plus the empty string, 'abba', 'dvdf',
    mixed case with a space and '!', and a single space.

    - When s[right] was seen at index j, move left to max(left, j + 1). Without max, 'abba' moves left backward and returns 3.
    - Update the best length after moving left, using right - left + 1.
    - Spaces, symbols, and upper/lower case are all distinct characters; do not filter or lowercase them.
    """
    result = Solution().lengthOfLongestSubstring(*deepcopy(args))
    assert result == expected


def oracle(s):
    return max((j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                if len(set(s[i:j])) == j - i), default=0)


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random strings of length 0-12 over 'a', 'b', ' ', 'A', '!', compared against
    checking every substring for repeated characters. The Message line shows the string.

    - Run the failing string in the -d debug block and print left, right and the window at each step.
    - A last-seen index from before the window start must not pull left backward; check the max(...) when moving left.
    - Set last[char] = right on every character, not only on repeats; a stale index lets duplicates into the window.
    """
    rng = Random(seed)
    args = ("".join(rng.choice("ab A!") for _ in range(rng.randrange(13))),)
    expected = oracle(*args)
    result = Solution().lengthOfLongestSubstring(*deepcopy(args))
    assert result == expected, repr(args)


def test_large_structure():
    """Performance: 100,000 copies of 'a'; the answer is 1.

    - Building a set for every substring, or rescanning the window for each right, is O(n^2) or worse. Keep a last-seen dict and move left forward only.
    - The window never holds two 'a's here. If the answer is not 1, left is not moving past the repeated character.
    """
    assert Solution().lengthOfLongestSubstring("a" * 100_000) == 1


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
