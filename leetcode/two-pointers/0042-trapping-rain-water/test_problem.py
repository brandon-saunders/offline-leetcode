from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("height", "expected"), [
    param([0,1,0,2,1,0,1,3,2,1,2,1], 6, id="example-1"),
    param([4,2,0,3,2,5], 9, id="example-2"),
    param([0], 0, id="single-bar", marks=hint("One bar has no walls on either side, so it holds 0.")),
    param([100_000], 0, id="single-tall-bar", marks=hint("A tall lone bar still holds 0.")),
    param([3,1], 0, id="two-bars", marks=hint("Two bars have no gap between them, so nothing is trapped.")),
    param([1,2,3,4], 0, id="rising", marks=hint("Strictly rising: no bar has a taller wall on its right.")),
    param([4,3,2,1], 0, id="falling", marks=hint("Strictly falling: no bar has a taller wall on its left.")),
    param([2,2,2,2], 0, id="flat", marks=hint("Equal heights trap nothing; ties must not add water.")),
    param([3,0,3], 3, id="single-pit", marks=hint("Smallest real basin: one pit between equal walls.")),
    param([5,0,1,0,5], 14, id="bump-in-basin", marks=hint("A bump inside a basin is still under water, so the level is set by the outer walls.")),
    param([5,4,1,2], 1, id="right-wall-is-last-bar", marks=hint("The only right wall is the last bar.")),
    param([2,1,4,5], 1, id="left-wall-is-first-bar", marks=hint("The only left wall is the first bar.")),
    param([0,3,0,0], 0, id="peak-no-basin", marks=hint("A peak with nothing taller on either side holds 0.")),
])
def test_examples_and_basins(height, expected):
    """Examples and edge cases: the two LeetCode examples plus small shapes
    (single bar, rising, falling, flat, one pit, walls at the array ends).

    - Water above bar i is min(tallest bar on its left, tallest bar on its right) - height[i]. Check that both maxima include every bar on that side, the first and last bars too.
    - A bar taller than one of its walls holds 0, not a negative amount.
    - Loops that assume at least 3 bars can crash or skip work on inputs of length 1 or 2.
    """
    assert Solution().trap(height[:]) == expected


def test_exhaustive_small_profiles():
    """Brute-force check: every profile of length 1-6 with heights 0-2, compared against
    min(left max, right max) - height summed per bar. The Message line shows the profile that broke.

    - Run the failing profile in the -d debug block and compare the water at each bar by hand.
    - Ties (equal walls, plateaus) are the usual cause; check < versus <= when moving pointers or popping a stack.
    - Bars of height 0 at either end hold nothing and are not walls.
    """
    for n in range(1, 7):
        for heights in product(range(3), repeat=n):
            expected = sum(min(max(heights[:i+1]), max(heights[i:])) - value
                           for i, value in enumerate(heights))
            assert Solution().trap(list(heights)) == expected, heights


def test_maximum_basin():
    """Performance: 20,000 bars forming one wide basin; the answer is 1,999,800,000.

    - Rescanning left and right for every bar is O(n^2); use two pointers or prefix/suffix max arrays for O(n).
    - A hard-coded cap or a width/height mix-up shows up here as a wrong total.
    """
    heights = [100_000] + [0] * 19_998 + [100_000]
    assert Solution().trap(heights) == 1_999_800_000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
