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


def check_sum(left, right, expected):
    l1, _ = make_list(left)
    l2, _ = make_list(right)
    result = Solution().addTwoNumbers(l1, l2)
    actual = read_nodes(result, len(expected))
    assert [node.val for node in actual] == expected


@pytest.mark.parametrize("left,right,expected", [
    ([2,4,3], [5,6,4], [7,0,8]),
    ([0], [0], [0]),
    ([9,9,9,9,9,9,9], [9,9,9,9], [8,9,9,9,0,0,0,1]),
    ([9], [1], [0,1]),
    ([0], [7,0,1], [7,0,1]),
    ([1], [9,9,9], [0,0,0,1]),
    ([9] * 100, [1], [0] * 100 + [1]),
    ([9] * 100, [9] * 100, [8] + [9] * 99 + [1]),
])
def test_examples_and_boundaries(left, right, expected):
    check_sum(left, right, expected)


def test_small_integer_oracle():
    for a in range(0, 121, 7):
        for b in range(0, 151, 11):
            left = [int(d) for d in reversed(str(a))]
            right = [int(d) for d in reversed(str(b))]
            expected = [int(d) for d in reversed(str(a + b))]
            check_sum(left, right, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
