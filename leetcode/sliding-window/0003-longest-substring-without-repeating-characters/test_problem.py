from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check

PARAMS = ('s',)


def check_case(args, expected):
    check(lambda: Solution().lengthOfLongestSubstring(*deepcopy(args)), expected, inputs=dict(zip(PARAMS, args)))


@pytest.mark.parametrize(("args", "expected"), [
    param(('abcabcbb',), 3, id="example-1"),
    param(('bbbbb',), 1, id="example-2"),
    param(('pwwkew',), 3, id="example-3"),
    param(('',), 0, id="empty"),
    param(('abba',), 2, id="abba"),
    param(('dvdf',), 3, id="dvdf"),
    param(('a A!a',), 4, id="mixed-case-and-symbols"),
    param((' ',), 1, id="single-space"),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the three LeetCode examples plus the empty string, 'abba', 'dvdf',
    mixed case with a space and '!', and a single space."""
    check_case(args, expected)


def oracle(s):
    return max((j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                if len(set(s[i:j])) == j - i), default=0)


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random strings of length 0-12 over 'a', 'b', ' ', 'A', '!', compared against
    checking every substring for repeated characters."""
    rng = Random(seed)
    args = ("".join(rng.choice("ab A!") for _ in range(rng.randrange(13))),)
    expected = oracle(*args)
    check_case(args, expected)


def test_large_structure():
    """Performance: 100,000 copies of 'a'; the answer is 1."""
    check_case(("a" * 100_000,), 1)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
