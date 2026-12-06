from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("height", "expected"), [
    param([0,1,0,2,1,0,1,3,2,1,2,1], 6, id="example-1"),
    param([4,2,0,3,2,5], 9, id="example-2"),
    param([0], 0, id="single-bar"),
    param([100_000], 0, id="single-tall-bar"),
    param([3,1], 0, id="two-bars"),
    param([1,2,3,4], 0, id="rising"),
    param([4,3,2,1], 0, id="falling"),
    param([2,2,2,2], 0, id="flat"),
    param([3,0,3], 3, id="single-pit"),
    param([5,0,1,0,5], 14, id="bump-in-basin"),
    param([5,4,1,2], 1, id="right-wall-is-last-bar"),
    param([2,1,4,5], 1, id="left-wall-is-first-bar"),
    param([0,3,0,0], 0, id="peak-no-basin"),
])
def test_examples_and_basins(height, expected):
    """Examples and edge cases: the two LeetCode examples plus small shapes
    (single bar, rising, falling, flat, one pit, walls at the array ends)."""
    check(lambda: Solution().trap(height[:]), expected, inputs={"height": height})


def test_exhaustive_small_profiles():
    """Brute-force check: every profile of length 1-6 with heights 0-2, compared against
    min(left max, right max) - height summed per bar."""
    for n in range(1, 7):
        for heights in product(range(3), repeat=n):
            expected = sum(min(max(heights[:i+1]), max(heights[i:])) - value
                           for i, value in enumerate(heights))
            height = list(heights)
            check(lambda: Solution().trap(height), expected, inputs={"height": height})


def test_maximum_basin():
    """Performance: 20,000 bars forming one wide basin; the answer is 1,999,800,000."""
    heights = [100_000] + [0] * 19_998 + [100_000]
    check(lambda: Solution().trap(heights), 1_999_800_000, inputs={"height": heights})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
