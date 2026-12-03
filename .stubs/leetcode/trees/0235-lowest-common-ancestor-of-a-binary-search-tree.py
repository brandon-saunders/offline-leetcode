# Run the tests from the repo root:
#   run 235
#   run 0235-lowest-common-ancestor-of-a-binary-search-tree
#   run 235 -v               # verbose output
#   run 235 -k <test_name>   # run only matching tests
#   run 235 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 235
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class TreeNode:
    """Provided binary-tree node type."""

    def __init__(self, x: int):
        self.val = x
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree, find_node
    # root = build_tree(TreeNode, [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    # p, q = find_node(root, 2), find_node(root, 8)
    # print(Solution().lowestCommonAncestor(root, p, q).val)
    # # expected: 6
    pass
