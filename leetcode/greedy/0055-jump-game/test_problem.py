from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('nums', 'expected'), [
    param([2,3,1,1,4], True, id="example-1"),
    param([3,2,1,0,4], False, id="example-2"),
    param([0], True, id="single-zero", marks=hint("You start on the last index, so it is reachable even with a 0.")),
    param([0,100000], False, id="zero-start", marks=hint("A 0 at index 0 means you cannot move; the big value after it is never used.")),
    param([2,0,0], True, id="zero-at-end", marks=hint("Index 0 jumps straight to the last index. A 0 on the last index does not block anything.")),
    param([1,0,1], False, id="stuck-on-zero", marks=hint("You can only reach index 1, which is 0, so the end is out of reach.")),
    param([2,3,0,0,1], True, id="jump-over-zeros", marks=hint("Index 1 (value 3) reaches past the zeros to the end.")),
    param([1] * 10000, True, id="all-ones-10000", marks=hint("10,000 one-step jumps reach the end. An O(n^2) or recursive approach is slow or too deep here.")),
    param([1] * 9998 + [0,1], False, id="blocked-near-end-10000", marks=hint("Every jump is 1 and the second-to-last value is 0, so the last index is unreachable.")),
    param([100000] + [0] * 9999, True, id="one-big-jump", marks=hint("The first value alone reaches the end, so all the zeros after it do not matter.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus zeros at the start, middle, and end, and
    three 10,000-element arrays. The result must be the bool True or False.

    - Track the farthest reachable index. If i > farthest, return False; you are stuck before i.
    - A 0 on the last index is fine. Do not return False just because nums[-1] == 0.
    - Return a real bool; the test uses `is`, so 1 or 0 fails.
    """
    assert Solution().canJump(nums[:]) is expected


def test_exhaustive_reachability():
    """Brute-force check: every array of length 1-7 with values 0-2, compared against marking every
    index reachable from index 0. The Message line shows the array that broke.

    - Update farthest = max(farthest, i + nums[i]) at each reachable index, not just at i = 0.
    - A jump can land anywhere from i + 1 to i + nums[i], not only exactly on i + nums[i].
    """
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
