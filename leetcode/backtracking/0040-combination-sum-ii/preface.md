# Preface: 40. Combination Sum II

> **Topic:** `backtracking` · **Difficulty:** Medium · **Core Pattern:** Sorted DFS Backtracking with Level-Based Duplicate Skipping

---

## 1. Prerequisites & Core Concepts
### Backtracking with Duplicate-Value Pruning
- **What it is:** Depth-first subset search over a sorted multiset where each array entry may be used at most once, combined with a same-level skip rule that prevents identical sibling branches from generating duplicate combinations.
- **How it works:** Sorting places equal values contiguously (e.g., `[1, 2, 2, 2, 5]`). Within any single recursion frame `backtrack(start, remaining)`, choosing the first copy of a value (`i == start`) explores all valid combinations that contain 1, 2, …, `k` copies of it via deeper calls (`i + 1`). Choosing a second copy *at the same depth* (`i > start` with `ordered[i] == ordered[i - 1]`) would only re-explore a strict subset of the first copy's tree—so we skip it in `O(1)`.
- **Key operations & costs:**
  - Initial sort `sorted(candidates)`: `O(n log n)` time, `O(n)` space.
  - Early break on `ordered[i] > remaining` and duplicate skip `i > start and ordered[i] == ordered[i - 1]`: `O(1)` per iteration.
  - Snapshot valid combination with `path.copy()`: `O(n)` worst-case per result.
  - Overall: `O(n · 2^n)` worst-case time, `O(n)` auxiliary space (excluding output).
- **Python toolkit:** This problem uses only Python built-ins (`sorted`, `list`, `list.copy`)—no standard-library imports are needed.
  - `sorted(candidates)` gives a sorted copy so adjacent duplicates can be compared via `ordered[i] == ordered[i - 1]` without mutating the input.
  - Use `path.copy()` when saving a hit (`remaining == 0`) so later `path.pop()` calls do not mutate already-recorded answers.

---

## 2. Problem Reframing
- **In plain English:** Given a list of positive integers that may contain duplicate values and a `target` sum, return every unique combination of entries that adds up to `target`. Each array index can be picked at most once, so a number can appear multiple times in a combination only up to its frequency in `candidates`.
- **Input → Output:** `candidates: list[int]` (`1 <= len(candidates) <= 100`, duplicates allowed) and `target: int` (`1 <= target <= 30`) → `list[list[int]]` of unique combinations summing to `target` (in any order).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Find all distinct combinations" | Must enumerate every valid list, pointing to DFS backtracking. |
| "Each input entry may be used at most once" | Advance the cursor to `i + 1` on recursion (never reuse index `i`). |
| "Equal values may appear … Do not return duplicate combinations" | Sort first, then skip duplicate **siblings** (`i > start and ordered[i] == ordered[i - 1]`) while still allowing duplicate **children** (`i == start`). |
| `len(candidates) <= 100`, `target <= 30`, `candidates[i] >= 1` | `n = 100` would crush naive `2^100` subset search without pruning; sorting + `val > remaining` early break + duplicate-sibling skipping collapse identical subtrees dramatically. |

**What this rules out:**
- **Post-hoc deduplication with a `set` of tuples:** On an input like `[1] * 100` with `target = 30`, generating all subsets and deduplicating afterward explores `C(100, 30)` identical combinations and times out immediately—you *must* prune duplicate siblings during recursion.
- **Unbounded reuse (`backtrack(i, ...)`):** Would allow using a single copy of a number multiple times, violating the at-most-once rule.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) skip every duplicate globally (`if i > 0 and ordered[i] == ordered[i - 1]: continue`), or (b) run standard include/exclude backtracking and deduplicate results in a hash set at the end.
- **Counterexample / Bottleneck:**
  - **Trap (a) gives the WRONG answer:** On `candidates = [2, 5, 2, 1, 2], target = 5` (sorted `[1, 2, 2, 2, 5]`), checking `i > 0` instead of `i > start` blocks `ordered[2] = 2` even *inside* the child call after picking `ordered[1] = 2`, falsely dropping the valid answer `[1, 2, 2]`.
  - **Trap (b) blows up in time:** On `candidates = [1] * 50, target = 25`, there is only **1** unique answer (`[1] * 25`), yet naive include/exclude without level-skipping visits millions of identical branches (over `10^14` subsets) before deduplicating them in a set.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Distinguish **vertical** reuse (going deeper down the tree: picking another copy of the same value at a *later* index) from **horizontal** duplication (picking the same value again at the *same* decision level). The condition `i > start and ordered[i] == ordered[i - 1]` forbids only horizontal duplicates while preserving vertical copies!
- **State / Invariant:**
  - `ordered` is sorted ascending, so equal values form contiguous runs and values strictly grow once a run ends.
  - At call `backtrack(start, remaining)`, `path` contains elements chosen from indices `< start` whose sum is `target - remaining`.
  - Every distinct value present in `ordered[start:]` is branched on **at most once** as the next element appended to `path`.
- **Transition / Progression:** Iterate `i` from `start` to `len(ordered) - 1`. If `ordered[i] > remaining`, `break` immediately (pruning all larger values). If `i > start and ordered[i] == ordered[i - 1]`, `continue` (already explored this value at this level). Otherwise append `ordered[i]`, recurse with `(i + 1, remaining - ordered[i])`, and pop on return.

