from collections import Counter
from copy import deepcopy
import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("tickets,expected", [
    param([["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]],
          ["JFK","MUC","LHR","SFO","SJC"], id="example-1"),
    param([["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]],
          ["JFK","ATL","JFK","SFO","ATL","SFO"], id="example-2"),
    param([["JFK","KUL"],["JFK","NRT"],["NRT","JFK"]], ["JFK","NRT","JFK","KUL"], id="smallest-first-is-dead-end",
          marks=hint("KUL sorts first but has no way back, so taking it greedily strands the NRT tickets.")),
    param([["JFK","AAA"]], ["JFK","AAA"], id="single-ticket", marks=hint("One ticket: the route is the start plus its destination.")),
    param([["JFK","AAA"],["AAA","JFK"],["JFK","AAA"]], ["JFK","AAA","JFK","AAA"], id="duplicate-tickets",
          marks=hint("JFK -> AAA appears twice and both copies must be used; a set of destinations drops one.")),
])
def test_examples_and_edges(tickets, expected):
    """Examples and edge cases: the two LeetCode examples, a lexically smallest choice that dead-ends,
    one ticket, and duplicate tickets.

    - Always choosing the smallest destination fails when it is a dead end; use Hierholzer's (add an airport to the route only when it has no tickets left, then reverse) or backtrack.
    - Store destinations in a list or multiset, not a set, so duplicate tickets are each used once.
    - The route must have len(tickets) + 1 airports and start at "JFK".
    """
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
    """Brute-force check: 65 random walks of 1-8 tickets over JFK, AAA, BBB, CCC (shuffled), compared
    against enumerating every route that uses all tickets and taking the smallest.
    The Message line shows the tickets.

    - A route shorter than len(tickets) + 1 means a smallest-first walk hit a dead end; use Hierholzer's or backtrack.
    - Repeated tickets and returns to JFK are common here; check that each ticket is used exactly once.
    - Sort destinations per airport (or sort reversed and pop from the end) so the first complete route is the smallest.
    - If you build the route in post-order, reverse it at the end.
    """
    rng = random.Random(332)
    airports = ["JFK", "AAA", "BBB", "CCC"]
    for _ in range(65):
        route = ["JFK"]
        for _ in range(rng.randint(1, 8)):
            route.append(rng.choice([a for a in airports if a != route[-1]]))
        tickets = [list(pair) for pair in zip(route, route[1:])]
        rng.shuffle(tickets)
        assert Solution().findItinerary(deepcopy(tickets)) == lexical_oracle(tickets), repr(tickets)


def test_ticket_limit():
    """Performance: 300 tickets (the limit), 150 copies each of JFK -> AAA and AAA -> JFK, so the route
    alternates JFK, AAA, ... and ends at JFK.

    - Removing a ticket with list.remove or scanning all tickets at each step is O(E^2); pop from a pre-sorted list for O(E log E).
    - Backtracking that copies the remaining ticket list at every step is slow at 300 tickets.
    - The route has 301 airports; a backtracking stop condition of len(route) == len(tickets) quits one ticket early.
    """
    tickets = [["JFK", "AAA"], ["AAA", "JFK"]] * 150
    expected = ["JFK"] + [airport for _ in range(150) for airport in ("AAA", "JFK")]
    assert Solution().findItinerary(tickets) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
