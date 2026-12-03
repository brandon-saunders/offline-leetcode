# Preface: 124. Binary Tree Maximum Path Sum

> **Topic:** `trees` · **Difficulty:** Hard · **Core Pattern:** Bottom-Up Postorder DFS (Split Path vs. Upward Gain)

---

## 1. Prerequisites & Core Concepts
### Postorder Tree DP (Dual Role per Node)
- **What it is:** A bottom-up postorder DFS where every node performs **two distinct calculations**:
  1. **Local candidate (turning path):** The best path whose *highest* node (lowest common ancestor of the path) is the current node, potentially combining **both** left and right child branches.
  2. **Upward gain (extendable path):** The best single-branch downward sum starting at the current node that can still be extended upward to its parent (at most **one** child branch).
- **How it works:** In a tree, any simple path goes up from some node to a unique highest "turning" node, then back down. Evaluating the turning sum at every node during postorder covers all possible paths in the entire tree in one `O(n)` pass.
- **Key operations & costs:**
  - Clamp negative child gains with `max(0, gain)`: `O(1)`
  - Update global best with `node.val + left + right`: `O(1)`
  - Return upward single-branch gain `node.val + max(left, right)`: `O(1)`
  - Full traversal: `O(n)` time, `O(h)` call-stack space (`O(log n)` balanced, `O(n)` skewed)
- **Python toolkit:** This problem uses pure Python built-ins—no standard-library imports are needed:
  - `max(0, child_gain)` discards harmful negative subtrees cleanly in `O(1)`.
  - `nonlocal best` lets a nested `max_gain(node)` helper update the global maximum across recursive frames while its return value stays reserved for the upward single-branch gain.
  - Initializing `best = root.val` (safe because the tree has at least `1` node) avoids infinity sentinels and handles all-negative trees accurately.

---

## 2. Problem Reframing
- **In plain English:** Pick any non-empty simple path of connected nodes anywhere in the binary tree (no repeated nodes; need not pass through `root` or touch any leaf) to maximize the sum of its node values.
- **Input → Output:** Given the `root` of a non-empty binary tree (`1 <= n <= 3 × 10^4`, `-1000 <= Node.val <= 1000`), return an integer representing the maximum possible path sum (which can be negative if every node is negative).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "may start and finish anywhere... cannot use a node more than once" | Every valid path has a unique highest turning node; decompose paths by their peak using postorder DFS. |
| `-1000 <= Node.val <= 1000` (negative values allowed) | Taking a child branch is **optional**—clamp negative child gains to `0` so you drop losing branches, and never initialize `best = 0`. |
| `1 <= n <= 3 × 10^4` nodes | Must run in `O(n)` time; `O(n^2)` all-pairs or repeated downward DFS (~`4.5 × 10^8` ops) will TLE. |

**What this rules out:**
- **Root-to-leaf DFS (like Path Sum I/II):** Optimal paths can start and end at internal nodes and completely ignore the root (see Example 2: `15 → 20 → 7 = 42` skips `-10`).
- **Returning the turning path sum to the parent:** A path that already uses *both* left and right children of `u` cannot continue to `u.parent` without branching (creating a Y-shape, not a simple path).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Three classic traps catch solvers on this Hard problem:
  1. **Recomputing downward gains at every node:** Calling a `max_down(child)` helper from every node gives `O(n^2)` time on skewed trees of `3 × 10^4` nodes.
  2. **Returning `node.val + left + right` upward:** Mixes up the turning-path candidate with the extendable gain, producing illegal forked paths.
  3. **Initializing `best = 0` or forgetting to clamp negative branches:** Either returns `0` on an all-negative tree or forces the path to absorb negative subtrees.
- **Counterexample / Bottleneck:**
  - **Forked-path bug:** Consider `root = 10` with right child `1`, and `1` having children `2` and `3`. At node `1`, the turning sum is `2 + 1 + 3 = 6`. Returning `6` upward to `10` yields `10 + 6 = 16` via an illegal Y-shaped path (`10–1–2` and `1–3`), whereas the true maximum simple path is `10 → 1 → 3 = 14`.
  - **Zero-initialization bug:** On single-node tree `root = [-3]`, initializing `best = 0` returns `0` (empty path) instead of the required `-3`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Separate **what you record** from **what you return**:
  - **Record** the best path *turning* at `node`: `node.val + left + right` (uses 0, 1, or 2 child branches because clamping to `0` makes each branch optional).
  - **Return** the best path *continuing upward* through `node`: `node.val + max(left, right)` (uses at most 1 child branch so the parent can still attach cleanly).
