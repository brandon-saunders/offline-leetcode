# Preface: 39. Combination Sum

> **Topic:** `backtracking` · **Difficulty:** Medium · **Core Pattern:** Sorted DFS Backtracking with Unlimited Reuse & Early Pruning

---

## 1. Prerequisites & Core Concepts
### Backtracking for Unbounded Combinations
- **What it is:** Depth-first exploration of combinations where each distinct candidate may be chosen any number of times, using a monotonic `start` index to guarantee every combination is generated in a single canonical order.
- **How it works:** Rather than searching all permutations and deduplicating afterward, restrict each recursive call to only consider indices `i >= start`. Because candidates are distinct and explored in nondecreasing index order, `[2, 2, 3]` is generated once while `[2, 3, 2]` and `[3, 2, 2]` are never even visited. Passing `i` (instead of `i + 1`) to the next call enables unlimited reuse of `candidates[i]`.
- **Key operations & costs:**
  - Initial sort `sorted(candidates)`: `O(n log n)` time, `O(n)` space.
  - Append/pop on mutable `path`: `O(1)` amortized per step.
  - Snapshot valid combination with `path.copy()`: `O(T / m)` time per valid output (where `T = target`, `m = min(candidates)`).
  - Overall: `O(n^(T/m + 1))` worst-case time, `O(T/m + n)` auxiliary space (excluding output).
- **Python toolkit:** This problem uses only Python built-ins (`sorted`, `list`, `list.copy`)—no standard-library imports are needed.
  - Use `sorted(candidates)` to obtain an ascending copy without mutating the caller's input list.
  - Always snapshot `path.copy()` (or `list(path)`) when recording a solution; appending `path` directly stores a reference that later `path.pop()` calls will empty out.

---

## 2. Problem Reframing
- **In plain English:** Given an array of distinct positive integers (`candidates`) and a positive `target`, find every multiset of candidates that sums to `target`. You may reuse any candidate infinitely many times, and two combinations are the same if they use the same counts of each number.
- **Input → Output:** `candidates: list[int]` (distinct integers `>= 2`) and `target: int` (`>= 1`) → `list[list[int]]` of all unique combinations summing to `target` (or `[]` if none exist).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return every distinct combination" | Must enumerate actual lists (not just count ways), so backtracking is needed rather than a scalar DP count. |
| "A value may be selected as many times as needed" | Unbounded choice: pass the **same** index `i` (not `i + 1`) into the recursive call. |
| "Order within a combination does not distinguish it" | Maintain a nondecreasing `start` index so earlier candidates are never revisited after moving past them. |
| `1 <= len(candidates) <= 30`, `2 <= candidates[i] <= 40`, `target <= 40`, `< 150` outputs | Small target and guaranteed tiny output count; sorting + `val > remaining` pruning keeps the search tree tiny and guarantees finite depth `<= target // 2 <= 20`. |

**What this rules out:**
- **DP counting (`Coin Change II` / `Combination Sum IV`):** DP gives the *number* of combinations in `O(n · T)`, whereas here we must construct every concrete list.
- **Duplicate-sibling skipping (`if i > start and vals[i] == vals[i-1]`):** Unnecessary here because the prompt guarantees all values in `candidates` are distinct.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Start the loop from `0` at every recursive call (trying every candidate at every depth), then sort each found combination and insert it into a `set` of tuples to remove duplicates.
- **Counterexample / Bottleneck:**
  - On `candidates = [2, 3, 6, 7], target = 7`, looping from `0` generates `[2, 2, 3]`, `[2, 3, 2]`, and `[3, 2, 2]` separately—exploring permutations instead of combinations.
  - For larger targets like `target = 40` with `[2, 3, 5, 7, ...]`, permutation search explores exponentially more redundant orderings (`k!` duplicates per length-`k` combination) instead of pruning them upfront with a `start` index and sorted early break.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Sorting `candidates` buys you two wins at once: (1) constraining choices to `i >= start` produces each multiset in nondecreasing order—uniquely, with zero post-hoc deduplication; (2) the first `values[i] > remaining` means *every* remaining candidate in the loop is also too big, so you can `break` immediately instead of continuing or recursing into negative sums.
- **State / Invariant:**
  - `path` holds the chosen numbers in nondecreasing order, and `sum(path) + remaining == target`.
  - `start` is the lowest index in `values` still eligible to be picked; no element at index `< start` will ever be added in this subtree.
  - Because every candidate is `>= 2`, `remaining` strictly decreases by at least 2 on every recursive call, guaranteeing termination.
- **Transition / Progression:** At `(start, remaining)`, loop `i` from `start` to `len(values) - 1`. Break if `values[i] > remaining`. Otherwise choose `values[i]`, recurse on `(i, remaining - values[i])` so `values[i]` can be chosen again while indices `< i` stay locked out, and pop `values[i]` on return.

