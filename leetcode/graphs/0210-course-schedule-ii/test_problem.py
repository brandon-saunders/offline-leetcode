from itertools import permutations
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check_order(n, edges, possible, solver=None):
    solver = solver or Solution()
    result = solver.findOrder(n, [edge[:] for edge in edges])
    assert isinstance(result, list)
    if not possible:
        assert result == []
        return
    assert len(result) == n
    assert set(result) == set(range(n))
    positions = {course: index for index, course in enumerate(result)}
    assert all(positions[before] < positions[after] for after, before in edges)


@pytest.mark.parametrize("n,edges,possible", [
    param(2, [[1, 0]], True, id="example-1"),
    param(4, [[1, 0], [2, 0], [3, 1], [3, 2]], True, id="example-2"),
    param(1, [], True, id="example-3"),
    param(6, [], True, id="no-prerequisites",
          marks=hint("No edges: any order works, but all 6 courses must appear exactly once.")),
    param(2, [[1, 0], [0, 1]], False, id="two-cycle", marks=hint("Courses 0 and 1 require each other, so return [].")),
    param(5, [[1, 0], [3, 2], [2, 3]], False, id="cycle-in-other-component",
          marks=hint("2 and 3 form a cycle apart from the rest. Return [], not a partial order of the other courses.")),
    param(4, [[0, 3], [1, 3], [2, 0], [2, 1]], True, id="shared-prerequisite",
          marks=hint("3 must come first and 2 last; course 2 depends on two courses that share prerequisite 3.")),
    param(5, [[1, 0], [2, 1], [3, 2], [0, 3]], False, id="four-cycle-plus-free-course",
          marks=hint("0 -> 1 -> 2 -> 3 -> 0 is a cycle and course 4 is free; the answer is [], not [4].")),
])
def test_examples_and_order_contract(n, edges, possible):
    """Examples and edge cases: the three LeetCode examples plus no prerequisites, cycles inside and outside
    the main component, and a shared prerequisite. Any valid order is accepted; a cycle must give [].

    - Each pair [a, b] means b comes before a. Building edges a -> b instead of b -> a returns the order reversed.
    - With Kahn's algorithm, return the order only if it holds all n courses; otherwise return [].
    - Courses with no edges must still appear in the result. Seed the queue with every course whose indegree is 0, not only those named in a pair.
    """
    check_order(n, edges, possible)


def any_valid_permutation(n, edges):
    for order in permutations(range(n)):
        positions = {course: index for index, course in enumerate(order)}
        if all(positions[b] < positions[a] for a, b in edges):
            return True
    return False


def test_exhaustive_small_graphs():
    """Brute-force check: every directed graph without self-loops on 1-3 courses, checking that the returned
    order lists every course once and respects every edge, or is [] when no order exists. One Solution is reused.

    - Reset the graph, indegrees, and result list inside findOrder. Lists stored on self keep entries from earlier calls.
    - A result with a repeated course usually means a course was enqueued each time its indegree was decremented, not only when it reached 0.
    - In DFS post-order, the finished list comes out reversed; reverse it once at the end.
    """
    solver = Solution()
    for n in range(1, 4):
        possible = [(a, b) for a in range(n) for b in range(n) if a != b]
        for mask in range(1 << len(possible)):
            edges = [list(edge) for bit, edge in enumerate(possible) if mask & (1 << bit)]
            check_order(n, edges, any_valid_permutation(n, edges), solver)


def test_seeded_graphs():
    """Brute-force check: 120 random directed graphs on 4 courses with 0-12 edges, checked the same way as the
    exhaustive test.

    - Run the failing seed's edges in the -d block and check which edge [after, before] the returned order breaks.
    - Returning a partial order when a cycle exists fails here; check len(order) == n before returning.
    """
    rng = Random(210)
    solver = Solution()
    possible = [(a, b) for a in range(4) for b in range(4) if a != b]
    for _ in range(120):
        edges = [list(edge) for edge in rng.sample(possible, rng.randrange(13))]
        check_order(4, edges, any_valid_permutation(4, edges), solver)


def test_maximum_chain_and_disconnected_courses():
    """Performance: a 2,000-course chain where only one order works, then 2,000 courses with a single edge.

    - Recursive DFS goes 2,000 calls deep on the chain; use Kahn's algorithm or an explicit stack if recursion fails.
    - Using list.pop(0) as the queue is O(n) per pop; use collections.deque.
    - In the second call, 1,998 courses have no edges and must all be in the result.
    """
    check_order(2000, [[i, i - 1] for i in range(1, 2000)], True)
    check_order(2000, [[1, 0]], True)


def test_dense_dag_and_cycle():
    """Performance: a complete DAG on 100 courses (4,950 edges) with one valid order, then the same graph plus
    [0, 99], which creates a cycle.

    - Without a done state in DFS, revisiting shared prerequisites takes exponential time on this graph.
    - With the extra edge every course is in or after the cycle, so Kahn's algorithm removes nothing and the answer is [].
    """
    edges = [[a, b] for a in range(100) for b in range(a)]
    check_order(100, edges, True)
    check_order(100, edges + [[0, 99]], False)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
