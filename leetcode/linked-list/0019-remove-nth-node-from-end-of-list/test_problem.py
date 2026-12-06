import pytest
from pytest import param

from problem import ListNode, Solution

hint = pytest.mark.hint


def make_list(values):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    return (nodes[0] if nodes else None), nodes


def read_nodes(head, expected_length):
    nodes = []
    for _ in range(expected_length):
        assert head is not None, "Result ended before the expected length"
        nodes.append(head)
        head = head.next
    assert head is None, "Result has extra nodes or a cycle"
    return nodes


def assert_node_order(head, expected, original_values):
    actual = read_nodes(head, len(expected))
    assert all(a is e for a, e in zip(actual, expected))
    assert [node.val for node in actual] == original_values


def check_removal(values, n):
    head, nodes = make_list(values)
    index = len(values) - n
    expected = nodes[:index] + nodes[index + 1:]
    result = Solution().removeNthFromEnd(head, n)
    assert_node_order(result, expected, values[:index] + values[index + 1:])


@pytest.mark.parametrize("values,n", [
    param([1,2,3,4,5], 2, id="example-1"),
    param([1], 1, id="example-2"),
    param([1,2], 1, id="example-3"),
    param([1,2], 2, id="remove-head", marks=hint("n equals the length, so the head itself goes; return head.next.")),
    param([7,7,7,7], 3, id="equal-values", marks=hint("All values are equal; the test checks node identity, so remove the second node object, not just any 7.")),
    param([0,100,0], 3, id="remove-head-of-three", marks=hint("n = 3 on a 3-node list removes the head again; a dummy node before head handles this without a special case.")),
])
def test_examples_and_boundaries(values, n):
    """Examples and edge cases: the three LeetCode examples plus removing the head and removing
    from lists of equal values. The test checks that the remaining nodes are the original objects.

    - When n equals the list length, the head is removed. Start both pointers at a dummy node before head and return dummy.next.
    - Move the fast pointer n + 1 steps ahead of slow (from the dummy), so slow stops just before the node to remove.
    - Unlink the node with slow.next = slow.next.next. Do not build a new list or copy values between nodes.
    """
    check_removal(values, n)


def test_every_deletion_position():
    """Brute-force check: every list length 1-30 and every n from 1 to the length, with values i % 5.
    Each result must keep the original nodes in order, minus the removed one.

    - n = 1 removes the tail. The node before it must end up with next = None.
    - n = length removes the head. Without a dummy node, slow has nothing before the head to relink.
    - An off-by-one in the gap between fast and slow removes the neighbor of the right node. Check this on [1,2,3] with n = 1, 2, 3.
    """
    for length in range(1, 31):
        for n in range(1, length + 1):
            check_removal([i % 5 for i in range(length)], n)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
