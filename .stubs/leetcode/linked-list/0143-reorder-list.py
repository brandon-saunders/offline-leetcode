# Run the tests from the repo root:
#   run 143
#   run 0143-reorder-list
#   run 143 -v               # verbose output
#   run 143 -k <test_name>   # run only matching tests
#   run 143 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 143
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class ListNode:
    """Provided node type for a singly linked list."""

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_list, list_values
    # head = build_list(ListNode, [1, 2, 3, 4])
    # Solution().reorderList(head)
    # print(list_values(head))
    # # expected: [1, 4, 2, 3]
    pass
