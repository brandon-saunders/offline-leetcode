# Preface: 199. Binary Tree Right Side View

> **Topic:** `trees` · **Difficulty:** Medium · **Core Pattern:** BFS Level-Order Traversal (or Right-First DFS)

---

## 1. Prerequisites & Core Concepts
### Breadth-First Search (BFS) Level-Order Traversal
- **What it is:** A FIFO queue-based traversal that explores a binary tree strictly depth by depth (`depth 0`, then `depth 1`, etc.), visiting all nodes on a level from left to right before advancing to the next depth.
- **How it works:** Before processing a level, snapshot `level_size = len(queue)`. That exact count marks the boundary between the current level and the children being enqueued for the next level. Because nodes are enqueued left-to-right, the node processed at index `level_size - 1` is guaranteed to be the **rightmost** node at that depth.
- **Key operations & costs:**
  - Enqueue / dequeue each node once: `O(1)` per node → `O(n)` total time
  - Record the last node of each level: `O(1)` per level
  - Queue space: `O(w)` auxiliary space, where `w` is the tree's maximum width (up to `⌈n / 2⌉` for a complete tree, worst-case `O(n)`)
- **Python toolkit:**
```python
from collections import deque
```
  - `deque([root])`: Double-ended queue supporting `O(1)` `popleft()` from the front and `O(1)` `append()` at the back (unlike `list.pop(0)`, which is `O(n)`).
  - `len(queue)`: `O(1)` lookup used at the start of each `while` iteration to freeze the current level's node count.

### Alternative: Right-First Preorder DFS
- **What it is:** A depth-first traversal (`Node → Right → Left`) tracking `depth`, which visits the rightmost node of every depth *before* any other node at that depth.
- **How it works:** Because each depth is entered for the very first time via its rightmost available node, whenever `depth == len(view)`, appending `node.val` captures the exact right-side view in `O(n)` time and `O(h)` stack space.

---

## 2. Problem Reframing
- **In plain English:** Stand to the right of a binary tree and look horizontally left across every depth level. At each occupied depth, all nodes to the left are hidden behind the rightmost node at that depth. Return the list of visible node values from top (`depth 0`) to bottom.
- **Input → Output:** Given `root` of a binary tree (possibly empty, up to 100 nodes), return a `list[int]` of length `height` containing the rightmost node's value at each depth. Return `[]` if `root is None`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Rightmost node at each occupied depth", "from top to bottom" | Grouping nodes by depth in left-to-right order points directly to **level-order BFS** (taking the last node per level) |
| Up to 100 nodes, `-100 <= Node.val <= 100`, can be empty (`0` nodes) | `O(n)` traversal is instant; must explicitly handle `root is None` → `[]` |
| Deeper nodes in the left subtree can still be visible if the right subtree ends earlier | You **must** traverse the entire tree (every branch can reach a depth nobody to its right reaches) |

**What this rules out:**
- **Greedy single-path descent (`root → right → right …`):** Ignores deeper branches in the left subtree that peek out beneath a shorter right subtree.
- **Sorting or coordinate-grid hashing:** Unnecessary overhead; BFS naturally visits each depth in left-to-right order without storing `(row, col)` pairs.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Start at `root` and repeatedly follow `node.right` (or fall back to `node.left` if `node.right` is `None`) until hitting a leaf.
- **Counterexample / Bottleneck:** Look at **Example 2**: `root = [1, 2, 3, 4, null, null, null, 5]`.
  ```text
          1
         / \
        2   3
       /
      4
     /
    5
  ```
  - Walking right from `1` goes `1 → 3` and stops because `3` is a leaf, returning `[1, 3]`.
  - Yet at depth 2 and depth 3, nodes `4` and `5` have nothing to their right, so both are visible! The true answer is `[1, 3, 4, 5]`.
  - Even if `3` had a child at depth 2, a deeper left branch reaching depth 3 would still be missed by any single-path walk.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Visibility from the right depends *only* on depth and left-to-right order within that depth—not on whether a node lies in the root's left or right subtree.
- **State / Invariant (BFS):**
  - At the beginning of each outer `while queue:` iteration, `queue` contains **all and only the nodes at the current depth `d`**, ordered strictly from leftmost to rightmost.
  - After `d` completed iterations, `view` has length `d` and holds the rightmost value for depths `0 .. d - 1`.
