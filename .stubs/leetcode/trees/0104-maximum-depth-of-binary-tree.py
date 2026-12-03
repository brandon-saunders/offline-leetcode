# Run the tests from the repo root:
#   run 104
#   run 0104-maximum-depth-of-binary-tree
#   run 104 -v               # verbose output
#   run 104 -k <test_name>   # run only matching tests
#   run 104 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 104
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
    def maxDepth(self, root: TreeNode | None) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [3, 9, 20, None, None, 15, 7])
    # print(Solution().maxDepth(root))
    # # expected: 3
    pass
