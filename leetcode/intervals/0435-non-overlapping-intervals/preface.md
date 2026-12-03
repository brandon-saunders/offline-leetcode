# Preface: 435. Non-overlapping Intervals

> **Topic:** `intervals` · **Difficulty:** Medium · **Core Pattern:** Greedy Activity Selection (Sort by End Time)

---

## 1. Prerequisites & Core Concepts
### Greedy Interval Scheduling (Earliest Finish Time First)
- **What it is:** The classic **Activity Selection** algorithm — choosing the largest possible subset of mutually non-overlapping intervals by always picking the compatible interval that finishes earliest.
- **How it works:** Minimizing the number of intervals *deleted* is mathematically identical to maximizing the number of non-overlapping intervals *kept* (`removed = n - kept`). Among all remaining intervals that start on or after the last kept interval's end, committing to the one with the **smallest end time** leaves the largest possible remaining timeline `[end, +inf)` for future intervals.
- **Key operations & costs:**
  - Sort `n` intervals by `end` coordinate (`interval[1]`): `O(n log n)` time, `O(n)` auxiliary space.
  - Single greedy scan comparing `start >= last_end`: `O(n)` time, `O(1)` extra space.
- **Python toolkit:**
  This problem uses only Python built-ins (`sorted` with a `key` function, `float("-inf")`) — no standard-library imports are needed.
  - `sorted(intervals, key=lambda interval: interval[1])` sorts by the second element (`end`) without mutating the input list.
  - `float("-inf")` serves as a safe initial sentinel for `last_end`, guaranteed to be strictly less than any valid negative coordinate (down to `-5 * 10^4`).

---

## 2. Problem Reframing
- **In plain English:** Given a list of intervals `[start, end]`, delete as few of them as possible so that no two surviving intervals overlap. Intervals that only touch at an endpoint (like `[1,2]` and `[2,3]`) are allowed to coexist.
- **Input → Output:** Given a non-empty list `intervals` (`start < end`, coordinates may be negative), return the minimum integer count of intervals to remove — equivalently, `len(intervals) - max_non_overlapping_kept`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "smallest number of intervals to delete so that no remaining pair overlaps" | Complement of Activity Selection: minimize removals ⇔ maximize count of compatible intervals kept. |
| "sharing only an endpoint is allowed: `[1,2]` and `[2,3]` do not overlap" | Half-open compatibility rule: an interval is compatible with `last_end` when `start >= last_end`. |
| `1 <= len(intervals) <= 10^5` | Rules out `O(2^n)` recursion and `O(n^2)` LIS-style DP (`10^10` ops); demands `O(n log n)` greedy sorting. |
| `-5 * 10^4 <= start < end <= 5 * 10^4` | Coordinates can be **negative** — never initialize `last_end = 0`! |

**What this rules out:**
- **Dynamic Programming (weighted interval scheduling / LIS-style DP):** DP is needed when intervals carry arbitrary weights/profits, but here every interval has equal weight (`1`), so the greedy earliest-end choice is provably optimal and runs in `O(n log n)` instead of `O(n^2)`.
- **Sort by start time + keep first:** Keeps long early-starting intervals that block many shorter ones.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. Sort by **start time** and greedily keep each non-overlapping interval as it arrives, OR
  2. Sort by **shortest duration** (`end - start`) and greedily keep the shortest non-overlapping intervals first.
- **Counterexample / Bottleneck:**
  - *Earliest start fails:* On `[[1, 100], [2, 3], [4, 5]]`, sorting by start keeps `[1, 100]` and discards both `[2, 3]` and `[4, 5]` (2 deletions). Keeping `[2, 3]` and `[4, 5]` only deletes `1`.
  - *Shortest duration fails:* On `[[1, 5], [4, 6], [5, 9]]`, the shortest interval is `[4, 6]` (length 2), which overlaps *both* `[1, 5]` and `[5, 9]`, forcing `2` deletions instead of keeping `[1, 5]` and `[5, 9]` (`1` deletion).
  - *Exhaustive keep/skip recursion blows up:* Exploring keep vs. skip for every interval takes `O(2^n)` time, which times out instantly well before `n = 10^5`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight (Exchange Argument):** Suppose some optimal non-overlapping schedule picks interval `A` first, while the globally earliest-ending interval is `B` (`B.end <= A.end`). Replacing `A` with `B` cannot conflict with any later interval in the optimal schedule (since every later interval starts at or after `A.end >= B.end`), and preserves the same count. Repeating this inductively proves that always picking the earliest-ending compatible interval achieves the global maximum `kept`.
