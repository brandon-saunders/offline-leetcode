# Run the tests from the repo root:
#   run 105
#   run 0105-construct-binary-tree-from-preorder-and-inorder-traversal
#   run 105 -v               # verbose output
#   run 105 -k <test_name>   # run only matching tests
#   run 105 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 105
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
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import tree_values
    # print(tree_values(Solution().buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])))
    # # expected: [3, 9, 20, None, None, 15, 7]
    pass
