# Preface: 78. Subsets

> **Topic:** `backtracking` · **Difficulty:** Medium · **Core Pattern:** Binary Include/Exclude Backtracking (Power Set DFS)

---

## 1. Prerequisites & Core Concepts
### Binary Decision-Tree Backtracking (Power Set Enumeration)
- **What it is:** A depth-first traversal over a binary tree of height `n`, where level `index` makes a single yes/no decision for `nums[index]`: either **exclude** it or **include** it in the current subset `path`.
- **How it works:** Because each of the `n` distinct elements is independently either absent or present in a subset, every root-to-leaf path corresponds 1-to-1 with one of the `2ⁿ` subsets in the power set. Mutating one shared `path` list (append on entry, pop on exit) keeps auxiliary space at O(n) while exploring all `2ⁿ` leaves.
- **Key operations & costs:**
  - Branch exclude: O(1) (just advance `index + 1`)
  - Branch include (`path.append(x)` then `path.pop()`): O(1) amortized
  - Snapshot leaf (`path.copy()`): O(n) worst-case per leaf (average O(n / 2))
- **Python toolkit:**
  - Uses only Python built-ins (`list`, `.append()`, `.pop()`, `.copy()`) — no standard-library imports are needed.
  - `path.copy()` creates a shallow copy of the current subset at each leaf (`index == len(nums)`). Because elements are immutable integers, a shallow copy completely isolates each recorded subset from future `.append()` / `.pop()` calls.
  - Note: An equivalent iterative "cascading" idiom (`answers += [subset + [num] for subset in answers]`) also achieves O(n · 2ⁿ) time by doubling the list of subsets one element at a time, while backtracking establishes the reusable template needed for constrained subset problems (like `Subsets II` and `Combination Sum`).

---

