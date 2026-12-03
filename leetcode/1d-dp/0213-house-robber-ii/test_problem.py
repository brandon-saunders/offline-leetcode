from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([2, 3, 2], 3), ([1, 2, 3, 1], 4), ([1, 2, 3], 3),
    ([0], 0), ([1000], 1000), ([4, 7], 7), ([7, 4], 7),
    ([5, 1, 1, 5], 6), ([1, 8, 1, 8, 1], 16),
    ([1000] * 100, 50000), ([1000] * 99, 49000), ([0] * 100, 0),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().rob(nums) == expected


def circle_optimum(nums):
    best = 0
    n = len(nums)
    for mask in range(1 << n):
        if mask & (mask << 1):
            continue
        if n > 1 and mask & 1 and mask & (1 << (n - 1)):
            continue
        best = max(best, sum(value for i, value in enumerate(nums) if mask & (1 << i)))
    return best


def test_small_circles_against_subsets():
    solver = Solution()
    for size in range(1, 7):
        for values in product((0, 1, 4), repeat=size):
            nums = list(values)
            assert solver.rob(nums) == circle_optimum(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
