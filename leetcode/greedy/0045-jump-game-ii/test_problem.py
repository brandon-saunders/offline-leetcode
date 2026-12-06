from collections import deque
from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('nums', 'expected'), [
    param([2,3,1,1,4], 2, id="example-1"),
    param([2,3,0,1,4], 2, id="example-2"),
    param([0], 0, id="single-zero"),
    param([1000], 0, id="single-large"),
    param([1,0], 1, id="two-elements"),
    param([2,1,0], 1, id="overshoot-to-end"),
    param([2,3,0,0,1], 2, id="skip-zeros"),
    param([1] * 10000, 9999, id="all-ones-10000"),
    param([1000] * 10000, 10, id="all-1000-10000"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus a single element, short arrays, a jump
    that must avoid zeros, and two 10,000-element arrays."""
    check(lambda: Solution().jump(nums[:]), expected, inputs={"nums": nums})


def test_small_reachable_arrays():
    """Brute-force check: every array of length 1-6 with values 0-2 whose end is reachable, compared
    against a BFS over indices."""
    for n in range(1, 7):
        for nums in product(range(3), repeat=n):
            queue = deque([(0, 0)])
            seen = {0}
            expected = None
            while queue:
                i, distance = queue.popleft()
                if i == n - 1:
                    expected = distance
                    break
                for j in range(i + 1, min(n, i + nums[i] + 1)):
                    if j not in seen:
                        seen.add(j)
                        queue.append((j, distance + 1))
            if expected is not None:
                check(lambda: Solution().jump(list(nums)), expected, inputs={"nums": list(nums)})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
