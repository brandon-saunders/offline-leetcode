from itertools import combinations
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_triplets(nums, expected):
    wanted = {tuple(sorted(row)) for row in expected}

    def valid(result):
        assert isinstance(result, list), "the answer must be a list"
        assert all(isinstance(row, list) and len(row) == 3 for row in result), \
            "every triplet must be a list of three values"
        normalized = [tuple(sorted(row)) for row in result]
        assert len(normalized) == len(set(normalized)), "the same value triplet appears more than once"
        assert set(normalized) == wanted, "the set of triplets is wrong (one is missing or extra)"
        return True

    check(lambda: Solution().threeSum(nums[:]), expected, inputs={"nums": nums}, valid=valid,
          note="triplets in any order, values in any order inside a triplet")


@pytest.mark.parametrize(("nums", "expected"), [
    param([-1,0,1,2,-1,-4], [[-1,-1,2],[-1,0,1]], id="example-1"),
    param([0,1,1], [], id="example-2"),
    param([0,0,0], [[0,0,0]], id="example-3"),
    param([0,0,0,0,0], [[0,0,0]], id="five-zeros"),
    param([-2,0,0,2,2], [[-2,0,2]], id="duplicate-zeros-and-twos"),
    param([-2,1,1], [[-2,1,1]], id="repeated-value-in-triplet"),
    param([-100_000,0,100_000], [[-100_000,0,100_000]], id="extreme-values"),
    param([-1,-1,-1], [], id="all-negative"),
    param([1,2,3], [], id="all-positive"),
    param([-2,0,1], [], id="three-values-no-zero-sum"),
])
def test_examples_and_duplicates(nums, expected):
    """Examples and edge cases: the three LeetCode examples plus repeated values, a triplet with a
    repeated value, extreme values, and inputs with no answer. Order does not matter, but each value
    triplet must appear once."""
    check_triplets(nums, expected)


@pytest.mark.parametrize("seed", range(100))
def test_index_combinations_oracle(seed):
    """Brute-force check: 100 seeded lists of 3-13 values in -8..8, compared against every
    combination of three indices whose values sum to 0 (as a set of sorted triplets)."""
    rng = Random(seed)
    nums = [rng.randint(-8, 8) for _ in range(rng.randint(3, 13))]
    expected = sorted({tuple(sorted(row)) for row in combinations(nums, 3) if sum(row) == 0})
    check_triplets(nums, [list(row) for row in expected])


def test_maximum_length_repeated_values():
    """Performance: 3,000 zeros; the only answer is [[0,0,0]]."""
    check_triplets([0] * 3000, [[0,0,0]])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
