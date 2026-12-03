# Run the tests from the repo root:
#   run 21
#   run 0021-merge-two-sorted-lists
#   run 21 -v               # verbose output
#   run 21 -k <test_name>   # run only matching tests
#   run 21 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 21
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class ListNode:
    """Provided node type for a singly linked list."""

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_list, list_values
    # list1 = build_list(ListNode, [1, 2, 4])
    # list2 = build_list(ListNode, [1, 3, 4])
    # print(list_values(Solution().mergeTwoLists(list1, list2)))
    # # expected: [1, 1, 2, 3, 4, 4]
    pass
