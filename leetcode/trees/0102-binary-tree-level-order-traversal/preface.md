# Preface: 102. Binary Tree Level Order Traversal

> **Topic:** `trees` · **Difficulty:** Medium · **Core Pattern:** Level-by-Level BFS (Queue)

---

## 1. Prerequisites & Core Concepts

### Breadth-First Search (BFS) with Level Snapshotting
- **What it is:** A layer-by-layer graph/tree traversal that visits all nodes at depth `d` before visiting any node at depth `d + 1`, using a FIFO (First-In, First-Out) queue.
- **How it works:** Because nodes enter the queue in left-to-right order at depth `d`, their children (enqueued left before right) automatically line up in left-to-right order for depth `d + 1`. Capturing `len(queue)` at the start of each outer loop iteration locks in the exact boundary between the current level and the next level—no depth tuples or sentinel markers required.
- **Key operations & costs:**
  - Enqueue right (`append`) and dequeue left (`popleft`): `O(1)` each.
  - Total time: `O(n)` — every node is enqueued once and dequeued once.
  - Auxiliary space: `O(w)`, where `w` is the maximum width of any single level (up to `n / 2` in a full binary tree, so `O(n)` worst case, excluding the `O(n)` output).
- **Python toolkit:**
```python
from collections import deque
```
  - `queue = deque([root])` initializes a double-ended queue with `root` as its first element.
  - `queue.popleft()` removes from the front in `O(1)` time (never use `list.pop(0)`, which is `O(w)` per pop and degrades BFS to `O(n^2)`).
  - `queue.append(child)` appends to the back in `O(1)` time.
  - `for _ in range(len(queue)):` evaluates `len(queue)` **once** when the `for` loop starts, so enqueuing children inside the loop does not change how many iterations run for the current level.

### Alternative View: Preorder DFS with Depth Bucket
- **What it is:** A recursive DFS `dfs(node, depth)` that appends `node.val` directly into `levels[depth]`.
- **How it works:** Because preorder visits `node.left` before `node.right`, nodes at every depth are still discovered strictly left-to-right. It achieves `O(n)` time and `O(h)` auxiliary recursion space (better than BFS on very wide, shallow trees; worse on skewed chains if recursion depth is large).

---

