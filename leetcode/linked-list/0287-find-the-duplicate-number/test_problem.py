from collections import Counter
from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check_duplicate(nums, expected):
    original = nums.copy()
    assert Solution().findDuplicate(nums) == expected
    assert nums == original


@pytest.mark.parametrize('nums, expected', [
    param([1, 3, 4, 2, 2], 2, id="example-1"),
    param([3, 1, 3, 4, 2], 3, id="example-2"),
    param([3, 3, 3, 3, 3], 3, id="example-3"),
    param([1, 1], 1, id="smallest", marks=hint("n = 1: the only possible value is 1, and it appears twice.")),
    param([2, 2, 2], 2, id="missing-values", marks=hint("1 never appears and 2 appears three times; the duplicate can push other values out entirely.")),
    param([1, 1, 1, 2], 1, id="duplicate-is-1", marks=hint("The duplicate is 1 and appears three times, so value 2 is the only other value present.")),
    param([2, 1, 4, 4, 3], 4, id="duplicate-is-n-adjacent", marks=hint("The duplicate is the largest value n = 4, and its copies sit next to each other.")),
    param([4, 2, 1, 3, 4], 4, id="duplicate-at-both-ends", marks=hint("The duplicate n = 4 is at the first and last positions.")),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus n = 1, a duplicate that appears many
    times, the duplicate being 1 or n, and copies at the ends. nums must be unchanged afterward.

    - The duplicate can appear more than twice, so some values in 1..n may be missing. Formulas like sum(nums) - n(n+1)/2 give wrong answers.
    - Do not sort nums in place or mark visited entries by negating them. The test checks that nums is unchanged.
    - With Floyd's method, start slow and fast at nums[0], and in phase two reset one pointer to nums[0] (or index 0 consistently).
    """
    check_duplicate(nums, expected)


def test_exhaustive_small_valid_arrays():
    """Brute-force check: every valid array for n = 1-4 (length n + 1, values 1..n, exactly one repeated value),
    compared against counting values.

    - Many of these arrays repeat one value three or four times, so XOR or sum tricks do not work.
    - For binary search on the value range, count values <= mid. If the count is greater than mid, the duplicate is in [low, mid].
    - If you mark entries while scanning, restore them before every return. The test checks nums afterward.
    """
    for n in range(1, 5):
        for values in product(range(1, n + 1), repeat=n + 1):
            repeated = [value for value, count in Counter(values).items() if count > 1]
            if len(repeated) == 1:
                check_duplicate(list(values), repeated[0])


def test_seeded_permutations():
    """Brute-force check: shuffled arrays of 1..n plus one extra copy, for n in 5, 8, 31, 100, 257 and the
    duplicate equal to 1, n // 2, and n.

    - A duplicate equal to n or 1 tests both ends of a binary search range. Check that low and high start at 1 and n.
    - Floyd's phase two must move both pointers one step at a time until they meet; the meeting point of phase one is not the answer.
    """
    rng = Random(287)
    for n in [5, 8, 31, 100, 257]:
        for duplicate in [1, n // 2, n]:
            values = [*range(1, n + 1), duplicate]
            rng.shuffle(values)
            check_duplicate(values, duplicate)


def test_maximum_length():
    """Performance: n = 100,000, once with 1..100000 plus an extra 100000 and once with 100,001 copies of 75000.

    - Comparing every pair is O(n^2), about 5 * 10^9 steps here. Floyd's cycle detection is O(n) and binary search on values is O(n log n).
    - When every entry is 75000, the cycle is a self-loop at index 75000. Floyd's method must still find it.
    """
    check_duplicate([*range(1, 100001), 100000], 100000)
    check_duplicate([75000] * 100001, 75000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
