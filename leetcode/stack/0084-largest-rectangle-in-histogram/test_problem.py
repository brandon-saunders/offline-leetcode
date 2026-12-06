from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('heights', 'expected'), [
    param([2,1,5,6,2,3], 10, id="example-1"),
    param([2,4], 4, id="example-2"),
    param([0], 0, id="single-zero", marks=hint("One bar of height 0 has area 0.")),
    param([10000], 10000, id="single-tall", marks=hint("One bar: the area is its height times width 1.")),
    param([2,2,2], 6, id="equal-heights", marks=hint("Equal bars form one rectangle of width 3; popping on ties must not lose the left extent.")),
    param([2,0,2], 2, id="zero-splits", marks=hint("The 0 bar splits the histogram; no rectangle crosses it.")),
    param([2,1,2], 3, id="short-bar-spans-all", marks=hint("The short middle bar extends under both neighbors: 1 * 3 = 3.")),
    param([5,4,3,2,1], 9, id="falling", marks=hint("Falling heights: height 3 over width 3 gives 9; each popped bar extends left to where its run started.")),
    param([1,2,3,4,5], 9, id="rising", marks=hint("Rising heights: nothing pops during the scan, so the bars left on the stack must be flushed at the end.")),
    param([4,2,0,3,2,5], 6, id="zero-in-middle", marks=hint("The best rectangle is height 2 over [3, 2, 5], to the right of the 0.")),
])
def test_examples_and_stack_boundaries(heights, expected):
    """Examples and edge cases: the two LeetCode examples plus single bars, equal heights, a zero bar,
    a short bar that spans everything, falling and rising heights, and a zero in the middle.

    - Keep a stack of increasing heights with their start index. When a shorter bar comes, pop and compute height * (i - start).
    - The current bar's start is the start of the last bar it popped, not its own index; otherwise it cannot extend left.
    - Flush the stack at the end (a trailing 0 sentinel does this), or rising histograms return too little.
    """
    assert Solution().largestRectangleArea(heights[:]) == expected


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
    best min-height * width over every pair of ends. The Message line shows the heights.

    - Ties are common with heights 0-11. Use the same comparison (< or <=) every time, and carry the popped start forward.
    - Width after a pop is i - start of the popped bar (or i - stack[-1] - 1 with an index stack); off by one here gives wrong areas.
    - Bars still on the stack at the end extend to len(heights).
    """
    rng = Random(84)
    solver = Solution()
    for _ in range(250):
        heights = [rng.randrange(12) for _ in range(rng.randint(1, 35))]
        assert solver.largestRectangleArea(heights[:]) == brute(heights), heights


def test_large_plateau_and_monotonic():
    """Performance: 100,000 bars of height 10000 (area 10**9), 100,000 zeros (area 0), and heights 1..10000
    rising and falling (best is height * (10001 - height)).

    - Expanding left and right from every bar is O(n^2) on a plateau. A monotonic stack pushes and pops each bar once.
    - Divide and conquer on the minimum bar is O(n^2) on sorted input; use the stack.
    """
    solver = Solution()
    assert solver.largestRectangleArea([10000] * 100000) == 1000000000
    assert solver.largestRectangleArea([0] * 100000) == 0
    increasing = list(range(1, 10001))
    expected = max(height * (10001 - height) for height in increasing)
    assert solver.largestRectangleArea(increasing[:]) == expected
    assert solver.largestRectangleArea(increasing[::-1]) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
