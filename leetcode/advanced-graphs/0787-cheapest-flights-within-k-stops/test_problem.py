from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_price(n, flights, src, dst, k, expected):
    check(lambda: Solution().findCheapestPrice(n, deepcopy(flights), src, dst, k), expected,
          inputs={"n": n, "flights": flights, "src": src, "dst": dst, "k": k})


@pytest.mark.parametrize("n,flights,src,dst,k,expected", [
    param(4, [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], 0, 3, 1, 700, id="example-1"),
    param(3, [[0,1,100],[1,2,100],[0,2,500]], 0, 2, 1, 200, id="example-2"),
    param(3, [[0,1,100],[1,2,100],[0,2,500]], 0, 2, 0, 500, id="example-3"),
    param(2, [], 0, 1, 1, -1, id="no-flights"),
    param(2, [[0,1,10000]], 1, 0, 1, -1, id="flight-wrong-direction"),
    param(5, [[0,1,1],[1,2,1],[0,2,5],[2,3,1],[3,4,1]], 0, 4, 2, 7, id="cheapest-path-has-too-many-stops"),
    param(3, [[0,1,1],[1,2,1]], 0, 2, 0, -1, id="zero-stops-no-direct-flight"),
])
def test_examples_and_edges(n, flights, src, dst, k, expected):
    """Examples and edge cases: the three LeetCode examples plus no flights, a one-way flight in the
    wrong direction, a cheaper path that needs too many stops, and k = 0."""
    check_price(n, flights, src, dst, k, expected)


def bounded_walk_oracle(n, flights, src, dst, k):
    answers = []
    def visit(u, remaining, total):
        if u == dst:
            answers.append(total)
        if remaining:
            for a, b, price in flights:
                if a == u:
                    visit(b, remaining - 1, total + price)
    visit(src, k + 1, 0)
    return min(answers, default=-1)


def test_small_flight_networks():
    """Brute-force check: 100 random flight networks of 2-6 cities with prices 1-30 and random k,
    compared against trying every walk of up to k + 1 flights."""
    rng = random.Random(787)
    for _ in range(100):
        n = rng.randint(2, 6)
        pairs = [(u,v) for u in range(n) for v in range(n) if u != v]
        rng.shuffle(pairs)
        flights = [[u,v,rng.randint(1,30)] for u,v in pairs[:rng.randint(0,n*(n-1)//2)]]
        src, dst = rng.sample(range(n), 2)
        k = rng.randrange(n)
        expected = bounded_walk_oracle(n, flights, src, dst, k)
        check_price(n, flights, src, dst, k, expected)


def test_flight_limit_and_large_prices():
    """Edge case: a chain of 99 flights 0 -> 1 -> ... -> 99 costing 10,000 each. Reaching 99 needs 98
    stops, so k = 97 gives -1 and k = 98 gives 990,000."""
    flights = [[u, u+1, 10000] for u in range(99)]
    check_price(100, flights, 0, 99, 97, -1)
    check(lambda: Solution().findCheapestPrice(100, flights, 0, 99, 98), 990000,
          inputs={"n": 100, "flights": flights, "src": 0, "dst": 99, "k": 98})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
