from collections import Counter
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "k", "expected"), [
    ([1, 1, 1, 2, 2, 3], 2, {1, 2}), ([1], 1, {1}),
    ([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, {1, 2}),
    ([-1, -1, 0, 0, 0, 2], 1, {0}),
    ([3, 2, 1], 3, {1, 2, 3}), ([5, 5, 5], 1, {5}),
    ([10000, -10000, -10000], 1, {-10000}),
    ([1, 1, 2, 2, 3], 2, {1, 2}),
])
def test_examples_and_unique_boundary(nums, k, expected):
    check(nums, k, expected)


def check(nums, k, expected):
    result = Solution().topKFrequent(nums[:], k)
    assert len(result) == k
    assert len(set(result)) == k
    assert set(result) == expected


def test_generated_unique_answers():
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
    nums = [0] * 50000 + [1] * 30000 + [2] * 20000
    check(nums, 2, {0, 1})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