---

## 6. Visual Dry Run
Input: `candidates = [2, 5, 2, 1, 2], target = 5` → sorted `ordered = [1, 2, 2, 2, 5]`.

```text
backtrack(start=0, rem=5), path=[]
 ├── i=0 (val=1): path=[1], call (start=1, rem=4)
 │    ├── i=1 (val=2): path=[1,2], call (start=2, rem=2)
 │    │    ├── i=2 (val=2): i == start (ALLOWED! vertical copy)
 │    │    │    path=[1,2,2], call (start=3, rem=0) ──> RECORD [1,2,2]
 │    │    ├── i=3 (val=2): i > start (3>2) & ordered[3]==ordered[2] ──> SKIP!
 │    │    └── i=4 (val=5 > rem=2) ──> BREAK
 │    ├── i=2 (val=2): i > start (2>1) & ordered[2]==ordered[1] ──> SKIP!
 │    ├── i=3 (val=2): i > start (3>1) & ordered[3]==ordered[2] ──> SKIP!
 │    └── i=4 (val=5 > rem=4) ──> BREAK
 ├── i=1 (val=2): path=[2], call (start=2, rem=3)
 │    ├── i=2 (val=2): path=[2,2], call (start=3, rem=1)
 │    │    └── i=3 (val=2 > rem=1) ──> BREAK
 │    ├── i=3 (val=2): i > start (3>2) & ordered[3]==ordered[2] ──> SKIP!
 │    └── i=4 (val=5 > rem=3) ──> BREAK
 ├── i=2 (val=2): i > start (2>0) & ordered[2]==ordered[1] ──> SKIP!
 ├── i=3 (val=2): i > start (3>0) & ordered[3]==ordered[2] ──> SKIP!
 └── i=4 (val=5): path=[5], call (start=5, rem=0) ──> RECORD [5]
```

Key decision: notice `i = 2 (val = 2)` in two contexts—under `start = 2` (`path = [1, 2]`), `i == start` so the second `2` **is** allowed to form `[1, 2, 2]`; under `start = 1` (`path = [1]`), `i > start` so the second `2` is **skipped** to avoid generating `[1, 2, 2]` a second time. Output: `[[1, 2, 2], [5]]`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Sort `candidates` in ascending order into `ordered`.
   - Create `results` (list of valid combinations) and `path` (current partial combination).
2. **Main recursion (`backtrack(start, remaining)`):**
   - **Base case:** If `remaining == 0`, append `path.copy()` to `results` and return.
3. **Update / Transition:**
   - Loop `i` from `start` to `len(ordered) - 1`:
     - Let `val = ordered[i]`.
     - **Overshoot prune:** If `val > remaining`, `break` out of the loop.
     - **Sibling dedup:** If `i > start` and `val == ordered[i - 1]`, `continue` to the next index.
     - Append `val` to `path`.
     - Recurse with `(i + 1, remaining - val)` so index `i` cannot be reused.
     - Pop the last element from `path`.
4. **Finalize:**
   - Call `backtrack(0, target)` and return `results`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - All identical elements (e.g., `[1, 1, 1, ..., 1]` of length 100, `target = 30`): Must skip duplicate siblings in-flight so it returns `[[1]*30]` in `O(n)` instead of timing out.
  - No valid combination (e.g., `sum(candidates) < target` or all elements `> target`): Returns `[]`.
  - Single element equal to `target` (e.g., `[5], target = 5`): `i = 0` equals `start = 0`, recurses to `(1, 0)`, records `[5]`.
- **Implementation traps:**
  - **Writing `i > 0` instead of `i > start`:** Wrongly forbids valid combinations that legitimately use multiple copies of a duplicated value (like `[1, 1, 6]` in Example 1 or `[1, 2, 2]` in Example 2).
  - **Passing `i` instead of `i + 1`:** Allows reusing the same array entry more times than it exists in `candidates`.
  - **Forgetting to sort `candidates`:** Breaks *both* `ordered[i] == ordered[i - 1]` (non-adjacent duplicates slip through) and `val > remaining` early `break`.
  - **Appending `path` instead of `path.copy()`:** Produces a list of empty lists once backtracking unwinds.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `39. Combination Sum` | `run 39` | Same sorted backtracking frame, except inputs are distinct and reuse is unlimited (recurse on `i` instead of `i + 1`, no sibling skip needed). |
| `90. Subsets II` | `run 90` | Uses the exact same sort + `i > start and nums[i] == nums[i - 1]` level-deduplication rule, recording every node rather than only `remaining == 0`. |
| `47. Permutations II` | Not in repo | Applies the same sort-and-skip-duplicate-siblings idea to permutations, using a `used` array (`not used[i - 1]`) instead of a `start` pointer. |
| `216. Combination Sum III` | Not in repo | Single-use combination sum over distinct digits `1..9`, swapping duplicate-skipping for a fixed combination size `k`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must the duplicate-skipping condition check `i > start` rather than `i > 0`? Give a minimal example where `i > 0` returns the wrong answer.
2. Why does sorting solve *two* separate needs in this problem (both correctness/deduplication and performance)?
3. What happens on `[1] * 100, target = 30` if you use a `set` of tuples to deduplicate *after* recursion instead of skipping duplicate siblings *during* recursion?

</details>
