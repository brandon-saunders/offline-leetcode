# Preface: 128. Longest Consecutive Sequence

> **Topic:** `arrays-and-hashing` · **Difficulty:** Medium · **Core Pattern:** Hash Set with Sequence-Start Detection

---

## 1. Prerequisites & Core Concepts
### Hash Set & Amortized Counting
- **What it is:** A hash set stores the distinct elements of `nums` with `O(1)` average membership testing, turning "does `x + 1` exist anywhere in the array?" from an `O(n)` scan into an `O(1)` lookup.
- **How it works:** Rather than expanding forward from *every* number (which re-walks the same chains repeatedly), we check `start - 1 in values` first. Only the leftmost element of each maximal consecutive run triggers a forward `while` walk, guaranteeing each unique number is visited at most twice in total.
- **Key operations & costs:**
  - Build set from `nums` (`set(nums)`): `O(n)` average time, `O(n)` space
  - Membership test (`x in values`): `O(1)` average
  - Total work across all forward walks: `O(n)` amortized (every unique element enters the `while` loop at most once)
- **Python toolkit:** This problem uses Python built-ins only — no standard-library imports are needed.
  - `set(nums)`: simultaneously gives `O(1)` average membership checks and deduplicates repeated values.
  - Iterate over `values` (the `set`), **not** over `nums`: iterating over the deduplicated set prevents re-walking a long chain multiple times when its starting element is duplicated in `nums`.

---

## 2. Problem Reframing
- **In plain English:** Given an unsorted array of integers (which may be empty or contain duplicates and negative values), find the length of the longest unbroken chain of consecutive integers `x, x + 1, ..., x + L - 1` present in the array, regardless of their positions — strictly in `O(n)` time.
- **Input → Output:** Unsorted `nums: list[int]` → integer length of the longest consecutive value run (`0` if `nums` is empty).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "The array is unsorted. Your algorithm must run in `O(n)` time." | Explicitly forbids `O(n log n)` sorting — points straight to hashing (`set` or `dict`). |
| "values need not be adjacent ... duplicate occurrences do not extend a run" | Order and multiplicity don't matter at all — collapse `nums` into a `set` immediately. |
| `0 <= len(nums) <= 10^5`, `-10^9 <= nums[i] <= 10^9` | Value span (`2 × 10^9`) rules out counting sort / boolean bucket arrays, while `n = 10^5` rules out `O(n^2)` approaches. |

**What this rules out:**
- **Sorting + linear scan (`O(n log n)`):** Simple and accurate, but violates the explicit `O(n)` time requirement.
- **Counting / Bucket array:** `-10^9 <= nums[i] <= 10^9` makes allocating an indexable range impossible.
- **Sliding window / Two pointers:** Input is unsorted and consecutive values do not need to be contiguous in `nums`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. Sort `nums` and scan adjacent differences (`O(n log n)` — violates `O(n)`).
  2. Put `nums` in a hash set and walk `while cur + 1 in values:` from *every* element without checking whether `cur - 1` exists.
  3. Include the `start - 1 in values` check, but loop `for start in nums:` instead of `for start in values:`.
- **Counterexample / Bottleneck:**
  - **Missing `start - 1` guard:** On `nums = [1, 2, 3, ..., n]`, starting a forward walk from every element executes `n + (n - 1) + ... + 1 = n(n + 1) / 2` lookups — `O(n^2)` (~5 × 10^9 steps at `n = 10^5`).
  - **Looping over `nums` instead of `values`:** On `nums = [1, 1, ..., 1, 2, 3, ..., m]` (where `1` is repeated `n / 2` times followed by `2..n/2`), `0` is never in `values`, so *every* copy of `1` passes the `start - 1` guard and walks the entire chain of length `n / 2` — still `O(n^2)`! Iterating over the deduplicated `set` fixes this completely.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Every maximal consecutive sequence `[a, a + 1, ..., b]` has a **unique** starting point `a` characterized by a local `O(1)` property: `a - 1` is **not** in the set. If you only start counting at true sequence starts, every sequence is traversed from left to right *exactly once*.
