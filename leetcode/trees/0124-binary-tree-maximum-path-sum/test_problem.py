from collections import deque

import pytest

from problem import TreeNode, Solution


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
    ([1, 2, 3], 6),
    ([-10, 9, 20, None, None, 15, 7], 42),
    ([-1000], -1000),
    ([-3, -2, -5], -2),
    ([0, 0, 0], 0),
    ([2, -1], 2),
    ([1, -2, 3], 4),
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48),
    ([-1, 10, -2, 20, 30], 60),
])
def test_examples_and_path_rules(values, expected):
    assert Solution().maxPathSum(tree(values)) == expected


def test_maximum_chain():
    root = chain([1000] * 30_000)
    assert Solution().maxPathSum(root) == 30_000_000
    root = chain([-1000] * 30_000, "left")
    assert Solution().maxPathSum(root) == -1000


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
    from random import Random

    rng = Random(124)
    solver = Solution()
    for _ in range(100):
        root = random_tree(rng, rng.randint(1, 12), -15, 15)
        assert solver.maxPathSum(root) == exhaustive_path_sum(root)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
