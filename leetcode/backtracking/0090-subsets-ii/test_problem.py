from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def canonical(result):
    normalized = [tuple(sorted(subset)) for subset in result]
    assert len(normalized) == len(set(normalized)), "Duplicate subsets returned"
    return set(normalized)


def expected_subsets(nums):
    return {tuple(sorted(nums[i] for i in range(len(nums)) if mask & (1 << i)))
            for mask in range(1 << len(nums))}


@pytest.mark.parametrize(("nums", "expected"), [
    param([1, 2, 2], [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]], id="example-1"),
    param([0], [[], [0]], id="example-2"),
    param([2, 2, 2], [[], [2], [2, 2], [2, 2, 2]], id="all-equal",
          marks=hint("Three equal values give 4 subsets, one per count of 2s, not 8.")),
    param([-10, 10, -10], [[], [-10], [10], [-10, -10], [-10, 10], [-10, -10, 10]], id="unsorted-duplicates",
          marks=hint("The two -10s are not adjacent. Sort first so the duplicate skip can see them.")),
])
def test_examples_and_multiplicities(nums, expected):
    """Examples and edge cases: the two LeetCode examples plus all-equal values and duplicates that are not
    adjacent. Subsets may come in any order, but each must appear exactly once.

    - Sort nums, then skip nums[i] when i > start and nums[i] == nums[i - 1]. That keeps one branch per distinct value at each depth.
    - Using i > 0 instead of i > start drops subsets like [2, 2] that need the second copy.
    - Record the path at every call (including []), and append a copy, not the path list.
    """
    assert canonical(Solution().subsetsWithDup(nums[:])) == canonical(expected)


@pytest.mark.parametrize("length", range(1, 6))
def test_all_small_inputs(length):
    """Brute-force check: every array of the given length (1-5) over (-1, 0, 1), compared against all index
    subsets as sorted tuples. The Message line shows the array.

    - Inputs are often unsorted, like [1, -1, 1]. Sort before skipping duplicates.
    - "Duplicate subsets returned" means equal values are tried twice at the same depth.
    - One solver handles many arrays in a row. Keep the result list local to each call.
    """
    solver = Solution()
    for values in product((-1, 0, 1), repeat=length):
        nums = list(values)
        assert canonical(solver.subsetsWithDup(nums[:])) == expected_subsets(nums), repr(nums)


@pytest.mark.parametrize("nums", [
    param([-10] * 10, id="ten-equal", marks=hint("Ten equal values give 11 subsets, one per count.")),
    param(list(range(-5, 5)), id="ten-distinct", marks=hint("Ten distinct values give all 1,024 subsets; the skip must never fire.")),
    param([2, 1] * 5, id="two-values-interleaved",
          marks=hint("Five 1s and five 2s, interleaved, give 6 * 6 = 36 subsets. Sort first.")),
])
def test_maximum_length(nums):
    """Edge cases: length-10 inputs (the maximum) with all-equal, all-distinct, and interleaved values.

    - Generating all 2^10 subsets and deduplicating with a set passes, but the duplicate skip during search is the intended approach.
    - An interleaved input that is not sorted produces duplicate subsets like [1, 2] and [2, 1].
    """
    assert canonical(Solution().subsetsWithDup(nums[:])) == expected_subsets(nums)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
