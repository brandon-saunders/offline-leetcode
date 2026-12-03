import pytest

from problem import ListNode, Solution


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
    ([1,2,3,4,5], 2), ([1], 1), ([1,2], 1),
    ([1,2], 2), ([7,7,7,7], 3), ([0,100,0], 3),
])
def test_examples_and_boundaries(values, n):
    check_removal(values, n)


def test_every_deletion_position():
    for length in range(1, 31):
        for n in range(1, length + 1):
            check_removal([i % 5 for i in range(length)], n)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
