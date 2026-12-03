# Run the tests from the repo root:
#   run 110
#   run 0110-balanced-binary-tree
#   run 110 -v               # verbose output
#   run 110 -k <test_name>   # run only matching tests
#   run 110 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 110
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
    def isBalanced(self, root: TreeNode | None) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [3, 9, 20, None, None, 15, 7])
    # print(Solution().isBalanced(root))
    # # expected: True
    pass
