# Run the tests from the repo root:
#   run 543
#   run 0543-diameter-of-binary-tree
#   run 543 -v               # verbose output
#   run 543 -k <test_name>   # run only matching tests
#   run 543 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 543
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class TreeNode:
    """Provided binary-tree node type."""

    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [1, 2, 3, 4, 5])
    # print(Solution().diameterOfBinaryTree(root))
    # # expected: 3
    pass
