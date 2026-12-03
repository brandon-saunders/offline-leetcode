from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([2, 3, -2, 4], 6), ([-2, 0, -1], 0), ([-2], -2), ([0], 0),
    ([-10], -10), ([-10, -10], 100),
    ([-2, 3, -4], 24), ([-2, -3, -4], 12), ([0, 2], 2),
    ([2, -5, -2, -4, 3], 24), ([-1, -1], 1), ([10] * 9, 10**9),
    ([0] * 20000, 0), ([-1] * 20000, 1),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().maxProduct(nums) == expected


def brute_product(nums):
    best = nums[0]
    for start in range(len(nums)):
        value = 1
        for end in range(start, len(nums)):
            value *= nums[end]
            best = max(best, value)
    return best


def test_all_short_sign_patterns():
    solver = Solution()
    for size in range(1, 7):
        for values in product((-2, -1, 0, 2), repeat=size):
            nums = list(values)
            assert solver.maxProduct(nums) == brute_product(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
