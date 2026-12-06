from itertools import product
from math import prod

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3, 4], [24, 12, 8, 6], id="example-1"), param([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0], id="example-2"),
    param([0, 0], [0, 0], id="two-zeros"),
    param([0, 5], [5, 0], id="zero-first"),
    param([5, 0], [0, 5], id="zero-last"),
    param([-2, -3], [-3, -2], id="two-negatives"),
    param([1, 1, 1], [1, 1, 1], id="all-ones"),
    param([30, -30, 0, 0], [0, 0, 0, 0], id="two-zeros-with-extremes"),
])
def test_examples_and_zeros(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus one or two zeros at different positions,
    two negatives, and all ones."""
    check(lambda: Solution().productExceptSelf(nums[:]), expected, inputs={"nums": nums})


def test_exhaustive_small_arrays():
    """Brute-force check: every array of length 2-5 built from {-2, -1, 0, 1, 2}, compared against
    multiplying all other elements directly."""
    for n in range(2, 6):
        for values in product((-2, -1, 0, 1, 2), repeat=n):
            expected = [prod(values[:i] + values[i + 1:]) for i in range(n)]
            nums = list(values)
            check(lambda: Solution().productExceptSelf(nums), expected, inputs={"nums": nums})


def test_maximum_length():
    """Performance: 100,000 values (the limit), all 1 except one -1 at index 54,321; every answer is -1
    except 1 at that index."""
    nums = [1] * 100000
    nums[54321] = -1
    expected = [-1] * 100000
    expected[54321] = 1
    check(lambda: Solution().productExceptSelf(nums), expected, inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
