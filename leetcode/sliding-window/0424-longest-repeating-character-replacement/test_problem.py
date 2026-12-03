from collections import Counter
from copy import deepcopy
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("args", "expected"), [(('ABAB', 2), 4), (('AABABBA', 1), 4), (('A', 0), 1), (('ABCDE', 5), 5), (('AAAB', 0), 3), (('ABBB', 1), 4), (('BAAAB', 2), 5), (('ABCDE', 1), 2)])
def test_examples_and_boundaries(args, expected):
    result = Solution().characterReplacement(*deepcopy(args))
    assert result == expected


def oracle(s, k):
    return max(j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
               if j - i - max(Counter(s[i:j]).values()) <= k)


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    rng = Random(seed)
    s = "".join(rng.choice("ABCD") for _ in range(rng.randint(1, 16)))
    args = (s, rng.randint(0, len(s)))
    expected = oracle(*args)
    result = Solution().characterReplacement(*deepcopy(args))
    assert result == expected


def test_large_structure():
    assert Solution().characterReplacement("AB" * 50_000, 0) == 1


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
