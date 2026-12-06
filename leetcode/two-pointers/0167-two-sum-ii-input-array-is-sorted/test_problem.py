from collections import defaultdict
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("numbers", "target", "expected"), [
    param([2,7,11,15], 9, [1,2], id="example-1"),
    param([2,3,4], 6, [1,3], id="example-2"),
    param([-1,0], -1, [1,2], id="example-3"),
    param([0,0], 0, [1,2], id="two-zeros", marks=hint("Two equal values 0 + 0 make the target. The two indices must differ.")),
    param([3,3], 6, [1,2], id="two-equal-values", marks=hint("3 + 3 = 6 uses both copies, so the answer is [1,2], not [1,1].")),
    param([-1000,0,1000], 0, [1,3], id="first-and-last", marks=hint("The pair is the two ends, so the very first check matches.")),
    param([-5,-3,-1,0,8], -4, [2,3], id="negative-pair-in-middle", marks=hint("-3 + -1 = -4 at indices 2 and 3. Both pointers have to move inward.")),
    param([1,2,4,8], 6, [2,3], id="pair-in-middle", marks=hint("2 + 4 = 6 at indices 2 and 3, reached by moving right down from 8 and left up from 1.")),
])
def test_examples_and_boundaries(numbers, target, expected):
    """Examples and edge cases: the three LeetCode examples plus equal values, negative values, and
    pairs at the ends or in the middle. The answer is 1-indexed as [index1, index2] with index1 < index2.

    - Return 1-based indices: [left + 1, right + 1]. Returning 0-based indices is off by one in both slots.
    - Move left up when the sum is too small and right down when it is too large. Swapping these walks away from the target.
    - The two indices must differ. Loop while left < right, not left <= right.
    """
    assert Solution().twoSum(numbers[:], target) == expected


@pytest.mark.parametrize("seed", range(100))
def test_generated_unique_pairs(seed):
    """Brute-force check: 100 seeded sorted lists of 2-14 distinct values in -50..50, checked for every
    target that exactly one pair reaches, against an O(n^2) scan over every pair. The Message line shows
    numbers and target.

    - Return the pair as a list of two 1-based indices in increasing order.
    - A wrong pair usually means a pointer moved the wrong way or the loop exited before left and right met.
    """
    rng = Random(seed)
    numbers = sorted(rng.sample(range(-50, 51), rng.randint(2, 14)))
    pairs = defaultdict(list)
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            pairs[numbers[i] + numbers[j]].append([i + 1, j + 1])
    checked = 0
    for target, answers in pairs.items():
        if len(answers) == 1:
            assert Solution().twoSum(numbers[:], target) == answers[0], f"numbers={numbers}, target={target}"
            checked += 1
    assert checked > 0


def test_maximum_length_unique_pair():
    """Performance: 30,000 numbers (29,998 copies of -1000, then 0 and 1000) with target 1000; the
    answer is [29999, 30000].

    - Checking every pair is O(n^2), about 4.5 * 10^8 pairs here. Two pointers are O(n).
    - left has to walk past all 29,998 copies of -1000. Each step must be O(1), with no slicing or searching inside the loop.
    """
    numbers = [-1000] * 29_998 + [0,1000]
    assert Solution().twoSum(numbers, 1000) == [29_999,30_000]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
