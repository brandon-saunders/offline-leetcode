from itertools import combinations
from random import Random

import pytest

from problem import Solution


def check(nums, expected):
    result = Solution().threeSum(nums[:])
    assert isinstance(result, list)
    assert all(isinstance(row, list) and len(row) == 3 for row in result)
    normalized = [tuple(sorted(row)) for row in result]
    assert len(normalized) == len(set(normalized)), "Duplicate value triplets"
    assert set(normalized) == {tuple(sorted(row)) for row in expected}


@pytest.mark.parametrize(("nums", "expected"), [
    ([-1,0,1,2,-1,-4], [[-1,-1,2],[-1,0,1]]),
    ([0,1,1], []),
    ([0,0,0], [[0,0,0]]),
    ([0,0,0,0,0], [[0,0,0]]),
    ([-2,0,0,2,2], [[-2,0,2]]),
    ([-2,1,1], [[-2,1,1]]),
    ([-100_000,0,100_000], [[-100_000,0,100_000]]),
    ([-1,-1,-1], []),
    ([1,2,3], []),
    ([-2,0,1], []),
])
def test_examples_and_duplicates(nums, expected):
    check(nums, expected)


@pytest.mark.parametrize("seed", range(100))
def test_index_combinations_oracle(seed):
    rng = Random(seed)
    nums = [rng.randint(-8, 8) for _ in range(rng.randint(3, 13))]
    expected = [row for row in combinations(nums, 3) if sum(row) == 0]
    check(nums, expected)


def test_maximum_length_repeated_values():
    check([0] * 3000, [[0,0,0]])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
