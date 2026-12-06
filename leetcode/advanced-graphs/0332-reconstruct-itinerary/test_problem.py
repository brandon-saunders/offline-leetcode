from collections import Counter
from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_itinerary(tickets, expected):
    check(lambda: Solution().findItinerary(deepcopy(tickets)), expected, inputs={"tickets": tickets})


@pytest.mark.parametrize("tickets,expected", [
    param([["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]],
          ["JFK","MUC","LHR","SFO","SJC"], id="example-1"),
    param([["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]],
          ["JFK","ATL","JFK","SFO","ATL","SFO"], id="example-2"),
    param([["JFK","KUL"],["JFK","NRT"],["NRT","JFK"]], ["JFK","NRT","JFK","KUL"], id="smallest-first-is-dead-end"),
    param([["JFK","AAA"]], ["JFK","AAA"], id="single-ticket"),
    param([["JFK","AAA"],["AAA","JFK"],["JFK","AAA"]], ["JFK","AAA","JFK","AAA"], id="duplicate-tickets"),
])
def test_examples_and_edges(tickets, expected):
    """Examples and edge cases: the two LeetCode examples, a lexically smallest choice that dead-ends,
    one ticket, and duplicate tickets."""
    check_itinerary(tickets, expected)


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
    """Brute-force check: 65 random walks of 1-8 tickets over JFK, AAA, BBB, CCC (shuffled), compared
    against enumerating every route that uses all tickets and taking the smallest."""
    rng = random.Random(332)
    airports = ["JFK", "AAA", "BBB", "CCC"]
    for _ in range(65):
        route = ["JFK"]
        for _ in range(rng.randint(1, 8)):
            route.append(rng.choice([a for a in airports if a != route[-1]]))
        tickets = [list(pair) for pair in zip(route, route[1:])]
        rng.shuffle(tickets)
        check_itinerary(tickets, lexical_oracle(tickets))


def test_ticket_limit():
    """Performance: 300 tickets (the limit), 150 copies each of JFK -> AAA and AAA -> JFK, so the route
    alternates JFK, AAA, ... and ends at JFK."""
    tickets = [["JFK", "AAA"], ["AAA", "JFK"]] * 150
    expected = ["JFK"] + [airport for _ in range(150) for airport in ("AAA", "JFK")]
    check(lambda: Solution().findItinerary(tickets), expected, inputs={"tickets": [t[:] for t in tickets]})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
