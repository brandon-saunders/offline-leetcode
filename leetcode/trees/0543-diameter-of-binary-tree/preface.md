# Preface: 543. Diameter of Binary Tree

> **Topic:** `trees` · **Difficulty:** Easy · **Core Pattern:** Postorder DFS (Height Return + Global Max Update)

---

## 1. Prerequisites & Core Concepts
### Postorder DFS with Dual Responsibilities
- **What it is:** A bottom-up recursive tree traversal where each node computes two distinct quantities in a single pass: one value **returned to its parent** (the longest single downward branch) and one value **checked against a global maximum** (the longest two-branch arch peaking at this node).
- **How it works:** Any simple path in a binary tree has a unique highest node `u` (the LCA of its endpoints). That path consists of at most one downward chain into `u.left` and one downward chain into `u.right`. Because a node's parent can only extend *one* of its child branches (not both—otherwise the path forks), the recursion returns the single deepest branch while updating the best two-branch candidate along the way.
- **Key operations & costs:**
  - Visit every node exactly once: `O(n)` time.
  - Per-node combination (`max` and `+`): `O(1)` time.
  - Recursion call stack: `O(h)` space (`O(log n)` balanced, `O(n)` skewed).
- **Python toolkit:** No standard-library imports are required—only Python built-ins apply:
  - `nonlocal diameter` lets a nested `height(node)` helper update the enclosing function's scalar `diameter` without wrapping it in a 1-element list or instance attribute.
  - Built-in `max()` cleanly handles both the global diameter update and choosing the taller child branch.
  - Explicit `if node is None: return 0` defines the empty-subtree height cleanly in node count so `left_h + right_h` directly equals the edge count!

---

## 2. Problem Reframing
- **In plain English:** Find the length—measured in **edges**, not nodes—of the longest simple path between any two nodes in a binary tree. The path does not have to pass through the root.
- **Input → Output:** Root node `root` (guaranteed at least 1 node) → non-negative integer representing the maximum number of edges on any path between two nodes (`0` for a single-node tree).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "path between any two nodes ... need not include the root" | Every node must be evaluated as a potential highest turning point ("peak") of the optimal path. |
| "largest number of edges" | Watch edge-count vs. node-count conventions carefully: a path of `k` nodes has `k - 1` edges. |
| `1` to `10^4` nodes | Recomputing subtree heights at every node is `O(n^2)` (slow on skewed trees); single-pass postorder DFS achieves `O(n)`. |

**What this rules out:**
- **Checking only `height(root.left) + height(root.right)`:** Misses cases where the longest path lies completely inside one subtree.
- **Breadth-First Search from `root` alone:** Finds the deepest nodes from `root`, not necessarily the farthest pair of nodes in the tree (a 2-BFS tree-diameter algorithm works on undirected graphs, but requires parent links here and does two passes instead of one).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (two common traps):**
  1. *Wrong shortcut:* Assume the longest path always goes through `root`, returning `height(root.left) + height(root.right)`.
  2. *Slow top-down recursion:* Compute `diameter(u) = max(height(u.left) + height(u.right), diameter(u.left), diameter(u.right))` by calling a separate `height()` function at every node.
- **Counterexample / Bottleneck:**
  - *Counterexample to Trap 1:* Consider the tree where `root = 1` has `1.left = 2` (and `1.right = None`), `2.left = 3`, `2.right = 4`, `3.left = 5`, `4.right = 6`:
    - Path through `root (1)`: `5 → 3 → 2 → 1` has length `3` edges (`height(1.left) + height(1.right) = 3 + 0 = 3`).
    - Path peaking at `2`: `5 → 3 → 2 → 4 → 6` has length `4` edges (`height(2.left) + height(2.right) = 2 + 2 = 4`).
    - Returning only the root's sum outputs `3` instead of `4`!
  - *Bottleneck of Trap 2:* On a skewed chain of `n = 10^4` nodes, calling `height()` fresh at every node performs `n + (n - 1) + ... + 1 ≈ 5 × 10^7` calls (`O(n^2)`), whereas combining height and diameter in one postorder DFS performs just `10^4` calls (`O(n)`).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Separate what a node **contributes upward** from what it **combines locally**. When `height(node)` returns the number of **nodes** on the longest downward path starting at `node` (with `height(None) = 0`), the number of **edges** in the longest path peaking at `node` is simply `left_h + right_h`—with zero off-by-one arithmetic!
  - Why does `left_h + right_h` equal edges? If `left_h` is the node count in the left chain, there are `left_h - 1` edges inside the left subtree *plus* `1` edge from `node` to `node.left` = `left_h` edges! The same holds on the right, so total edges through `node` is `left_h + right_h` (and if a child is `None`, `0` nodes contributes `0` edges automatically).
