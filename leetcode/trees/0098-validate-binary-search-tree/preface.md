# Preface: 98. Validate Binary Search Tree

> **Topic:** `trees` · **Difficulty:** Medium · **Core Pattern:** BST Inorder Traversal / Ancestor Value Bounds

---

## 1. Prerequisites & Core Concepts

### Binary Search Tree (BST) Ordering Property
- **What it is:** A binary tree where every node acts as a strict partition boundary for its entire left and right subtrees—not just its immediate children.
- **How it works:** For every node `x`, every key anywhere in `x.left` must be strictly less than `x.val`, and every key anywhere in `x.right` must be strictly greater than `x.val`. This global constraint is equivalent to saying an **inorder traversal** (`left → node → right`) visits all keys in **strictly increasing** order.
- **Key operations & costs:**
  - Full validation traversal (inorder or bounded DFS): `O(n)` time, visiting each node once.
  - Explicit stack or recursion stack: `O(h)` space, where `h` is the tree height (`O(log n)` balanced, `O(n)` skewed).
- **Python toolkit:** Uses Python built-ins only (no stdlib imports needed).
  - `list` as an explicit LIFO stack: `path.append(node)` to push (`O(1)` amortized) and `path.pop()` to pop (`O(1)`).
  - `None` as a type-safe "no previous value yet" sentinel (`previous is not None`), avoiding any finite integer sentinel that could collide with `-2^31`.
  - For the recursive bounds alternative: `float("-inf")` and `float("inf")` represent unbounded intervals, and Python supports chained comparisons `low < node.val < high`.

### Iterative Inorder Traversal (Explicit Stack)
- **What it is:** Simulating recursive inorder traversal (`left → node → right`) with a manual stack of ancestor nodes.
- **How it works:** Repeatedly push the current node and step left until reaching `None`. Pop the top node—its entire left subtree has already been processed—visit it, and then switch to its right child.
- **Why it helps here:** It visits nodes in exact sorted order for a valid BST, letting you compare each node solely against the single previously visited value and terminate early on the first violation.

---

## 2. Problem Reframing
- **In plain English:** Given the root of a binary tree, decide whether every single node obeys the strict Binary Search Tree ordering invariant across its entire left and right subtrees, with no duplicate values allowed.
- **Input → Output:** Given `root: TreeNode | None` (1 to `10^4` nodes, values in `[-2^31, 2^31 - 1]`), return a boolean: `True` if the tree is a valid strict BST, `False` otherwise.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "**all** values in its left subtree ... strictly smaller ... **all** values in its right subtree ... strictly larger" | Local parent-child checks are insufficient; you need either ancestor-propagated bounds or a global inorder check. |
| "Equal keys are not allowed" | Comparisons must be strict (`<=` triggers failure in inorder; `low < val < high` in bounded DFS). |
| `1 <= n <= 10^4` nodes | `O(n)` single-pass traversal easily passes; `O(n^2)` subtree re-scanning risks degrading badly on skewed trees. |
| `-2^31 <= Node.val <= 2^31 - 1` | A node's value can equal `-2^31` or `2^31 - 1`, so fixed 32-bit integer sentinels will cause false failures. |

