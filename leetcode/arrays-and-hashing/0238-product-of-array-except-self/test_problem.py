from itertools import product
from math import prod

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 3, 4], [24, 12, 8, 6], id="example-1"), param([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0], id="example-2"),
    param([0, 0], [0, 0], id="two-zeros", marks=hint("Every product skips one 0 but includes the other, so all answers are 0.")),
    param([0, 5], [5, 0], id="zero-first", marks=hint("The 0's own slot gets the product of the rest (5); dividing the total by 0 fails here.")),
    param([5, 0], [0, 5], id="zero-last", marks=hint("Same as above with the 0 at the end; the suffix pass must reach index 0.")),
    param([-2, -3], [-3, -2], id="two-negatives", marks=hint("With two elements, each answer is simply the other element.")),
    param([1, 1, 1], [1, 1, 1], id="all-ones", marks=hint("All products are 1; the prefix and suffix must start at 1, not 0.")),
    param([30, -30, 0, 0], [0, 0, 0, 0], id="two-zeros-with-extremes", marks=hint("Two zeros make every answer 0, even at the 0 positions.")),
])
def test_examples_and_zeros(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus one or two zeros at different positions,
    two negatives, and all ones.

    - answer[i] = (product of nums[:i]) * (product of nums[i + 1:]); store the running prefix before multiplying in nums[i].
    - Do not divide the total product by nums[i]; it fails whenever nums contains a 0.
    - Start both running products at 1 and run the suffix pass from n - 1 down to 0 inclusive.
    """
    assert Solution().productExceptSelf(nums[:]) == expected


def test_exhaustive_small_arrays():
    """Brute-force check: every array of length 2-5 built from {-2, -1, 0, 1, 2}, compared against
    multiplying all other elements directly. The Message line shows the array.

    - Arrays with exactly one 0 need the product of the others at the 0's index and 0 elsewhere.
    - Updating the running product before storing it (left *= nums[i]; answer[i] = left) includes nums[i] itself.
    - Sign mistakes show up with an odd number of negatives; check the product is not taken with abs().
    """
    for n in range(2, 6):
        for values in product((-2, -1, 0, 1, 2), repeat=n):
            expected = [prod(values[:i] + values[i + 1:]) for i in range(n)]
            assert Solution().productExceptSelf(list(values)) == expected, repr(values)


def test_maximum_length():
    """Performance: 100,000 values (the limit), all 1 except one -1 at index 54,321; every answer is -1
    except 1 at that index.

    - Two passes (prefix, then suffix) are O(n) and pass; multiplying all other elements for each index is O(n^2).
    - Building a new list slice per index (nums[:i] + nums[i + 1:]) is also O(n) per index.
    """
    nums = [1] * 100000
    nums[54321] = -1
    expected = [-1] * 100000
    expected[54321] = 1
    assert Solution().productExceptSelf(nums) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
