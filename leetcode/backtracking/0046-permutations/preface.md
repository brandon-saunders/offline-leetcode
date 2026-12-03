# Preface: 46. Permutations

> **Topic:** `backtracking` · **Difficulty:** Medium · **Core Pattern:** In-Place Swap Backtracking (Fixing One Slot at a Time)

---

## 1. Prerequisites & Core Concepts
### Backtracking for Permutations (In-Place Swapping)
- **What it is:** A depth-first search that builds every ordering of `n` distinct elements by fixing one index `start` at a time: swap each remaining candidate `nums[i]` (`i >= start`) into slot `start`, permute the suffix `nums[start + 1:]`, and swap back when unwinding.
- **How it works:** Instead of maintaining a separate `used` boolean array and scanning all `n` elements at every level, the array itself partitions into two contiguous zones:
  - `nums[0 : start]` = the **chosen prefix** (already locked in for this branch).
  - `nums[start : n]` = the **unused pool** (all `n - start` remaining candidates).
  Swapping `nums[start]` with `nums[i]` simultaneously moves `nums[i]` into the prefix and keeps the remaining `n - start - 1` candidates contiguous in `nums[start + 1:]` in `O(1)` time.
- **Key operations & costs:**
  - In-place tuple swap `nums[start], nums[i] = nums[i], nums[start]`: `O(1)` time, `O(1)` extra space.
  - Snapshot completed permutation `nums.copy()` at a leaf (`start == n`): `O(n)` time × `n!` leaves.
  - Total: `O(n · n!)` time (internal nodes `< e · n!`), `O(n)` auxiliary space for the recursion stack alone (excluding output).
- **Python toolkit:** This problem uses only Python built-ins (`list`, `list.copy`, and tuple unpacking swaps)—no standard-library imports are needed.
  - Python's parallel assignment `nums[start], nums[i] = nums[i], nums[start]` performs the swap cleanly in one expression without a temporary variable.
  - Always copy at leaves with `nums.copy()` (or `nums[:]`), because `nums` is mutated in place throughout the search.
  - *(Alternative variant in `solution.md`: a `used = [False] * len(nums)` boolean array + `path` list with `enumerate(nums)` achieves the same `O(n · n!)` time and `O(n)` auxiliary space if you prefer preserving input order without mutating `nums`.)*

---

## 2. Problem Reframing
- **In plain English:** Given a list of distinct integers, generate every possible rearrangement (ordering) that uses each integer exactly once.
- **Input → Output:** `nums: list[int]` of `1 <= len(nums) <= 6` distinct integers → `list[list[int]]` containing all `n!` permutations in any order.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return all arrangements … each input value appears exactly once" | Full permutation enumeration—every leaf has length `n` and order matters. |
| `1 <= len(nums) <= 6` | Tiny `n` is the classic factorial signal: `6! = 720`, so `O(n · n!)` backtracking is both necessary and instant. |
| "All input values are distinct" | Every swap of `nums[start]` with a different `i >= start` yields a unique branch—no sorting or duplicate-value guard is needed. |
| "You may return the permutations in any order" | In-place swapping is legal even though it does not emit permutations in lexicographical order (unlike a `used`-array scan over sorted input). |

**What this rules out:**
- **Subset / combination `start`-index pruning (`backtrack(i + 1)`):** Combinations forbid picking elements from earlier positions after moving forward; permutations *must* allow every unused element to appear in any remaining slot.
- **Duplicate-skipping guards (`Permutations II`):** Unnecessary here because all elements in `nums` are guaranteed distinct.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Build a new sliced array `remaining[:i] + remaining[i+1:]` and a new path `path + [remaining[i]]` at every recursive call, or check `if val in path:` inside the loop.
- **Counterexample / Bottleneck:**
  - Creating `remaining[:i] + remaining[i+1:]` and `path + [val]` allocates `O(n)` memory on *every internal edge* of the permutation tree—not just at leaves—and incurs extra GC overhead (`O(n^2)` stack-retained slices simultaneously across depth `n`).
  - Checking `if val in path:` scans `path` linearly in `O(n)` per candidate (`O(n^2)` per node) even before recursing.
  - In-place swapping eliminates all per-step allocations and membership checks: each branch does two `O(1)` swaps, and `O(n)` copying happens *only* at the `n!` leaves.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You don't need a separate `used` set to remember which elements are left—just keep the chosen elements on the left (`0..start-1`) and the unchosen elements on the right (`start..n-1`) inside `nums` itself, swapping each unchosen element into position `start` in turn.
- **State / Invariant:**
  - Upon entering `backtrack(start)`, `nums[0 : start]` is the fixed prefix chosen so far, and `nums[start : n]` contains the exact `n - start` elements not yet placed.
  - Upon returning from `backtrack(start)`, `nums` is restored to the **exact** element order it had upon entry (because every swap is reversed before moving to the next `i`).
- **Transition / Progression:** At slot `start`, try every `i` in `range(start, n)` (including `i == start`, which keeps the current element in place). Swap `nums[start]` with `nums[i]`, recurse on `start + 1`, then swap them back. Depth strictly increases by 1 per call until `start == n`.

