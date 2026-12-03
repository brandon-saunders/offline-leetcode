from copy import deepcopy
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("args", "expected"), [(('ab', 'eidbaooo'), True), (('ab', 'eidboaoo'), False), (('aab', 'abb'), False), (('aab', 'xxbaa'), True), (('ab', 'a'), False), (('a', 'a'), True), (('abc', 'axbxc'), False)])
def test_examples_and_boundaries(args, expected):
    result = Solution().checkInclusion(*deepcopy(args))
    assert result is expected


def oracle(s1, s2):
    return any(sorted(s2[i:i + len(s1)]) == sorted(s1)
               for i in range(len(s2) - len(s1) + 1))


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    rng = Random(seed)
    args = ("".join(rng.choice("abcd") for _ in range(rng.randint(1, 8))),
            "".join(rng.choice("abcd") for _ in range(rng.randint(1, 24))))
    expected = oracle(*args)
    result = Solution().checkInclusion(*deepcopy(args))
    assert result is expected


def test_large_structure():
    assert Solution().checkInclusion("ab", "c" * 9998 + "ba") is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
