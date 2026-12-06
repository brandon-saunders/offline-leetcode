from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('heights', 'expected'), [
    param([2,1,5,6,2,3], 10, id="example-1"),
    param([2,4], 4, id="example-2"),
    param([0], 0, id="single-zero"),
    param([10000], 10000, id="single-tall"),
    param([2,2,2], 6, id="equal-heights"),
    param([2,0,2], 2, id="zero-splits"),
    param([2,1,2], 3, id="short-bar-spans-all"),
    param([5,4,3,2,1], 9, id="falling"),
    param([1,2,3,4,5], 9, id="rising"),
    param([4,2,0,3,2,5], 6, id="zero-in-middle"),
])
def test_examples_and_stack_boundaries(heights, expected):
    """Examples and edge cases: the two LeetCode examples plus single bars, equal heights, a zero bar,
    a short bar that spans everything, falling and rising heights, and a zero in the middle."""
    check(lambda: Solution().largestRectangleArea(heights[:]), expected, inputs={"heights": heights})


def brute(heights):
    best = 0
    for left in range(len(heights)):
        minimum = heights[left]
        for right in range(left, len(heights)):
            minimum = min(minimum, heights[right])
            best = max(best, minimum * (right - left + 1))
    return best


def test_seeded_histograms():
    """Brute-force check: 250 random histograms of 1-35 bars with heights 0-11, compared against the
    best min-height * width over every pair of ends."""
    rng = Random(84)
    solver = Solution()
    for _ in range(250):
        heights = [rng.randrange(12) for _ in range(rng.randint(1, 35))]
        check(lambda: solver.largestRectangleArea(heights[:]), brute(heights), inputs={"heights": heights})


def test_large_plateau_and_monotonic():
    """Performance: 100,000 bars of height 10000 (area 10**9), 100,000 zeros (area 0), and heights 1..10000
    rising and falling (best is height * (10001 - height))."""
    solver = Solution()
    increasing = list(range(1, 10001))
    best = max(height * (10001 - height) for height in increasing)
    for heights, expected in [
        ([10000] * 100000, 1000000000),
        ([0] * 100000, 0),
        (increasing, best),
        (increasing[::-1], best),
    ]:
        check(lambda: solver.largestRectangleArea(heights[:]), expected, inputs={"heights": heights})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
