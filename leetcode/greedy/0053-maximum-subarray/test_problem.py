from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(('nums', 'expected'), [
    ([-2,1,-3,4,-1,2,1,-5,4], 6), ([1], 1), ([5,4,-1,7,8], 23),
    ([-10000], -10000), ([-5,-1,-3], -1), ([0,0,0], 0),
    ([4,-10,5], 5), ([10000] * 100000, 1000000000),
    ([-10000] * 100000, -10000),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().maxSubArray(nums[:]) == expected


def test_exhaustive_subarrays():
    for n in range(1, 7):
        for nums in product((-2, 0, 3), repeat=n):
            expected = max(sum(nums[i:j]) for i in range(n) for j in range(i + 1, n + 1))
            assert Solution().maxSubArray(list(nums)) == expected, nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
