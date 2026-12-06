from collections import deque
from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('nums', 'expected'), [
    param([2,3,1,1,4], 2, id="example-1"),
    param([2,3,0,1,4], 2, id="example-2"),
    param([0], 0, id="single-zero", marks=hint("You start on the last index, so 0 jumps are needed.")),
    param([1000], 0, id="single-large", marks=hint("One element is already the end; a big jump value does not add a jump.")),
    param([1,0], 1, id="two-elements", marks=hint("One jump reaches the last index. The 0 at the end is never jumped from.")),
    param([2,1,0], 1, id="overshoot-to-end", marks=hint("Index 0 reaches the end directly, so the answer is 1, not 2.")),
    param([2,3,0,0,1], 2, id="skip-zeros", marks=hint("Jump to index 1 (value 3) to clear the zeros; jumping farthest from index 0 lands on a 0.")),
    param([1] * 10000, 9999, id="all-ones-10000", marks=hint("Every jump moves one step, so 9,999 jumps. An O(n^2) scan is slow here.")),
    param([1000] * 10000, 10, id="all-1000-10000", marks=hint("Each jump covers 1000 indices, so 10 jumps reach index 9999.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus a single element, short arrays, a jump
    that must avoid zeros, and two 10,000-element arrays.

    - Keep the end of the current jump range and the farthest index reachable from it. Add a jump only when i reaches the current end.
    - Loop i over range(len(nums) - 1), not the full length. Counting a jump at the last index gives one too many.
    - Do not greedily jump to i + nums[i]. Pick the index in range that reaches farthest, or you land on a 0 in skip-zeros.
    """
    assert Solution().jump(nums[:]) == expected


def test_small_reachable_arrays():
    """Brute-force check: every array of length 1-6 with values 0-2 whose end is reachable, compared
    against a BFS over indices. The Message line shows the array that broke.

    - Update the farthest reach from every index inside the current range before deciding the next jump.
    - Arrays with zeros in the middle catch code that jumps exactly nums[i] steps instead of up to nums[i].
    - Length 1 must return 0.
    """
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