- **Transition / Progression:**
  - Snapshot `level_size = len(queue)`.
  - Pop `level_size` nodes in FIFO order, appending each node's non-null `left` child then `right` child to the back of `queue` (preserving left-to-right order for depth `d + 1`).
  - When `i == level_size - 1`, the popped node is the last (rightmost) node of depth `d` → append `node.val` to `view`.

---

## 6. Visual Dry Run
Trace **BFS** on **Example 1**: `root = [1, 2, 3, null, 5, null, 4]` → expected output `[1, 3, 4]`.

```text
        1
       / \
      2   3
       \   \
        5   4
```

```text
Depth | Queue at Start | level_size | Pop Sequence (i : node → enqueued)   | Recorded | view
------+----------------+------------+--------------------------------------+----------+----------
  0   | [1]            |     1      | i=0: pop 1 (last!) → enqueue 2, 3    |    1     | [1]
  1   | [2, 3]         |     2      | i=0: pop 2 → enqueue 5               |    —     | [1]
      |                |            | i=1: pop 3 (last!) → enqueue 4       |    3     | [1, 3]
  2   | [5, 4]         |     2      | i=0: pop 5 → (no children)           |    —     | [1, 3]
      |                |            | i=1: pop 4 (last!) → (no children)   |    4     | [1, 3, 4]
  —   | []             |     —      | queue empty → done                   |    —     | [1, 3, 4]
```

*Key decision at Depth 2:* Both `5` (from the left subtree) and `4` (from the right subtree) are in the queue in left-to-right order. Only `i == level_size - 1` (`4`) is appended. *(In Example 2, `4` and `5` are the sole—hence last—nodes on levels 2 and 3, so both are automatically recorded.)*

---

## 7. Implementation Blueprint
1. **Initialize:** Guard `if root is None: return []`. Create `view = []` and `queue = deque([root])`.
2. **Main loop:** While `queue` is non-empty, capture `level_size = len(queue)` before processing the current depth.
3. **Update / Transition:** Loop `i` from `0` to `level_size - 1`:
   - Pop `node = queue.popleft()`.
   - If `i == level_size - 1`, append `node.val` to `view`.
   - Enqueue `node.left` if not `None`, then `node.right` if not `None`.
4. **Finalize:** Once `queue` empties, return `view`. *(Alternative DFS: recurse right-before-left with `depth`, appending `node.val` whenever `depth == len(view)`.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - **Empty tree (`root = None`):** Must return `[]` before initializing `deque([root])` (otherwise `deque([None])` puts `None` into the queue and crashes on `node.val`).
  - **Single-node tree (`[1]`):** Returns `[1]`.
  - **All-left-skewed tree (`[1, 2, null, 3]`):** Every node is still visible from the right; returns `[1, 2, 3]`.
  - **Negative node values (`-100 <= Node.val <= 100`):** Never use `0` or `-1` as a sentinel for "unfilled depth"; rely on `i == level_size - 1` (BFS) or `depth == len(view)` (DFS).
- **Implementation traps:**
  - **Not freezing `level_size`:** Looping `while queue` without snapshotting `len(queue)` mixes nodes from adjacent depths, making it impossible to know where a level ends.
  - **Enqueuing `right` before `left` while still recording `i == level_size - 1`:** That returns the *left* side view instead! Left-to-right enqueue pairs with taking the **last** node (`i == level_size - 1`); right-to-left enqueue pairs with taking the **first** node (`i == 0`).
  - **Using `list.pop(0)` instead of `deque.popleft()`:** Degrades traversal to `O(n^2)` in the worst case.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `102. Binary Tree Level Order Traversal` | `run 102` | Uses the exact same `level_size` BFS template, collecting every node on each level instead of only the rightmost one. |
| `103. Binary Tree Zigzag Level Order Traversal` | Not in repo | Same level-snapshot BFS skeleton, alternating left-to-right and right-to-left output ordering per depth. |
| `987. Vertical Order Traversal of a Binary Tree` | Not in repo | Generalizes depth-only grouping into 2D `(col, row)` buckets with value tie-breaking. |
| `104. Maximum Depth of Binary Tree` | `run 104` | The length of the right-side view equals the tree's maximum depth, solvable with the same level-by-level BFS or depth-tracking DFS. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Give a small counterexample showing why always following `node.right` (with fallback to `node.left`) fails to produce the right-side view.
2. In the BFS approach, why must you snapshot `level_size = len(queue)` before starting the inner loop?
3. In the alternative right-first DFS, why is `depth == len(view)` both necessary and sufficient to identify the rightmost node at each depth?

</details>
