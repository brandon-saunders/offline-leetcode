from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("height", "expected"), [
    param([1,8,6,2,5,4,8,3,7], 49, id="example-1"),
    param([1,1], 1, id="example-2"),
    param([0,0], 0, id="two-zeros", marks=hint("Both lines have height 0, so the area is 0.")),
    param([0,10_000], 0, id="one-zero-line", marks=hint("The shorter line sets the height, so a 0 next to 10,000 still gives 0.")),
    param([5,0,0,0,5], 20, id="outer-walls-widest", marks=hint("The two outer 5s give width 4 * height 5 = 20; the zeros inside do not matter.")),
    param([1,2,3,4,5], 6, id="rising", marks=hint("Strictly rising: heights 2 and 5 (width 3) or 3 and 5 (width 2) give 6. The two ends give only 4.")),
    param([5,4,3,2,1], 6, id="falling", marks=hint("Mirror of rising: heights 5 and 2 or 5 and 3 give 6, found after moving the right pointer inward.")),
    param([2,100,100,2], 100, id="tall-middle-pair", marks=hint("The two 100s are adjacent, width 1, area 100. That beats the outer 2s at width 3 (area 6).")),
    param([5,1,6,1,5], 20, id="tallest-line-inside", marks=hint("The tallest line 6 is in the middle, but the outer 5s at width 4 give 20.")),
])
def test_examples_and_boundaries(height, expected):
    """Examples and edge cases: the two LeetCode examples plus zero heights, rising and falling
    lines, and cases where the best pair is the outer walls or two adjacent tall lines.

    - Area is (right - left) * min(height[left], height[right]). Using max instead of min, or right - left + 1 for width, gives too much.
    - Move the pointer at the shorter line. Moving the taller one can skip the best pair, as in [2,100,100,2].
    - Update the best area before moving a pointer, so the first pair (the two ends) is counted.
    """
    assert Solution().maxArea(height[:]) == expected


@pytest.mark.parametrize("seed", range(100))
def test_pairs_oracle(seed):
    """Brute-force check: 100 seeded lists of 2-20 heights in 0-11, compared against the max area
    over every pair (i, j). The Message line shows the heights that broke.

    - Ties are common here. When both heights are equal, moving either pointer is fine, but the loop must still move one.
    - The loop must run while left < right. Stopping at left < right - 1 skips adjacent pairs.
    - Width is j - i, not j - i + 1.
    """
    rng = Random(seed)
    height = [rng.randrange(12) for _ in range(rng.randint(2, 20))]
    expected = max((j-i) * min(height[i], height[j])
                   for i in range(len(height)) for j in range(i+1, len(height)))
    assert Solution().maxArea(height) == expected, repr(height)


def test_maximum_length_and_height():
    """Performance: 100,000 lines all of height 10,000; the answer is 99,999 * 10,000 = 999,990,000.

    - Checking every pair is O(n^2), about 5 * 10^9 pairs here. Use two pointers from both ends for O(n).
    - With all heights equal the best pair is the two ends. A width off by one gives 1,000,000,000 or 999,980,000.
    """
    assert Solution().maxArea([10_000] * 100_000) == 999_990_000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
