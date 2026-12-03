from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(('nums', 'expected'), [
    ([2,3,1,1,4], True), ([3,2,1,0,4], False), ([0], True),
    ([0,100000], False), ([2,0,0], True), ([1,0,1], False),
    ([2,3,0,0,1], True), ([1] * 10000, True),
    ([1] * 9998 + [0,1], False), ([100000] + [0] * 9999, True),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().canJump(nums[:]) is expected


def test_exhaustive_reachability():
    for n in range(1, 8):
        for nums in product(range(3), repeat=n):
            reachable = {0}
            for i in range(n):
                if i in reachable:
                    reachable.update(range(i + 1, min(n, i + nums[i] + 1)))
            assert Solution().canJump(list(nums)) is (n - 1 in reachable), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
