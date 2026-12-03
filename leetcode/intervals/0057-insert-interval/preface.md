# Preface: 57. Insert Interval

> **Topic:** `intervals` · **Difficulty:** Medium · **Core Pattern:** Three-Phase Linear Scan

---

## 1. Prerequisites & Core Concepts
### Sorted Disjoint Interval Partitioning
- **What it is:** Splitting an already-sorted, non-overlapping list of intervals into three contiguous zones relative to a target interval `[start, end]`: completely before, overlapping, and completely after.
- **How it works:** Because existing intervals are sorted and mutually disjoint, every interval `intervals[i] = [s_i, e_i]` falls into exactly one zone in strictly monotonic order:
  1. **Strictly before:** `e_i < start` (too far left to touch `[start, end]`).
  2. **Overlapping:** once `e_i >= start`, any interval with `s_i <= end` shares at least one point with `[start, end]` and merges into it.
  3. **Strictly after:** once `s_i > end`, this interval and every later interval lie completely to the right.
- **Key operations & costs:**
  - Single index `i` scanning from `0` to `n` across three `while` loops: `O(n)` time total.
  - Constant scalar state (`start`, `end`, `i`): `O(1)` auxiliary space (excluding the `O(n)` output list).
- **Python toolkit:**
  This problem uses only Python built-ins (`list`, slicing `[:]`, `min`, `max`) — no standard-library imports are needed.
  - Unpacking `start, end = newInterval` separates the mutable merged range from the input list `newInterval`.
  - Copying unchanged intervals via `intervals[i][:]` avoids aliasing the caller's nested lists in the returned output.

---

## 2. Problem Reframing
- **In plain English:** You are given a sorted list of non-overlapping closed intervals and one extra interval to insert. Merge the new interval with any existing intervals it touches or overlaps, and return the updated sorted list of disjoint intervals.
- **Input → Output:** Given `intervals` (possibly empty, sorted by start, non-overlapping) and `newInterval = [start, end]`, return a new sorted list of non-overlapping closed intervals representing their combined union.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "non-overlapping closed intervals sorted by increasing start" | The input is *already* sorted — avoid `O(n log n)` re-sorting and aim directly for an `O(n)` single pass. |
| "merging any intervals that share at least one point" | Touching endpoints merge: strictly before is `e_i < start`, and overlapping continues while `s_i <= end`. |
| `0 <= len(intervals) <= 10^4` | `O(n)` time is optimal (since constructing the output list already takes `O(n)`). Also signals `intervals` may be empty! |
| "You may return a new list; in-place modification is not required" | Building a fresh `answer` list avoids `O(n)` mid-array `list.insert` / `list.pop` shifts. |

**What this rules out:**
- **Binary search + in-place splice (`bisect`):** Finding the insertion boundaries takes `O(log n)`, but splicing into a Python `list` still shifts up to `O(n)` elements, giving the same `O(n)` overall complexity with trickier boundary indices.
- **Append + sort + merge:** Works in `O(n log n)`, but ignores the crucial pre-sorted invariant and wastes log-factor work.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. Append `newInterval` to `intervals`, sort everything, and run Merge Intervals (`O(n log n)`), OR
  2. Write a single `for` loop that tries to insert `newInterval` on the fly as soon as an interval starts after `end`.
- **Counterexample / Bottleneck:**
  - *Re-sorting wastes the sorted input:* `O(n log n)` time and extra sorting space when the problem specifically guarantees sorted, disjoint input for an `O(n)` scan.
  - *Single-loop insertion bugs:* On `intervals = [[1,2], [3,4]]`, `newInterval = [5,6]`, the "insert when `s_i > end`" trigger never fires inside the loop — forgetting a post-loop append silently drops `[5,6]`! Similarly, if `newInterval` is inserted early without tracking a flag, it can get appended multiple times on `[[5,6], [8,9]]`, `newInterval = [1,2]`.
  - Dividing the pass into **three explicit sequential `while` loops** sharing one index `i` eliminates every flag and post-loop edge case.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** All intervals that overlap `newInterval` form a single **contiguous slice** of `intervals`. Because `newInterval` only ever grows outward as it absorbs neighbors, we can process the three contiguous regions — left, middle (merged), right — with one monotonically advancing pointer `i`.
- **State / Invariant:**
  - `i` is the index of the next unprocessed interval (`0 <= i <= n`).
  - `[start, end]` holds the merged union of `newInterval` and all overlapping intervals consumed so far in Phase 2.
  - After Phase 1 finishes, every remaining interval `j >= i` satisfies `intervals[j][1] >= start`.
  - Therefore, during Phase 2, checking only `intervals[i][0] <= end` is *both necessary and sufficient* for overlap! (We already know `intervals[i][1] >= start`.)
- **Transition / Progression:**
  - **Phase 1:** Copy intervals with `intervals[i][1] < start` directly to `answer`.
  - **Phase 2:** While `intervals[i][0] <= end`, expand `start = min(start, intervals[i][0])` and `end = max(end, intervals[i][1])`. Once the loop ends, emit `[start, end]` exactly once.
  - **Phase 3:** Copy all remaining intervals (`i < n`) directly to `answer`.

