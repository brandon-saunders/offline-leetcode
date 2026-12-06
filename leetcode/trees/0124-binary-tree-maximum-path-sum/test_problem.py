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


@pytest.mark.parametrize("values, expected", [
    param([1, 2, 3], 6, id="example-1"),
    param([-10, 9, 20, None, None, 15, 7], 42, id="example-2"),
    param([-1000], -1000, id="single-negative-node", marks=hint("The path must be non-empty, so the only node's value -1000 is the answer, not 0.")),
    param([-3, -2, -5], -2, id="all-negative", marks=hint("Every extension lowers the sum, so the best path is the single largest node, -2.")),
    param([0, 0, 0], 0, id="all-zero", marks=hint("All zeros: any path sums to 0.")),
    param([2, -1], 2, id="skip-negative-child", marks=hint("Adding the -1 child only lowers the sum, so the best path is the root alone.")),
    param([1, -2, 3], 4, id="skip-negative-left-branch", marks=hint("Best is 1 + 3. The negative left child is left out by clamping its gain to 0.")),
    param([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48, id="long-path-through-root", marks=hint("Best is 7, 11, 4, 5, 8, 13: down one branch of the root and up the other.")),
    param([-1, 10, -2, 20, 30], 60, id="bend-below-negative-root", marks=hint("Best is 20, 10, 30, which bends at node 10 and never touches the negative root.")),
])
def test_examples_and_path_rules(values, expected):
    """Examples and edge cases: the two LeetCode examples plus negative and zero trees, negative branches
    that should be skipped, and best paths that bend at the root or at a lower node.

    - Initialize the best sum to root.val or -infinity, not 0. Starting at 0 returns 0 for all-negative trees.
    - At each node, update best with node.val + left_gain + right_gain, but return node.val + max(left_gain, right_gain) to the parent. A path can bend only once.
    - Clamp each child gain with max(0, gain) so negative branches are dropped.
    """
    assert Solution().maxPathSum(tree(values)) == expected


def test_maximum_chain():
    """Edge cases: 30,000-node chains (the size limit). All 1000s to the right (answer 30,000,000) and
    all -1000s to the left (answer -1000).

    - The chain is 30,000 levels deep. Recursion relies on the raised recursion limit; an iterative postorder avoids it.
    - In the negative chain every gain clamps to 0, so the answer is one node's value. A best initialized to 0 returns 0.
    - Calling a separate max-gain function at every node is O(n^2) on a chain this long; compute gains in one postorder pass.
    """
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
    """Brute-force check: 100 random trees of 1-12 nodes with values -15 to 15 (seed 124), compared
    against walking every path from every start node.

    - Mixed signs expose returning the bent sum (left + node + right) to the parent. The parent can extend only one branch.
    - Some random trees are all negative. If you get 0, best started at 0 instead of root.val or -infinity.
    - Keep best as a nonlocal or attribute reset on each call. The same Solution object handles all 100 trees.
    """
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
