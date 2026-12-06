from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("height", "expected"), [
    param([1,8,6,2,5,4,8,3,7], 49, id="example-1"),
    param([1,1], 1, id="example-2"),
    param([0,0], 0, id="two-zeros"),
    param([0,10_000], 0, id="one-zero-line"),
    param([5,0,0,0,5], 20, id="outer-walls-widest"),
    param([1,2,3,4,5], 6, id="rising"),
    param([5,4,3,2,1], 6, id="falling"),
    param([2,100,100,2], 100, id="tall-middle-pair"),
    param([5,1,6,1,5], 20, id="tallest-line-inside"),
])
def test_examples_and_boundaries(height, expected):
    """Examples and edge cases: the two LeetCode examples plus zero heights, rising and falling
    lines, and cases where the best pair is the outer walls or two adjacent tall lines."""
    check(lambda: Solution().maxArea(height[:]), expected, inputs={"height": height})


@pytest.mark.parametrize("seed", range(100))
def test_pairs_oracle(seed):
    """Brute-force check: 100 seeded lists of 2-20 heights in 0-11, compared against the max area
    over every pair (i, j)."""
    rng = Random(seed)
    height = [rng.randrange(12) for _ in range(rng.randint(2, 20))]
    expected = max((j-i) * min(height[i], height[j])
                   for i in range(len(height)) for j in range(i+1, len(height)))
    check(lambda: Solution().maxArea(height), expected, inputs={"height": height})


def test_maximum_length_and_height():
    """Performance: 100,000 lines all of height 10,000; the answer is 99,999 * 10,000 = 999,990,000."""
    height = [10_000] * 100_000
    check(lambda: Solution().maxArea(height), 999_990_000, inputs={"height": height})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
