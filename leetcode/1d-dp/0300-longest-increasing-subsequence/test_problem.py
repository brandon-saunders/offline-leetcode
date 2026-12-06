from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([10, 9, 2, 5, 3, 7, 101, 18], 4, id="example-1"),
    param([0, 1, 0, 3, 2, 3], 4, id="example-2"),
    param([7, 7, 7, 7, 7, 7, 7], 1, id="example-3"),
    param([0], 1, id="single", marks=hint("One element is an increasing subsequence of length 1.")),
    param([2, 2, 3], 2, id="duplicate-then-larger", marks=hint("Strictly increasing: 2, 2 does not count, so 2, 3 gives 2.")),
    param([3, 1, 2], 2, id="later-start", marks=hint("The best run 1, 2 starts after the first element.")),
    param([4, 10, 4, 3, 8, 9], 3, id="replace-tail", marks=hint("4, 8, 9 (or 3, 8, 9). The 10 must be replaced, not kept.")),
    param([-3, -1, -2, 0], 3, id="negatives", marks=hint("-3, -1, 0 or -3, -2, 0.")),
    param([-10000, 10000], 2, id="value-extremes", marks=hint("The smallest and largest allowed values.")),
    param(list(range(2500)), 2500, id="max-increasing", marks=hint("2,500 increasing values: the whole array.")),
    param(list(range(2500, 0, -1)), 1, id="max-decreasing", marks=hint("2,500 decreasing values: every subsequence of length 2 decreases.")),
    param([1] * 2500, 1, id="max-all-equal", marks=hint("2,500 equal values. Use bisect_left, not bisect_right, so equal values replace instead of append.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus duplicates, negatives, and
    2,500-element increasing, decreasing, and constant arrays.

    - The subsequence must be strictly increasing. Use < in the DP, or bisect_left on tails, so equal values do not extend it.
    - dp[i] is the LIS ending at i; the answer is max(dp), not dp[-1]. Arrays that end on a small value break dp[-1].
    - O(n^2) DP is about 6 million steps at n = 2,500 and passes; tails with binary search is O(n log n).
    """
    assert Solution().lengthOfLIS(nums) == expected


def enumerate_subsequences(nums):
    best = 0
    for mask in range(1 << len(nums)):
        chosen = [value for i, value in enumerate(nums) if mask & (1 << i)]
        if all(a < b for a, b in zip(chosen, chosen[1:])):
            best = max(best, len(chosen))
    return best


def test_short_arrays_against_subsequence_enumeration():
    """Brute-force check: every array of length 1-6 over -1, 0, 1, compared against the longest
    strictly increasing subsequence found by trying every subset. The Message line shows the array.

    - Too large an answer usually means equal values were counted as increasing.
    - With tails, replace the first element >= x. Replacing the first element > x lets duplicates extend the length.
    - Returning dp[-1] instead of max(dp) fails arrays that end with a small value.
    """
    solver = Solution()
    for size in range(1, 7):
        for values in product((-1, 0, 1), repeat=size):
            nums = list(values)
            assert solver.lengthOfLIS(nums) == enumerate_subsequences(nums), nums


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
