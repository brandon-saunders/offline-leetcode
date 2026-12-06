import pytest
from pytest import param

from problem import ListNode, Solution
from testinfo import check


def make_list(values):
    nodes = [ListNode(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    return (nodes[0] if nodes else None), nodes


def read_nodes(head, expected_length):
    nodes = []
    for _ in range(expected_length):
        assert head is not None, "the result list is shorter than expected"
        nodes.append(head)
        head = head.next
    assert head is None, "the result list has extra nodes or a cycle"
    return nodes


def assert_node_order(head, expected, original_values):
    actual = read_nodes(head, len(expected))
    assert all(a is e for a, e in zip(actual, expected)), \
        "the result must be the original nodes, relinked with each full group of k reversed"
    assert [node.val for node in actual] == original_values, "a node's value was changed"


def check_groups(values, k):
    head, nodes = make_list(values)
    expected = []
    for start in range(0, len(nodes), k):
        group = nodes[start:start + k]
        expected.extend(reversed(group) if len(group) == k else group)
    saved = {id(node): node.val for node in nodes}
    expected_values = [saved[id(node)] for node in expected]

    def valid(result):
        assert_node_order(result, expected, expected_values)
        return True

    check(lambda: Solution().reverseKGroup(head, k), expected_values,
          inputs={"head": head, "k": k}, valid=valid)


@pytest.mark.parametrize("values,k", [
    param([1,2,3,4,5], 2, id="example-1"),
    param([1,2,3,4,5], 3, id="example-2"),
    param([0], 1, id="single-node"),
    param([1,2,3], 1, id="k-is-1"),
    param([1,2,3], 3, id="k-is-length"),
    param([5,5,5,5,5], 2, id="equal-values"),
    param([0,1000,2,3,4,5,6,7], 3, id="two-groups-and-leftover"),
])
def test_examples_and_boundaries(values, k):
    """Examples and edge cases: the two LeetCode examples plus a single node, k = 1, k equal to the
    length, equal values, and a short leftover group. The test checks node identity, not just values."""
    check_groups(values, k)


def test_all_small_group_sizes():
    """Brute-force check: every length 1-20 and every k from 1 to the length, compared against
    reversing each full k-sized slice of the original nodes."""
    for length in range(1, 21):
        for k in range(1, length + 1):
            check_groups([i % 4 for i in range(length)], k)


@pytest.mark.parametrize("k", [1, 2, 4999, 5000])
def test_maximum_length(k):
    """Performance: a 5,000-node list with k = 1, 2, 4999, and 5000."""
    check_groups([i % 1001 for i in range(5000)], k)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
