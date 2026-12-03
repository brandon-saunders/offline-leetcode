# Run the tests from the repo root:
#   run 199
#   run 0199-binary-tree-right-side-view
#   run 199 -v               # verbose output
#   run 199 -k <test_name>   # run only matching tests
#   run 199 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 199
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
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree
    # root = build_tree(TreeNode, [1, 2, 3, None, 5, None, 4])
    # print(Solution().rightSideView(root))
    # # expected: [1, 3, 4]
    pass
