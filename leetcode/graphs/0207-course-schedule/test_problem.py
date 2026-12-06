from itertools import permutations, product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("n,prerequisites,expected", [
    param(2, [[1, 0]], True, id="example-1"),
    param(2, [[1, 0], [0, 1]], False, id="example-2"),
    param(1, [], True, id="single-course", marks=hint("One course with no prerequisites can be taken.")),
    param(1, [[0, 0]], False, id="self-loop", marks=hint("A course that requires itself is a cycle of length 1.")),
    param(5, [], True, id="no-prerequisites",
          marks=hint("No edges at all; courses that appear in no pair still count and can all be taken.")),
    param(4, [[1, 0], [2, 0], [3, 1], [3, 2]], True, id="diamond",
          marks=hint("Course 3 is reached by two paths from 0. Reaching a finished course again is not a cycle.")),
    param(5, [[1, 0], [3, 2], [2, 3]], False, id="cycle-in-other-component",
          marks=hint("The cycle 2 <-> 3 is not connected to 0 or 1; search from every course, not only course 0.")),
    param(4, [[1, 0], [2, 1], [3, 2], [1, 3]], False, id="cycle-after-free-course",
          marks=hint("Course 0 is free, but 1 -> 2 -> 3 -> 1 is a cycle after it.")),
    param(4, [[0, 3], [1, 3], [2, 0], [2, 1]], True, id="shared-prerequisite",
          marks=hint("Course 2 needs 0 and 1, which both need 3. A DFS that treats any visited node as a cycle returns False here.")),
])
def test_examples_and_cycle_shapes(n, prerequisites, expected):
    """Examples and edge cases: the two LeetCode examples plus a self-loop, no prerequisites, diamonds, and
    cycles that are or are not connected to course 0. The answer is True exactly when there is no cycle.

    - In DFS, use three states: unvisited, on the current path, and done. Only an edge to a node on the current path is a cycle.
    - Start a search from every course 0..n-1. Courses with no edges and separate components must be checked too.
    - With Kahn's algorithm, the answer is True only if the number of courses removed equals n.
    """
    assert Solution().canFinish(n, [pair[:] for pair in prerequisites]) is expected


def permutation_oracle(n, prerequisites):
    # Exhaust all schedules, independent of cycle detection or indegrees.
    for order in permutations(range(n)):
        position = {course: i for i, course in enumerate(order)}
        if all(position[b] < position[a] for a, b in prerequisites):
            return True
    return False


def test_all_directed_graphs_up_to_three_courses():
    """Brute-force check: every directed graph on 1-3 courses, self-loops included, compared against trying
    every ordering of the courses. One Solution object is reused. The Message line shows (n, edges).

    - Start a search from every course. A cycle that course 0 cannot reach, even a self-loop like [1, 1], must still give False.
    - A wrong False on an acyclic graph usually means a course finished earlier was treated as a cycle.
    - Reset the graph and visit states inside canFinish. State kept on self from an earlier call gives wrong answers later.
    """
    solver = Solution()
    for n in range(1, 4):
        possible = list(product(range(n), repeat=2))
        for mask in range(1 << len(possible)):
            edges = [list(edge) for bit, edge in enumerate(possible) if mask & (1 << bit)]
            assert solver.canFinish(n, [edge[:] for edge in edges]) is permutation_oracle(n, edges), repr((n, edges))


def test_seeded_four_course_graphs():
    """Brute-force check: 100 random directed graphs on 4 courses with 0-16 edges, compared against trying
    every ordering. The Message line shows the edges.

    - Copy the failing edges into the -d block and draw the graph to see whether a cycle exists.
    - A wrong False on an acyclic graph usually means a node finished earlier was treated as still on the path.
    - A wrong True usually means the search skipped some starting courses or reset the on-path mark too early.
    """
    rng = Random(207)
    possible = list(product(range(4), repeat=2))
    solver = Solution()
    for _ in range(100):
        edges = [list(edge) for edge in rng.sample(possible, rng.randrange(17))]
        assert solver.canFinish(4, [edge[:] for edge in edges]) is permutation_oracle(4, edges), repr(edges)


def test_maximum_course_chain_and_back_edge():
    """Performance: a chain of 2,000 courses (True), then the same chain plus one edge that closes it into a
    cycle (False).

    - Recursive DFS goes 2,000 calls deep here. If recursion fails, switch to an explicit stack or Kahn's algorithm.
    - The back edge [0, 1999] makes course 0 depend on the last course; the cycle covers all 2,000 courses.
    """
    solver = Solution()
    chain = [[course, course - 1] for course in range(1, 2000)]
    assert solver.canFinish(2000, [edge[:] for edge in chain]) is True
    assert solver.canFinish(2000, chain + [[0, 1999]]) is False


def test_many_prerequisites():
    """Performance: 5,000 edges forming a dense acyclic graph on courses 0-100, out of 2,000 courses; the
    answer is True.

    - Mark a course done after its DFS finishes and skip it next time. Without that, DFS re-explores the same courses and takes exponential time.
    - Build an adjacency list once, O(V + E). Scanning the whole prerequisites list for each course is O(V * E).
    """
    edges = [[a, b] for a in range(101) for b in range(a)][:5000]
    assert len(edges) == 5000
    assert Solution().canFinish(2000, edges) is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
