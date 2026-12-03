from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(('gas', 'cost', 'expected'), [
    ([1,2,3,4,5], [3,4,5,1,2], 3), ([2,3,4], [3,4,3], -1),
    ([0], [0], 0), ([0], [1], -1), ([10000], [0], 0),
    ([0,0,3], [1,1,1], 2), ([1,0,0], [0,1,1], -1),
])
def test_examples_and_boundaries(gas, cost, expected):
    assert Solution().canCompleteCircuit(gas[:], cost[:]) == expected


def test_small_unique_or_impossible_routes():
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
    gas = [0] * 99999 + [10000]
    cost = [0] * 99998 + [1,9999]
    assert Solution().canCompleteCircuit(gas, cost) == 99999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
