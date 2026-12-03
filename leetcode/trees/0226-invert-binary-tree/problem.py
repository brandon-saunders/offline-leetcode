# Run the tests from the repo root:
#   run 226
#   run 0226-invert-binary-tree
#   run 226 -v               # verbose output
#   run 226 -k <test_name>   # run only matching tests
#   run 226 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 226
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
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree, tree_values
    # root = build_tree(TreeNode, [4, 2, 7, 1, 3, 6, 9])
    # print(tree_values(Solution().invertTree(root)))
    # # expected: [4, 7, 2, 9, 6, 3, 1]
    pass
