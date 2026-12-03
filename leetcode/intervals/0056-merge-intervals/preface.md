# Preface: 56. Merge Intervals

> **Topic:** `intervals` · **Difficulty:** Medium · **Core Pattern:** Sort by Start + Linear Merge

---

## 1. Prerequisites & Core Concepts
### Interval Sorting & Linear Sweep
- **What it is:** Representing each closed segment `[start, end]` on a 1D number line, ordering segments from left to right by their left endpoint, and collapsing consecutive overlapping segments into their union in one pass.
- **How it works:** Two closed intervals `[a, b]` and `[c, d]` with `a <= c` overlap if and only if `c <= b`. Once intervals are sorted by `start`, any interval that overlaps the current merged block must appear immediately next (or before the first disjoint gap), so you only ever compare the incoming interval against the *last* merged interval.
- **Key operations & costs:**
  - Sort `n` intervals by start coordinate: `O(n log n)` time, `O(n)` auxiliary space (Python Timsort).
  - Append a new disjoint interval to result list: `O(1)` amortized.
  - Extend the right endpoint of the last merged interval: `O(1)`.
- **Python toolkit:**
  This problem uses only Python built-ins (`sorted`, `list`, `max`) — no standard-library imports are needed.
  - `sorted(intervals)` sorts lists of `[start, end]` lexicographically (first by `start`, breaking ties by `end`) without mutating the input list.
  - `merged[-1][1]` accesses and updates the right endpoint of the most recently merged interval in `O(1)`.
  - Tuple unpacking `for start, end in sorted(intervals):` keeps comparisons clean and avoids error-prone `[0]`/`[1]` indexing inside the loop.

---

## 2. Problem Reframing
- **In plain English:** You are given a collection of closed ranges `[start, end]` in arbitrary order. Combine every group of overlapping or endpoint-touching ranges into a single consolidated range covering the exact same set of points.
- **Input → Output:** Given a non-empty list of `[start, end]` pairs (`start <= end`), return a list of mutually disjoint closed intervals (in any order) whose union equals the union of the input intervals.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "merging intervals that overlap" & "whose union is exactly the input's union" | Classic interval consolidation: sort by start time and greedily extend the active interval's right boundary. |
| "Sharing an endpoint counts as overlap" | Use a non-strict overlap check (`start <= last_end`), meaning a gap requires strictly `start > last_end`. |
| `1 <= len(intervals) <= 10^4` | `O(n log n)` sorting + `O(n)` scan easily passes (~1.3 × 10^5 ops); quadratic/cubic pairwise merging (`O(n^2)`–`O(n^3)`) is too slow. |
| Output may be returned in any order, input is unsorted | Sorting upfront is allowed and unlocks a single-pass merge. |

**What this rules out:**
- **Greedy sort-by-end (activity selection):** Sorting by end time is for maximizing *non-overlapping* intervals you keep, not computing a union; an earlier-ending interval can fail to absorb a longer interval that started before it.
- **Two-pointer sweep / min-heap of active rooms:** Those track *peak concurrency* (how many overlap at once), whereas here we only need the outer boundaries of connected overlapping components.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. Scan the input in its given order and merge each interval with the previous one (without sorting), OR
  2. Repeatedly check all pairs `(i, j)` for overlap and fuse them until no overlapping pairs remain.
- **Counterexample / Bottleneck:**
  - *Unsorted linear scan fails:* On `[[1,3], [8,10], [2,6]]`, `[1,3]` and `[8,10]` appear disjoint, so `[8,10]` starts a new entry; when `[2,6]` arrives, comparing only against `[8,10]` misses its overlap with `[1,3]` and outputs `[[1,3], [8,10], [2,6]]` instead of `[[1,6], [8,10]]`.
  - *Repeated pairwise merging blows up:* Scanning all pairs takes `O(n^2)` per pass, and chained merges can trigger up to `O(n)` passes — `O(n^3)` worst case (far beyond time limits at `n = 10^4`).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Sorting by `start` turns a global "which intervals touch anywhere?" problem into a strictly local check against only the *rightmost* merged interval so far.
- **State / Invariant:**
  - `merged` stores a list of **disjoint, sorted** closed intervals representing the exact union of all intervals processed so far.
  - Because input intervals are processed in non-decreasing order of `start`, every future interval has `start >= merged[-1][0]`. Therefore, a future interval can *never* overlap any interval earlier than `merged[-1]` (since all earlier intervals ended strictly before `merged[-1][0]`).
