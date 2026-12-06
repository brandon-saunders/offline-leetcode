from copy import deepcopy
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("args", "expected"), [
    param(([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7], id="example-1"),
    param(([1], 1), [1], id="example-2"),
    param(([5, 5, 1], 2), [5, 5], id="equal-values", marks=hint("Equal maxima: after the first 5 leaves, the second 5 must still be the max of the window [5, 1].")),
    param(([9, 8, 7, 6], 2), [9, 8, 7], id="strictly-falling", marks=hint("Falling values: the max of each window is its first element, which must drop out when the window passes it.")),
    param(([-4, -2, -5], 2), [-2, -2], id="all-negative", marks=hint("All values are negative; do not start the running max at 0.")),
    param(([3, 1, 2], 1), [3, 1, 2], id="k-equals-one", marks=hint("k = 1: each window is a single element, so the output equals nums.")),
    param(([3, 1, 2], 3), [3], id="k-equals-n", marks=hint("k = len(nums): one window, so the output is a single max.")),
])
def test_examples_and_boundaries(args, expected):
    """Examples and edge cases: the two LeetCode examples plus equal values, a falling array, all negative
    values, k = 1, and k = len(nums). The output has len(nums) - k + 1 values.

    - Keep a deque of indices with falling values. Before using the front, pop it if its index is <= right - k.
    - Pop from the back while nums[back] <= nums[right]; the new value is at least as big and stays longer.
    - Start writing output once right >= k - 1. Earlier windows are not full and must not be recorded.
    """
    result = Solution().maxSlidingWindow(*deepcopy(args))
    assert result == expected


def oracle(nums, k):
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]


@pytest.mark.parametrize("seed", range(160))
def test_generated_against_small_oracle(seed):
    """Brute-force check: 160 random arrays of 1-30 values from -10 to 10 with a random k from 1 to len(nums),
    compared against max(nums[i:i + k]) for each window. The Message line shows (nums, k).

    - Store indices in the deque, not values. With values alone you cannot tell when the front left the window.
    - If a window's max is too large, the front was not removed when it fell out; check the right - k comparison.
    - If the output length is wrong, check the right >= k - 1 condition for recording.
    """
    rng = Random(seed)
    nums = [rng.randint(-10, 10) for _ in range(rng.randint(1, 30))]
    args = (nums, rng.randint(1, len(nums)))
    expected = oracle(*args)
    result = Solution().maxSlidingWindow(*deepcopy(args))
    assert result == expected, repr(args)


def test_large_structure():
    """Performance: 100,000 values (10000 down to 1, repeated 10 times) with k = 50,000;
    every window max is 10,000.

    - Calling max() on each window is O(n * k), about 2.5 billion steps here. A monotonic deque is O(n).
    - A heap with lazy removal, O(n log n), also passes; a sorted list with list.remove does not.
    """
    nums = list(range(10_000, 0, -1)) * 10
    assert Solution().maxSlidingWindow(nums, 50_000) == [10_000] * 50_001


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
