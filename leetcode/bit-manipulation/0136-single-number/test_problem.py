import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        param([2, 2, 1], 1, id="example-1"),
        param([4, 1, 2, 1, 2], 4, id="example-2"),
        param([1], 1, id="example-3"),
        param([0], 0, id="single-zero", marks=hint("The single number can be 0; do not treat 0 as 'not found'.")),
        param([-7], -7, id="single-negative", marks=hint("A lone negative value comes back unchanged.")),
        param([-1, 0, -1], 0, id="zero-is-single", marks=hint("The pairs are -1 and the single is 0, so the answer is 0.")),
        param([0, -30000, 30000, 0, 30000], -30000, id="extreme-values", marks=hint("The single is the minimum value -30000; pairs of 0 and 30000 cancel.")),
    ],
)
def test_examples_and_signs(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus single 0, negative values, and the
    value bounds -30000 and 30000.

    - XOR every value into an accumulator that starts at 0; pairs cancel and the single remains. Starting at nums[0] and then XORing all of nums cancels nums[0] too.
    - Negative numbers work with Python's ^ as is; do not mask to 32 bits or take abs().
    - Sorting or a set also works but is not O(1) extra space.
    """
    assert Solution().singleNumber(nums) == expected


def test_shuffled_pairs():
    """Brute-force check: 100 shuffled arrays of up to 159 values in [-30000, 30000] where every value but
    one appears twice. The Message line shows the array.

    - Pairs are not adjacent after the shuffle; comparing nums[i] with nums[i + 1] without sorting misses them.
    - The single value can sit anywhere, including the first or last position.
    """
    rng = random.Random(136)
    solve = Solution().singleNumber
    for _ in range(100):
        values = rng.sample(range(-30000, 30001), rng.randint(1, 80))
        unique, *paired = values
        nums = [unique] + paired + paired
        rng.shuffle(nums)
        assert solve(nums) == unique, repr(nums)


def test_near_maximum_length():
    """Performance: 29,999 values, pairs of -14999..-1 plus a single 30000 at the front.

    - XOR in one pass is O(n). Calling nums.count(x) for each x is O(n^2), about 9 * 10^8 steps here.
    """
    nums = [30000] + list(range(-14999, 0)) * 2
    assert len(nums) == 29999
    assert Solution().singleNumber(nums) == 30000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
