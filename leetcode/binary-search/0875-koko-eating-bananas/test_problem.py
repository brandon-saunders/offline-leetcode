from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(('piles', 'h', 'expected'), [
    ([3, 6, 7, 11], 8, 4), ([30, 11, 23, 4, 20], 5, 30),
    ([30, 11, 23, 4, 20], 6, 23), ([1], 1, 1), ([9], 2, 5),
    ([1, 1, 9], 3, 9), ([2, 2], 3, 2), ([2, 2], 4, 1),
    ([10**9], 10**9, 1), ([10**9, 10**9, 10**9], 3, 10**9),
    ([10**9, 10**9, 10**9], 10**9, 4),
])
def test_examples_and_boundaries(piles, h, expected):
    assert Solution().minEatingSpeed(piles[:], h) == expected


@pytest.mark.parametrize('seed', range(180))
def test_small_inputs_against_hour_simulation(seed):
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
    assert Solution().minEatingSpeed(piles[:], h) == expected


def test_maximum_pile_count():
    assert Solution().minEatingSpeed([10**9] * 10000, 10000) == 10**9


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
