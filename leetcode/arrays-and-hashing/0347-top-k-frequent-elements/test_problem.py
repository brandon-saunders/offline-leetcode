from collections import Counter
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("nums", "k", "expected"), [
    param([1, 1, 1, 2, 2, 3], 2, {1, 2}, id="example-1"), param([1], 1, {1}, id="example-2"),
    param([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, {1, 2}, id="example-3"),
    param([-1, -1, 0, 0, 0, 2], 1, {0}, id="zero-most-frequent",
          marks=hint("0 appears 3 times and wins; 0 is falsy, so `if counts.get(x)`-style checks can skip it.")),
    param([3, 2, 1], 3, {1, 2, 3}, id="k-equals-distinct", marks=hint("Every value appears once and k covers all of them.")),
    param([5, 5, 5], 1, {5}, id="single-value", marks=hint("One distinct value with frequency n = 3; the bucket list needs index n, so size it n + 1.")),
    param([10000, -10000, -10000], 1, {-10000}, id="extreme-values",
          marks=hint("Values at both limits; buckets are indexed by frequency, not by value.")),
    param([1, 1, 2, 2, 3], 2, {1, 2}, id="tie-inside-top-k",
          marks=hint("1 and 2 tie at frequency 2 and both fit in k = 2; 3 is left out.")),
])
def test_examples_and_unique_boundary(nums, k, expected):
    """Examples and edge cases: the three LeetCode examples plus 0 as the answer, k equal to the number of
    distinct values, a single repeated value, extreme values, and a tie inside the top k.
    Any order is accepted.

    - Return exactly k distinct values; stop collecting as soon as you have k, even mid-bucket.
    - Return the values, not their counts or (value, count) pairs.
    - With bucket sort, size the buckets len(nums) + 1 and walk from the highest frequency down.
    """
    check(nums, k, expected)


def check(nums, k, expected):
    result = Solution().topKFrequent(nums[:], k)
    assert len(result) == k
    assert len(set(result)) == k
    assert set(result) == expected


def test_generated_unique_answers():
    """Brute-force check: 180 random lists of 1-29 distinct values, each with a different count from 1 to
    59, shuffled, with random k; compared against sorting the counts.

    - Sort by frequency, not by value; sorted(counts)[:k] returns the smallest values.
    - With heapq, nlargest(k, counts, key=counts.get) works; a min-heap of size k must pop the smallest count, not the smallest value.
    - k can equal the number of distinct values; do not drop the last one.
    """
    rng = Random(347)
    for _ in range(180):
        values = rng.sample(range(-100, 101), rng.randrange(1, 30))
        # Different counts ensure every chosen cutoff has a unique answer.
        frequencies = rng.sample(range(1, 60), len(values))
        nums = [v for v, count in zip(values, frequencies) for _ in range(count)]
        rng.shuffle(nums)
        k = rng.randrange(1, len(values) + 1)
        counts = Counter(nums)
        expected = set(sorted(counts, key=counts.get, reverse=True)[:k])
        check(nums, k, expected)


def test_maximum_length():
    """Performance: 100,000 values (the limit): 50,000 zeros, 30,000 ones, 20,000 twos, with k = 2.

    - Counting with a dict or Counter is O(n) and passes; calling nums.count(x) for every element is O(n^2).
    - 0 is the most frequent value here; it must not be skipped as falsy.
    """
    nums = [0] * 50000 + [1] * 30000 + [2] * 20000
    check(nums, 2, {0, 1})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
