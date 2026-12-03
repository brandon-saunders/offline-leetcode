from itertools import product
from math import prod

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "expected"), [
    ([1, 2, 3, 4], [24, 12, 8, 6]), ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
    ([0, 0], [0, 0]), ([0, 5], [5, 0]), ([5, 0], [0, 5]),
    ([-2, -3], [-3, -2]), ([1, 1, 1], [1, 1, 1]),
    ([30, -30, 0, 0], [0, 0, 0, 0]),
])
def test_examples_and_zeros(nums, expected):
    assert Solution().productExceptSelf(nums[:]) == expected


def test_exhaustive_small_arrays():
    for n in range(2, 6):
        for values in product((-2, -1, 0, 1, 2), repeat=n):
            expected = [prod(values[:i] + values[i + 1:]) for i in range(n)]
            assert Solution().productExceptSelf(list(values)) == expected


def test_maximum_length():
    nums = [1] * 100000
    nums[54321] = -1
    expected = [-1] * 100000
    expected[54321] = 1
    assert Solution().productExceptSelf(nums) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