---

## 6. Visual Dry Run
Example 2: `intervals = [[1,2], [3,5], [6,7], [8,10], [12,16]]`, `newInterval = [4,8]`

```text
Init: start = 4, end = 8, i = 0, answer = []

Phase 1 (intervals[i][1] < start):
  i = 0: [1, 2]  -> 2 < 4 (before)       -> answer = [[1,2]], i = 1
  i = 1: [3, 5]  -> 5 < 4 False          -> exit Phase 1

Phase 2 (intervals[i][0] <= end):
  i = 1: [3, 5]  -> 3 <= 8 (overlap)     -> start = min(4,3)=3, end = max(8,5)=8,  i = 2
  i = 2: [6, 7]  -> 6 <= 8 (overlap)     -> start = min(3,6)=3, end = max(8,7)=8,  i = 3
  i = 3: [8, 10] -> 8 <= 8 (touches!)    -> start = min(3,8)=3, end = max(8,10)=10, i = 4
  i = 4: [12,16] -> 12 <= 10 False       -> exit Phase 2
  Emit merged [3, 10]                    -> answer = [[1,2], [3,10]]

Phase 3 (remaining i < n):
  i = 4: [12,16] -> append [12,16]       -> answer = [[1,2], [3,10], [12,16]], i = 5

Output: [[1,2], [3,10], [12,16]]
```

Key decision at `i = 3`: `[8, 10]` touches `end = 8` (`8 <= 8`), so it merges and stretches `end` to `10`. At `i = 4`, `12 > 10` ends Phase 2 cleanly.

---

## 7. Implementation Blueprint
1. **Initialize:** Unpack `start, end = newInterval`, create an empty `answer` list, set `i = 0`, and store `n = len(intervals)`.
2. **Phase 1 (strictly before):** While `i < n` and `intervals[i][1] < start`, append a copy of `intervals[i]` to `answer` and increment `i`.
3. **Phase 2 (overlapping):** While `i < n` and `intervals[i][0] <= end`, update `start = min(start, intervals[i][0])` and `end = max(end, intervals[i][1])`, and increment `i`. After this loop, append `[start, end]` to `answer`.
4. **Phase 3 (strictly after) & Finalize:** While `i < n`, append a copy of `intervals[i]` to `answer` and increment `i`. Return `answer`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Empty `intervals = []`: Phases 1 and 2 iterate zero times, Phase 2 still appends `[start, end]`, Phase 3 iterates zero times → returns `[newInterval]`.
  - `newInterval` belongs strictly before all intervals (e.g. `intervals = [[5,7]]`, `newInterval = [1,2]`): Phase 1 skips, Phase 2 runs zero merges and emits `[1,2]`, Phase 3 copies `[5,7]`.
  - `newInterval` belongs strictly after all intervals: Phase 1 copies everything, Phase 2 emits `[start, end]`, Phase 3 skips.
  - `newInterval` swallows every existing interval (e.g. `intervals = [[2,3],[5,6]]`, `newInterval = [0,10]`): Phase 2 consumes all intervals and emits `[0,10]`.
  - Zero-length interval (`start == end`, e.g. `[5,5]`): still merges cleanly if any interval contains `5`.
- **Implementation traps:**
  - **Checking `intervals[i][0] < end` instead of `<=`:** Misses touching endpoints like `[8,10]` touching `[4,8]`.
  - **Worrying whether shrinking `start` in Phase 2 can retroactively overlap Phase 1:** It cannot — every Phase-1 interval ended strictly before the original `start` and also ended strictly before the first Phase-2 interval's start (because existing intervals are sorted and disjoint), so lowering `start` to `intervals[i][0]` still keeps it strictly after all Phase-1 intervals.
  - **Using `intervals[i][1] <= start` in Phase 1:** Wrongly puts an interval ending *at* `start` (like `[1,4]` with `newInterval = [4,6]`) into Phase 1 instead of merging it in Phase 2.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `56. Merge Intervals` | `run 56` | General version with unsorted, arbitrarily overlapping input — requires `O(n log n)` sorting instead of an `O(n)` three-phase scan. |
| `986. Interval List Intersections` | Not in repo | Also exploits two pre-sorted disjoint interval lists in `O(n + m)` linear time, computing intersections instead of a union. |
| `715. Range Module` | Not in repo | Dynamic version of Insert Interval supporting repeated additions, removals, and coverage queries online. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In Phase 2, why is checking only `intervals[i][0] <= end` sufficient to prove that `intervals[i]` overlaps `[start, end]`?
2. Why does the three-phase structure handle `intervals = []` and inserting after the last interval without any extra `if` checks?
3. What happens if Phase 1 uses `intervals[i][1] <= start` instead of `intervals[i][1] < start`? Give a counterexample.

</details>