- **State / Invariant:**
  - `height(u)` returns the maximum number of nodes along any downward path starting at `u` (`0` if `u is None`, `1` for a leaf).
  - After `height(u)` completes, `diameter` holds the maximum edge-length of any path whose highest point lies inside `u`'s subtree.
- **Transition / Progression:**
  1. Compute `left_h = height(node.left)` and `right_h = height(node.right)`.
  2. Update `diameter = max(diameter, left_h + right_h)`.
  3. Return `1 + max(left_h, right_h)` to `node`'s parent.

---

## 6. Visual Dry Run
Example 1: `root = [1, 2, 3, 4, 5]`
```text
        1
       / \
      2   3
     / \
    4   5
```

Postorder execution trace (`diameter` starts at `0`):
```text
Step | Node | left_h | right_h | Candidate (L+R) | diameter | Return (1+max(L,R))
-----+------+--------+---------+-----------------+----------+--------------------
  1  |  4   |   0    |    0    |        0        |    0     |         1
  2  |  5   |   0    |    0    |        0        |    0     |         1
  3  |  2   |   1    |    1    |    2 (4-2-5)    |    2     |         2
  4  |  3   |   0    |    0    |        0        |    2     |         1
  5  |  1   |   2    |    1    |   3 (4-2-1-3)   |    3     |         3
```
Key decision at node `2`: even though path `4 → 2 → 5` has length `2` (updating `diameter` to `2`), node `2` returns `2` (one branch of 2 nodes, e.g. `2 → 4`), *not* the forked 3-node path `4 → 2 → 5`, so node `1` can legally extend it into `4 → 2 → 1 → 3` (length `3`).

---

## 7. Implementation Blueprint
1. **Initialize:** Set `diameter = 0` inside `diameterOfBinaryTree`.
2. **Define postorder helper `height(node)`:**
   - Declare `nonlocal diameter`.
   - Base case: if `node is None`, return `0`.
   - Recurse: compute `left_h = height(node.left)` and `right_h = height(node.right)`.
3. **Update / Transition:**
   - Update `diameter = max(diameter, left_h + right_h)`.
   - Return `1 + max(left_h, right_h)`.
4. **Finalize:** Invoke `height(root)` and return `diameter`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-node tree (`[1]`): `left_h = 0, right_h = 0` → `diameter = 0`, returns `0` (0 edges).
  - Two-node tree (`[1, 2]`): `left_h = 1, right_h = 0` → `diameter = 1`, returns `1`.
  - Skewed line of `n` nodes: Longest path runs from root to the single leaf with `n - 1` edges (`left_h = n - 1, right_h = 0` at root).
  - Diameter entirely inside a subtree (does not pass through `root`): Captured automatically because `diameter` is updated at every node, not just `root`.
- **Implementation traps:**
  - Confusing **edges vs. nodes**: Returning `left_h + right_h + 1` counts *nodes* on the path instead of *edges* (off by +1).
  - Returning `left_h + right_h` instead of `1 + max(left_h, right_h)` to the parent: A path cannot branch in two directions and still continue upward to the parent!
  - Forgetting `nonlocal diameter` in Python, which causes `UnboundLocalError` when reassigning `diameter` inside the nested function.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `104. Maximum Depth of Binary Tree` | `run 104` | Computes the exact same `height(node)` recurrence, without tracking a two-branch global max. |
| `110. Balanced Binary Tree` | `run 110` | Same single-pass postorder height pattern that checks a `left_h` vs. `right_h` condition at every node. |
| `124. Binary Tree Maximum Path Sum` | `run 124` | Hard generalization: same "update global arch, return single downward branch" DFS, but with weighted (possibly negative!) node values instead of unit edge weights. |
| `236. Lowest Common Ancestor of a Binary Tree` | Not in repo | Also relies on postorder bottom-up reporting from left and right subtrees. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does `left_h + right_h` give the exact number of **edges** when `height(None) = 0` and `height(leaf) = 1`?
2. Why can't `height(node)` return the diameter of its subtree to its parent instead of `1 + max(left_h, right_h)`?
3. Construct a small tree where the true diameter does **not** pass through `root`.

</details>
