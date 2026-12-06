from itertools import product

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


def check_merge(values):
    heads = [make_list(group)[0] for group in values]
    expected = sorted(value for group in values for value in group)
    result = Solution().mergeKLists(heads)
    actual = read_nodes(result, len(expected))
    assert [node.val for node in actual] == expected


@pytest.mark.parametrize("values", [
    param([[1,4,5],[1,3,4],[2,6]], id="example-1"),
    param([], id="example-2"),
    param([[]], id="example-3"),
    param([[],[],[]], id="all-empty", marks=hint("Three empty lists (None heads) merge to an empty result; skip None heads instead of reading .val.")),
    param([[1,1], [1], [1,1,1]], id="all-equal", marks=hint("Six nodes with the same value; heap entries need a tie-breaker (like a counter or list index) because ListNode objects cannot be compared.")),
    param([[], [-10000,0,10000], []], id="one-nonempty-between-empties", marks=hint("Only the middle list has nodes; the result is that list, with values at both limits.")),
    param([[-3,-2,-1]], id="single-list", marks=hint("With one list there is nothing to merge; return its nodes in order.")),
    param([[1,100], [2,3], [4,5], [0,101]], id="interleaved-ranges", marks=hint("The first and last lists span the whole range, so the merge must keep switching between lists.")),
])
def test_examples_and_ties(values):
    """Examples and edge cases: the three LeetCode examples plus all-empty lists, equal values in
    every list, one non-empty list, a single list, and lists whose ranges interleave.

    - lists can be [] or contain None heads. Return None for both and never push None onto the heap.
    - With heapq, push (node.val, index, node). Without the index, equal values make Python compare ListNode objects and raise TypeError.
    - After popping a node, push its next node (if any) from the same list before popping again.
    """
    check_merge(values)


def test_small_list_combinations():
    """Brute-force check: every choice of 3 lists from [], [-1], [0,0], [-1,1], [1,1] (125 cases),
    compared against sorting all values together.

    - Equal values across lists are common here. A heap without a tie-breaker raises TypeError on ListNode comparison.
    - Divide and conquer must handle an odd number of lists and empty lists on either side of a merge.
    - Every node must appear once. Check that the merged tail ends with next = None.
    """
    choices = [[], [-1], [0,0], [-1,1], [1,1]]
    for groups in product(choices, repeat=3):
        check_merge(groups)


def test_maximum_list_count():
    """Performance: 10,000 single-node lists with values in -50..50 and many repeats.

    - Merging lists one at a time into a growing result is O(k * N), about 5 * 10^7 steps here. Use a heap or pairwise divide and conquer for O(N log k).
    - Scanning all k heads to find the minimum each step is O(N * k) and is also too slow.
    """
    check_merge([[(i * 37) % 101 - 50] for i in range(10000)])


def test_maximum_total_nodes_in_long_lists():
    """Performance: 20 lists of 500 consecutive values each, 10,000 nodes in total, covering -10000..9999.

    - Each list starts above the previous list's end, so they never interleave. All 20 heads must be in the heap from the start.
    - A recursive two-list merge goes up to 10,000 calls deep here. If you see RecursionError, switch to an iterative merge.
    """
    check_merge([list(range(start, start + 500))
                          for start in range(-10000, 10000, 1000)])


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
