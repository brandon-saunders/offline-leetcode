from collections import Counter
from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_duplicate(nums, expected):
    original = nums.copy()

    def valid(result):
        assert result == expected, f"{result} is not the repeated number"
        assert nums == original, "nums must not be modified"
        return True

    check(lambda: Solution().findDuplicate(nums), expected, inputs={"nums": nums}, valid=valid)


@pytest.mark.parametrize('nums, expected', [
    param([1, 3, 4, 2, 2], 2, id="example-1"),
    param([3, 1, 3, 4, 2], 3, id="example-2"),
    param([3, 3, 3, 3, 3], 3, id="example-3"),
    param([1, 1], 1, id="smallest"),
    param([2, 2, 2], 2, id="missing-values"),
    param([1, 1, 1, 2], 1, id="duplicate-is-1"),
    param([2, 1, 4, 4, 3], 4, id="duplicate-is-n-adjacent"),
    param([4, 2, 1, 3, 4], 4, id="duplicate-at-both-ends"),
])
def test_examples_and_boundaries(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus n = 1, a duplicate that appears many
    times, the duplicate being 1 or n, and copies at the ends. nums must be unchanged afterward."""
    check_duplicate(nums, expected)


def test_exhaustive_small_valid_arrays():
    """Brute-force check: every valid array for n = 1-4 (length n + 1, values 1..n, exactly one repeated value),
    compared against counting values."""
    for n in range(1, 5):
        for values in product(range(1, n + 1), repeat=n + 1):
            repeated = [value for value, count in Counter(values).items() if count > 1]
            if len(repeated) == 1:
                check_duplicate(list(values), repeated[0])


def test_seeded_permutations():
    """Brute-force check: shuffled arrays of 1..n plus one extra copy, for n in 5, 8, 31, 100, 257 and the
    duplicate equal to 1, n // 2, and n."""
    rng = Random(287)
    for n in [5, 8, 31, 100, 257]:
        for duplicate in [1, n // 2, n]:
            values = [*range(1, n + 1), duplicate]
            rng.shuffle(values)
            check_duplicate(values, duplicate)


def test_maximum_length():
    """Performance: n = 100,000, once with 1..100000 plus an extra 100000 and once with 100,001 copies of 75000."""
    check_duplicate([*range(1, 100001), 100000], 100000)
    check_duplicate([75000] * 100001, 75000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
