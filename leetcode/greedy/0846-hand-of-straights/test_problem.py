from functools import lru_cache
from itertools import combinations
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('hand', 'group_size', 'expected'), [
    param([1,2,3,6,2,3,4,7,8], 3, True, id="example-1"),
    param([1,2,3,4,5], 4, False, id="example-2"),
    param([0], 1, True, id="single-card"),
    param([1000000000,1000000000], 1, True, id="size-one-duplicates"),
    param([1,1,2,2,3,3], 3, True, id="two-copies"),
    param([1,2,3,4,5,7], 3, False, id="gap"),
    param([1,1,2,3], 2, False, id="leftover-duplicate"),
    param([0,1,2], 3, True, id="starts-at-zero"),
    param([999999998,999999999,1000000000], 3, True, id="large-values"),
    param(list(range(10000)), 10000, True, id="one-group-10000"),
    param([0] * 10000, 2, False, id="all-same-10000"),
])
def test_examples_and_boundaries(hand, group_size, expected):
    """Examples and edge cases: the two LeetCode examples plus group size 1, duplicate runs, gaps, values
    near 10^9, and 10,000-card hands. The result must be the bool True or False."""
    check(lambda: Solution().isNStraightHand(hand[:], group_size), expected,
          inputs={"hand": hand, "groupSize": group_size})


@pytest.mark.parametrize('seed', range(100))
def test_against_exhaustive_groupings(seed):
    """Brute-force check: 100 random hands of 1-9 cards with values 0-5 and a random group size, compared
    against trying every grouping that contains the first card."""
    rng = Random(seed)
    hand = [rng.randrange(6) for _ in range(rng.randint(1,9))]
    group_size = rng.randint(1,len(hand))

    @lru_cache(None)
    def possible(cards):
        if not cards:
            return True
        if len(cards) < group_size:
            return False
        # Enumerate every group containing the first card, without a greedy choice.
        for rest in combinations(range(1,len(cards)), group_size - 1):
            indices = (0,) + rest
            values = sorted(cards[i] for i in indices)
            if all(b == a + 1 for a, b in zip(values, values[1:])):
                remaining = tuple(x for i, x in enumerate(cards) if i not in indices)
                if possible(remaining):
                    return True
        return False

    expected = possible(tuple(hand))
    check(lambda: Solution().isNStraightHand(hand[:], group_size), expected,
          inputs={"hand": hand, "groupSize": group_size})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
