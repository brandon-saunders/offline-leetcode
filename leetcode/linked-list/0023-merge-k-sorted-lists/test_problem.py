from itertools import product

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


def check_merge(values):
    heads = [make_list(group)[0] for group in values]
    expected = sorted(value for group in values for value in group)
    result = Solution().mergeKLists(heads)
    actual = read_nodes(result, len(expected))
    assert [node.val for node in actual] == expected


@pytest.mark.parametrize("values", [
    [[1,4,5],[1,3,4],[2,6]], [], [[]], [[],[],[]],
    [[1,1], [1], [1,1,1]], [[], [-10000,0,10000], []],
    [[-3,-2,-1]], [[1,100], [2,3], [4,5], [0,101]],
])
def test_examples_and_ties(values):
    check_merge(values)


def test_small_list_combinations():
    choices = [[], [-1], [0,0], [-1,1], [1,1]]
    for groups in product(choices, repeat=3):
        check_merge(groups)


def test_maximum_list_count():
    check_merge([[(i * 37) % 101 - 50] for i in range(10000)])


def test_maximum_total_nodes_in_long_lists():
    check_merge([list(range(start, start + 500))
                          for start in range(-10000, 10000, 1000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
