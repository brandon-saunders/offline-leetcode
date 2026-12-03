from collections import defaultdict
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("numbers", "target", "expected"), [
    ([2,7,11,15], 9, [1,2]),
    ([2,3,4], 6, [1,3]),
    ([-1,0], -1, [1,2]),
    ([0,0], 0, [1,2]),
    ([3,3], 6, [1,2]),
    ([-1000,0,1000], 0, [1,3]),
    ([-5,-3,-1,0,8], -4, [2,3]),
    ([1,2,4,8], 6, [2,3]),
])
def test_examples_and_boundaries(numbers, target, expected):
    assert Solution().twoSum(numbers[:], target) == expected


@pytest.mark.parametrize("seed", range(100))
def test_generated_unique_pairs(seed):
    rng = Random(seed)
    numbers = sorted(rng.sample(range(-50, 51), rng.randint(2, 14)))
    pairs = defaultdict(list)
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            pairs[numbers[i] + numbers[j]].append([i + 1, j + 1])
    checked = 0
    for target, answers in pairs.items():
        if len(answers) == 1:
            assert Solution().twoSum(numbers[:], target) == answers[0]
            checked += 1
    assert checked > 0


def test_maximum_length_unique_pair():
    numbers = [-1000] * 29_998 + [0,1000]
    assert Solution().twoSum(numbers, 1000) == [29_999,30_000]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
