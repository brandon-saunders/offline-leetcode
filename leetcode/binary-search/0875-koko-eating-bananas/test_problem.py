from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('piles', 'h', 'expected'), [
    param([3, 6, 7, 11], 8, 4, id="example-1"),
    param([30, 11, 23, 4, 20], 5, 30, id="example-2"),
    param([30, 11, 23, 4, 20], 6, 23, id="example-3"),
    param([1], 1, 1, id="single-banana"),
    param([9], 2, 5, id="odd-pile-two-hours"),
    param([1, 1, 9], 3, 9, id="h-equals-pile-count"),
    param([2, 2], 3, 2, id="one-spare-hour"),
    param([2, 2], 4, 1, id="exact-fit-at-one"),
    param([10**9], 10**9, 1, id="huge-pile-huge-h"),
    param([10**9, 10**9, 10**9], 3, 10**9, id="max-piles-min-h"),
    param([10**9, 10**9, 10**9], 10**9, 4, id="max-piles-max-h"),
])
def test_examples_and_boundaries(piles, h, expected):
    """Examples and edge cases: the three LeetCode examples plus single piles, h equal to the pile
    count, exact fits, and piles of 10^9."""
    check(lambda: Solution().minEatingSpeed(piles[:], h), expected, inputs={"piles": piles, "h": h})


@pytest.mark.parametrize('seed', range(180))
def test_small_inputs_against_hour_simulation(seed):
    """Brute-force check: random piles of size 1-25 (1-8 piles) with h from len(piles) to sum + 5,
    compared against simulating every speed from 1 upward."""
    rng = Random(seed)
    piles = [rng.randint(1, 25) for _ in range(rng.randint(1, 8))]
    h = rng.randint(len(piles), sum(piles) + 5)
    for speed in range(1, max(piles) + 1):
        hours = 0
        for pile in piles:
            remaining = pile
            while remaining > 0:
                remaining -= speed
                hours += 1
        if hours <= h:
            expected = speed
            break
    check(lambda: Solution().minEatingSpeed(piles[:], h), expected, inputs={"piles": piles, "h": h})


def test_maximum_pile_count():
    """Performance: 10,000 piles of 10^9 bananas with h = 10,000; the answer is 10^9."""
    piles = [10**9] * 10000
    check(lambda: Solution().minEatingSpeed(piles, 10000), 10**9, inputs={"piles": piles, "h": 10000})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