- **State / Invariant:**
  - Intervals are visited in non-decreasing order of `end`.
  - `kept` is the maximum number of mutually non-overlapping intervals achievable among all intervals processed so far.
  - `last_end` is the **minimum possible end time** among all optimal non-overlapping sets of size `kept` formed from the processed prefix.
- **Transition / Progression:**
  - For each `[start, end]` in end-time order:
    - If `start >= last_end`: it does not overlap the last kept interval → keep it (`kept += 1`, `last_end = end`).
    - Otherwise (`start < last_end`): it overlaps the last kept interval *and* finishes no earlier (`end >= last_end` by sort order), so discarding it is strictly optimal.

---

## 6. Visual Dry Run
Example 1: `intervals = [[1,2], [2,3], [3,4], [1,3]]`
Sorted by `end` (`interval[1]`): `[[1,2], [2,3], [1,3], [3,4]]`

```text
Init: last_end = -inf, kept = 0

Step | Interval | Compatible (start >= last_end)? | Action                     | kept | last_end
-----+----------+---------------------------------+----------------------------+------+---------
  1  | [1, 2]   | 1 >= -inf  -> Yes               | Keep [1, 2]                |  1   |    2
  2  | [2, 3]   | 2 >= 2     -> Yes (touching OK) | Keep [2, 3]                |  2   |    3
  3  | [1, 3]   | 1 >= 3     -> No (overlap!)     | Skip (delete [1, 3])       |  2   |    3
  4  | [3, 4]   | 3 >= 3     -> Yes (touching OK) | Keep [3, 4]                |  3   |    4

Result: len(intervals) - kept = 4 - 3 = 1
```

Key decision at Step 3: Both `[2, 3]` and `[1, 3]` end at `3`, so once `[2, 3]` is kept (`last_end = 3`), `[1, 3]` fails `1 >= 3` and is discarded. Even if `[1, 3]` appeared before `[2, 3]` in the sort tie, `[1, 3]` would fail `1 >= 2` and `[2, 3]` would still be kept!

---

## 7. Implementation Blueprint
1. **Initialize:** Set `last_end = float("-inf")` and `kept = 0`.
2. **Main loop:** Iterate over `start, end` in `intervals` sorted ascending by `end` (`key=lambda interval: interval[1]`).
3. **Update / Transition:** If `start >= last_end`, increment `kept` by `1` and set `last_end = end`; otherwise, skip the interval (counting it as deleted).
4. **Finalize:** Return `len(intervals) - kept`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single interval (`[[1, 2]]`): kept `1` → returns `0` deletions.
  - Identical intervals (Example 2: `[[1,2], [1,2], [1,2]]`): first is kept (`last_end = 2`), next two fail `1 >= 2` → returns `2`.
  - All negative coordinates (e.g., `[[-10, -5], [-4, -1]]`): both are kept when `last_end` starts at `-inf` → returns `0`.
  - Touching chain (Example 3: `[[1,2], [2,3]]`): `2 >= 2` keeps both → returns `0`.
- **Implementation traps:**
  - **Initializing `last_end = 0`:** Fails immediately on negative intervals like `[[-5, -2]]` because `-5 >= 0` is `False`, wrongly deleting every interval starting below `0`! Always use `float("-inf")`.
  - **Strict `>` instead of `>=`:** Checking `start > last_end` wrongly treats touching intervals `[1,2]` and `[2,3]` as overlapping and deletes `[2,3]`.
  - **Returning `kept` instead of `len(intervals) - kept`:** The prompt asks for the number of intervals *removed*, not kept.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `252. Meeting Rooms` | Not in repo | Same half-open overlap rule, but asks only if `0` deletions suffice (so sorting by start time is enough). |
| `56. Merge Intervals` | `run 56` | Sorts by *start* time to union overlapping intervals, contrasting with sorting by *end* time here to maximize disjoint intervals. |
| `630. Course Schedule III` | Not in repo | Harder greedy scheduling cousin sorted by deadline (`end`), using a max-heap to evict the longest chosen task when over budget. |
| `1288. Remove Covered Intervals` | Not in repo | Removes intervals completely contained inside another (sorting by `start` asc, `end` desc) rather than resolving partial overlaps. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Give a concrete 3-interval counterexample showing why sorting by *start* time fails, and another showing why sorting by *shortest duration* fails.
2. In two sentences, state the exchange argument proving that picking the earliest-ending compatible interval is always optimal.
3. Why does initializing `last_end = 0` introduce a bug under this problem's constraints?

</details>
