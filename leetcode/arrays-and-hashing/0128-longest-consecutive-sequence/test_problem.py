from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "expected"), [
    param([100, 4, 200, 1, 3, 2], 4, id="example-1"), param([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9, id="example-2"),
    param([1, 0, 1, 2], 3, id="example-3"),
    param([], 0, id="empty"),
    param([5], 1, id="single"),
    param([2, 2, 2], 1, id="all-duplicates"),
    param([-3, -1, -2, 0, 2], 4, id="negatives"),
    param([1, 3, 5], 1, id="no-neighbors"),
    param([-10**9, 10**9], 1, id="extreme-values"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus an empty list, one element, all
    duplicates, negatives, no neighbors, and extreme values."""
    check(lambda: Solution().longestConsecutive(nums[:]), expected, inputs={"nums": nums})


def test_generated_against_sorted_runs():
    """Brute-force check: 200 random lists of 0-99 values from -30 to 30 (many duplicates), compared against
    sorting the distinct values and measuring runs."""
    rng = Random(128)
    for _ in range(200):
        nums = [rng.randrange(-30, 31) for _ in range(rng.randrange(100))]
        ordered = sorted(set(nums))
        best = current = 0
        for i, value in enumerate(ordered):
            current = current + 1 if i and value == ordered[i - 1] + 1 else 1
            best = max(best, current)
        check(lambda: Solution().longestConsecutive(nums), best, inputs={"nums": nums})


def test_long_run_and_duplicate_starts():
    """Performance: 100,000 values 99,999 down to 0 (one run of 100,000), then 50,000 zeros plus 0..49,999
    (one run of 50,000 with the start value repeated 50,000 times)."""
    descending = list(range(99999, -1, -1))
    check(lambda: Solution().longestConsecutive(descending), 100000, inputs={"nums": descending})
    nums = [0] * 50000 + list(range(50000))
    check(lambda: Solution().longestConsecutive(nums), 50000, inputs={"nums": nums})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
