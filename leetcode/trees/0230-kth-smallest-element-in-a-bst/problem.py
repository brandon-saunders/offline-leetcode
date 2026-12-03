# Run the tests from the repo root:
#   run 230
#   run 0230-kth-smallest-element-in-a-bst
#   run 230 -v               # verbose output
#   run 230 -k <test_name>   # run only matching tests
#   run 230 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 230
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
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [3, 1, 4, None, 2])
    # k = 1
    # print(Solution().kthSmallest(root, k))
    # # expected: 1
    pass
