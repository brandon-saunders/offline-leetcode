# Run the tests from the repo root:
#   run 19
#   run 0019-remove-nth-node-from-end-of-list
#   run 19 -v               # verbose output
#   run 19 -k <test_name>   # run only matching tests
#   run 19 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 19
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class ListNode:
    """Provided node type for a singly linked list."""

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_list, list_values
    # head = build_list(ListNode, [1, 2, 3, 4, 5])
    # n = 2
    # print(list_values(Solution().removeNthFromEnd(head, n)))
    # # expected: [1, 2, 3, 5]
    pass
