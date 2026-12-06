from collections import deque

import pytest
from pytest import param

from problem import TreeNode, Solution

hint = pytest.mark.hint


def tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def chain(values, side="right"):
    root = None
    for value in reversed(values):
        node = TreeNode(value)
        setattr(node, side, root)
        root = node
    return root


def random_tree(rng, count, low, high):
    if count == 0:
        return None
    root = TreeNode(rng.randint(low, high))
    slots = [(root, "left"), (root, "right")]
    for _ in range(count - 1):
        parent, side = slots.pop(rng.randrange(len(slots)))
        node = TreeNode(rng.randint(low, high))
        setattr(parent, side, node)
        slots.extend([(node, "left"), (node, "right")])
    return root


def depth_groups(root):
    groups = []

    def visit(node, depth):
        if node is None:
            return
        if len(groups) == depth:
            groups.append([])
        groups[depth].append(node.val)
        visit(node.left, depth + 1)
        visit(node.right, depth + 1)

    visit(root, 0)
    return groups


@pytest.mark.parametrize("values, expected", [
    param([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]], id="example-1"),
    param([1], [[1]], id="example-2"),
    param([], [], id="example-3"),
    param([1, 2, 3, None, 4, 5], [[1], [2, 3], [4, 5]], id="gaps-in-last-level", marks=hint("4 is the right child of 2 and 5 is the left child of 3. Missing children are skipped, not added as None.")),
    param([0, -1000, 1000, -1000, None, None, 1000], [[0], [-1000, 1000], [-1000, 1000]], id="extreme-values-with-gaps", marks=hint("Value limits -1000 and 1000 with missing middle children; the last level holds only the two outer grandchildren.")),
])
def test_examples_and_sparse_levels(values, expected):
    """Examples and edge cases: the three LeetCode examples (including the empty tree) plus levels with
    missing children and the value limits.

    - Return [] for an empty tree, not [[]].
    - Record len(queue) at the start of each level and pop exactly that many nodes. Reading the length inside the loop mixes children into the current level.
    - Enqueue only children that exist. Appending None and then reading .val crashes, and keeping None in the output adds extra entries.
    """
    assert Solution().levelOrder(tree(values)) == expected


def test_maximum_width_and_depth():
    """Edge cases: a 2,000-node complete tree (widest levels, last level partly filled) and a
    2,000-node left chain of zeros (2,000 levels of one node each).

    - The last level of the complete tree is partial. Stop when the queue is empty, not after a computed number of levels.
    - Use collections.deque and popleft(). list.pop(0) is O(n) per pop.
    - The chain is 2,000 levels deep. A BFS queue handles it without recursion.
    """
    values = [i - 1000 for i in range(2000)]
    expected = []
    start, width = 0, 1
    while start < len(values):
        expected.append(values[start:start + width])
        start += width
        width *= 2
    assert Solution().levelOrder(tree(values)) == expected
    assert Solution().levelOrder(chain([0] * 2000, "left")) == [[0]] * 2000


def test_seeded_shapes():
    """Brute-force check: 80 random trees of 0-79 nodes (seed 102), compared against a DFS that appends
    each value to the list for its depth.

    - Within a level, nodes must appear left to right. Enqueue the left child before the right child.
    - Lopsided trees have levels whose nodes come from different parents. Process the whole level before starting the next one.
    """
    from random import Random

    rng = Random(102)
    solver = Solution()
    for count in range(80):
        root = random_tree(rng, count, -1000, 1000)
        assert solver.levelOrder(root) == depth_groups(root)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
