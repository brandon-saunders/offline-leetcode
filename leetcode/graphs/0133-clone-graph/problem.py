# Run the tests from the repo root:
#   run 133
#   run 0133-clone-graph
#   run 133 -v               # verbose output
#   run 133 -k <test_name>   # run only matching tests
#   run 133 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 133
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

class Node:
    """Provided graph node; each instance owns its neighbor list."""

    def __init__(self, val: int = 0, neighbors: list["Node"] | None = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: "Node | None") -> "Node | None":
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_graph, graph_values
    # node = build_graph(Node, [[2, 4], [1, 3], [2, 4], [1, 3]])
    # clone = Solution().cloneGraph(node)
    # print(clone is not node)
    # # expected: True
    # print(graph_values(clone))
    # # expected: [[2, 4], [1, 3], [2, 4], [1, 3]]
    pass
