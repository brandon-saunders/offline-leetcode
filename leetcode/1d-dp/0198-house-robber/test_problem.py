from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([1, 2, 3, 1], 4), ([2, 7, 9, 3, 1], 12), ([0], 0), ([400], 400),
    ([2, 1], 2), ([2, 1, 1, 2], 4), ([1, 3, 1, 3, 100], 103),
    ([0] * 100, 0), ([400] * 100, 20000),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().rob(nums) == expected


def subset_optimum(nums):
    best = 0
    for mask in range(1 << len(nums)):
        if mask & (mask << 1):
            continue
        best = max(best, sum(value for i, value in enumerate(nums) if mask & (1 << i)))
    return best


def test_short_streets_against_subsets():
    solver = Solution()
    for size in range(1, 7):
        for values in product((0, 1, 4), repeat=size):
            nums = list(values)
            assert solver.rob(nums) == subset_optimum(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
