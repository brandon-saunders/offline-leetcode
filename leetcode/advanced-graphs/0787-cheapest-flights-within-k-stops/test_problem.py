from copy import deepcopy
import random

import pytest

from problem import Solution


@pytest.mark.parametrize("n,flights,src,dst,k,expected", [
    (4, [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], 0, 3, 1, 700),
    (3, [[0,1,100],[1,2,100],[0,2,500]], 0, 2, 1, 200),
    (3, [[0,1,100],[1,2,100],[0,2,500]], 0, 2, 0, 500),
    (2, [], 0, 1, 1, -1),
    (2, [[0,1,10000]], 1, 0, 1, -1),
    (5, [[0,1,1],[1,2,1],[0,2,5],[2,3,1],[3,4,1]], 0, 4, 2, 7),
    (3, [[0,1,1],[1,2,1]], 0, 2, 0, -1),
])
def test_examples_and_edges(n, flights, src, dst, k, expected):
    assert Solution().findCheapestPrice(n, deepcopy(flights), src, dst, k) == expected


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
    rng = random.Random(787)
    for _ in range(100):
        n = rng.randint(2, 6)
        pairs = [(u,v) for u in range(n) for v in range(n) if u != v]
        rng.shuffle(pairs)
        flights = [[u,v,rng.randint(1,30)] for u,v in pairs[:rng.randint(0,n*(n-1)//2)]]
        src, dst = rng.sample(range(n), 2)
        k = rng.randrange(n)
        expected = bounded_walk_oracle(n, flights, src, dst, k)
        assert Solution().findCheapestPrice(n, deepcopy(flights), src, dst, k) == expected


def test_flight_limit_and_large_prices():
    flights = [[u, u+1, 10000] for u in range(99)]
    assert Solution().findCheapestPrice(100, deepcopy(flights), 0, 99, 97) == -1
    assert Solution().findCheapestPrice(100, flights, 0, 99, 98) == 990000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
