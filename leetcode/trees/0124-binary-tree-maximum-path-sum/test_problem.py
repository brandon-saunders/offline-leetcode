from collections import deque

import pytest
from pytest import param

from problem import TreeNode, Solution
from testinfo import check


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


@pytest.mark.parametrize("values, expected", [
    param([1, 2, 3], 6, id="example-1"),
    param([-10, 9, 20, None, None, 15, 7], 42, id="example-2"),
    param([-1000], -1000, id="single-negative-node"),
    param([-3, -2, -5], -2, id="all-negative"),
    param([0, 0, 0], 0, id="all-zero"),
    param([2, -1], 2, id="skip-negative-child"),
    param([1, -2, 3], 4, id="skip-negative-left-branch"),
    param([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48, id="long-path-through-root"),
    param([-1, 10, -2, 20, 30], 60, id="bend-below-negative-root"),
])
def test_examples_and_path_rules(values, expected):
    """Examples and edge cases: the two LeetCode examples plus negative and zero trees, negative branches
    that should be skipped, and best paths that bend at the root or at a lower node."""
    check_answer(Solution(), tree(values), expected)


def check_answer(solver, root, expected):
    check(lambda: solver.maxPathSum(root), expected, inputs={"root": root})


def test_maximum_chain():
    """Edge cases: 30,000-node chains (the size limit). All 1000s to the right (answer 30,000,000) and
    all -1000s to the left (answer -1000)."""
    root = chain([1000] * 30_000)
    check_answer(Solution(), root, 30_000_000)
    root = chain([-1000] * 30_000, "left")
    check_answer(Solution(), root, -1000)


def exhaustive_path_sum(root):
    # Independent small-input oracle: enumerate every starting node and endpoint.
    neighbors = {}
    pending = [root]
    while pending:
        node = pending.pop()
        neighbors.setdefault(node, [])
        for child in (node.left, node.right):
            if child is not None:
                neighbors[node].append(child)
                neighbors.setdefault(child, []).append(node)
                pending.append(child)
    best = float("-inf")
    for start in neighbors:
        stack = [(start, None, 0)]
        while stack:
            node, previous, total = stack.pop()
            total += node.val
            best = max(best, total)
            for neighbor in neighbors[node]:
                if neighbor is not previous:
                    stack.append((neighbor, node, total))
    return best


def test_seeded_small_trees_against_all_paths():
    """Brute-force check: 100 random trees of 1-12 nodes with values -15 to 15 (seed 124), compared
    against walking every path from every start node."""
    from random import Random

    rng = Random(124)
    solver = Solution()
    for _ in range(100):
        root = random_tree(rng, rng.randint(1, 12), -15, 15)
        check_answer(solver, root, exhaustive_path_sum(root))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
