from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(('heights', 'expected'), [
    ([2,1,5,6,2,3], 10), ([2,4], 4), ([0], 0), ([10000], 10000),
    ([2,2,2], 6), ([2,0,2], 2), ([2,1,2], 3), ([5,4,3,2,1], 9),
    ([1,2,3,4,5], 9), ([4,2,0,3,2,5], 6),
])
def test_examples_and_stack_boundaries(heights, expected):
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
    rng = Random(84)
    solver = Solution()
    for _ in range(250):
        heights = [rng.randrange(12) for _ in range(rng.randint(1, 35))]
        assert solver.largestRectangleArea(heights[:]) == brute(heights), heights


def test_large_plateau_and_monotonic():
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
