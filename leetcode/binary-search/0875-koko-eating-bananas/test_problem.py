from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('piles', 'h', 'expected'), [
    param([3, 6, 7, 11], 8, 4, id="example-1"),
    param([30, 11, 23, 4, 20], 5, 30, id="example-2"),
    param([30, 11, 23, 4, 20], 6, 23, id="example-3"),
    param([1], 1, 1, id="single-banana", marks=hint("The slowest allowed speed is 1, never 0.")),
    param([9], 2, 5, id="odd-pile-two-hours", marks=hint("9 bananas in 2 hours needs ceil(9 / 2) = 5. Floor division gives 4, which takes 3 hours.")),
    param([1, 1, 9], 3, 9, id="h-equals-pile-count", marks=hint("h = len(piles) means one hour per pile, so the speed must be max(piles).")),
    param([2, 2], 3, 2, id="one-spare-hour", marks=hint("Speed 1 needs 4 hours, one too many, so the answer is 2.")),
    param([2, 2], 4, 1, id="exact-fit-at-one", marks=hint("Speed 1 takes exactly h = 4 hours; hours <= h counts as finished.")),
    param([10**9], 10**9, 1, id="huge-pile-huge-h", marks=hint("One pile of 10^9 with 10^9 hours: speed 1 works. A linear speed scan from max(piles) down is far too slow.")),
    param([10**9, 10**9, 10**9], 3, 10**9, id="max-piles-min-h", marks=hint("One hour per pile forces the speed to 10^9, the upper end of the search range.")),
    param([10**9, 10**9, 10**9], 10**9, 4, id="max-piles-max-h", marks=hint("Each pile gets about 10^9 / 3 hours; speed 3 needs 3 * ceil(10^9 / 3) = 10^9 + 2 hours, so the answer is 4.")),
])
def test_examples_and_boundaries(piles, h, expected):
    """Examples and edge cases: the three LeetCode examples plus single piles, h equal to the pile
    count, exact fits, and piles of 10^9.

    - Hours for one pile are ceil(pile / speed) = (pile + speed - 1) // speed. Plain pile // speed undercounts any pile that is not a multiple of speed.
    - The search range is [1, max(piles)]. Starting at 0 divides by zero; ending below max(piles) fails when h = len(piles).
    - A speed is feasible when total hours <= h. Keep it with high = speed instead of skipping it with high = speed - 1.
    """
    assert Solution().minEatingSpeed(piles[:], h) == expected


@pytest.mark.parametrize('seed', range(180))
def test_small_inputs_against_hour_simulation(seed):
    """Brute-force check: random piles of size 1-25 (1-8 piles) with h from len(piles) to sum + 5,
    compared against simulating every speed from 1 upward. The Message line shows piles and h.

    - Returning low + 1 or high - 1 at the end gives an answer one off from the smallest feasible speed.
    - When h exceeds sum(piles) the answer is 1; check the lower bound of the search is 1.
    - Count hours per pile with ceiling division, not a single sum(piles) / speed over all piles.
    """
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
    assert Solution().minEatingSpeed(piles[:], h) == expected, repr((piles, h))


def test_maximum_pile_count():
    """Performance: 10,000 piles of 10^9 bananas with h = 10,000; the answer is 10^9.

    - Binary search over [1, max(piles)] is O(n log M), about 30 scans of 10,000 piles. Testing speeds one by one is O(n * M) and never finishes.
    - The total hours can reach about 10^13 at low speeds; that is fine in Python but overflows 32-bit counters in other languages.
    """
    assert Solution().minEatingSpeed([10**9] * 10000, 10000) == 10**9


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
