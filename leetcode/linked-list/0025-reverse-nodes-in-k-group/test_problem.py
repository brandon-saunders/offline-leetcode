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
    ([1,2,3,4,5], 2), ([1,2,3,4,5], 3), ([0], 1),
    ([1,2,3], 1), ([1,2,3], 3), ([5,5,5,5,5], 2),
    ([0,1000,2,3,4,5,6,7], 3),
])
def test_examples_and_boundaries(values, k):
    check_groups(values, k)


def test_all_small_group_sizes():
    for length in range(1, 21):
        for k in range(1, length + 1):
            check_groups([i % 4 for i in range(length)], k)


@pytest.mark.parametrize("k", [1, 2, 4999, 5000])
def test_maximum_length(k):
    check_groups([i % 1001 for i in range(5000)], k)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