- **State / Invariant:**
  - `max_gain(node)` returns the maximum sum of a downward path **starting at `node`** (necessarily including `node` itself, and extending into at most one child).
  - `left = max(0, max_gain(node.left))` and `right = max(0, max_gain(node.right))` represent the non-negative contribution we *choose* to take from each child (`0` means "skip that child").
  - After `max_gain(node)` finishes, `best` is at least the maximum sum of any path entirely contained within `node`'s subtree.
- **Transition / Progression:**
  - Postorder guarantees both `left` and `right` gains are finalized before `node` evaluates its turning sum and returns its own upward gain.

---

## 6. Visual Dry Run
Input (Example 2): `root = [-10, 9, 20, null, null, 15, 7]` (Initial `best = root.val = -10`)

```text
Tree:
        -10
        /  \
       9    20
           /  \
          15   7

Bottom-Up Postorder Trace:
Step | Node | Clamped L | Clamped R | Turning Sum (val+L+R) | best | Returned Gain (val+max(L,R))
-----+------+-----------+-----------+-----------------------+------+-----------------------------
 1   | 9    | 0         | 0         | 9 + 0 + 0 = 9         | 9    | 9 + 0 = 9
 2   | 15   | 0         | 0         | 15 + 0 + 0 = 15       | 15   | 15 + 0 = 15
 3   | 7    | 0         | 0         | 7 + 0 + 0 = 7         | 15   | 7 + 0 = 7
 4   | 20   | 15        | 7         | 20 + 15 + 7 = 42      | 42   | 20 + max(15, 7) = 35  <-- Key split!
 5   | -10  | 9         | 35        | -10 + 9 + 35 = 34     | 42   | -10 + max(9, 35) = 25
```

Key decision at Step 4: Node `20` uses **both** children (`15 → 20 → 7 = 42`) to update `best`, but returns only its **single best branch** (`20 → 15 = 35`) upward to `-10`. If node `15` had value `-5`, clamping `max(0, -5) = 0` would drop it cleanly.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `best = root.val` (guarantees a valid non-empty path even if all values are negative).
2. **Define postorder helper `max_gain(node)`:**
   - Base case: if `node` is `None`, return `0`.
   - Recurse on children and clamp negative contributions: `left = max(0, max_gain(node.left))`, `right = max(0, max_gain(node.right))`.
3. **Update global answer:** Set `best = max(best, node.val + left + right)` to test the path turning at `node`.
4. **Return upward gain:** Return `node.val + max(left, right)` so the parent only extends a valid linear branch.
5. **Finalize:** Invoke `max_gain(root)` (discarding its return value) and return `best`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single negative node (`[-3]`): `best` starts at `-3`, `left = right = 0`, `best` stays `-3` → returns `-3`.
  - All-negative multi-node tree (`[-2, -1]`): `max_gain(-1)` updates `best` to `-1` and returns `-1`; at `-2`, clamping gives `left = max(0, -1) = 0`, turning sum `-2`, `best` remains `-1` (picks the single least-negative node).
  - Skewed tree of `3 × 10^4` nodes: reduces to Kadane's maximum subarray sum along a chain.
- **Implementation traps:**
  - **Clamping the return value of `max_gain` vs. clamping at the caller:** Either works if consistent, *provided* you still update `best` with `node.val + left + right` **before** clamping—otherwise an all-negative tree could clamp `best` to `0`! Clamping `left` and `right` at the caller keeps `best` guaranteed non-empty.
  - **Returning `max_gain(root)` instead of `best`:** `max_gain(root)` forces the path to include `root` and only extend down one side, missing Example 2's `15 → 20 → 7 = 42`.
  - **Forgetting `nonlocal best`:** Raises `UnboundLocalError` in Python when updating `best` inside the nested function.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `543. Diameter of Binary Tree` | `run 543` | Exact same structural pattern (update global `best` with `left + right`, return `1 + max(left, right)` upward), but unweighted and non-negative so no clamping is needed. |
| `110. Balanced Binary Tree` | `run 110` | Uses the same bottom-up postorder DFS framework, returning height upward while checking a local condition at each node. |
| `437. Path Sum III` | Not in repo | Also allows paths starting/ending anywhere, but restricts paths to go strictly **downward** (solved via top-down prefix-sum hashing instead of turning-node postorder). |
| `129. Sum Root to Leaf Numbers` | Not in repo | Contrasting top-down DFS where paths are locked to root-to-leaf, passing running values downward instead of gains upward. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does `max_gain(node)` update `best` using `node.val + left + right`, yet return only `node.val + max(left, right)`?
2. Why do we clamp `left` and `right` with `max(0, ...)` instead of clamping `best`, and what happens on `root = [-2, -1]`?
3. Why is the final answer `best` rather than the value returned by `max_gain(root)`?

</details>
