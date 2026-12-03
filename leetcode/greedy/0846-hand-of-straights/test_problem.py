from functools import lru_cache
from itertools import combinations
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(('hand', 'group_size', 'expected'), [
    ([1,2,3,6,2,3,4,7,8], 3, True), ([1,2,3,4,5], 4, False),
    ([0], 1, True), ([1000000000,1000000000], 1, True),
    ([1,1,2,2,3,3], 3, True), ([1,2,3,4,5,7], 3, False),
    ([1,1,2,3], 2, False), ([0,1,2], 3, True),
    ([999999998,999999999,1000000000], 3, True),
    (list(range(10000)), 10000, True), ([0] * 10000, 2, False),
])
def test_examples_and_boundaries(hand, group_size, expected):
    assert Solution().isNStraightHand(hand[:], group_size) is expected


@pytest.mark.parametrize('seed', range(100))
def test_against_exhaustive_groupings(seed):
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
    assert Solution().isNStraightHand(hand[:], group_size) is expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
