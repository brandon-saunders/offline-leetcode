from collections import Counter
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("nums", "k", "expected"), [
    param([1, 1, 1, 2, 2, 3], 2, [1, 2], id="example-1"), param([1], 1, [1], id="example-2"),
    param([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, [1, 2], id="example-3"),
    param([-1, -1, 0, 0, 0, 2], 1, [0], id="zero-most-frequent"),
    param([3, 2, 1], 3, [1, 2, 3], id="k-equals-distinct"),
    param([5, 5, 5], 1, [5], id="single-value"),
    param([10000, -10000, -10000], 1, [-10000], id="extreme-values"),
    param([1, 1, 2, 2, 3], 2, [1, 2], id="tie-inside-top-k"),
])
def test_examples_and_unique_boundary(nums, k, expected):
    """Examples and edge cases: the three LeetCode examples plus 0 as the answer, k equal to the number of
    distinct values, a single repeated value, extreme values, and a tie inside the top k.
    Any order is accepted."""
    check_top_k(nums, k, expected)


def check_top_k(nums, k, expected):
    def valid(result):
        assert len(result) == k, f"the answer must hold k = {k} values, not {len(result)}"
        assert len(set(result)) == k, "the answer holds a value more than once"
        assert set(result) == set(expected), "the answer is not the set of the k most frequent values"
        return True

    check(lambda: Solution().topKFrequent(nums[:], k), expected, inputs={"nums": nums, "k": k},
          valid=valid, note="any order")


def test_generated_unique_answers():
    """Brute-force check: 180 random lists of 1-29 distinct values, each with a different count from 1 to
    59, shuffled, with random k; compared against sorting the counts."""
    rng = Random(347)
    for _ in range(180):
        values = rng.sample(range(-100, 101), rng.randrange(1, 30))
        # Different counts ensure every chosen cutoff has a unique answer.
        frequencies = rng.sample(range(1, 60), len(values))
        nums = [v for v, count in zip(values, frequencies) for _ in range(count)]
        rng.shuffle(nums)
        k = rng.randrange(1, len(values) + 1)
        counts = Counter(nums)
        expected = sorted(counts, key=counts.get, reverse=True)[:k]
        check_top_k(nums, k, expected)


def test_maximum_length():
    """Performance: 100,000 values (the limit): 50,000 zeros, 30,000 ones, 20,000 twos, with k = 2."""
    nums = [0] * 50000 + [1] * 30000 + [2] * 20000
    check_top_k(nums, 2, [0, 1])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
