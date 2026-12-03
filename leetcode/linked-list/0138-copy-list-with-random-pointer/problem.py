# Run the tests from the repo root:
#   run 138
#   run 0138-copy-list-with-random-pointer
#   run 138 -v               # verbose output
#   run 138 -k <test_name>   # run only matching tests
#   run 138 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 138
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class Node:
    """Provided singly linked node with an additional random link."""

    def __init__(self, x: int, next: Node | None = None, random: Node | None = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: Node | None) -> Node | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_random_list, random_list_values
    # head = build_random_list(Node, [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]])
    # print(random_list_values(Solution().copyRandomList(head)))
    # # expected: [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    pass
