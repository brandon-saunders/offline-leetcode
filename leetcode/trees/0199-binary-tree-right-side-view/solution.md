# Solution: Binary Tree Right Side View

## Baseline
- Traverse the tree level by level from left to right using a BFS queue.
- At each level, the rightmost node is the last node processed in that level's frontier.
- Append the value of the last node in each level to the result list.
- Enqueue each node's non-null left and right children to build the next level.
- Return the collected values once all levels have been processed.

## Complexity
**Time**: O(n)
- Every node in the tree is enqueued and dequeued exactly once.
- Recording the rightmost value at each level takes O(1) work per level.

```python
while queue:
    level_size = len(queue)
    for i in range(level_size):    # visits all n nodes once total
        node = queue.popleft()
        if i == level_size - 1:
            view.append(node.val)
```

**Space**: O(w) (worst-case O(n))
- The BFS queue holds at most one full level at a time, bounded by the tree's maximum width `w` (up to `n / 2` for a complete tree).
- Excluding the output list of length `h`, auxiliary space is O(w).

```python
queue = deque([root])              # holds up to w nodes (max width of tree)
```

## Code
<details>
<summary>Solution: Right-First DFS</summary>

```python
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        view: list[int] = []

        def dfs(node: TreeNode | None, depth: int) -> None:
            if node is None:
                return
            # First node reached at a new depth is guaranteed to be the rightmost
            if depth == len(view):
                view.append(node.val)
            # Visit right subtree before left subtree
            dfs(node.right, depth + 1)
            dfs(node.left, depth + 1)

        dfs(root, 0)
        return view

# Time:  O(n) — visits every node once
# Space: O(h) — recursion stack proportional to tree height h (worst-case O(n))
```

</details>

<details>
<summary>Optimized: BFS Level-Order Traversal</summary>

```python
from collections import deque


class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []

        view: list[int] = []
        queue = deque([root])

        while queue:
            level_size = len(queue)
            for i in range(level_size):
                node = queue.popleft()
                # The last node in the level is visible from the right side
                if i == level_size - 1:
                    view.append(node.val)
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)

        return view

# Time:  O(n) — each node is enqueued and dequeued once
# Space: O(w) — queue holds at most the maximum width w of the tree (worst-case O(n))
```

</details>
