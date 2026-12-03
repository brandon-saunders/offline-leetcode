# Run the tests from the repo root:
#   run 297
#   run 0297-serialize-and-deserialize-binary-tree
#   run 297 -v               # verbose output
#   run 297 -k <test_name>   # run only matching tests
#   run 297 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 297
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class TreeNode:
    """Provided binary-tree node type."""

    def __init__(self, x: int):
        self.val = x
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        raise NotImplementedError

    def deserialize(self, data: str) -> TreeNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_tree, tree_values
    # root = build_tree(TreeNode, [1, 2, 3, None, None, 4, 5])
    # data = Codec().serialize(root)
    # print(data)
    # print(tree_values(Codec().deserialize(data)))
    # # expected: [1, 2, 3, None, None, 4, 5]
    pass
