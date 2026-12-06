from collections import deque
import random

import pytest
from pytest import param

from problem import TreeNode, Solution

hint = pytest.mark.hint


def build(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    index = 1
    while queue and index < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if index < len(values):
                value = values[index]
                index += 1
                if value is not None:
                    child = TreeNode(value)
                    setattr(node, side, child)
                    queue.append(child)
    return root


def nodes(root):
    result = []
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        result.append(node)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return result


def shape(root):
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(None if node is None else node.val)
        if node is not None:
            queue.extend((node.left, node.right))
    while result and result[-1] is None:
        result.pop()
    return result


def random_tree(rng, count, values):
    if count == 0:
        return None
    made = [TreeNode(values(i)) for i in range(count)]
    slots = [(made[0], "left"), (made[0], "right")]
    for child in made[1:]:
        index = rng.randrange(len(slots))
        parent, side = slots.pop(index)
        setattr(parent, side, child)
        slots.extend(((child, "left"), (child, "right")))
    return made[0]


@pytest.mark.parametrize("values,expected", [
    param([1,2,3,4,5],3, id="example-1"),
    param([1,2],1, id="example-2"),
    param([0],0, id="single-node", marks=hint("One node has no edges, so the diameter is 0, not 1.")),
    param([1,2,None,3,4,5,None,None,6],4, id="diameter-below-root",
          marks=hint("The longest path 5-3-2-4-6 bends at node 2 and skips the root. A path through the root is only 3 edges.")),
    param([-100,100,-100],2, id="negative-values",
          marks=hint("Node values do not matter. Count edges, not the sum of values.")),
])
def test_examples_and_nonroot_diameter(values, expected):
    """Examples and edge cases: the two LeetCode examples, a single node, a tree whose longest path does
    not pass through the root, and negative values. Each case also checks that a fresh one-node tree
    then returns 0 on the same Solution.

    - Track the best left_height + right_height at every node, not only at the root.
    - Diameter counts edges. If height counts nodes (None = 0, leaf = 1), left + right is already in edges; adding 1 is off by one.
    - A running maximum stored on self must be reset at the start of each call, or the follow-up one-node check returns the old answer.
    """
    root = build(values)
    solution = Solution()
    assert solution.diameterOfBinaryTree(root) == expected
    assert solution.diameterOfBinaryTree(build([1])) == 0


def test_against_pairwise_distances():
    """Brute-force check: random trees of 1-59 nodes (seed 543), compared against a BFS from every node
    that takes the largest distance between any two nodes.

    - The Message line shows the tree size. Random trees often have their longest path inside one subtree, so update the answer at every node.
    - Return the height from the DFS but update the diameter separately. Returning the diameter as the height mixes the two.
    - Use max(left, right) + 1 for height, not left + right + 1.
    """
    rng = random.Random(543)
    for size in range(1,60):
        root = random_tree(rng,size,lambda _: 0)
        adjacency = {n:[] for n in nodes(root)}
        for node in adjacency:
            for child in (node.left,node.right):
                if child is not None:
                    adjacency[node].append(child)
                    adjacency[child].append(node)
        expected = 0
        for start in adjacency:
            queue = deque([(start,None,0)])
            while queue:
                node,parent,distance = queue.popleft()
                expected = max(expected,distance)
                queue.extend((child,node,distance+1) for child in adjacency[node] if child is not parent)
        assert Solution().diameterOfBinaryTree(root) == expected, f"size={size}"


def test_maximum_chain():
    """Performance: a right-only chain of 10,000 nodes; the diameter is 9,999 edges.

    - Calling a separate height() at every node is O(n^2) on a chain. Compute height and diameter in the same postorder pass for O(n).
    - The chain is 10,000 deep. Recursive DFS relies on the raised recursion limit.
    - A 10,000-node chain has 9,999 edges. Getting 10,000 means you counted nodes.
    """
    root = TreeNode(0)
    node = root
    for _ in range(9999):
        node.right = TreeNode(0)
        node = node.right
    assert Solution().diameterOfBinaryTree(root) == 9999


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