**What this rules out:**
- **Parent-only local checks:** Validating `left.val < node.val < right.val` misses deeper descendants that violate an ancestor's boundary.
- **Level-order BFS (without range metadata):** Standard BFS does not visit nodes in sorted order, so it cannot verify strict ordering via a single `previous` variable.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Recursively verify `node.left.val < node.val < node.right.val` at every node, or at each node re-scan its entire left and right subtrees to check every descendant against `node.val`.
- **Counterexample / Bottleneck:**
  - *Local check fails correctness:* Take `root = [5, 1, 6, null, null, 3, 7]` (root `5`, left `1`, right `6`, and `6`'s children `3` and `7`). Every immediate parent-child link looks valid (`1 < 5 < 6` and `3 < 6 < 7`), yet `3` lies in `5`'s right subtree with `3 < 5`. The local check falsely returns `True`.
  - *Subtree re-scan fails efficiency:* Checking all descendants at every node does `O(n^2)` work on a skewed tree of `10^4` nodes (~`5 × 10^7` checks) instead of `O(n)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A binary tree is a valid strict BST **if and only if** its inorder traversal produces a strictly increasing sequence. Instead of storing the whole sequence in a list, you only ever need to remember the single most recently visited value `previous`. (Equivalently, top-down DFS passes a narrowing `(low, high)` open interval down to every node.)
- **State / Invariant:**
  - `path` (stack) holds ancestors whose left subtrees are currently being explored; the top of `path` is always the next smallest unvisited node in the active branch.
  - `previous` holds the value of the immediately preceding node in inorder sequence (`None` before the leftmost node is visited). Every node visited prior to `current` has already been verified to be strictly increasing up through `previous`.
- **Transition / Progression:**
  - Descend as far left as possible, pushing nodes onto `path`.
  - Pop `current`: check `previous is not None and current.val <= previous`. If true, return `False` immediately.
  - Set `previous = current.val` and step into `current = current.right` so the right subtree is explored next in sorted order.

---

## 6. Visual Dry Run
Trace iterative inorder traversal on Example 2: `root = [5, 1, 4, null, null, 3, 6]`.

```text
        5
       / \
      1   4
         / \
        3   6
```

```text
Step | Action                          | Stack (bottom->top) | Popped | previous | Check (val <= prev?) | Next current
-----+---------------------------------+---------------------+--------+----------+----------------------+-------------
  1  | Descend left from 5             | [5, 1]              |   —    | None     | —                    | None
  2  | Pop 1, visit                    | [5]                 |   1    | None->1  | skip (prev is None)  | 1.right (None)
  3  | Pop 5, visit                    | []                  |   5    | 1 -> 5   | 5 <= 1? False (OK)   | 5.right (4)
  4  | Descend left from 4             | [4, 3]              |   —    | 5        | —                    | None
  5  | Pop 3, visit                    | [4]                 |   3    | 5        | 3 <= 5? TRUE -> STOP | return False
```

Key decision at **Step 5**: Even though `3 < 4` locally, inorder visits `5` before `3`, exposing `3 <= 5` immediately without even popping `4` or `6`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty list `path` as the explicit stack, set `current = root`, and set `previous = None`.
2. **Main loop:** Continue while `path` is non-empty or `current` is not `None`.
   - Inner descent loop: while `current` is not `None`, push `current` onto `path` and move `current = current.left`.
3. **Visit & validate:** Pop the top node from `path` into `current`.
   - If `previous` is not `None` and `current.val <= previous`, return `False` immediately.
   - Update `previous = current.val`.
   - Advance `current = current.right` to process the right subtree next.
4. **Finalize:** If the outer loop completes with no ordering violations, return `True`.

*(Twin blueprint — Bounded DFS: define `dfs(node, low, high)` starting with `(-inf, +inf)`; return `True` if `node is None`, `False` if not `low < node.val < high`, else recurse left with `(low, node.val)` and right with `(node.val, high)`.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-node tree (e.g., `[0]` or `[-2^31]`): valid BST, must return `True`.
  - Tree containing `-2^31` or `2^31 - 1`: using `-2**31` as the initial `previous` value falsely rejects a root/leftmost node equal to `-2^31`. Always initialize `previous = None` (or `float("-inf")` in bounded DFS).
  - Duplicate adjacent values (e.g., `[2, 2, 2]` or `[1, 1]`): must return `False`.
- **Implementation traps:**
  - Using `<` instead of `<=` when checking violations (`current.val < previous` mistakenly allows equal keys).
  - Testing `if previous:` instead of `if previous is not None:`: when a valid node has value `0`, `bool(0)` is `False`, silently skipping the comparison with the next node!
  - In recursive bounded DFS, accidentally passing `(low, high)` unchanged instead of tightening `high = node.val` on the left and `low = node.val` on the right.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `99. Recover Binary Search Tree` | Not in repo | Uses the exact same inorder walk, but instead of stopping on the first violation, tracks the 1 or 2 inversions and swaps the misplaced values. |
| `230. Kth Smallest Element in a BST` | `run 230` | Uses the same iterative inorder traversal on a valid BST, stopping once `k` nodes have been popped. |
| `173. Binary Search Tree Iterator` | Not in repo | Suspends the exact same explicit-stack inorder state across `next()` and `hasNext()` calls. |
| `235. Lowest Common Ancestor of a Binary Search Tree` | `run 235` | Exploits the BST ordering property to navigate downward in `O(h)` time without scanning both subtrees. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does checking `node.left.val < node.val < node.right.val` at every node fail to validate a BST? Give a minimal counterexample.
2. Why will `if previous and current.val <= previous:` introduce a subtle bug in Python, and how do you write it safely?
3. What is the time and auxiliary space complexity of iterative inorder validation, and when does space reach `O(n)`?

</details>
