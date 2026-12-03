# Run the tests from the repo root:
#   run 102
#   run 0102-binary-tree-level-order-traversal
#   run 102 -v               # verbose output
#   run 102 -k <test_name>   # run only matching tests
#   run 102 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 102
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class TreeNode:
    """Provided node type for a binary tree."""

    def __init__(
        self,
        val: int = 0,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [3, 9, 20, None, None, 15, 7])
    # print(Solution().levelOrder(root))
    # # expected: [[3], [9, 20], [15, 7]]
    pass
