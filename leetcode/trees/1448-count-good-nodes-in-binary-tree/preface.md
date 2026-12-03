# Preface: 1448. Count Good Nodes in Binary Tree

> **Topic:** `trees` · **Difficulty:** Medium · **Core Pattern:** Top-Down Preorder DFS (Path-State Passing)

---

## 1. Prerequisites & Core Concepts
### Top-Down Preorder DFS with Path State
- **What it is:** A depth-first traversal that computes or updates a summary value along the current root-to-node path *before* recursing into children, passing that updated path summary downward as a function parameter (or stack-tuple element).
- **How it works:** Instead of storing the entire ancestor list for every node, you compress everything needed about the ancestors into a single scalar — here, `max_so_far`, the maximum value seen from `root` to the current node's parent. Passing `new_max` by value (an immutable `int`) automatically isolates sibling branches: updates in the left subtree never leak into the right subtree.
- **Key operations & costs:**
  - Each node performs one comparison (`node.val >= max_so_far`), one `max()` update, and combines left/right counts: `O(1)` work per node.
  - Full traversal: `O(n)` time, `O(h)` auxiliary space (`O(log n)` balanced, `O(n)` skewed).
- **Python toolkit:**
  This problem uses only Python built-ins (`max()`, integer recursion, or a built-in `list` as an explicit stack of `(node, max_so_far)` tuples).
  - Because `int` is immutable in Python, passing `new_max = max(max_so_far, node.val)` down recursive calls gives each branch its own independent path maximum without manual backtracking/undo.
  - For an iterative version (which also avoids Python's ~1000 default recursion limit on skewed `10^5`-node trees), push `(child, new_max)` pairs onto a `list` stack and pop with `stack.pop()`.

---

## 2. Problem Reframing
- **In plain English:** Count how many nodes in a binary tree have a value greater than or equal to *every* ancestor along the unique path from the root down to that node. Ties count as good, and the root is always good.
- **Input → Output:** Nonempty binary tree `root` (`1` to `10^5` nodes, `-10^4 <= val <= 10^4`) → `int`, the total number of good nodes (always at least `1`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "no value on the path from the root to that node is greater than the node's own value" | Equivalent to `node.val >= max(ancestors)` — a single running maximum passed top-down summarizes the entire ancestor path! |
| `1 <= n <= 10^5` nodes | Needs `O(n)` time; scanning the full path of ancestors at each node (`O(n^2)` on skewed trees) will TLE. |
| `-10^4 <= Node.val <= 10^4` | Values can be **negative** — never initialize `max_so_far = 0`; seed it with `root.val` (or `-float("inf")`). |
| "Equality is allowed, and the root is always good" | Use `>=` (non-strict inequality), not `>`. |

**What this rules out:**
- **Parent-only comparison (`node.val >= parent.val`):** Ignores larger grandparents/ancestors higher up the path.
- **Bottom-up postorder DFS alone:** A subtree's good-node count depends on the maximum ancestor *above* it, which isn't known until you traverse top-down from `root`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) only compare each node with its immediate parent, (b) initialize `max_so_far = 0`, or (c) store a single mutable `max_so_far` across the whole traversal.
- **Counterexample / Bottleneck:**
  - **Parent-only check fails on `3 -> 1 -> 2`** (`root = [3, 1, null, 2]`): `2 >= 1` (parent) looks good, but ancestor `3 > 2` disqualifies node `2`.
  - **Initializing `max_so_far = 0` fails on `root = [-1]`:** `-1 >= 0` is `False`, returning `0` instead of `1` (the root is *always* good).
  - **Shared global `max_so_far` fails on Example 1** (`root = [3, 1, 4, 3, null, 1, 5]`): if you visit the right subtree first (`4`, `5`) and mutate a shared `max_so_far = 5`, then visiting the left subtree's leaf `3` compares `3 >= 5` and misses it, returning `3` instead of `4`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Checking "no ancestor is greater than `node.val`" is mathematically identical to checking `node.val >= max_so_far`, where `max_so_far` is the running maximum along the root-to-node path. That shrinks per-node path state from `O(h)` ancestors down to a single `O(1)` integer.
- **State / Invariant:** Whenever `dfs(node, max_so_far)` is entered (or `(node, max_so_far)` is popped from the stack), `max_so_far` equals the maximum value on the path from `root` to `node`'s parent (or `root.val` when `node is root`).
- **Transition / Progression:**
  1. Test goodness: `good = 1` if `node.val >= max_so_far` else `0`.
  2. Advance path max: `new_max = max(max_so_far, node.val)`.
  3. Propagate `new_max` independently to `node.left` and `node.right`, returning `good + left_count + right_count`.

---

## 6. Visual Dry Run
Tracing **Example 1** (`root = [3,1,4,3,null,1,5]`):

```text
Tree:         3
            /   \
           1     4
          /     / \
         3     1   5

Call / Node          | max_so_far | node.val >= max? | new_max | Good? | Returned sum
---------------------+------------+------------------+---------+-------+-------------
dfs(3 [root], 3)     |     3      | 3 >= 3  (Yes)    |    3    |  +1   | 1 + 1 + 2 = 4
  dfs(1 [L], 3)      |     3      | 1 >= 3  (No)     |    3    |   0   | 0 + 1 + 0 = 1
    dfs(3 [LL], 3)   |     3      | 3 >= 3  (Yes)    |    3    |  +1   | 1 + 0 + 0 = 1
  dfs(4 [R], 3)      |     3      | 4 >= 3  (Yes)    |    4    |  +1   | 1 + 0 + 1 = 2
    dfs(1 [RL], 4)   |     4      | 1 >= 4  (No)     |    4    |   0   | 0
    dfs(5 [RR], 4)   |     4      | 5 >= 4  (Yes)    |    5    |  +1   | 1

Notice: `new_max = 4` in the right subtree never leaks into the left subtree (`LL` still sees `max_so_far = 3`!).
Final answer = 4 (nodes: root 3, left-leaf 3, 4, 5).
```

---

## 7. Implementation Blueprint
1. **Initialize:** Define `dfs(node, max_so_far)` (or for iterative DFS, set `count = 0` and `stack = [(root, root.val)]`).
2. **Base case:** In recursion, if `node is None`, return `0`.
3. **Evaluate & transition:**
   - Compute `good = 1` if `node.val >= max_so_far` else `0`.
   - Compute `new_max = max(max_so_far, node.val)`.
   - Recurse on both children with `new_max` (or push non-`None` `(child, new_max)` onto `stack`).
4. **Finalize:** Return `good + dfs(node.left, new_max) + dfs(node.right, new_max)` starting from `dfs(root, root.val)` (or return `count` when the iterative stack empties).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-node tree with negative value (`root = [-10000]`): starting with `max_so_far = root.val` ensures `-10000 >= -10000` → returns `1`.
  - All equal values (`root = [5, 5, 5, 5]`): equality counts as good (`>=`), so every node is good → returns `n`.
  - Strictly decreasing path (`root = [5, 4, null, 3, null, 2]`): only the root is good → returns `1`.
  - Skewed tree with `10^5` nodes: Python's default recursion limit is ~1000, so the iterative stack version (`stack = [(root, root.val)]`) is immune to `RecursionError` on worst-case chain trees.
- **Implementation traps:**
  - **Using `>` instead of `>=`:** Breaks on Example 1's second `3` (`3 → 1 → 3`) and Example 2's second `3` (`3 → 3`).
  - **Using `0` as initial `max_so_far`:** Breaks whenever `root.val < 0`. Always start with `root.val` (or `-float("inf")`).
  - **Forgetting `new_max` stays unchanged when `node.val < max_so_far`:** Don't overwrite `max_so_far = node.val` unconditionally — always take `max(max_so_far, node.val)`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `98. Validate Binary Search Tree` | `run 98` | Same top-down preorder DFS passing ancestor constraints, using a `(low, high)` interval instead of a single `max_so_far`. |
| `129. Sum Root to Leaf Numbers` | Not in repo | Top-down preorder DFS carrying an accumulated path value (`curr_sum * 10 + node.val`) down to leaves. |
| `437. Path Sum III` | Not in repo | Also evaluates ancestor-to-descendant path conditions, but allows paths to start at any node (requiring prefix-sum backtracking). |
| `104. Maximum Depth of Binary Tree` | `run 104` | Simpler pure DFS aggregation that needs no ancestor state passed downward. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `max_so_far = root.val` safe across all constraints, whereas `max_so_far = 0` fails?
2. Why does passing `new_max` as a recursive parameter (or inside a stack tuple) prevent state from leaking between left and right subtrees?
3. When would you prefer the iterative stack version over the recursive preorder DFS in Python given `n <= 10^5`?

</details>
