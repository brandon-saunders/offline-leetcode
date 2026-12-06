from functools import lru_cache
from itertools import combinations
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('hand', 'group_size', 'expected'), [
    param([1,2,3,6,2,3,4,7,8], 3, True, id="example-1"),
    param([1,2,3,4,5], 4, False, id="example-2"),
    param([0], 1, True, id="single-card", marks=hint("Group size 1: every card is its own group.")),
    param([1000000000,1000000000], 1, True, id="size-one-duplicates", marks=hint("Group size 1 accepts duplicates, since each card stands alone.")),
    param([1,1,2,2,3,3], 3, True, id="two-copies", marks=hint("Two copies of 1,2,3 make two groups; counts must be used, not a set.")),
    param([1,2,3,4,5,7], 3, False, id="gap", marks=hint("After 1,2,3 the group 4,5,6 needs a 6, and 7 does not fill it.")),
    param([1,1,2,3], 2, False, id="leftover-duplicate", marks=hint("Taking 1,2 leaves 1,3, which are not consecutive.")),
    param([0,1,2], 3, True, id="starts-at-zero", marks=hint("Card value 0 is valid. A truthiness check like `if card:` skips it.")),
    param([999999998,999999999,1000000000], 3, True, id="large-values", marks=hint("Values near 10^9 rule out an array indexed by card value; use a Counter.")),
    param(list(range(10000)), 10000, True, id="one-group-10000", marks=hint("One group holds every card 0..9999.")),
    param([0] * 10000, 2, False, id="all-same-10000", marks=hint("Equal cards can never be consecutive, so groups of 2 fail.")),
])
def test_examples_and_boundaries(hand, group_size, expected):
    """Examples and edge cases: the two LeetCode examples plus group size 1, duplicate runs, gaps, values
    near 10^9, and 10,000-card hands. The result must be the bool True or False.

    - Return False early when len(hand) % group_size != 0.
    - Count cards, then start each group at the smallest card with a nonzero count and take group_size consecutive values, decrementing each.
    - Starting a group at any card other than the current smallest can strand that smaller card. Use sorted keys or a min-heap.
    """
    assert Solution().isNStraightHand(hand[:], group_size) is expected


@pytest.mark.parametrize('seed', range(100))
def test_against_exhaustive_groupings(seed):
    """Brute-force check: 100 random hands of 1-9 cards with values 0-5 and a random group size, compared
    against trying every grouping that contains the first card.

    - The Message line shows hand and group_size. Paste them into the -d block to trace the case.
    - When a needed value has count 0, return False right away; do not skip it and keep going.
    - Group size 1 always returns True, and group size len(hand) needs all values distinct and consecutive.
    """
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
    assert Solution().isNStraightHand(hand[:], group_size) is expected, f"hand={hand}, group_size={group_size}"


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
