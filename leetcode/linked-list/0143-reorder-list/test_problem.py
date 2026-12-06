import pytest
from pytest import param

from problem import ListNode, Solution

hint = pytest.mark.hint


def check_reorder(values):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    expected = []
    left, right = 0, len(nodes) - 1
    while left <= right:
        expected.append(nodes[left])
        if left != right:
            expected.append(nodes[right])
        left += 1
        right -= 1
    head = nodes[0]
    assert Solution().reorderList(head) is None
    current = head
    for node in expected:
        assert current is node, f"length={len(values)}"
        current = current.next
    assert current is None
    assert [node.val for node in nodes] == values


@pytest.mark.parametrize('values', [
    param([1, 2, 3, 4], id="example-1"),
    param([1, 2, 3, 4, 5], id="example-2"),
    param([1], id="single-node", marks=hint("One node is already in order; return without touching it.")),
    param([1, 2], id="two-nodes", marks=hint("L0 -> L1 is already the reordered form, so the list is unchanged.")),
    param([1, 2, 3], id="three-nodes", marks=hint("Odd length: the result is 1 -> 3 -> 2, and the middle node 2 ends the list.")),
    param([1000, 1, 1000, 1, 1000, 1], id="repeated-values", marks=hint("Values repeat, so the test checks node identity; relink nodes instead of copying values.")),
    param([7] * 7, id="all-equal", marks=hint("Seven equal values: a values-only check would pass, but the node order must still be L0, L6, L1, L5, L2, L4, L3.")),
])
def test_examples_and_boundaries(values):
    """Examples and edge cases: the two LeetCode examples plus one, two, and three nodes and lists of
    repeated values. The method must return None and relink the original nodes in place.

    - Split at the middle, reverse the second half, then merge the halves one node at a time. Cut the first half with mid.next = None.
    - For odd lengths the first half keeps the extra middle node, and it must end the list with next = None.
    - Return None and change links only. Building a new list or swapping values fails the identity checks.
    """
    check_reorder(values)


def test_short_lengths():
    """Brute-force check: every length 1-100, compared against taking nodes alternately from the
    front and the back. The Message line shows the length.

    - Odd and even lengths put the middle in different places. Check slow/fast so the first half has ceil(n / 2) nodes.
    - Forgetting to cut the first half from the second leaves a cycle, reported as "extra nodes or a cycle" or a timeout.
    - The merge must stop when the reversed half runs out, without dropping the last node of the first half.
    """
    for length in range(1, 101):
        check_reorder([1 + i % 1000 for i in range(length)])


def test_maximum_length():
    """Performance: a 50,000-node list.

    - Walking to the current tail for each pair is O(n^2). Find the middle, reverse, and merge in O(n).
    - Recursing once per node goes 50,000 deep. Use loops for the reverse and the merge.
    """
    check_reorder([1 + i % 1000 for i in range(50000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
