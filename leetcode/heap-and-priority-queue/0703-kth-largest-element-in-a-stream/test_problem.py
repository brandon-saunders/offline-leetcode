from random import Random

import pytest
from pytest import param

from problem import KthLargest
from testinfo import run_ops


def run_stream(k, initial, added, expected):
    run_ops(
        KthLargest,
        ["KthLargest"] + ["add"] * len(added),
        [[k, initial[:]]] + [[value] for value in added],
        [None] + list(expected),
    )


@pytest.mark.parametrize("k,initial,added,expected", [
    param(3,[4,5,8,2],[3,5,10,9,4],[4,5,5,8,8], id="example-1"),
    param(4,[7,7,7,7,8,3],[2,10,9,9],[7,7,7,8], id="example-2"),
    param(1,[],[-10000,10000,0],[-10000,10000,10000], id="empty-initial"),
    param(3,[-5,-4],[-3,-10,-2],[-5,-5,-4], id="fewer-than-k-initial"),
    param(1,[3],[2,4,4],[3,4,4], id="k-is-1"),
])
def test_examples_and_edges(k, initial, added, expected):
    """Examples and edge cases: the two LeetCode examples plus an empty initial list, fewer than k initial
    values, and k = 1. The list shows what each add returns."""
    run_stream(k, initial, added, expected)

def test_seeded_streams():
    """Brute-force check: 70 seeded streams with 0-29 initial values and 60 adds in -20 to 20, k up to
    len(initial) + 1, compared against sorting everything seen."""
    rng = Random(703)
    for _ in range(70):
        initial = [rng.randint(-20,20) for _ in range(rng.randrange(30))]
        k = rng.randint(1,len(initial)+1)
        seen = initial[:]
        added, expected = [], []
        for _ in range(60):
            value = rng.randint(-20,20)
            seen.append(value)
            added.append(value)
            expected.append(sorted(seen,reverse=True)[k-1])
        run_stream(k, initial, added, expected)

def test_independent_instances():
    """Edge case: two KthLargest objects with k = 1, one starting with [1] and one with [20]; each must
    keep its own values."""

    class Pair:
        def __init__(self):
            self.first, self.second = KthLargest(1, [1]), KthLargest(1, [20])

        def addFirst(self, val):
            return self.first.add(val)

        def addSecond(self, val):
            return self.second.add(val)

    run_ops(Pair, ["Pair", "addFirst", "addSecond"], [[], [5], [2]], [None, 5, 20])

def test_maximum_stream():
    """Performance: k = 10,001 with 10,000 zeros, then 10,000 adds of 10,000; every add returns 0."""
    run_stream(10001, [0]*10000, [10000]*10000, [0]*10000)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
