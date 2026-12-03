# Solution: Diameter of Binary Tree

## Baseline
- The longest path through any node `u` as its highest point has length `height(u.left) + height(u.right)` edges.
- Run a postorder DFS that returns each subtree's height (in nodes) as `1 + max(left_height, right_height)`, with `0` for `None`.
- At each node, update a running `diameter` with `max(diameter, left_height + right_height)`.
- Return `diameter` after the single traversal finishes.

## Complexity
**Time**: O(n)
- The postorder DFS visits each of the `n` nodes exactly once.
- Computing the height and updating the diameter at each node takes O(1) work.

```python
def height(node):
    if not node:
        return 0
    left = height(node.left)            # Visits each node once -> O(n) total
    right = height(node.right)
    diameter = max(diameter, left + right)
    return 1 + max(left, right)
```

**Space**: O(h)
- The recursion stack grows to the height `h` of the tree.
- In the worst case (skewed tree), `h = n` giving O(n) space; for a balanced tree, `h = O(log n)`.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        def height(node: TreeNode | None) -> int:
            if node is None:
                return 0
            return 1 + max(height(node.left), height(node.right))

        if root is None:
            return 0

        # Best path passing through root vs. best path entirely inside left or right subtree
        through_root = height(root.left) + height(root.right)
        left_best = self.diameterOfBinaryTree(root.left)
        right_best = self.diameterOfBinaryTree(root.right)
        return max(through_root, left_best, right_best)

# Time:  O(n²) — recomputes subtree heights from scratch at every node on a skewed tree
# Space: O(h)  — recursion stack depth equals tree height h (O(n) worst case)
```

</details>

<details>
<summary>Optimized: Postorder DFS</summary>

```python
class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        diameter = 0

        def height(node: TreeNode | None) -> int:
            nonlocal diameter
            if node is None:
                return 0

            left_h = height(node.left)
            right_h = height(node.right)

            # Longest path with `node` as its highest point uses both downward branches
            diameter = max(diameter, left_h + right_h)

            # Return node count on the longest downward branch to parent
            return 1 + max(left_h, right_h)

        height(root)
        return diameter

# Time:  O(n) — visits every node once in a single postorder DFS
# Space: O(h) — recursion stack proportional to tree height h (O(n) worst case, O(log n) balanced)
```

</details>
