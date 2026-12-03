# Solution: Binary Tree Maximum Path Sum

## Baseline
- Every path in a binary tree has a unique highest node where it may combine a left branch, the node itself, and a right branch.
- Run a bottom-up postorder DFS that returns each node's maximum downward **gain** (using at most one child branch so the path can extend to its parent).
- Clamp negative child gains to `0` (`max(0, dfs(child))`) since extending into a negative branch only lowers the sum.
- At each node, update a global `best` (initialized to `root.val` to handle all-negative trees) with `node.val + left_gain + right_gain`.
- Return `node.val + max(left_gain, right_gain)` upward to the parent.

## Complexity
**Time**: O(n)
- Each node is visited once in postorder, computing its clamped child gains and updating `best` in O(1) time.

```python
left = max(0, dfs(node.left))
right = max(0, dfs(node.right))
best = max(best, node.val + left + right)  # O(1) per node
return node.val + max(left, right)
```

**Space**: O(h)
- The recursion stack reaches depth `h`, where `h` is the height of the tree (`O(log n)` balanced, `O(n)` skewed).

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        # Compute maximum downward path sum starting at node from scratch
        def max_down(node: TreeNode | None) -> int:
            if node is None:
                return 0
            return max(0, node.val + max(max_down(node.left), max_down(node.right)))

        best = root.val

        def visit(node: TreeNode | None) -> None:
            nonlocal best
            if node is None:
                return
            # Evaluate the best path turning at this node by recomputing child gains
            best = max(best, node.val + max_down(node.left) + max_down(node.right))
            visit(node.left)
            visit(node.right)

        visit(root)
        return best

# Time:  O(n²) — recomputes max_down over subtrees for every node (O(n²) on skewed trees)
# Space: O(h)  — recursion stack depth up to tree height h
```

</details>

<details>
<summary>Optimized: Bottom-Up DFS (Postorder)</summary>

```python
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        # Initialize to root.val (not 0) because the path must contain at least one node
        best = root.val

        def max_gain(node: TreeNode | None) -> int:
            nonlocal best
            if node is None:
                return 0

            # Ignore negative child branches by clamping their gain to 0
            left = max(0, max_gain(node.left))
            right = max(0, max_gain(node.right))

            # Candidate path that turns at this node using both branches
            best = max(best, node.val + left + right)

            # Only one branch can extend upward to the parent
            return node.val + max(left, right)

        max_gain(root)
        return best

# Time:  O(n) — visits every node once in postorder
# Space: O(h) — recursion stack up to tree height h (O(log n) balanced, O(n) skewed)
```

</details>
