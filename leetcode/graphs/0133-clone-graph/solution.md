# Solution: Clone Graph

## Baseline
- Return `None` immediately if the input `node` is `None`.
- Maintain a hash map `copies` mapping each original `Node` object to its cloned `Node` so shared neighbors are reused and cycles do not loop infinitely.
- Create and store `copies[node] = Node(node.val)` upon discovery, before traversing its neighbors, and push `node` onto a stack (or queue).
- For each popped `original` node, iterate over its `neighbors`: if a neighbor is not yet in `copies`, create its clone and push the neighbor to be processed.
- Append `copies[neighbor]` to `copies[original].neighbors` for every edge, and return `copies[node]` once traversal finishes.

## Complexity
**Time**: O(V + E)
- Each of the `V` vertices is created and pushed onto the stack exactly once.
- Each of the `E` undirected edges is traversed twice (once from each endpoint) while copying neighbor lists, giving O(V + E) total time.

```python
while stack:                                            # O(V) vertices popped once
    original = stack.pop()
    for neighbor in original.neighbors:                 # O(E) total edge inspections
        if neighbor not in copies:
            copies[neighbor] = Node(neighbor.val)
            stack.append(neighbor)
        copies[original].neighbors.append(copies[neighbor])
```

**Space**: O(V)
- The `copies` dictionary stores one entry per vertex, taking O(V) auxiliary space (excluding the O(V + E) cloned graph returned as output).
- The explicit DFS stack (or recursion stack in recursive DFS) holds at most O(V) vertices at once.

```python
copies = {node: Node(node.val)}  # O(V) node-to-clone map
stack = [node]                   # O(V) traversal stack
```

## Code
<details>
<summary>Optimized: Recursive DFS</summary>

```python
class Solution:
    def cloneGraph(self, node: "Node | None") -> "Node | None":
        if node is None:
            return None

        copies: dict["Node", "Node"] = {}

        def dfs(original: "Node") -> "Node":
            if original in copies:
                return copies[original]
            # Record the clone before recursing to handle cycles safely
            clone = Node(original.val)
            copies[original] = clone
            for neighbor in original.neighbors:
                clone.neighbors.append(dfs(neighbor))
            return clone

        return dfs(node)

# Time:  O(V + E) — visits each vertex once and traverses each edge from both endpoints
# Space: O(V)     — hash map and recursion stack store at most V nodes (excluding output graph)
```

</details>

<details>
<summary>Optimized: Iterative DFS</summary>

```python
class Solution:
    def cloneGraph(self, node: "Node | None") -> "Node | None":
        if node is None:
            return None

        # Create the entry clone before traversal so cycles can reference it immediately
        copies = {node: Node(node.val)}
        stack = [node]

        while stack:
            original = stack.pop()
            for neighbor in original.neighbors:
                if neighbor not in copies:
                    copies[neighbor] = Node(neighbor.val)
                    stack.append(neighbor)
                copies[original].neighbors.append(copies[neighbor])

        return copies[node]

# Time:  O(V + E) — each vertex is popped once and each edge is processed twice
# Space: O(V)     — hash map and explicit stack hold up to V vertices (excluding output graph)
```

</details>
