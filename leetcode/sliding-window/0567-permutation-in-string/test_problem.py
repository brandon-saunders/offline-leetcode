from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("args", "expected"), [
    param(('ab', 'eidbaooo'), True, id="example-1"),
    param(('ab', 'eidboaoo'), False, id="example-2"),
    param(('aab', 'abb'), False, id="counts-differ", marks=hint("'abb' has the right letters but two 'b's and one 'a', so it is not a permutation of 'aab'.")),
    param(('aab', 'xxbaa'), True, id="match-at-end", marks=hint("'baa' is the last three characters of s2; the final window must be checked.")),
    param(('ab', 'a'), False, id="s1-longer", marks=hint("s1 is longer than s2, so no window fits and the answer is False.")),
    param(('a', 'a'), True, id="single-char", marks=hint("Equal one-letter strings: the only window matches.")),
    param(('abc', 'axbxc'), False, id="letters-not-contiguous", marks=hint("s2 has a, b and c but not next to each other; the window must be contiguous.")),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the two LeetCode examples plus same letters with different counts, a match at
    the end, s1 longer than s2, one-letter strings, and letters that are present but not contiguous. The
    result must be the bool True or False.

    - Compare letter counts, not sets. The window must have exactly the counts of s1.
    - Keep the window exactly len(s1) long and check it after each slide, including the last window.
    - Return False at once when len(s1) > len(s2).
    """
    result = Solution().checkInclusion(*deepcopy(args))
    assert result is expected


def oracle(s1, s2):
    return any(sorted(s2[i:i + len(s1)]) == sorted(s1)
               for i in range(len(s2) - len(s1) + 1))


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random cases with s1 of length 1-8 and s2 of length 1-24 over 'a'-'d', compared
    against sorting every window of s2. The Message line shows (s1, s2).

    - Return a real bool; the test uses `is True` / `is False`, so returning 1, 0 or None fails.
    - If a match at the end is missed, the loop stops one window early. If a false match appears, the departing character was not removed.
    """
    rng = Random(seed)
    args = ("".join(rng.choice("abcd") for _ in range(rng.randint(1, 8))),
            "".join(rng.choice("abcd") for _ in range(rng.randint(1, 24))))
    expected = oracle(*args)
    result = Solution().checkInclusion(*deepcopy(args))
    assert result is expected, repr(args)


def test_large_structure():
    """Performance: s1 = 'ab' and s2 is 9,998 'c's followed by 'ba'; the answer is True.

    - Generating permutations of s1 is O(m!) and only works for tiny s1. Slide one count array over s2 instead.
    - The match is the very last window, so the loop must run to the end of s2.
    """
    assert Solution().checkInclusion("ab", "c" * 9998 + "ba") is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
