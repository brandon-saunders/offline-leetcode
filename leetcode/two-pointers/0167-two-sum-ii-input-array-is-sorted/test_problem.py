from collections import defaultdict
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("numbers", "target", "expected"), [
    param([2,7,11,15], 9, [1,2], id="example-1"),
    param([2,3,4], 6, [1,3], id="example-2"),
    param([-1,0], -1, [1,2], id="example-3"),
    param([0,0], 0, [1,2], id="two-zeros"),
    param([3,3], 6, [1,2], id="two-equal-values"),
    param([-1000,0,1000], 0, [1,3], id="first-and-last"),
    param([-5,-3,-1,0,8], -4, [2,3], id="negative-pair-in-middle"),
    param([1,2,4,8], 6, [2,3], id="pair-in-middle"),
])
def test_examples_and_boundaries(numbers, target, expected):
    """Examples and edge cases: the three LeetCode examples plus equal values, negative values, and
    pairs at the ends or in the middle. The answer is 1-indexed as [index1, index2] with index1 < index2."""
    check_pair(numbers, target, expected)


def check_pair(numbers, target, expected):
    check(lambda: Solution().twoSum(numbers[:], target), expected, inputs={"numbers": numbers, "target": target})


@pytest.mark.parametrize("seed", range(100))
def test_generated_unique_pairs(seed):
    """Brute-force check: 100 seeded sorted lists of 2-14 distinct values in -50..50, checked for every
    target that exactly one pair reaches, against an O(n^2) scan over every pair."""
    rng = Random(seed)
    numbers = sorted(rng.sample(range(-50, 51), rng.randint(2, 14)))
    pairs = defaultdict(list)
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            pairs[numbers[i] + numbers[j]].append([i + 1, j + 1])
    checked = 0
    for target, answers in pairs.items():
        if len(answers) == 1:
            check_pair(numbers, target, answers[0])
            checked += 1
    assert checked > 0


def test_maximum_length_unique_pair():
    """Performance: 30,000 numbers (29,998 copies of -1000, then 0 and 1000) with target 1000; the
    answer is [29999, 30000]."""
    numbers = [-1000] * 29_998 + [0,1000]
    check(lambda: Solution().twoSum(numbers, 1000), [29_999,30_000], inputs={"numbers": numbers, "target": 1000})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
