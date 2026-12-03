# Preface: 104. Maximum Depth of Binary Tree

> **Topic:** `trees` · **Difficulty:** Easy · **Core Pattern:** Bottom-Up Postorder DFS (Divide & Conquer)

---

## 1. Prerequisites & Core Concepts
### Binary Tree Depth & Postorder DFS
- **What it is:** A binary tree is a recursive structure where every node points to at most two smaller binary trees (`left` and `right`). Postorder DFS resolves both children first, then combines their results at the parent.
- **How it works:** The maximum depth of a subtree depends solely on the maximum depths of its left and right subtrees. Because the subproblems are disjoint, every node is visited once and never recomputed.
- **Key operations & costs:**
  - Visit a node and read `node.left` / `node.right`: `O(1)`
  - Combine two child depths with `1 + max(left, right)`: `O(1)`
  - Full tree traversal: `O(n)` time, `O(h)` auxiliary space (`h` = tree height: `O(log n)` balanced, `O(n)` skewed)
- **Python toolkit:** This problem uses pure Python built-ins—no standard-library imports are needed:
  - `max(a, b)` cleanly selects the deeper subtree in `O(1)`.
  - Recursion uses the call stack implicitly; for deeply skewed trees (up to `10^4` nodes, which exceeds Python's default recursion limit of `~1000`), a plain `list` works as an explicit LIFO stack storing `(node, depth)` tuples (`stack.append(...)` / `stack.pop()`, both amortized `O(1)`).

---

## 2. Problem Reframing
- **In plain English:** Find the number of **nodes** on the longest downward path starting at `root` and ending at any leaf. An empty tree (`root is None`) has depth `0`.
- **Input → Output:** Given the `root` of a binary tree (`TreeNode | None`), return a non-negative integer representing its maximum node count along any root-to-leaf path (`0` if `root` is `None`, `1` for a single-node tree).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "longest root-to-leaf path" / "maximum depth" | A subtree's answer is an exact aggregation (`1 + max(...)`) of its two child subtrees—classic bottom-up tree DFS. |
| `0 <= n <= 10^4` nodes | `O(n)` time is required and effortless; `h` can reach `10^4` on a skewed tree, so watch Python's recursion depth if using recursion in strict environments. |
| Tree nodes have no parent pointers and values `-100 <= Node.val <= 100` are unused | Structure-only traversal: `Node.val` is irrelevant to the result. |

**What this rules out:**
- **Greedy single-branch descent:** You cannot tell which child hides a deeper path without exploring both subtrees—a short branch at the top might lead nowhere while the other hides a long chain.
- **Dynamic programming / memoization table:** A tree has no overlapping subproblems (every node has a unique path from the root), so caching results by node adds memory with zero speedup.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two common mistakes trip up first attempts:
  1. **Counting nodes visited instead of path length** (adding `1 + left + right` or incrementing a shared counter on every node).
  2. **Confusing edges with nodes** (returning `0` for a leaf instead of `1`, or returning `-1` for `None` without adjusting the empty-tree case).
  3. **Assuming the call stack is always `O(log n)`:** On a degenerate chain of `10^4` nodes, recursion depth equals `10^4`, which can trigger `RecursionError` under Python's default ~1000-frame limit—motivating the iterative `(node, depth)` stack alternative.
- **Counterexample / Bottleneck:**
  - On Example 1 (`root = [3,9,20,null,null,15,7]`):
    - Summing children (`1 + left + right`) returns `5` (total nodes in the tree) instead of `3` (longest path `3 → 20 → 15`).
    - Counting edges instead of nodes returns `2` instead of `3`.
  - On a right-skewed chain `1 → 2 → ... → 10000`, naive recursion requires `10,000` active frames while an explicit stack handles it iteratively in `O(n)` heap memory without hitting the interpreter stack cap.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** If you already knew the maximum depth of `root.left` and `root.right`, the answer for `root` is immediately `1 + max(left_depth, right_depth)`. The base case `None → 0` makes leaves automatically evaluate to `1 + max(0, 0) = 1`.
- **State / Invariant:**
  - **Recursive (bottom-up):** `maxDepth(node)` always returns the exact number of nodes on the longest downward path starting at `node` (or `0` when `node is None`).
  - **Iterative (top-down stack):** Every tuple `(node, depth)` on the stack stores the exact node count on the path from `root` down to `node`, and `deepest` equals the maximum `depth` popped so far.
- **Transition / Progression:**
  - Bottom-up DFS resolves leaves first (`depth = 1`) and bubbles maxima upward to `root`.
  - Iterative DFS starts with `(root, 1)`, updates `deepest = max(deepest, depth)` on each pop, and pushes each non-null child with `depth + 1`.

---

## 6. Visual Dry Run
Input: `root = [3, 9, 20, null, null, 15, 7]`

```text
Tree:
        3
       / \
      9   20
         /  \
        15   7

Bottom-Up Postorder DFS Trace:
Step | Call         | Left Result | Right Result | Returned Value (1 + max(L, R))
-----+--------------+-------------+--------------+-------------------------------
 1   | dfs(None)    | -           | -            | 0  (base case)
 2   | dfs(9)       | 0           | 0            | 1 + max(0, 0) = 1
 3   | dfs(15)      | 0           | 0            | 1 + max(0, 0) = 1
 4   | dfs(7)       | 0           | 0            | 1 + max(0, 0) = 1
 5   | dfs(20)      | 1 (from 15) | 1 (from 7)   | 1 + max(1, 1) = 2
 6   | dfs(3)       | 1 (from 9)  | 2 (from 20)  | 1 + max(1, 2) = 3  <-- Key choice: picks deeper right subtree (2 > 1)
```

Result: `3` (matching path `3 → 20 → 15` or `3 → 20 → 7`).

---

## 7. Implementation Blueprint
### Recursive Postorder DFS
1. **Initialize / Base case:** If `root` is `None`, immediately return `0`.
2. **Recurse:** Compute the maximum depth of `root.left` and the maximum depth of `root.right`.
3. **Combine:** Return `1` plus the larger of the two child depths.
4. **Finalize:** The top-level call on `root` directly yields the final answer.

### Iterative DFS Alternative (Stack-Safe for Skewed Trees)
1. **Initialize:** If `root` is `None`, return `0`. Create a stack holding `(root, 1)` and set `deepest = 0`.
2. **Main loop:** While the stack is non-empty, pop `(node, depth)`.
3. **Update:** Set `deepest = max(deepest, depth)`. Push `(node.right, depth + 1)` and `(node.left, depth + 1)` for any non-null children.
4. **Finalize:** Return `deepest` once the stack empties.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty tree (`root = None`): must return `0`, not `1` or crash accessing `root.left`.
  - Single-node tree (`[1]`): must return `1`.
  - Skewed tree (all left or all right children, up to `10^4` nodes): depth equals `n`; prefer iterative DFS if recursion-depth limits are tight.
- **Implementation traps:**
  - Returning `0` at a leaf instead of at `None` undercounts depth by `1` (counts edges instead of nodes).
  - Using `min` instead of `max` breaks on trees with one missing child (e.g. `[1, null, 2]` would yield `1` instead of `2`).
  - Pushing `None` children onto the iterative stack with `depth + 1` and updating `deepest` on them overcounts depth by `1`—only push non-null children (or skip `None` before updating `deepest`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `110. Balanced Binary Tree` | `run 110` | Uses the exact same bottom-up height recursion, but adds a balance check and `-1` sentinel early exit at each node. |
| `543. Diameter of Binary Tree` | `run 543` | Computes subtree heights bottom-up just like 104, while also tracking `left_height + right_height` as a candidate longest path turning at each node. |
| `102. Binary Tree Level Order Traversal` | `run 102` | Solves tree levels via BFS queue batching; the number of emitted levels equals the maximum depth. |
| `1448. Count Good Nodes in Binary Tree` | `run 1448` | Flips the information flow to top-down DFS, passing path state downward instead of bubbling height upward. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the base case return `0` for `None` instead of `1` for a leaf, and what happens if a node has only one child?
2. What are the time and space complexities for a balanced tree vs. a completely skewed tree of `n` nodes?
3. In the iterative DFS stack approach, what tuple do you store on the stack and why must you avoid updating `deepest` on `None` children?

</details>
