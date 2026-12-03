# Run the tests from the repo root:
#   run 124
#   run 0124-binary-tree-maximum-path-sum
#   run 124 -v               # verbose output
#   run 124 -k <test_name>   # run only matching tests
#   run 124 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 124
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
    def maxPathSum(self, root: TreeNode | None) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [1, 2, 3])
    # print(Solution().maxPathSum(root))
    # # expected: 6
    pass
