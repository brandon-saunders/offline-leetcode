from copy import deepcopy
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("args", "expected"), [(('abcabcbb',), 3), (('bbbbb',), 1), (('pwwkew',), 3), (('',), 0), (('abba',), 2), (('dvdf',), 3), (('a A!a',), 4), ((' ',), 1)])
def test_examples_and_boundaries(args, expected):
    result = Solution().lengthOfLongestSubstring(*deepcopy(args))
    assert result == expected


def oracle(s):
    return max((j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                if len(set(s[i:j])) == j - i), default=0)


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    rng = Random(seed)
    args = ("".join(rng.choice("ab A!") for _ in range(rng.randrange(13))),)
    expected = oracle(*args)
    result = Solution().lengthOfLongestSubstring(*deepcopy(args))
    assert result == expected


def test_large_structure():
    assert Solution().lengthOfLongestSubstring("a" * 100_000) == 1


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
