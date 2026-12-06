from collections import Counter
from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("args", "expected"), [
    param(('ABAB', 2), 4, id="example-1"),
    param(('AABABBA', 1), 4, id="example-2"),
    param(('A', 0), 1, id="single-letter", marks=hint("One letter with k = 0: the answer is 1.")),
    param(('ABCDE', 5), 5, id="k-covers-all", marks=hint("k = 5 can replace every letter, so the answer is the full length 5.")),
    param(('AAAB', 0), 3, id="k-zero", marks=hint("k = 0: no replacements, so the answer is the longest run 'AAA', length 3.")),
    param(('ABBB', 1), 4, id="replace-first", marks=hint("Replace the leading 'A' with 'B' to get 'BBBB', length 4.")),
    param(('BAAAB', 2), 5, id="replace-both-ends", marks=hint("Replace both 'B's at the ends to get 'AAAAA'; the window must keep the whole string.")),
    param(('ABCDE', 1), 2, id="all-distinct", marks=hint("All letters differ: one replacement turns any two adjacent letters into a pair, so the answer is 2.")),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the two LeetCode examples plus one letter, k large enough to replace all,
    k = 0, a replacement at one end, replacements at both ends, and all-distinct letters.

    - A window is valid when its length minus the count of its most common letter is <= k.
    - When the window is invalid, move left forward by one and lower counts[s[left]]; do not reset the window.
    - The answer can never be more than len(s). Cap it, or compute it from the window length.
    """
    result = Solution().characterReplacement(*deepcopy(args))
    assert result == expected


def oracle(s, k):
    return max(j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
               if j - i - max(Counter(s[i:j]).values()) <= k)


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random strings of length 1-16 over 'A'-'D' with k from 0 to len(s), compared
    against checking every substring. The Message line shows (s, k).

    - Use < versus <= carefully: the window is valid when (length - max count) <= k, and invalid only when it is > k.
    - Lower counts[s[left]] before left += 1. Lowering the count of the wrong letter makes later windows look valid or invalid by mistake.
    - If the answer is 1 too small, the best length was recorded before the window grew to include right.
    """
    rng = Random(seed)
    s = "".join(rng.choice("ABCD") for _ in range(rng.randint(1, 16)))
    args = (s, rng.randint(0, len(s)))
    expected = oracle(*args)
    result = Solution().characterReplacement(*deepcopy(args))
    assert result == expected, repr(args)


def test_large_structure():
    """Performance: 'AB' repeated 50,000 times with k = 0; the answer is 1.

    - Checking every substring is O(n^2) at 100,000 characters. Keep one window, move each pointer at most n times, and update the counts as you go.
    - With k = 0 the window is valid only when it holds one letter; the answer is 1.
    """
    assert Solution().characterReplacement("AB" * 50_000, 0) == 1


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
