# Solution: Balanced Binary Tree

## Baseline
- Use a bottom-up postorder DFS that returns the subtree's height if balanced, or `-1` as a sentinel if any descendant is unbalanced.
- Recursively compute `left_height` and `right_height`, propagating `-1` immediately if either subtree is already unbalanced.
- If `abs(left_height - right_height) > 1`, return `-1`; otherwise return `1 + max(left_height, right_height)`.
- The tree is balanced if and only if the helper does not return `-1` for `root`.

## Complexity
**Time**: O(n)
- Each node is visited at most once in postorder, doing O(1) work to compare and combine its children's heights.
- Short-circuiting on `-1` avoids unnecessary traversal once an imbalance is detected.

```python
left = height_or_unbalanced(node.left)
if left == -1:
    return -1  # Early exit without revisiting any subtree
```

**Space**: O(h)
- The recursion call stack grows up to the height `h` of the tree (`O(log n)` for a balanced tree, `O(n)` for a skewed tree).

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def height(node: TreeNode | None) -> int:
            if node is None:
                return 0
            return 1 + max(height(node.left), height(node.right))

        if root is None:
            return True

        # Recomputes subtree heights from scratch at every node
        if abs(height(root.left) - height(root.right)) > 1:
            return False
        return self.isBalanced(root.left) and self.isBalanced(root.right)

# Time:  O(n²) — worst-case skewed tree recomputes height over O(n) nodes at each level
# Space: O(h)  — recursion stack depth up to tree height h
```

</details>

<details>
<summary>Optimized: Bottom-Up DFS</summary>

```python
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def check(node: TreeNode | None) -> int:
            if node is None:
                return 0

            # Propagate -1 immediately if the left or right subtree is unbalanced
            left = check(node.left)
            if left == -1:
                return -1
            right = check(node.right)
            if right == -1:
                return -1

            # Current node violates the height-balance invariant
            if abs(left - right) > 1:
                return -1
            return 1 + max(left, right)

        return check(root) != -1

# Time:  O(n) — visits each node at most once in postorder
# Space: O(h) — recursion stack up to tree height h (O(log n) balanced, O(n) skewed)
```

</details>
