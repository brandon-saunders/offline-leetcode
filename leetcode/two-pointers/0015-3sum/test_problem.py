from itertools import combinations
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(nums, expected, context=None):
    result = Solution().threeSum(nums[:])
    assert isinstance(result, list)
    assert all(isinstance(row, list) and len(row) == 3 for row in result)
    normalized = [tuple(sorted(row)) for row in result]
    assert len(normalized) == len(set(normalized)), "Duplicate value triplets"
    if context is None:
        assert set(normalized) == {tuple(sorted(row)) for row in expected}
    else:
        assert set(normalized) == {tuple(sorted(row)) for row in expected}, repr(context)


@pytest.mark.parametrize(("nums", "expected"), [
    param([-1,0,1,2,-1,-4], [[-1,-1,2],[-1,0,1]], id="example-1"),
    param([0,1,1], [], id="example-2"),
    param([0,0,0], [[0,0,0]], id="example-3"),
    param([0,0,0,0,0], [[0,0,0]], id="five-zeros", marks=hint("Five zeros hold only one distinct triplet [0,0,0]. Skip repeated values for every pointer.")),
    param([-2,0,0,2,2], [[-2,0,2]], id="duplicate-zeros-and-twos", marks=hint("Repeated 0s and 2s must not produce [-2,0,2] twice.")),
    param([-2,1,1], [[-2,1,1]], id="repeated-value-in-triplet", marks=hint("A triplet may use the same value twice when it appears twice in nums, as in [-2,1,1].")),
    param([-100_000,0,100_000], [[-100_000,0,100_000]], id="extreme-values", marks=hint("The values at the -10^5 and 10^5 limits still sum to 0.")),
    param([-1,-1,-1], [], id="all-negative", marks=hint("All values are negative, so no triplet sums to 0.")),
    param([1,2,3], [], id="all-positive", marks=hint("All values are positive. Breaking out once values[first] > 0 is safe here.")),
    param([-2,0,1], [], id="three-values-no-zero-sum", marks=hint("Only one triplet exists and it sums to -1, so the answer is empty.")),
])
def test_examples_and_duplicates(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus repeated values, a triplet with a
    repeated value, extreme values, and inputs with no answer. Order does not matter, but each value
    triplet must appear once.

    - After sorting, skip a first value equal to the previous one. After a match, move left and right past equal neighbors.
    - Skipping duplicates before the first use of a value loses triplets like [-2,1,1]. Compare with the previous index, not the next.
    - Return a list of lists of length 3, not tuples or a set.
    """
    check(nums, expected)


@pytest.mark.parametrize("seed", range(100))
def test_index_combinations_oracle(seed):
    """Brute-force check: 100 seeded lists of 3-13 values in -8..8, compared against every
    combination of three indices whose values sum to 0 (as a set of sorted triplets).

    - "Duplicate value triplets" means the same values were added twice. Check the duplicate skips for first, left, and right.
    - A missing triplet usually means a skip ran too far or the loop stopped early. The early break is only valid when values[first] > 0.
    - The Message line shows nums. Paste it into the -d block to trace the case.
    """
    rng = Random(seed)
    nums = [rng.randint(-8, 8) for _ in range(rng.randint(3, 13))]
    expected = [row for row in combinations(nums, 3) if sum(row) == 0]
    check(nums, expected, f"nums={nums}")


def test_maximum_length_repeated_values():
    """Performance: 3,000 zeros; the only answer is [[0,0,0]].

    - Without duplicate skipping, the two-pointer scan records [0,0,0] millions of times and fails the duplicate check.
    - Deduplicating at the end with a set still runs O(n^2) inner steps that each append; skip equal values while scanning instead.
    - A triple loop over indices is O(n^3), about 4.5 * 10^9 steps here.
    """
    check([0] * 3000, [[0,0,0]])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
