from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("cost", "expected"), [
    ([10,15,20], 15), ([1,100,1,1,1,100,1,1,100,1], 6),
    ([0,0], 0), ([0,999], 0), ([999,0], 0), ([9,4], 4),
    ([1,0,0,1], 0), ([1,100,1,1,100,1], 4),
    ([999] * 1000, 499500), ([0] * 1000, 0),
])
def test_examples_start_and_top(cost, expected):
    assert Solution().minCostClimbingStairs(cost[:]) == expected


@pytest.mark.parametrize("seed", range(100))
def test_enumerated_paths(seed):
    rng = Random(seed)
    cost = [rng.randint(0, 20) for _ in range(rng.randint(2, 12))]

    def finish(position):
        if position >= len(cost):
            return 0
        return cost[position] + min(finish(position + 1), finish(position + 2))

    expected = min(finish(0), finish(1))
    assert Solution().minCostClimbingStairs(cost) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
