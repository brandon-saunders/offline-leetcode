# Run the tests from the repo root:
#   run 1448
#   run 1448-count-good-nodes-in-binary-tree
#   run 1448 -v               # verbose output
#   run 1448 -k <test_name>   # run only matching tests
#   run 1448 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 1448
#   rst --all                 # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class TreeNode:
    """Provided binary-tree node type."""

    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [3, 1, 4, 3, None, 1, 5])
    # print(Solution().goodNodes(root))
    # # expected: 4
    pass
