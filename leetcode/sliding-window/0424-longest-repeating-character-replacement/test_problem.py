from collections import Counter
from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check

PARAMS = ('s', 'k')


def check_case(args, expected):
    check(lambda: Solution().characterReplacement(*deepcopy(args)), expected, inputs=dict(zip(PARAMS, args)))


@pytest.mark.parametrize(("args", "expected"), [
    param(('ABAB', 2), 4, id="example-1"),
    param(('AABABBA', 1), 4, id="example-2"),
    param(('A', 0), 1, id="single-letter"),
    param(('ABCDE', 5), 5, id="k-covers-all"),
    param(('AAAB', 0), 3, id="k-zero"),
    param(('ABBB', 1), 4, id="replace-first"),
    param(('BAAAB', 2), 5, id="replace-both-ends"),
    param(('ABCDE', 1), 2, id="all-distinct"),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the two LeetCode examples plus one letter, k large enough to replace all,
    k = 0, a replacement at one end, replacements at both ends, and all-distinct letters."""
    check_case(args, expected)


def oracle(s, k):
    return max(j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
               if j - i - max(Counter(s[i:j]).values()) <= k)


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random strings of length 1-16 over 'A'-'D' with k from 0 to len(s), compared
    against checking every substring."""
    rng = Random(seed)
    s = "".join(rng.choice("ABCD") for _ in range(rng.randint(1, 16)))
    args = (s, rng.randint(0, len(s)))
    expected = oracle(*args)
    check_case(args, expected)


def test_large_structure():
    """Performance: 'AB' repeated 50,000 times with k = 0; the answer is 1."""
    check_case(("AB" * 50_000, 0), 1)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
