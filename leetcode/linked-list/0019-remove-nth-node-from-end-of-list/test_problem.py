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
        "the result must be the original nodes, minus the removed one, in their original order"
    assert [node.val for node in actual] == original_values, "a node's value was changed"


def check_removal(values, n):
    head, nodes = make_list(values)
    index = len(values) - n
    expected_nodes = nodes[:index] + nodes[index + 1:]
    expected_values = values[:index] + values[index + 1:]

    def valid(result):
        assert_node_order(result, expected_nodes, expected_values)
        return True

    check(lambda: Solution().removeNthFromEnd(head, n), expected_values,
          inputs={"head": head, "n": n}, valid=valid)


@pytest.mark.parametrize("values,n", [
    param([1,2,3,4,5], 2, id="example-1"),
    param([1], 1, id="example-2"),
    param([1,2], 1, id="example-3"),
    param([1,2], 2, id="remove-head"),
    param([7,7,7,7], 3, id="equal-values"),
    param([0,100,0], 3, id="remove-head-of-three"),
])
def test_examples_and_boundaries(values, n):
    """Examples and edge cases: the three LeetCode examples plus removing the head and removing
    from lists of equal values. The test checks that the remaining nodes are the original objects."""
    check_removal(values, n)


def test_every_deletion_position():
    """Brute-force check: every list length 1-30 and every n from 1 to the length, with values i % 5.
    Each result must keep the original nodes in order, minus the removed one."""
    for length in range(1, 31):
        for n in range(1, length + 1):
            check_removal([i % 5 for i in range(length)], n)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
