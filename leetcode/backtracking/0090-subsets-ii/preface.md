# Preface: 90. Subsets II

> **Topic:** `backtracking` · **Difficulty:** Medium · **Core Pattern:** Sort + Backtracking with Sibling Duplicate Skipping

---

## 1. Prerequisites & Core Concepts
### Backtracking over Combinations with Duplicate Elements
- **What it is:** A depth-first tree search that builds candidate subsets incrementally in a mutable `path` list, recording a snapshot at every node and undoing each choice on return.
- **How it works:** When the input contains repeated values, sorting first groups identical numbers into contiguous runs. Within any single recursion level (fixed `start` index), picking the first occurrence of a duplicate explores all valid subsets that use that value once or more; skipping subsequent identical values at the *same* level avoids generating the exact same subset from different index combinations while still allowing duplicates at *deeper* levels (`i + 1`).
- **Key operations & costs:**

| Operation | Complexity | Purpose |
| --- | --- | --- |
| `sorted(nums)` | O(n log n) | Group equal values adjacently without mutating caller input |
| `path.append(x)` / `path.pop()` | O(1) amortized | Advance into and undo a branch in-place |
| `path.copy()` | O(n) worst case | Snapshot the current subset into the result list |
| Full search tree | O(n · 2ⁿ) time, O(n) aux space | At most 2ⁿ unique subsets, recursion depth ≤ n |

- **Python toolkit:** No standard-library imports are needed—pure Python built-ins cover every operation:
  - `sorted(nums)` returns a new sorted list so the caller's input list is not mutated in place.
  - `path.copy()` (or `list(path)`) creates an independent shallow snapshot; appending `path` directly would store aliased references that all end up empty after backtracking finishes.
  - `range(start, len(values))` with `i > start` cleanly distinguishes a *sibling* duplicate (same depth) from a *child* duplicate (`i == start` at a deeper call).

---

## 2. Problem Reframing
- **In plain English:** Given a multiset of integers (duplicates allowed), produce the complete collection of unique subsets (its sub-multisets). Each subset may include a value at most as many times as it appears in `nums`, and no two subsets in the output may contain the same multiset of values.
- **Input → Output:** `nums: list[int]` (possibly unsorted, with duplicates and negatives) → `list[list[int]]` containing every distinct subset (including `[]` and the full multiset) in any order.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return every distinct subset" | Exhaustive enumeration problem—output size itself can be exponential, so backtracking (DFS over choices) is required. |
| `1 <= len(nums) <= 10` | Very small `n`: 2¹⁰ = 1,024 subsets max, confirming O(n · 2ⁿ) backtracking easily passes. |
| "Equal values may occur multiple times" + "Do not return the same subset more than once" | Classic duplicate-handling signal: sort first, then skip equal neighbors *at the same recursion depth* (`i > start`). |
| "The order of the returned subsets does not matter" | Sorting the input to canonicalize element order is safe and changes nothing about validity. |

**What this rules out:**
- **DP / Counting:** We must materialize every actual subset, not just count how many exist.
- **Unpruned bitmask + hash set (as the optimal approach):** Generating all 2ⁿ masks, sorting each subset into a tuple, and deduplicating in a `set` wastes O(n log n · 2ⁿ) time and O(n · 2ⁿ) extra hash-set space when sorting once upfront eliminates duplicates inline.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) run standard Subsets backtracking without skipping duplicates, or (b) add a naive guard `if i > 0 and values[i] == values[i - 1]: continue` after sorting.
- **Counterexample / Bottleneck:** Take `nums = [1, 2, 2]`:
  - Without duplicate skipping, choosing `(idx 0, idx 1)` and `(idx 0, idx 2)` both produce `[1, 2]`, and choosing `(idx 1)` and `(idx 2)` both produce `[2]`—returning duplicates.
  - With the overly strict guard `i > 0 and values[i] == values[i - 1]`, index `2` is skipped even when `start == 2` (a deeper call), so the second `2` can *never* be chosen—missing valid subsets `[1, 2, 2]` and `[2, 2]`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Think of each recursion frame `visit(start)` as deciding *which element to pick next* for the current prefix `path`. If `values` is sorted, choosing the first `2` at `start` already explores every valid continuation with one `2`, two `2`s, etc. Starting a *sibling* branch with a second `2` at the exact same `path` can only rediscover a strict subset of what the first `2` already explored.
- **State / Invariant:**
  - `values` is sorted non-decreasingly, so equal numbers sit side by side.
  - `path` holds the strictly-increasing-index elements chosen so far, representing one unique subset not yet recorded.
  - `start` is the lowest index eligible to extend `path`; every index `< start` has already been decided.
