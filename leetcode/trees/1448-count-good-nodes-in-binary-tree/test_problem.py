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
    param([3,1,4,3,None,1,5],4, id="example-1"),
    param([3,3,None,4,2],3, id="example-2"),
    param([1],1, id="example-3"),
    param([-10000,-10000,-9999],3, id="all-negative",
          marks=hint("Every node is good. Starting the running max at 0 instead of root.val or -inf makes them all fail.")),
    param([3,100,4,1,None,3,5],4, id="max-is-per-path",
          marks=hint("100 is only on the left path. The right branch still has max 4 there, so 4 and 5 are good: 3, 100, 4, 5.")),
    param([5,4,None,4,None,4],1, id="equal-to-parent-not-root",
          marks=hint("Each 4 equals its parent but is below the root 5. Compare to the path maximum, not the parent.")),
    param([0,0,0,0,0],5, id="all-equal", marks=hint("Equal to the path max counts as good, so all 5 nodes count. Use >=, not >.")),
])
def test_examples_and_path_maximum(values, expected):
    """Examples and edge cases: the three LeetCode examples plus all-negative values, a large value on
    one branch only, chains of equal values, and an all-zero tree. Each case also checks a fresh [-1]
    tree on the same Solution, which must return 1.

    - A node is good when node.val >= the max on its root path. Use >=; ties count.
    - Pass the running max down each path separately. A single shared max lets one branch's large value hide good nodes on another branch.
    - Start the max at root.val (or -inf). Starting at 0 fails when all values are negative.
    - A counter on self must be reset per call; the follow-up [-1] check catches leftover state.
    """
    root = build(values)
    solution = Solution()
    assert solution.goodNodes(root) == expected
    assert solution.goodNodes(build([-1])) == 1


def test_explicit_path_oracle():
    """Brute-force check: random trees of 1-99 nodes (seed 1448) with values in [-5, 5], compared against
    storing each node's full root path and checking that no value on it is larger.

    - Small values repeat, so ties are frequent. A strict > comparison undercounts.
    - Update the max with max(max_so_far, node.val) before visiting the children, not after.
    - The Message line shows the tree size. Look for a branch where a large value sits above smaller ones.
    """
    rng = random.Random(1448)
    for size in range(1,100):
        root = random_tree(rng,size,lambda _: rng.randint(-5,5))
        expected = 0
        stack = [(root,[])]
        while stack:
            node,path = stack.pop()
            expected += all(value <= node.val for value in path)
            for child in (node.left,node.right):
                if child is not None:
                    stack.append((child,path+[node.val]))
        assert Solution().goodNodes(root) == expected, f"size={size}"


def test_maximum_depth_and_equal_values():
    """Performance: a right-only chain of 100,000 nodes, all -10,000; every node is good, so the answer is
    100,000.

    - The chain is 100,000 deep. Recursive DFS relies on the raised recursion limit; an iterative stack of (node, max) pairs has no depth limit.
    - Copying the whole path list at each node is O(n^2) here. Carry only the running max.
    - All values are -10,000 and equal, so a max starting at 0 or a strict > comparison gives the wrong count.
    """
    root = TreeNode(-10000)
    node = root
    for _ in range(99999):
        node.right = TreeNode(-10000)
        node = node.right
    assert Solution().goodNodes(root) == 100000


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
