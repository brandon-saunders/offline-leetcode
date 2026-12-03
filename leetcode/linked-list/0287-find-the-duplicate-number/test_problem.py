from collections import Counter
from itertools import product
from random import Random

import pytest

from problem import Solution


def check_duplicate(nums, expected):
    original = nums.copy()
    assert Solution().findDuplicate(nums) == expected
    assert nums == original


@pytest.mark.parametrize('nums, expected', [
    ([1, 3, 4, 2, 2], 2), ([3, 1, 3, 4, 2], 3), ([3, 3, 3, 3, 3], 3),
    ([1, 1], 1), ([2, 2, 2], 2), ([1, 1, 1, 2], 1),
    ([2, 1, 4, 4, 3], 4), ([4, 2, 1, 3, 4], 4),
])
def test_examples_and_boundaries(nums, expected):
    check_duplicate(nums, expected)


def test_exhaustive_small_valid_arrays():
    for n in range(1, 5):
        for values in product(range(1, n + 1), repeat=n + 1):
            repeated = [value for value, count in Counter(values).items() if count > 1]
            if len(repeated) == 1:
                check_duplicate(list(values), repeated[0])


def test_seeded_permutations():
    rng = Random(287)
    for n in [5, 8, 31, 100, 257]:
        for duplicate in [1, n // 2, n]:
            values = [*range(1, n + 1), duplicate]
            rng.shuffle(values)
            check_duplicate(values, duplicate)


def test_maximum_length():
    check_duplicate([*range(1, 100001), 100000], 100000)
    check_duplicate([75000] * 100001, 75000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