- **Transition / Progression:**
  - Record `path.copy()` immediately upon entering `visit(start)` (every node in the tree is a valid subset, not just leaves).
  - Iterate `i` from `start` to `len(values) - 1`. If `i > start` and `values[i] == values[i - 1]`, skip `i` because an identical value was already branched on as a sibling at this depth.
  - Otherwise push `values[i]`, recurse with `visit(i + 1)` (where `i + 1` becomes the new `start`, so a duplicate at `i + 1` satisfies `index == new_start` and *is* allowed), then pop `values[i]`.

---

## 6. Visual Dry Run
Input: `nums = [1, 2, 2]` (already sorted as `values = [1, 2, 2]`).

```text
visit(start=0), path=[]  --> record []
├── i=0 (val=1): push 1 -> visit(start=1), path=[1]  --> record [1]
│   ├── i=1 (val=2): push 2 -> visit(start=2), path=[1, 2]  --> record [1, 2]
│   │   └── i=2 (val=2): i == start (2 == 2), ALLOWED!
│   │       push 2 -> visit(start=3), path=[1, 2, 2]  --> record [1, 2, 2]
│   │       pop 2
│   │   pop 2
│   └── i=2 (val=2): i > start (2 > 1) and values[2] == values[1] --> SKIP! (avoids duplicate [1, 2])
│   pop 1
├── i=1 (val=2): push 2 -> visit(start=2), path=[2]  --> record [2]
│   └── i=2 (val=2): i == start (2 == 2), ALLOWED!
│       push 2 -> visit(start=3), path=[2, 2]  --> record [2, 2]
│       pop 2
│   pop 2
└── i=2 (val=2): i > start (2 > 0) and values[2] == values[1] --> SKIP! (avoids duplicate [2])

Result: [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
```

Key decision: Notice how index `2` (`val=2`) is **allowed** inside `visit(2)` (producing `[1, 2, 2]` and `[2, 2]`) because `i == start`, yet **skipped** inside `visit(1)` and `visit(0)` because `i > start`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create `values = sorted(nums)`, an empty `answer` list for collected subsets, and an empty `path` list for the active branch.
2. **Main loop / recursion:** Define `visit(start)` that first appends `path.copy()` to `answer`, then loops `i` from `start` through `len(values) - 1`.
3. **Update / Transition:** Inside the loop, if `i > start` and `values[i] == values[i - 1]`, `continue` to skip the duplicate sibling. Otherwise append `values[i]` to `path`, recurse with `visit(i + 1)`, and pop `values[i]` afterward.
4. **Finalize:** Kick off `visit(0)` and return `answer`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single element (`nums = [0]`): returns `[[], [0]]`.
  - All elements identical (e.g., `nums = [2, 2, 2]`): only one branch per length survives, yielding `[[], [2], [2, 2], [2, 2, 2]]` (length `n + 1`, not 2ⁿ).
  - Negative values (`-10 <= nums[i] <= 10`): sorting handles negatives identically to positives; never assume values are non-negative.
- **Implementation traps:**
  - **Forgetting to sort first:** Adjacent equality `values[i] == values[i - 1]` only catches all duplicates when equal values are contiguous (e.g., `[2, 1, 2]` unsorted will still emit duplicate `[2]`).
  - **Using `i > 0` instead of `i > start`:** Accidentally blocks using a duplicate value at deeper recursion levels.
  - **Appending `path` instead of `path.copy()`:** Every recorded entry points to the same mutable list and becomes `[]` once recursion unwinds.
  - **Recursing with `start + 1` instead of `i + 1`:** Reuses elements earlier than `i` and produces both duplicates and illegal multiplicities.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `78. Subsets` | `run 78` | Identical subset-generation tree, but all input numbers are distinct so no sorting or sibling skip is needed. |
| `40. Combination Sum II` | `run 40` | Uses the exact same sort + `i > start` duplicate-sibling skip, adding a target-sum constraint and early pruning when `val > remaining`. |
| `47. Permutations II` | Not in repo | Same sort-and-skip-duplicate-siblings idea, but for full-length orderings using a `used` boolean array instead of a `start` index. |
| `77. Combinations` | Not in repo | Same `start`-indexed combination tree, except subsets are recorded only at fixed depth `k` rather than at every node. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must the duplicate-skip condition check `i > start` rather than `i > 0`?
2. Why do we record `path.copy()` at the start of every `visit(start)` call instead of only when `start == len(values)`?
3. What happens on `nums = [4, 4, 4, 1, 4]` if you forget to sort `nums` before backtracking?

</details>
