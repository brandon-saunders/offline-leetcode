# Solution: Serialize and Deserialize Binary Tree

## Baseline
- Encode the tree into a comma-separated level-order (BFS) stream using `"#"` as an explicit sentinel for `None` children.
- During `serialize`, pop nodes from a queue, emit `"#"` for `None`, or emit `str(node.val)` and enqueue both children.
- During `deserialize`, split the string into an iterator of tokens and return `None` if the first token is `"#"`.
- Create the root from the first token, push it into a queue, and for each dequeued parent consume the next two tokens to attach its non-null left and right children.

## Complexity
**Time**: O(n) for both `serialize` and `deserialize`
- A binary tree with `n` nodes has `n + 1` null child pointers, producing exactly `2n + 1` tokens.
- Both `serialize` and `deserialize` process each token once with O(1) queue operations.

```python
while queue:                    # processes n real nodes + (n + 1) null sentinels
    node = queue.popleft()
    if node is None:
        tokens.append("#")
    else:
        tokens.append(str(node.val))
        queue.extend((node.left, node.right))
```

**Space**: O(n) for both `serialize` and `deserialize`
- The token list and BFS queue each hold up to O(n) entries during encoding and decoding.

```python
tokens: list[str] = []          # stores 2n + 1 tokens
queue = deque([root])           # holds up to O(n) nodes/sentinels
```

## Code
<details>
<summary>Solution: Preorder DFS</summary>

```python
class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        tokens: list[str] = []

        def dfs(node: TreeNode | None) -> None:
            if node is None:
                tokens.append("#")
                return
            tokens.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(tokens)

    def deserialize(self, data: str) -> TreeNode | None:
        tokens = iter(data.split(","))

        def dfs() -> TreeNode | None:
            token = next(tokens)
            if token == "#":
                return None
            node = TreeNode(int(token))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()

# Time:  O(n) — emits and consumes 2n + 1 preorder tokens once each
# Space: O(n) — token list/string and O(h) recursion stack
```

</details>

<details>
<summary>Optimized: Level-Order BFS</summary>

```python
from collections import deque


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        tokens: list[str] = []
        queue = deque([root])

        while queue:
            node = queue.popleft()
            if node is None:
                tokens.append("#")
            else:
                tokens.append(str(node.val))
                # Enqueue both children (including None) to preserve structure
                queue.append(node.left)
                queue.append(node.right)

        return ",".join(tokens)

    def deserialize(self, data: str) -> TreeNode | None:
        tokens = iter(data.split(","))
        first = next(tokens)
        if first == "#":
            return None

        root = TreeNode(int(first))
        queue = deque([root])

        while queue:
            node = queue.popleft()
            # Consume left and right child tokens in the same order they were serialized
            left_token = next(tokens)
            if left_token != "#":
                node.left = TreeNode(int(left_token))
                queue.append(node.left)

            right_token = next(tokens)
            if right_token != "#":
                node.right = TreeNode(int(right_token))
                queue.append(node.right)

        return root

# Time:  O(n) — processes all 2n + 1 tokens once during serialize and deserialize
# Space: O(n) — stores the token list and BFS queue
```

</details>
