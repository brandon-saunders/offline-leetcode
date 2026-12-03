# Run the tests from the repo root:
#   run 206
#   run 0206-reverse-linked-list
#   run 206 -v               # verbose output
#   run 206 -k <test_name>   # run only matching tests
#   run 206 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 206
#   rst --all                # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class ListNode:
    """Provided node type for a singly linked list."""

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_list, list_values
    # head = build_list(ListNode, [1, 2, 3, 4, 5])
    # print(list_values(Solution().reverseList(head)))
    # # expected: [5, 4, 3, 2, 1]
    pass
