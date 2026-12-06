from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "target", "expected"), [
    param([2, 7, 11, 15], 9, [0, 1], id="example-1"),
    param([3, 2, 4], 6, [1, 2], id="example-2"),
    param([3, 3], 6, [0, 1], id="example-3"),
    param([0, 4, 3, 0], 0, [0, 3], id="two-zeros"),
    param([-3, 4, 3, 90], 0, [0, 2], id="negative-complement"),
    param([-10**9, 10**9], 0, [0, 1], id="extreme-values"),
    param([3, 2, 5], 7, [1, 2], id="pair-at-end"),
])
def test_examples_and_boundaries(nums, target, expected):
    """Examples and edge cases: the three LeetCode examples plus two zeros, a negative complement,
    extreme values, and a pair at the end. Indices may come back in either order."""
    check_two_sum(nums, target, expected)


def check_two_sum(nums, target, expected):
    def valid(result):
        assert isinstance(result, list) and len(result) == 2, "the answer must be a list of two indices"
        a, b = result
        assert isinstance(a, int) and isinstance(b, int), "both indices must be ints"
        assert 0 <= a < len(nums) and 0 <= b < len(nums), "an index is out of range"
        assert a != b, "the two indices must differ (an element cannot pair with itself)"
        assert nums[a] + nums[b] == target, f"nums[{a}] + nums[{b}] = {nums[a] + nums[b]}, not {target}"
        return True

    check(lambda: Solution().twoSum(nums[:], target), expected,
          inputs={"nums": nums, "target": target}, valid=valid, note="either order")


def test_deterministic_unique_pairs():
    """Brute-force check: 120 random lists of 2-13 values from -30 to 30 whose target has exactly one
    valid pair (checked by testing every pair)."""
    rng = Random(1)
    checked = 0
    while checked < 120:
        nums = [rng.randrange(-30, 31) for _ in range(rng.randrange(2, 14))]
        a, b = rng.sample(range(len(nums)), 2)
        target = nums[a] + nums[b]
        pairs = [[i, j] for i in range(len(nums)) for j in range(i + 1, len(nums))
                 if nums[i] + nums[j] == target]
        if len(pairs) == 1:
            check_two_sum(nums, target, pairs[0])
            checked += 1


def test_maximum_length():
    """Performance: 10,000 values (the limit), where the only pair is 9999 and -10^9 at the very end."""
    check_two_sum(list(range(1, 10000)) + [-10**9], -10**9 + 9999, [9998, 9999])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