- **Transition / Progression:**
  - For the next `[start, end]`:
    - If `merged` is empty or `start > merged[-1][1]`, no overlap is possible with `merged[-1]` (or anything before it), so append `[start, end]` as a new interval.
    - Otherwise (`start <= merged[-1][1]`), they overlap, so absorb it by extending `merged[-1][1] = max(merged[-1][1], end)`. Taking `max` is crucial when the new interval lies completely inside `merged[-1]`.

---

## 6. Visual Dry Run
Input: `intervals = [[8,10], [1,3], [15,18], [2,6]]` (shuffled version of Example 1)
After sorting by `start`: `[[1,3], [2,6], [8,10], [15,18]]`

```text
Step | Current   | Compare vs merged[-1] | Action                           | merged
-----+-----------+-----------------------+----------------------------------+---------------------------
  1  | [1, 3]    | merged is empty       | Start first interval             | [[1, 3]]
  2  | [2, 6]    | 2 <= 3  (overlap!)    | Extend end: max(3, 6) = 6        | [[1, 6]]
  3  | [8, 10]   | 8 > 6   (disjoint)    | Append new interval              | [[1, 6], [8, 10]]
  4  | [15, 18]  | 15 > 10 (disjoint)    | Append new interval              | [[1, 6], [8, 10], [15, 18]]
```

Key decision at Step 2: `[2, 6]` starts before `[1, 3]` ends (`2 <= 3`), so they fuse into `[1, 6]`. At Step 3, `8 > 6` guarantees `[8, 10]` (and every subsequent interval) cannot touch `[1, 6]`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty list `merged` to hold consolidated intervals.
2. **Main loop:** Iterate over `intervals` sorted in ascending order of `start` (unpacking each `start, end`).
3. **Update / Transition:**
   - If `merged` is empty or `start > merged[-1][1]`, append a new two-element list `[start, end]` to `merged`.
   - Otherwise, update `merged[-1][1]` to the larger of `merged[-1][1]` and `end`.
4. **Finalize:** Return `merged` after the single pass completes.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single interval (`len(intervals) == 1`): returns that single interval unchanged.
  - Zero-length / point intervals (e.g., `[[3,3], [3,5]]` or `[[0,0], [0,0]]`): valid since `start <= end`, and `start <= merged[-1][1]` merges them properly.
  - All intervals collapse into one (e.g., `[[1,10], [2,3], [4,8], [9,12]]` → `[[1,12]]`).
  - Endpoints merely touch (Example 2 & 3: `[[4,7], [1,4]]` → `[[1,7]]`).
- **Implementation traps:**
  - **Shrinking an enveloping interval:** Writing `merged[-1][1] = end` instead of `max(merged[-1][1], end)` breaks on `[[1,10], [2,5]]`, corrupting `[1,10]` into `[1,5]`.
  - **Wrong inequality on touching endpoints:** Using `start >= merged[-1][1]` treats `[1,4]` and `[4,5]` as disjoint; closed intervals require strict `start > merged[-1][1]` to start a new interval.
  - **Aliasing input sublists:** Appending the original sublist reference (`merged.append(interval)`) and later mutating `merged[-1][1]` silently mutates the caller's input. Constructing `[start, end]` avoids aliasing.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `57. Insert Interval` | `run 57` | Same closed-interval union semantics, but the input is already sorted and disjoint so you can avoid re-sorting and finish in `O(n)`. |
| `252. Meeting Rooms` | Not in repo | Same sort-by-start scan, but only checks whether *any* strict overlap exists (and touching endpoints do *not* conflict). |
| `759. Employee Free Time` | Not in repo | Flattens and merges all busy intervals across employees first, then returns the gaps between the merged intervals. |
| `1288. Remove Covered Intervals` | Not in repo | Sorts by `start` ascending and `end` descending to detect full containment rather than merging partial overlaps. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. After sorting intervals by `start`, why do we only need to compare the current interval against `merged[-1]` and never against earlier intervals in `merged`?
2. Give a concrete 2-interval input where updating `merged[-1][1] = end` without `max(...)` produces the wrong answer.
3. Why is the disjointness condition `start > merged[-1][1]` instead of `start >= merged[-1][1]`?

</details>
