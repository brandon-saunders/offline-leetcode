from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(('gas', 'cost', 'expected'), [
    param([1,2,3,4,5], [3,4,5,1,2], 3, id="example-1"),
    param([2,3,4], [3,4,3], -1, id="example-2"),
    param([0], [0], 0, id="single-zero", marks=hint("One station with gas 0 and cost 0 completes the circuit with a tank of 0, so start 0 works.")),
    param([0], [1], -1, id="single-short", marks=hint("Total gas 0 is less than total cost 1, so no start works.")),
    param([10000], [0], 0, id="single-surplus", marks=hint("One station with spare gas: the answer is index 0.")),
    param([0,0,3], [1,1,1], 2, id="start-at-last", marks=hint("Only the last station has gas, so the trip must start there and wrap around.")),
    param([1,0,0], [0,1,1], -1, id="total-short", marks=hint("Total gas 1 is less than total cost 2, so return -1 even though station 0 has a surplus.")),
])
def test_examples_and_boundaries(gas, cost, expected):
    """Examples and edge cases: the two LeetCode examples plus one-station circuits, a start at the last
    index, and a case where total gas is short.

    - Return -1 when sum(gas) < sum(cost). Otherwise a valid start always exists.
    - Reset the start to i + 1 and the tank to 0 whenever the tank drops below 0. Resetting to i instead points at the station that failed.
    - A tank of exactly 0 is fine. Reset on tank < 0, not tank <= 0.
    """
    assert Solution().canCompleteCircuit(gas[:], cost[:]) == expected


def test_small_unique_or_impossible_routes():
    """Brute-force check: every circuit of 1-6 stations with net change -1, 0, or +1 that has one valid
    start or none, compared against simulating the trip from every start. The Message line shows the net
    changes (gas - cost) per station.

    - Check the total first; the greedy reset only finds the right start when a full circuit is possible.
    - Tanks that hit exactly 0 mid-route must not trigger a reset.
    - The trip wraps around; the start can be any index, including the last.
    """
    for n in range(1, 7):
        for changes in product((-1,0,1), repeat=n):
            starts = []
            for start in range(n):
                fuel = 0
                for step in range(n):
                    fuel += changes[(start + step) % n]
                    if fuel < 0:
                        break
                else:
                    starts.append(start)
            if len(starts) > 1:
                continue  # The prompt guarantees a unique answer when feasible.
            gas = [max(0, x) for x in changes]
            cost = [max(0, -x) for x in changes]
            expected = starts[0] if starts else -1
            assert Solution().canCompleteCircuit(gas, cost) == expected, changes


def test_large_unique_start():
    """Performance: 100,000 stations where only the last one (index 99,999) works as a start.

    - Simulating a full lap from every start is O(n^2) and times out. One pass with a running tank and a total is O(n).
    - The tank runs down to exactly 0 at station 99,998 on the valid route; do not reset on 0.
    """
    gas = [0] * 99999 + [10000]
    cost = [0] * 99998 + [1,9999]
    assert Solution().canCompleteCircuit(gas, cost) == 99999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
