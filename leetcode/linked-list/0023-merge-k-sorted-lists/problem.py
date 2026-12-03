# Run the tests from the repo root:
#   run 23
#   run 0023-merge-k-sorted-lists
#   run 23 -v               # verbose output
#   run 23 -k <test_name>   # run only matching tests
#   run 23 -d               # run this file's __main__ block (debugging)
#
# Reset the problem (asks for confirmation):
#   rst 23
#   rst --all               # reset all problems
# Without the .venv activated, use scripts/run and scripts/rst instead.

from __future__ import annotations


class ListNode:
    """Provided node type for a singly linked list."""

    def __init__(self, val: int = 0, next: ListNode | None = None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        raise NotImplementedError


if __name__ == "__main__":
    # from debug_helpers import build_list, list_values
    # lists = [build_list(ListNode, values) for values in [[1, 4, 5], [1, 3, 4], [2, 6]]]
    # print(list_values(Solution().mergeKLists(lists)))
    # # expected: [1, 1, 2, 3, 4, 4, 5, 6]
    pass