## 2. Problem Reframing
- **In plain English:** Given the root of a binary tree, group all node values by their distance (depth) from the root, listing levels from top to bottom and nodes within each level from left to right.
- **Input → Output:** Given `root: TreeNode | None` (0 to 2000 nodes, values in `[-1000, 1000]`), return `list[list[int]]` where index `d` holds the left-to-right values at depth `d` (return `[]` if `root` is `None`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "grouped by depth ... from the root downward ... left to right" | Classic level-order BFS frontier pattern; FIFO ordering preserves left-to-right within each depth automatically. |
| Output is a 2D list (`list[list[int]]`) split by level | Need a clear level boundary mechanism—snapshotting `len(queue)` before processing each wave. |
| `0 <= n <= 2000` nodes | Tree can be empty (`root is None` must return `[]`, not `[[]]`); `O(n)` BFS finishes effortlessly. |

**What this rules out:**
- **Plain unbatched BFS:** Popping until the queue is empty without tracking level size yields a flat list of values rather than one sublist per depth.
- **Stack-based iterative DFS without depth tracking:** LIFO order dives down one branch before finishing sibling nodes at the same depth.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two classic traps appear here:
  1. Using a plain Python `list` as a FIFO queue (`queue.pop(0)`) instead of `collections.deque`.
  2. Calling `while queue:` and popping one node at a time without snapshotting the current level's size—so current-level nodes and newly enqueued next-level children get mixed together in the same output bucket.
- **Counterexample / Bottleneck:**
  - *Mixed-level bug:* On Example 1 (`[3, 9, 20, null, null, 15, 7]`), without freezing `len(queue)` per level, the loop pops `3`, pushes `9, 20`, then keeps popping into the same list, producing `[3, 9, 20, 15, 7]` instead of `[[3], [9, 20], [15, 7]]`.
  - *Performance trap:* On a balanced tree of `n` nodes, the bottom level holds ~`n / 2` nodes; calling `list.pop(0)` shifts `O(n)` elements on each pop, turning an `O(n)` algorithm into `O(n^2)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** At the start of each iteration of the outer `while queue:` loop, the queue contains **all and only** the nodes at the current depth `d`, arranged strictly from left to right.
- **State / Invariant:**
  - Before the inner `for` loop begins: `len(queue)` equals the exact number of nodes at depth `d`.
  - During the inner loop: every `popleft()` removes a depth-`d` node from the front, while every `append()` adds a depth-`(d + 1)` child to the back. Because the inner loop runs exactly the snapshotted count of times, no depth-`(d + 1)` node is ever popped prematurely.
- **Transition / Progression:**
  - After the inner loop finishes, all depth-`d` nodes have been collected into `level` (appended to `levels`), and the queue now holds all and only the depth-`(d + 1)` nodes in left-to-right order—restoring the loop invariant for the next level.

---

## 6. Visual Dry Run
Trace level-by-level BFS on Example 1: `root = [3, 9, 20, null, null, 15, 7]`.

```text
        3          <- depth 0
       / \
      9   20       <- depth 1
         /  \
        15   7     <- depth 2
```

```text
Depth | Queue at start | Snapshotted size | Popped -> Enqueued children     | Completed level | Queue at end
------+----------------+------------------+---------------------------------+-----------------+-------------
  0   | [3]            | 1                | 3 -> enqueue 9, 20              | [3]             | [9, 20]
  1   | [9, 20]        | 2                | 9 -> (none); 20 -> enqueue 15,7 | [9, 20]         | [15, 7]
  2   | [15, 7]        | 2                | 15 -> (none); 7 -> (none)       | [15, 7]         | []
```

Key decision at **Depth 1**: Freezing `size = 2` stops the inner loop after popping `9` and `20`, leaving `15` and `7` untouched in the queue for Depth 2.
Final output: `[[3], [9, 20], [15, 7]]`.

---

## 7. Implementation Blueprint
1. **Guard empty input:** If `root` is `None`, immediately return `[]`.
2. **Initialize:** Create an empty `levels` list and a `deque` seeded with `[root]`.
3. **Outer level loop:** While `queue` is non-empty:
   - Create an empty `level` list.
   - Loop exactly `len(queue)` times (frozen at the start of the `for` loop):
     - Pop the leftmost node (`popleft()`) and append `node.val` to `level`.
     - If `node.left` is not `None`, append `node.left` to `queue`.
     - If `node.right` is not `None`, append `node.right` to `queue`.
   - Append `level` to `levels`.
4. **Finalize:** Once `queue` empties, return `levels`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty tree (`root = None`, Example 3): must return `[]`. If you skip the early guard and do `deque([root])`, the queue contains `[None]` (truthy!), crashing on `node.val`.
  - Single-node tree (`root = [1]`, Example 2): must return `[[1]]`.
  - Completely skewed tree (all left or all right children, height `2000`): produces 2000 single-element sublists; iterative BFS avoids Python's default ~1000 recursion limit!
- **Implementation traps:**
  - Enqueuing `None` children and only skipping them on pop can append an extra empty `[]` level at the end of `levels`. Always guard `if node.left is not None:` before enqueuing (or check `if level:` before appending).
  - Enqueuing `node.right` before `node.left` reverses every level after the root.
  - Using `list.pop(0)` instead of `deque.popleft()`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `103. Binary Tree Zigzag Level Order Traversal` | Not in repo | Identical level-by-level BFS skeleton, adding a direction flag to reverse every odd-indexed level's values. |
| `199. Binary Tree Right Side View` | `run 199` | Uses the same level-by-level BFS, keeping only the last node popped at each depth instead of the full level list. |
| `987. Vertical Order Traversal of a Binary Tree` | Not in repo | Extends BFS coordinates from just `(depth)` to `(row, col)` and sorts ties within each column. |
| `104. Maximum Depth of Binary Tree` | `run 104` | Counts how many BFS levels exist (equivalent to `len(levelOrder(root))`), though typically solved directly with DFS. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does `for _ in range(len(queue)):` separate levels cleanly even though the loop body keeps appending children to `queue`?
2. What happens on `root = None` if you initialize `queue = deque([root])` without an early empty check?
3. Why is iterative BFS safer than recursive DFS on a skewed 2000-node tree in Python?

</details>
