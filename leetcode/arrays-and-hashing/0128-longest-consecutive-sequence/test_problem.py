from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([100, 4, 200, 1, 3, 2], 4, id="example-1"), param([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9, id="example-2"),
    param([1, 0, 1, 2], 3, id="example-3"),
    param([], 0, id="empty", marks=hint("No numbers means no run, so the answer is 0.")),
    param([5], 1, id="single", marks=hint("One number is a run of length 1.")),
    param([2, 2, 2], 1, id="all-duplicates", marks=hint("Repeats do not extend a run; three 2s are a run of length 1.")),
    param([-3, -1, -2, 0, 2], 4, id="negatives", marks=hint("-3, -2, -1, 0 is a run of 4 that crosses zero; 2 stands alone.")),
    param([1, 3, 5], 1, id="no-neighbors", marks=hint("Gaps of 2 everywhere, so the longest run is 1.")),
    param([-10**9, 10**9], 1, id="extreme-values", marks=hint("Values at both limits; a counting array sized by the value range is far too big.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus an empty list, one element, all
    duplicates, negatives, no neighbors, and extreme values.

    - Return 0 for an empty list; starting the best length at 1 is wrong there.
    - Put the numbers in a set first so duplicates do not count twice toward a run.
    - Start counting only at values whose value - 1 is not in the set, then walk up while value + 1 is in it.
    """
    assert Solution().longestConsecutive(nums[:]) == expected


def test_generated_against_sorted_runs():
    """Brute-force check: 200 random lists of 0-99 values from -30 to 30 (many duplicates), compared against
    sorting the distinct values and measuring runs. The Message line shows the list.

    - If you sort instead of using a set, skip equal neighbors without resetting the current run.
    - Update the best length inside the loop or after the last run; checking only when a run breaks misses a run at the end.
    """
    rng = Random(128)
    for _ in range(200):
        nums = [rng.randrange(-30, 31) for _ in range(rng.randrange(100))]
        ordered = sorted(set(nums))
        best = current = 0
        for i, value in enumerate(ordered):
            current = current + 1 if i and value == ordered[i - 1] + 1 else 1
            best = max(best, current)
        assert Solution().longestConsecutive(nums) == best, repr(nums)


def test_long_run_and_duplicate_starts():
    """Performance: 100,000 values 99,999 down to 0 (one run of 100,000), then 50,000 zeros plus 0..49,999
    (one run of 50,000 with the start value repeated 50,000 times).

    - Loop over the set, not over nums; looping over nums walks the run once for each duplicate 0, about 50,000 * 50,000 steps.
    - Walking up from every value instead of only from run starts (value - 1 not in the set) is O(n^2).
    """
    assert Solution().longestConsecutive(list(range(99999, -1, -1))) == 100000
    nums = [0] * 50000 + list(range(50000))
    assert Solution().longestConsecutive(nums) == 50000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
