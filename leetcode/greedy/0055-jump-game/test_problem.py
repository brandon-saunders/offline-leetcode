from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('nums', 'expected'), [
    param([2,3,1,1,4], True, id="example-1"),
    param([3,2,1,0,4], False, id="example-2"),
    param([0], True, id="single-zero"),
    param([0,100000], False, id="zero-start"),
    param([2,0,0], True, id="zero-at-end"),
    param([1,0,1], False, id="stuck-on-zero"),
    param([2,3,0,0,1], True, id="jump-over-zeros"),
    param([1] * 10000, True, id="all-ones-10000"),
    param([1] * 9998 + [0,1], False, id="blocked-near-end-10000"),
    param([100000] + [0] * 9999, True, id="one-big-jump"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus zeros at the start, middle, and end, and
    three 10,000-element arrays. The result must be the bool True or False."""
    check(lambda: Solution().canJump(nums[:]), expected, inputs={"nums": nums})


def test_exhaustive_reachability():
    """Brute-force check: every array of length 1-7 with values 0-2, compared against marking every
    index reachable from index 0."""
    for n in range(1, 8):
        for nums in product(range(3), repeat=n):
            reachable = {0}
            for i in range(n):
                if i in reachable:
                    reachable.update(range(i + 1, min(n, i + nums[i] + 1)))
            check(lambda: Solution().canJump(list(nums)), n - 1 in reachable, inputs={"nums": list(nums)})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
