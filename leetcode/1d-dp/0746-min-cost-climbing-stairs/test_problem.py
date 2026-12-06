from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("cost", "expected"), [
    param([10,15,20], 15, id="example-1"),
    param([1,100,1,1,1,100,1,1,100,1], 6, id="example-2"),
    param([0,0], 0, id="two-free-steps"),
    param([0,999], 0, id="start-at-zero"),
    param([999,0], 0, id="start-at-one"),
    param([9,4], 4, id="two-steps"),
    param([1,0,0,1], 0, id="skip-both-ends"),
    param([1,100,1,1,100,1], 4, id="avoid-expensive"),
    param([999] * 1000, 499500, id="max-equal"),
    param([0] * 1000, 0, id="max-zero"),
])
def test_examples_start_and_top(cost, expected):
    """Examples and edge cases: the two LeetCode examples plus two-step staircases, both free starting
    points, and 1,000-step staircases."""
    check(lambda: Solution().minCostClimbingStairs(cost[:]), expected, inputs={"cost": cost})


@pytest.mark.parametrize("seed", range(100))
def test_enumerated_paths(seed):
    """Brute-force check: one seeded random staircase of 2-12 steps with costs 0-20, compared against
    trying every path from both starting steps."""
    rng = Random(seed)
    cost = [rng.randint(0, 20) for _ in range(rng.randint(2, 12))]

    def finish(position):
        if position >= len(cost):
            return 0
        return cost[position] + min(finish(position + 1), finish(position + 2))

    expected = min(finish(0), finish(1))
    check(lambda: Solution().minCostClimbingStairs(cost), expected, inputs={"cost": cost})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
