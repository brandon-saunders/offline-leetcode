# Run the tests from the repo root:
#   run 2
#   run 0002-add-two-numbers
#   run 2 -v               # verbose output
#   run 2 -k <test_name>   # run only matching tests
#   run 2 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 2
#   rst --all              # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class ListNode:
    """Provided node type for a singly linked list."""

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_list, list_values
    # l1 = build_list(ListNode, [2, 4, 3])
    # l2 = build_list(ListNode, [5, 6, 4])
    # print(list_values(Solution().addTwoNumbers(l1, l2)))
    # # expected: [7, 0, 8]
    pass
