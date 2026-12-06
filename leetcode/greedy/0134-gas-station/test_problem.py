from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(('gas', 'cost', 'expected'), [
    param([1,2,3,4,5], [3,4,5,1,2], 3, id="example-1"),
    param([2,3,4], [3,4,3], -1, id="example-2"),
    param([0], [0], 0, id="single-zero"),
    param([0], [1], -1, id="single-short"),
    param([10000], [0], 0, id="single-surplus"),
    param([0,0,3], [1,1,1], 2, id="start-at-last"),
    param([1,0,0], [0,1,1], -1, id="total-short"),
])
def test_examples_and_boundaries(gas, cost, expected):
    """Examples and edge cases: the two LeetCode examples plus one-station circuits, a start at the last
    index, and a case where total gas is short."""
    check(lambda: Solution().canCompleteCircuit(gas[:], cost[:]), expected, inputs={"gas": gas, "cost": cost})


def test_small_unique_or_impossible_routes():
    """Brute-force check: every circuit of 1-6 stations with net change -1, 0, or +1 that has one valid
    start or none, compared against simulating the trip from every start."""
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
            check(lambda: Solution().canCompleteCircuit(gas[:], cost[:]), expected, inputs={"gas": gas, "cost": cost})


def test_large_unique_start():
    """Performance: 100,000 stations where only the last one (index 99,999) works as a start."""
    gas = [0] * 99999 + [10000]
    cost = [0] * 99998 + [1,9999]
    check(lambda: Solution().canCompleteCircuit(gas, cost), 99999, inputs={"gas": gas, "cost": cost})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