---

## 6. Visual Dry Run
Input: `nums = [1, 2, 3]` (showing `[prefix | pool]` split at `start`).

```text
start=0: [ | 1, 2, 3 ]
 ├── i=0 swap(0,0) -> [ 1 | 2, 3 ]
 │    ├── i=1 swap(1,1) -> [ 1, 2 | 3 ]
 │    │    └── i=2 swap(2,2) -> [ 1, 2, 3 | ] (start=3) ──> RECORD [1, 2, 3]
 │    │    swap back(1,1) -> [ 1 | 2, 3 ]
 │    └── i=2 swap(1,2) -> [ 1, 3 | 2 ]
 │         └── i=2 swap(2,2) -> [ 1, 3, 2 | ] (start=3) ──> RECORD [1, 3, 2]
 │         swap back(1,2) -> [ 1 | 2, 3 ]
 │    swap back(0,0) -> [ | 1, 2, 3 ]
 │
 ├── i=1 swap(0,1) -> [ 2 | 1, 3 ]
 │    ├── i=1 swap(1,1) -> [ 2, 1 | 3 ] ──> RECORD [2, 1, 3]
 │    └── i=2 swap(1,2) -> [ 2, 3 | 1 ] ──> RECORD [2, 3, 1], swap back -> [ 2 | 1, 3 ]
 │    swap back(0,1) -> [ | 1, 2, 3 ]
 │
 └── i=2 swap(0,2) -> [ 3 | 2, 1 ]
      ├── i=1 swap(1,1) -> [ 3, 2 | 1 ] ──> RECORD [3, 2, 1]
      └── i=2 swap(1,2) -> [ 3, 1 | 2 ] ──> RECORD [3, 1, 2], swap back -> [ 3 | 2, 1 ]
      swap back(0,2) -> [ | 1, 2, 3 ]
```

Key decision: including `i == start` (the no-op swap) is essential—it represents keeping the element already sitting at `nums[start]`. Notice also why `[3, 2, 1]` appears before `[3, 1, 2]`: swapping `(0, 2)` reverses the suffix order, which is fine since output order does not matter.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Create an empty list `results` to store completed permutations.
2. **Main recursion (`backtrack(start)`):**
   - **Base case:** If `start == len(nums)` (or `start == len(nums) - 1`, since 1 remaining element has only 1 arrangement), append `nums.copy()` to `results` and return.
3. **Update / Transition:**
   - Loop `i` from `start` to `len(nums) - 1`:
     - Swap `nums[start]` and `nums[i]` to place `nums[i]` into the current slot.
     - Recurse with `backtrack(start + 1)`.
     - Swap `nums[start]` and `nums[i]` back to restore `nums` for the next sibling branch.
4. **Finalize:**
   - Start with `backtrack(0)` and return `results`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single element (`nums = [1]`): `i = 0` swaps `(0, 0)`, recurses to `start = 1 == len(nums)`, appends `[1]`, returns `[[1]]`.
  - Negative numbers (`-10 <= nums[i] <= 10`): Handled identically since only indices and swaps are used, never element values as array indices.
  - Maximum length (`n = 6`): Emits `6! = 720` lists of length 6.
- **Implementation traps:**
  - **Appending `nums` instead of `nums.copy()`:** Because every swap is undone on the way back up, `results` ends up containing `n!` copies of the original `nums`!
  - **Forgetting to swap back after recursing:** Corrupts the unchosen pool for sibling iterations, producing missing permutations and duplicates.
  - **Starting the loop at `start + 1` instead of `start`:** Skips the branch where `nums[start]` stays in its own slot, dropping most permutations.
  - **Assuming lexicographical output:** In-place swapping does *not* preserve sorted order in `nums[start + 1:]`. If lexicographical order is ever required (or duplicates exist, as in `47. Permutations II`), use a `used` array over a sorted list instead.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `47. Permutations II` | Not in repo | Direct follow-up where `nums` may contain duplicates; requires sorting + skipping duplicate siblings (e.g., via `used` array or per-level seen set). |
| `78. Subsets` | `run 78` | Explores subsets where order does *not* matter (`2^n` outputs) using a forward-only `start` cursor rather than permuting all slots (`n!` outputs). |
| `77. Combinations` | Not in repo | Chooses `k` unordered elements from `1..n` (`C(n, k)`), contrasting with choosing all `n` elements in every order (`n!`). |
| `526. Beautiful Arrangement` | Not in repo | Permutation backtracking with a divisibility constraint checked at each slot `start`, pruning invalid branches early instead of emitting all `n!`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In the in-place swap algorithm, what invariant separates `nums[0 : start]` from `nums[start : n]`, and why must the loop start at `i = start` rather than `start + 1`?
2. What exact bug occurs if you write `results.append(nums)` instead of `results.append(nums.copy())` at the base case?
3. Why does the in-place swap approach have `O(n · n!)` time complexity even though it also visits internal nodes of the recursion tree?

</details>
