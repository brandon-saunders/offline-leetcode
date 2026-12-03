# Run the tests from the repo root:
#   run 98
#   run 0098-validate-binary-search-tree
#   run 98 -v               # verbose output
#   run 98 -k <test_name>   # run only matching tests
#   run 98 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 98
#   rst --all               # reset all problems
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
    def isValidBST(self, root: TreeNode | None) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [2, 1, 3])
    # print(Solution().isValidBST(root))
    # # expected: True
    pass
