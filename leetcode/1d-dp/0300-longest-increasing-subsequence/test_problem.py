from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([10, 9, 2, 5, 3, 7, 101, 18], 4, id="example-1"),
    param([0, 1, 0, 3, 2, 3], 4, id="example-2"),
    param([7, 7, 7, 7, 7, 7, 7], 1, id="example-3"),
    param([0], 1, id="single"),
    param([2, 2, 3], 2, id="duplicate-then-larger"),
    param([3, 1, 2], 2, id="later-start"),
    param([4, 10, 4, 3, 8, 9], 3, id="replace-tail"),
    param([-3, -1, -2, 0], 3, id="negatives"),
    param([-10000, 10000], 2, id="value-extremes"),
    param(list(range(2500)), 2500, id="max-increasing"),
    param(list(range(2500, 0, -1)), 1, id="max-decreasing"),
    param([1] * 2500, 1, id="max-all-equal"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus duplicates, negatives, and
    2,500-element increasing, decreasing, and constant arrays."""
    check(lambda: Solution().lengthOfLIS(nums), expected, inputs={"nums": nums})


def enumerate_subsequences(nums):
    best = 0
    for mask in range(1 << len(nums)):
        chosen = [value for i, value in enumerate(nums) if mask & (1 << i)]
        if all(a < b for a, b in zip(chosen, chosen[1:])):
            best = max(best, len(chosen))
    return best


def test_short_arrays_against_subsequence_enumeration():
    """Brute-force check: every array of length 1-6 over -1, 0, 1, compared against the longest
    strictly increasing subsequence found by trying every subset."""
    solver = Solution()
    for size in range(1, 7):
        for values in product((-1, 0, 1), repeat=size):
            nums = list(values)
            check(lambda: solver.lengthOfLIS(nums), enumerate_subsequences(nums), inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
