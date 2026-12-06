from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("cost", "expected"), [
    param([10,15,20], 15, id="example-1"),
    param([1,100,1,1,1,100,1,1,100,1], 6, id="example-2"),
    param([0,0], 0, id="two-free-steps", marks=hint("Two steps of cost 0.")),
    param([0,999], 0, id="start-at-zero", marks=hint("Start at index 0, pay 0, and jump 2 to the top.")),
    param([999,0], 0, id="start-at-one", marks=hint("Start at index 1 for free, pay 0, and step to the top.")),
    param([9,4], 4, id="two-steps", marks=hint("Start at index 1, pay 4, and step to the top.")),
    param([1,0,0,1], 0, id="skip-both-ends", marks=hint("Start at index 1 and jump from index 2 to the top, paying 0.")),
    param([1,100,1,1,100,1], 4, id="avoid-expensive", marks=hint("Pay the four 1s and jump over both 100s.")),
    param([999] * 1000, 499500, id="max-equal", marks=hint("1,000 equal steps: start at index 1 and pay 500 of them.")),
    param([0] * 1000, 0, id="max-zero", marks=hint("1,000 free steps.")),
])
def test_examples_start_and_top(cost, expected):
    """Examples and edge cases: the two LeetCode examples plus two-step staircases, both free starting
    points, and 1,000-step staircases.

    - The top is index len(cost), past the last step. Returning dp[n - 1] skips the last move ([10,15,20] gives 10).
    - Starting at index 0 or 1 is free: dp[0] = dp[1] = 0, then dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2]).
    - Recursion without memo is exponential at 1,000 steps.
    """
    assert Solution().minCostClimbingStairs(cost[:]) == expected


@pytest.mark.parametrize("seed", range(100))
def test_enumerated_paths(seed):
    """Brute-force check: one seeded random staircase of 2-12 steps with costs 0-20, compared against
    trying every path from both starting steps. The Message line shows cost.

    - If your answer is higher, the free start at index 1 is probably missing.
    - The last two steps can both jump straight to the top. Check the loop runs through i = len(cost).
    """
    rng = Random(seed)
    cost = [rng.randint(0, 20) for _ in range(rng.randint(2, 12))]

    def finish(position):
        if position >= len(cost):
            return 0
        return cost[position] + min(finish(position + 1), finish(position + 2))

    expected = min(finish(0), finish(1))
    assert Solution().minCostClimbingStairs(cost) == expected, repr(cost)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
