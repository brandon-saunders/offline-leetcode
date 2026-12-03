# Run the tests from the repo root:
#   run 141
#   run 0141-linked-list-cycle
#   run 141 -v               # verbose output
#   run 141 -k <test_name>   # run only matching tests
#   run 141 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 141
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class ListNode:
    """Provided node type for a singly linked list."""

    def __init__(self, x: int):
        self.val = x
        self.next = None


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_list
    # head = build_list(ListNode, [3, 2, 0, -4], pos=1)
    # print(Solution().hasCycle(head))
    # # expected: True
    pass
