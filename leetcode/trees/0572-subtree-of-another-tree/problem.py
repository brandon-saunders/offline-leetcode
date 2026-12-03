# Run the tests from the repo root:
#   run 572
#   run 0572-subtree-of-another-tree
#   run 572 -v               # verbose output
#   run 572 -k <test_name>   # run only matching tests
#   run 572 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 572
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
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [3, 4, 5, 1, 2])
    # subRoot = build_tree(TreeNode, [4, 1, 2])
    # print(Solution().isSubtree(root, subRoot))
    # # expected: True
    pass
