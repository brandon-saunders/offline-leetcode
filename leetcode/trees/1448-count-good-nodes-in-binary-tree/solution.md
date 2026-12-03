# Solution: Count Good Nodes in Binary Tree

## Baseline
- A node is good if its value is greater than or equal to the maximum value seen along the path from `root` to that node.
- Run a preorder DFS carrying `max_so_far`, initialized to `root.val` so negative node values are handled cleanly.
- At each node, count `1` if `node.val >= max_so_far`, then update `max_so_far = max(max_so_far, node.val)` before recursing into both children.
- Sum the counts from the current node and its left and right subtrees.

## Complexity
**Time**: O(n)
- The DFS visits each of the `n` nodes exactly once.
- Each node performs O(1) comparison and addition work.

```python
def dfs(node, max_so_far):
    if not node:
        return 0
    good = 1 if node.val >= max_so_far else 0
    new_max = max(max_so_far, node.val)
    return good + dfs(node.left, new_max) + dfs(node.right, new_max)  # O(n) total
```

**Space**: O(h)
- The recursion stack depth equals the height `h` of the tree.
- This is O(n) in the worst case (skewed tree) and O(log n) for a balanced tree.

## Code
<details>
<summary>Solution: Preorder DFS</summary>

```python
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: TreeNode | None, max_so_far: int) -> int:
            if node is None:
                return 0
            # Node is good if no ancestor has a strictly greater value
            good = 1 if node.val >= max_so_far else 0
            new_max = max(max_so_far, node.val)
            return good + dfs(node.left, new_max) + dfs(node.right, new_max)

        return dfs(root, root.val)

# Time:  O(n) — visits every node once
# Space: O(h) — recursion stack depth equals tree height h (O(n) worst case, O(log n) balanced)
```

</details>

<details>
<summary>Solution: Iterative DFS</summary>

```python
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        stack = [(root, root.val)]

        while stack:
            node, max_so_far = stack.pop()
            if node.val >= max_so_far:
                count += 1
            new_max = max(max_so_far, node.val)
            if node.left is not None:
                stack.append((node.left, new_max))
            if node.right is not None:
                stack.append((node.right, new_max))

        return count

# Time:  O(n) — processes every node once
# Space: O(h) — explicit stack holds at most O(h) nodes (O(n) worst case)
```

</details>