- **State / Invariant:**
  - `values` contains the exact set of distinct integers in `nums`.
  - For any `start` that passes `start - 1 not in values`, `end` starts at `start` and advances while `end + 1 in values`; when the inner loop terminates, `[start .. end]` is the full maximal consecutive run containing `start`, with length `end - start + 1`.
  - `longest` always holds the maximum run length among all maximal runs whose start has been processed so far.
- **Transition / Progression:**
  - Every element `x` in `values` is checked at most once in the outer loop (`x - 1 in values`) and stepped onto at most once by an inner `while` loop (only by the single run starting at the beginning of `x`'s maximal block). Total set lookups are bounded by `<= 3n` → `O(n)`.

---

## 6. Visual Dry Run
Tracing **Example 1**: `nums = [100, 4, 200, 1, 3, 2]`.
Build `values = {100, 4, 200, 1, 3, 2}`, `longest = 0`.
(Hash-set iteration order is arbitrary; shown below visiting elements in insertion order `100, 4, 200, 1, 3, 2`.)

```text
start | start - 1 in values? | Action / Forward Walk            | Run Len | longest
------+----------------------+----------------------------------+---------+--------
 100  | 99 in values?  No    | Start! 101 in? No -> end = 100   |    1    |    1
   4  |  3 in values?  Yes   | SKIP (not start of its run)      |    -    |    1
 200  | 199 in values? No    | Start! 201 in? No -> end = 200   |    1    |    1
   1  |  0 in values?  No    | Start! 2->3->4 (5 in? No) end=4  |    4    |    4
   3  |  2 in values?  Yes   | SKIP (already covered by 1..4)   |    -    |    4
   2  |  1 in values?  Yes   | SKIP (already covered by 1..4)   |    -    |    4

Final answer: longest = 4 (run [1, 2, 3, 4])
```

Key observation: `2`, `3`, and `4` were all skipped in `O(1)` by the `start - 1` guard, so the run `[1, 2, 3, 4]` was walked exactly once.

---

## 7. Implementation Blueprint
1. **Initialize:** Convert `nums` to a hash set `values = set(nums)` and set `longest = 0`.
2. **Main loop:** Iterate `start` over each unique integer in `values`.
   - Pruning condition: if `start - 1` is in `values`, `continue` (not a sequence start).
3. **Update / Transition:**
   - Initialize `end = start`.
   - While `end + 1` is in `values`, increment `end` by `1`.
   - Update `longest = max(longest, end - start + 1)`.
4. **Finalize:** Return `longest` (naturally returns `0` when `nums` is empty).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty array `[]`: `values` is empty, loop never runs, returns `0`.
  - Single element `[42]` or all identical `[7, 7, 7]`: `values` has size `1`, returns `1`.
  - Negative and zero-crossing sequences (`[-2, -1, 0, 1]`): `start - 1` works identically for negative integers (`-3` not in `values` → starts at `-2`, length `4`).
  - Disjoint singletons (`[10, 20, 30]`): every element is its own start of length `1`, returns `1`.
- **Implementation traps:**
  - **Iterating over `nums` instead of `values`:** Causes `O(n^2)` worst-case runtime on inputs with heavy duplicates at a run's starting value.
  - **Initializing `longest = 1`:** Fails on `nums = []` (must return `0`, not `1`).
  - **Off-by-one in run length:** When `end` stops at the last present integer in the run, the inclusive count is `end - start + 1` (not `end - start`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `217. Contains Duplicate` | `run 217` | Uses the same `O(n)` hash-set conversion and `O(1)` membership testing foundation. |
| `41. First Missing Positive` | Not in repo | Also examines consecutive integer runs (specifically starting at `1`), but requires `O(1)` auxiliary space via cyclic sort instead of a hash set. |
| `300. Longest Increasing Subsequence` | `run 300` | Contrasts sharply: values must respect original array order and need not differ by `1`, shifting from a hash set to DP / binary search. |
| `323. Number of Connected Components in an Undirected Graph` | Not in repo | Conceptual twin: each maximal consecutive run is a connected component if you imagine edges connecting `x` and `x + 1`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is the nested `while` loop still `O(n)` overall once you add the `if start - 1 in values: continue` guard?
2. Construct an input where looping `for start in nums:` degrades to `O(n^2)` even *with* the `start - 1` check, and explain why iterating over `set(nums)` fixes it.
3. Why can't we use sorting or a counting array to solve this problem under the given constraints?

</details>
