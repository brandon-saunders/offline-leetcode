# Solution: Maximum Depth of Binary Tree

## Baseline
- If `root` is `None`, the tree has depth `0`.
- Otherwise, recursively compute the maximum depth of `root.left` and `root.right`.
- Return `1 + max(left_depth, right_depth)` to include the current node.

## Complexity
**Time**: O(n)
- Every node in the tree is visited exactly once, performing O(1) work per call.

```python
return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))  # O(1) per node
```

**Space**: O(h)
- The recursion call stack grows up to the height `h` of the tree.
- In a balanced tree `h = O(log n)`, while in a completely skewed tree `h = O(n)`.

## Code
<details>
<summary>Optimized: Recursive DFS</summary>

```python
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        # Base case: an empty subtree has depth 0
        if root is None:
            return 0
        # Depth is 1 for the current node plus the deeper of its two subtrees
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))

# Time:  O(n) — visits every node once
# Space: O(h) — recursion stack depth equals tree height h (O(log n) balanced, O(n) skewed)
```

</details>

<details>
<summary>Optimized: Iterative DFS (Stack)</summary>

```python
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        # Explicit stack of (node, depth) avoids recursion-limit issues on skewed trees
        stack = [(root, 1)]
        deepest = 0

        while stack:
            node, depth = stack.pop()
            deepest = max(deepest, depth)
            if node.right is not None:
                stack.append((node.right, depth + 1))
            if node.left is not None:
                stack.append((node.left, depth + 1))

        return deepest

# Time:  O(n) — pushes and pops each node once
# Space: O(h) — stack holds at most O(h) nodes along the active path
```

</details>
