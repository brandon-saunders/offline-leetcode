from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(("height", "expected"), [
    ([0,1,0,2,1,0,1,3,2,1,2,1], 6),
    ([4,2,0,3,2,5], 9),
    ([0], 0),
    ([100_000], 0),
    ([3,1], 0),
    ([1,2,3,4], 0),
    ([4,3,2,1], 0),
    ([2,2,2,2], 0),
    ([3,0,3], 3),
    ([5,0,1,0,5], 14),
    ([5,4,1,2], 1),
    ([2,1,4,5], 1),
    ([0,3,0,0], 0),
])
def test_examples_and_basins(height, expected):
    assert Solution().trap(height[:]) == expected


def test_exhaustive_small_profiles():
    for n in range(1, 7):
        for heights in product(range(3), repeat=n):
            expected = sum(min(max(heights[:i+1]), max(heights[i:])) - value
                           for i, value in enumerate(heights))
            assert Solution().trap(list(heights)) == expected, heights


def test_maximum_basin():
    heights = [100_000] + [0] * 19_998 + [100_000]
    assert Solution().trap(heights) == 1_999_800_000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
