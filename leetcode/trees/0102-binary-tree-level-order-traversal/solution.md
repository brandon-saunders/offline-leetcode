# Solution: Binary Tree Level Order Traversal

## Baseline
- Return `[]` immediately if `root` is `None`.
- Use a BFS queue (`deque`) initialized with `[root]` to traverse the tree level by level.
- At the start of each iteration, record `len(queue)` as the exact number of nodes in the current level.
- Pop that many nodes from the left, append their values to the current level list, and enqueue each existing left and right child.
- Append each completed level list to the result and return it once the queue is empty.

## Complexity
**Time**: O(n)
- Every node in the tree is enqueued once and dequeued once, doing O(1) work per node.
- Appending each node's value to its level list takes O(1) amortized time, giving O(n) total time.

```python
while queue:
    level = []
    for _ in range(len(queue)):  # Total iterations across all levels = n
        node = queue.popleft()
        level.append(node.val)
```

**Space**: O(w)
- The queue holds at most one full level of nodes at a time, where `w` is the maximum width of the tree (up to `n / 2` in a full binary tree, so O(n) worst case).
- This is auxiliary space excluding the O(n) output list.

```python
queue = deque([root])  # Stores at most O(w) nodes (max level width)
```

## Code
<details>
<summary>Optimized: DFS (Preorder)</summary>

```python
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        levels: list[list[int]] = []

        def dfs(node: TreeNode | None, depth: int) -> None:
            if node is None:
                return
            # Create a new bucket the first time this depth is reached
            if depth == len(levels):
                levels.append([])
            levels[depth].append(node.val)
            # Visit left before right so each level stays in left-to-right order
            dfs(node.left, depth + 1)
            dfs(node.right, depth + 1)

        dfs(root, 0)
        return levels

# Time:  O(n) — visits every node once in preorder
# Space: O(h) — recursion stack up to tree height h (excluding O(n) output)
```

</details>

<details>
<summary>Optimized: BFS (Queue)</summary>

```python
from collections import deque


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []

        levels: list[list[int]] = []
        queue = deque([root])

        while queue:
            level: list[int] = []
            # Process exactly the nodes belonging to the current depth
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)
            levels.append(level)

        return levels

# Time:  O(n) — each node is enqueued and dequeued once
# Space: O(w) — queue holds at most the widest level w (up to O(n), excluding output)
```

</details>