---

## 6. Visual Dry Run
Input: `candidates = [2, 3, 6, 7], target = 7` (already sorted: `values = [2, 3, 6, 7]`).

```text
backtrack(start=0, rem=7), path=[]
 ├── i=0 (val=2): path=[2], call (start=0, rem=5)
 │    ├── i=0 (val=2): path=[2,2], call (start=0, rem=3)
 │    │    ├── i=0 (val=2): path=[2,2,2], call (start=0, rem=1)
 │    │    │    └── i=0 (val=2 > rem=1) ──> BREAK (prunes 2,3,6,7)
 │    │    ├── i=1 (val=3): path=[2,2,3], call (start=1, rem=0) ──> RECORD [2,2,3]
 │    │    └── i=2 (val=6 > rem=3) ──> BREAK (prunes 6,7)
 │    ├── i=1 (val=3): path=[2,3], call (start=1, rem=2)
 │    │    └── i=1 (val=3 > rem=2) ──> BREAK (prunes 3,6,7)
 │    └── i=2 (val=6 > rem=5) ──> BREAK (prunes 6,7)
 ├── i=1 (val=3): path=[3], call (start=1, rem=4)
 │    ├── i=1 (val=3): path=[3,3], call (start=1, rem=1)
 │    │    └── i=1 (val=3 > rem=1) ──> BREAK
 │    └── i=2 (val=6 > rem=4) ──> BREAK
 ├── i=2 (val=6): path=[6], call (start=2, rem=1)
 │    └── i=2 (val=6 > rem=1) ──> BREAK
 └── i=3 (val=7): path=[7], call (start=3, rem=0) ──> RECORD [7]
```

Key decision: after picking `3` at `i=1`, the recursive call passes `start=1`, so `2` is never reconsidered—preventing `[3, 2, 2]` while `[2, 2, 3]` was already found. Every `val > rem` triggers an immediate `break` thanks to sorting.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Sort `candidates` into `values` in ascending order.
   - Create `results` (list of completed combinations) and `path` (current partial combination).
2. **Main recursion (`backtrack(start, remaining)`):**
   - **Base case:** If `remaining == 0`, append `path.copy()` to `results` and return.
3. **Update / Transition:**
   - Loop `i` from `start` to `len(values) - 1`:
     - Let `val = values[i]`.
     - **Early prune:** If `val > remaining`, `break` out of the loop (all subsequent candidates are even larger).
     - Append `val` to `path`.
     - Recurse with `(i, remaining - val)`—passing `i` allows reusing `val`.
     - Pop the last element from `path` to restore state.
4. **Finalize:**
   - Call `backtrack(0, target)` and return `results`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `target < min(candidates)` (e.g., `candidates = [2], target = 1`): The very first iteration triggers `val > remaining` and breaks, cleanly returning `[]`.
  - Single candidate dividing `target` (e.g., `candidates = [2], target = 40`): Reaches maximum recursion depth `40 / 2 = 20`, well within Python's stack limit.
  - Candidate equal to `target` (e.g., `7` in Example 1): Handled seamlessly when `val == remaining` transitions to `remaining == 0`.
- **Implementation traps:**
  - **Passing `i + 1` instead of `i`:** Disallows reusing the same candidate, turning the problem into single-use subset sum and missing combinations like `[2, 2, 3]`.
  - **Using `continue` instead of `break` without sorting (or forgetting to sort before `break`):** Calling `break` on an *unsorted* array skips smaller valid candidates that appear later in `candidates` (e.g., `[7, 2]` with `remaining = 4`).
  - **Appending `path` instead of `path.copy()`:** Every entry in `results` aliases the same mutable list, which becomes `[]` once backtracking finishes!

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `40. Combination Sum II` | `run 40` | Direct sibling: each element can be used at most once (`i + 1`), and `candidates` may contain duplicates requiring a sibling-skip guard. |
| `216. Combination Sum III` | Not in repo | Same sorted backtracking template, restricted to digits `1..9` used at most once with an extra fixed-length constraint (`len(path) == k`). |
| `518. Coin Change II` | `run 518` | Same mathematical problem (unbounded combinations summing to `target`), but asks only for the *count*, making `O(n · T)` DP optimal instead of backtracking. |
| `377. Combination Sum IV` | Not in repo | Counts *ordered* sequences (permutations with reuse) summing to `target` using 1D DP—contrasts directly with why `start` is needed here to avoid orderings. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In `backtrack(start, remaining)`, what two things break if you (a) pass `start = 0` to recursive calls, or (b) pass `i + 1` instead of `i`?
2. Why is it safe to `break` (not just `continue`) when `values[i] > remaining`, and what preprocessing step makes that valid?
3. Why must you append `path.copy()` instead of `path` when `remaining == 0`?

</details>
