# Run the tests from the repo root:
#   run 25
#   run 0025-reverse-nodes-in-k-group
#   run 25 -v               # verbose output
#   run 25 -k <test_name>   # run only matching tests
#   run 25 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 25
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class ListNode:
    """Provided node type for a singly linked list."""

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_list, list_values
    # head = build_list(ListNode, [1, 2, 3, 4, 5])
    # k = 2
    # print(list_values(Solution().reverseKGroup(head, k)))
    # # expected: [2, 1, 4, 3, 5]
    pass
