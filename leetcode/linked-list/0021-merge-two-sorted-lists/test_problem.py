from itertools import combinations_with_replacement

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


def check_merge(left, right):
    first, first_nodes = make_list(left)
    second, second_nodes = make_list(right)
    originals = first_nodes + second_nodes
    saved = {id(node): node.val for node in originals}
    result = Solution().mergeTwoLists(first, second)
    actual = read_nodes(result, len(originals))
    assert [node.val for node in actual] == sorted(left + right)
    assert len({id(node) for node in actual}) == len(originals)
    assert {id(node) for node in actual} == set(saved), "Splice existing nodes"
    assert all(node.val == saved[id(node)] for node in actual)


@pytest.mark.parametrize("left,right", [
    ([1,2,4], [1,3,4]), ([], []), ([], [0]), ([0], []),
    ([-100,-100,100], [-100,0,100]), ([1,1,1], [1,1]),
    (list(range(-100, -50)), list(range(50))),
])
def test_examples_and_boundaries(left, right):
    check_merge(left, right)


def test_all_small_sorted_pairs():
    lists = [list(v) for length in range(4)
             for v in combinations_with_replacement((-1, 0, 1), length)]
    for left in lists:
        for right in lists:
            check_merge(left, right)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