## 2. Problem Reframing
- **In plain English:** Given a list of unique integers, produce every possible subset — from the empty set `[]` up to the full list `nums` — without repeating any subset. Subsets with the same elements in different orders count as the same subset.
- **Input → Output:** `nums: list[int]` of `1` to `10` distinct integers → `list[list[int]]` containing all `2ⁿ` unique subsets in any order. Since `len(nums) >= 1`, the output always has at least `2` subsets (`[]` and `[nums[0]]`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return the power set ... every possible subset" | Output itself has size `2ⁿ` (with total element count `n · 2ⁿ⁻¹`), so O(n · 2ⁿ) enumeration is asymptotically optimal. |
| `1 <= len(nums) <= 10` | Tiny `n` confirms exponential `2ⁿ` search (`2¹⁰ = 1,024` subsets) is intended. |
| "All input values are distinct" | Every include/exclude bit-vector produces a unique subset — no sorting or duplicate-skip logic is required. |
| "Order within a subset does not distinguish it" | Process elements strictly left-to-right by `index` so every subset appears in its single canonical index order. |

**What this rules out:**
- **Permutation-style iteration over all unused indices:** Choosing elements in arbitrary index order generates each `k`-element subset `k!` times and requires deduplication.
- **Dynamic programming / greedy:** We must construct all `2ⁿ` subsets explicitly rather than optimizing or counting a single property.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Two common mistakes arise when coding subset recursion for the first time:
  1. **Recording `path` without copying** (`answers.append(path)`): looks right during recursion, but since `path` is mutated in place and popped back to `[]` by the end, every entry in `answers` points to the same empty list!
  2. **Passing a newly concatenated list on every recursive call** (`backtrack(index + 1, path + [nums[index]])`): avoids `.pop()`, so it feels simpler, but copies the prefix at *every* internal include edge instead of only at the `2ⁿ` leaves, inflating call-stack memory from O(n) to O(n²).
- **Counterexample / Bottleneck:**
  - On `nums = [1, 2]`, forgetting `.copy()` returns `[[], [], [], []]` instead of `[[], [2], [1], [1, 2]]` because all four slots alias the same `path` object, which finishes empty after the final `path.pop()`.
  - Using mutable `path` + `.pop()` + `path.copy()` at the base case fixes both issues cleanly in O(n) auxiliary space.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A subset of `nums` is completely defined by `n` independent binary choices — for each position `index` from `0` to `n - 1`, either leave `nums[index]` out or put `nums[index]` in. Because every index is decided exactly once in left-to-right order, no subset can be skipped or duplicated.
- **State / Invariant:**
  - `index`: the next element of `nums` to decide on; decisions for `nums[0 .. index - 1]` are already fixed.
  - `path`: the exact subset of elements chosen from `nums[0 .. index - 1]`, in their original relative order.
  - **Clean-return invariant:** When `backtrack(index)` returns, `path` has the *exact same* contents it had when `backtrack(index)` was called.
- **Transition / Progression:**
  - **Base case (`index == len(nums)`):** All `n` elements have been decided — append `path.copy()` to `answers` and return.
  - **Branch 1 (Exclude):** Call `backtrack(index + 1)` with `path` unchanged.
  - **Branch 2 (Include):** Append `nums[index]` to `path`, call `backtrack(index + 1)`, then `path.pop()` to uphold the clean-return invariant.

---

## 6. Visual Dry Run
Input: `nums = [1, 2, 3]` (`n = 3`, `2³ = 8` leaves).

```text
backtrack(0), path=[]
├── exclude 1 -> backtrack(1), path=[]
│   ├── exclude 2 -> backtrack(2), path=[]
│   │   ├── exclude 3 -> backtrack(3), path=[]         --> RECORD []
│   │   └── include 3 -> backtrack(3), path=[3]        --> RECORD [3]      (then pop 3)
│   └── include 2 -> backtrack(2), path=[2]
│       ├── exclude 3 -> backtrack(3), path=[2]        --> RECORD [2]
│       └── include 3 -> backtrack(3), path=[2, 3]     --> RECORD [2, 3]   (then pop 3)
│       (pop 2)
└── include 1 -> backtrack(1), path=[1]
    ├── exclude 2 -> backtrack(2), path=[1]
    │   ├── exclude 3 -> backtrack(3), path=[1]        --> RECORD [1]
    │   └── include 3 -> backtrack(3), path=[1, 3]     --> RECORD [1, 3]   (then pop 3)
    └── include 2 -> backtrack(2), path=[1, 2]
        ├── exclude 3 -> backtrack(3), path=[1, 2]     --> RECORD [1, 2]
        └── include 3 -> backtrack(3), path=[1, 2, 3]  --> RECORD [1, 2, 3](then pop 3)
        (pop 2)
    (pop 1)
```

**Key decision highlighted:** Every internal node splits strictly into two disjoint halves — subsets without `nums[index]` and subsets with `nums[index]` — so all `8` leaves are guaranteed unique, and `path` returns to `[]` after the final `pop 1`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Create an empty `answers` list for completed subsets and an empty mutable `path` list for the active subset.
2. **Base case (`index == len(nums)`):**
   - Append `path.copy()` to `answers` and return.
3. **Explore both branches at `index`:**
   - **Exclude branch:** Recurse directly on `index + 1` without modifying `path`.
   - **Include branch:** Append `nums[index]` to `path`, recurse on `index + 1`, and immediately pop from `path` afterward.
4. **Finalize:**
   - Start the search with `backtrack(0)` and return `answers`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single element (`nums = [0]`): produces `[[], [0]]` (2 subsets).
  - Negative numbers (`-10 <= nums[i] <= 10`): values are never used as indices or bit positions, so negatives behave identically to positives.
  - Maximum size (`n = 10`): produces `1,024` subsets; recursion depth is only `10`, far below Python's recursion limit.
- **Implementation traps:**
  - **Missing `.copy()`:** `answers.append(path)` aliases the mutable list and yields `2ⁿ` empty lists.
  - **Missing `.pop()` after the include branch:** Leaves `nums[index]` stuck in `path` for sibling branches higher up the tree, corrupting all subsequent subsets.
  - **Confusing include/exclude DFS with `for`-loop DFS:** In include/exclude DFS, you record `path` *only* at the leaf `index == len(nums)`. If you instead record `path` at every node in include/exclude DFS, you will duplicate subsets! (Recording at every node only applies to the alternative `for i in range(start, n)` loop formulation.)

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `90. Subsets II` | `run 90` | Direct sequel where `nums` may contain duplicates; requires sorting and skipping repeated elements on the exclude/sibling branch. |
| `77. Combinations` | Not in repo | Restricts subsets to an exact size `k`, adding upper-bound feasibility pruning to avoid exploring all `2ⁿ` states. |
| `39. Combination Sum` | `run 39` | Same subset-style include/exclude choice, except elements may be reused and branches prune once the running sum exceeds `target`. |
| `416. Partition Equal Subset Sum` | `run 416` | Asks a yes/no question about subset sums with `n <= 200`, where `2ⁿ` backtracking explodes and overlapping subproblems call for 1D DP. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is the time complexity O(n · 2ⁿ) instead of O(2ⁿ)?
2. In include/exclude backtracking, why must `path.copy()` be recorded *only* when `index == len(nums)` rather than at every recursive call?
3. What bug occurs if you write `answers.append(path)` instead of `answers.append(path.copy())`, and what does the function actually return on `nums = [1, 2]`?

</details>
