from collections import Counter
from copy import deepcopy
import random

import pytest

from problem import Solution


@pytest.mark.parametrize("tickets,expected", [
    ([["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]],
     ["JFK","MUC","LHR","SFO","SJC"]),
    ([["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]],
     ["JFK","ATL","JFK","SFO","ATL","SFO"]),
    ([["JFK","KUL"],["JFK","NRT"],["NRT","JFK"]], ["JFK","NRT","JFK","KUL"]),
    ([["JFK","AAA"]], ["JFK","AAA"]),
    ([["JFK","AAA"],["AAA","JFK"],["JFK","AAA"]], ["JFK","AAA","JFK","AAA"]),
])
def test_examples_and_edges(tickets, expected):
    assert Solution().findItinerary(deepcopy(tickets)) == expected


def lexical_oracle(tickets):
    counts = Counter(map(tuple, tickets))
    answers = []
    def visit(route):
        if len(route) == len(tickets) + 1:
            answers.append(route[:])
            return
        for origin, destination in sorted(counts):
            if origin == route[-1] and counts[origin, destination]:
                counts[origin, destination] -= 1
                visit(route + [destination])
                counts[origin, destination] += 1
    visit(["JFK"])
    return min(answers)


def test_small_walks_against_ticket_enumeration():
    rng = random.Random(332)
    airports = ["JFK", "AAA", "BBB", "CCC"]
    for _ in range(65):
        route = ["JFK"]
        for _ in range(rng.randint(1, 8)):
            route.append(rng.choice([a for a in airports if a != route[-1]]))
        tickets = [list(pair) for pair in zip(route, route[1:])]
        rng.shuffle(tickets)
        assert Solution().findItinerary(deepcopy(tickets)) == lexical_oracle(tickets)


def test_ticket_limit():
    tickets = [["JFK", "AAA"], ["AAA", "JFK"]] * 150
    expected = ["JFK"] + [airport for _ in range(150) for airport in ("AAA", "JFK")]
    assert Solution().findItinerary(tickets) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
