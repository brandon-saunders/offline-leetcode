from collections import deque
from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(('nums', 'expected'), [
    ([2,3,1,1,4], 2), ([2,3,0,1,4], 2), ([0], 0), ([1000], 0),
    ([1,0], 1), ([2,1,0], 1), ([2,3,0,0,1], 2),
    ([1] * 10000, 9999), ([1000] * 10000, 10),
])
def test_examples_and_boundaries(nums, expected):
    assert Solution().jump(nums[:]) == expected


def test_small_reachable_arrays():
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
                assert Solution().jump(list(nums)) == expected, nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
