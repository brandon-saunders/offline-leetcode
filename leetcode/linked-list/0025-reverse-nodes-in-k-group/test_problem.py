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


def check_groups(values, k):
    head, nodes = make_list(values)
    expected = []
    for start in range(0, len(nodes), k):
        group = nodes[start:start + k]
        expected.extend(reversed(group) if len(group) == k else group)
    saved = {id(node): node.val for node in nodes}
    result = Solution().reverseKGroup(head, k)
    assert_node_order(result, expected, [saved[id(node)] for node in expected])


@pytest.mark.parametrize("values,k", [
    param([1,2,3,4,5], 2, id="example-1"),
    param([1,2,3,4,5], 3, id="example-2"),
    param([0], 1, id="single-node", marks=hint("One node with k = 1 is returned unchanged.")),
    param([1,2,3], 1, id="k-is-1", marks=hint("Groups of one reverse to themselves, so the list is unchanged.")),
    param([1,2,3], 3, id="k-is-length", marks=hint("One group covers the whole list, so the whole list reverses and the old tail becomes the head.")),
    param([5,5,5,5,5], 2, id="equal-values", marks=hint("All values are equal; the test checks node identity, so the links must change, not the values.")),
    param([0,1000,2,3,4,5,6,7], 3, id="two-groups-and-leftover", marks=hint("Two full groups of 3 reverse; the last 2 nodes stay in order and must stay linked to the second group.")),
])
def test_examples_and_boundaries(values, k):
    """Examples and edge cases: the two LeetCode examples plus a single node, k = 1, k equal to the
    length, equal values, and a short leftover group. The test checks node identity, not just values.

    - Before reversing a group, count k nodes ahead. If fewer than k remain, leave them in their original order.
    - After reversing a group, link the previous group's tail to the new group head and the new group tail to the next group's head.
    - Relink nodes. Swapping .val between nodes fails the identity check.
    """
    check_groups(values, k)


def test_all_small_group_sizes():
    """Brute-force check: every length 1-20 and every k from 1 to the length, compared against
    reversing each full k-sized slice of the original nodes.

    - When the length is a multiple of k, the last reversed group's tail must end with next = None.
    - The leftover group of fewer than k nodes must not be reversed, even when only one full group came before it.
    - Return the head of the first reversed group, not the original head.
    """
    for length in range(1, 21):
        for k in range(1, length + 1):
            check_groups([i % 4 for i in range(length)], k)


@pytest.mark.parametrize("k", [1, 2, 4999, 5000])
def test_maximum_length(k):
    """Performance: a 5,000-node list with k = 1, 2, 4999, and 5000.

    - Recursing once per group is fine, but recursing once per node goes 5,000 deep. An iterative reversal avoids RecursionError.
    - Each node should be visited a constant number of times, O(n) total. Re-walking from the head for every group is O(n^2 / k).
    - k = 4999 leaves one node at the end in place; k = 5000 reverses the whole list.
    """
    check_groups([i % 1001 for i in range(5000)], k)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
