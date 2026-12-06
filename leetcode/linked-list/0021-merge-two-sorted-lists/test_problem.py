from itertools import combinations_with_replacement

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


def check_merge(left, right):
    first, first_nodes = make_list(left)
    second, second_nodes = make_list(right)
    originals = first_nodes + second_nodes
    saved = {id(node): node.val for node in originals}
    result = Solution().mergeTwoLists(first, second)
    actual = read_nodes(result, len(originals))
    assert [node.val for node in actual] == sorted(left + right), repr((left, right))
    assert len({id(node) for node in actual}) == len(originals)
    assert {id(node) for node in actual} == set(saved), "Splice existing nodes"
    assert all(node.val == saved[id(node)] for node in actual)


@pytest.mark.parametrize("left,right", [
    param([1,2,4], [1,3,4], id="example-1"),
    param([], [], id="example-2"),
    param([], [0], id="example-3"),
    param([0], [], id="second-empty", marks=hint("When list2 is empty, return list1 unchanged.")),
    param([-100,-100,100], [-100,0,100], id="min-max-values-with-ties", marks=hint("Ties across lists at -100 and 100; every node must be kept, including equal ones.")),
    param([1,1,1], [1,1], id="all-equal", marks=hint("All five nodes have the same value; none may be dropped.")),
    param(list(range(-100, -50)), list(range(50)), id="all-left-before-right", marks=hint("Every node of list1 is smaller, so after list1 runs out the whole of list2 is attached as is.")),
])
def test_examples_and_boundaries(left, right):
    """Examples and edge cases: the three LeetCode examples plus an empty second list, ties at the
    value limits, all-equal values, and two 50-node lists that do not interleave. The test checks
    that the result uses the original nodes.

    - Splice the existing nodes. Creating new ListNode objects fails the "Splice existing nodes" check.
    - When one list runs out, attach the rest of the other list with tail.next = remaining.
    - Either list can be None. Start from a dummy node so the empty cases need no special code.
    """
    check_merge(left, right)


def test_all_small_sorted_pairs():
    """Brute-force check: every pair of sorted lists of length 0-3 over the values -1, 0, 1, compared
    against sorted(left + right). The Message line shows (left, right).

    - On equal values, take a node from either list but advance only that list's pointer. Advancing both drops a node.
    - When one list ends, attach the rest of the other. Leaving it off drops nodes, like the 1 in [0] merged with [-1, 1].
    - The last node of the result must end the list. Leftover links can create extra nodes or a cycle.
    """
    lists = [list(v) for length in range(4)
             for v in combinations_with_replacement((-1, 0, 1), length)]
    for left in lists:
        for right in lists:
            check_merge(left, right)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
