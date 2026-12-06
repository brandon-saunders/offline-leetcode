from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "target"), [
    param([2, 7, 11, 15], 9, id="example-1"), param([3, 2, 4], 6, id="example-2"), param([3, 3], 6, id="example-3"),
    param([0, 4, 3, 0], 0, id="two-zeros", marks=hint("The pair is the two 0s at indices 0 and 3; a single 0 must not pair with itself.")),
    param([-3, 4, 3, 90], 0, id="negative-complement", marks=hint("-3 + 3 = 0; the complement of a negative number is positive.")),
    param([-10**9, 10**9], 0, id="extreme-values", marks=hint("The smallest and largest allowed values sum to 0.")),
    param([3, 2, 5], 7, id="pair-at-end", marks=hint("The pair is the last two elements, 2 + 5; 3 has no partner.")),
])
def test_examples_and_boundaries(nums, target):
    """Examples and edge cases: the three LeetCode examples plus two zeros, a negative complement,
    extreme values, and a pair at the end. Indices may come back in either order.

    - Check whether target - num is in the map before storing num, so an element never pairs with itself (example 2: 3 + 3 with one 3).
    - Store each value's index, not the value; return two indices, not the two numbers.
    - A map built from the whole list first keeps the last index of duplicates; then [3, 3] needs care so both indices differ.
    """
    check(nums, target)


def check(nums, target):
    result = Solution().twoSum(nums[:], target)
    assert len(result) == 2
    a, b = result
    assert isinstance(a, int) and isinstance(b, int)
    assert 0 <= a < len(nums) and 0 <= b < len(nums)
    assert a != b
    assert nums[a] + nums[b] == target


def test_deterministic_unique_pairs():
    """Brute-force check: 120 random lists of 2-13 values from -30 to 30 whose target has exactly one
    valid pair (checked by testing every pair).

    - Duplicates and zeros are common here; check the complement before inserting the current value.
    - The result must be two distinct, in-range int indices whose values sum to target.
    - If a sorted two-pointer approach is used, map the sorted positions back to the original indices.
    """
    rng = Random(1)
    checked = 0
    while checked < 120:
        nums = [rng.randrange(-30, 31) for _ in range(rng.randrange(2, 14))]
        a, b = rng.sample(range(len(nums)), 2)
        target = nums[a] + nums[b]
        pairs = [(i, j) for i in range(len(nums)) for j in range(i + 1, len(nums))
                 if nums[i] + nums[j] == target]
        if len(pairs) == 1:
            check(nums, target)
            checked += 1


def test_maximum_length():
    """Performance: 10,000 values (the limit), where the only pair is 9999 and -10^9 at the very end.

    - One pass with a hash map is O(n) and passes; checking every pair is O(n^2), about 5 * 10^7 checks.
    - Searching the rest of the list with list.index or `in` on a list is also O(n) per element.
    """
    check(list(range(1, 10000)) + [-10**9], -10**9 + 9999)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
