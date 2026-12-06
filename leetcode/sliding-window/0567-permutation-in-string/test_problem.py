from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check

PARAMS = ('s1', 's2')


def check_case(args, expected):
    check(lambda: Solution().checkInclusion(*deepcopy(args)), expected, inputs=dict(zip(PARAMS, args)))


@pytest.mark.parametrize(("args", "expected"), [
    param(('ab', 'eidbaooo'), True, id="example-1"),
    param(('ab', 'eidboaoo'), False, id="example-2"),
    param(('aab', 'abb'), False, id="counts-differ"),
    param(('aab', 'xxbaa'), True, id="match-at-end"),
    param(('ab', 'a'), False, id="s1-longer"),
    param(('a', 'a'), True, id="single-char"),
    param(('abc', 'axbxc'), False, id="letters-not-contiguous"),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the two LeetCode examples plus same letters with different counts, a match at
    the end, s1 longer than s2, one-letter strings, and letters that are present but not contiguous. The
    result must be the bool True or False."""
    check_case(args, expected)


def oracle(s1, s2):
    return any(sorted(s2[i:i + len(s1)]) == sorted(s1)
               for i in range(len(s2) - len(s1) + 1))


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random cases with s1 of length 1-8 and s2 of length 1-24 over 'a'-'d', compared
    against sorting every window of s2."""
    rng = Random(seed)
    args = ("".join(rng.choice("abcd") for _ in range(rng.randint(1, 8))),
            "".join(rng.choice("abcd") for _ in range(rng.randint(1, 24))))
    expected = oracle(*args)
    check_case(args, expected)


def test_large_structure():
    """Performance: s1 = 'ab' and s2 is 9,998 'c's followed by 'ba'; the answer is True."""
    check_case(("ab", "c" * 9998 + "ba"), True)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
