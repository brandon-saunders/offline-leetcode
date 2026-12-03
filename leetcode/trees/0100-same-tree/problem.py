# Run the tests from the repo root:
#   run 100
#   run 0100-same-tree
#   run 100 -v               # verbose output
#   run 100 -k <test_name>   # run only matching tests
#   run 100 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 100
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
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # p = build_tree(TreeNode, [1, 2, 3])
    # q = build_tree(TreeNode, [1, 2, 3])
    # print(Solution().isSameTree(p, q))
    # # expected: True
    pass
