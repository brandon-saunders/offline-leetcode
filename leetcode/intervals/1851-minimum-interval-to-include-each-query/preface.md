# Preface: 1851. Minimum Interval to Include Each Query

> **Topic:** `intervals` · **Difficulty:** Hard · **Core Pattern:** Offline Sorting + Min-Heap (Lazy Deletion)

---

## 1. Prerequisites & Core Concepts

### Min-Heap (Priority Queue) with Lazy Deletion
- **What it is:** A binary heap that always exposes the smallest element at index `0` in `O(1)` time, paired with a strategy where stale entries are ignored until they surface at the top.
- **How it works:** Instead of searching the heap to delete an interval the moment it expires (`O(n)`), we leave it inside and pop from the root only when the root itself is expired. Because every entry is pushed once and popped at most once, total heap work stays `O(n log n)`.
- **Key operations & costs:**

| Operation | Cost | Purpose |
| --- | --- | --- |
| `heappush(heap, item)` | `O(log n)` | Insert an active interval `(size, right)` |
| `heap[0]` | `O(1)` | Peek at the smallest-size candidate |
| `heappop(heap)` | `O(log n)` | Evict an expired candidate from the top |

- **Python toolkit:**
```python
from heapq import heappop, heappush
```
  - Python's `heapq` implements a **min-heap** on a plain `list`; tuples compare lexicographically, so pushing `(size, right)` orders by smallest `size` first and breaks ties by smaller `right`.
  - Pair queries with their original indices using `sorted((v, i) for i, v in enumerate(queries))` so you can sweep in ascending order and still write answers back to `answer[original_index]`.

### Offline Query Processing (Sweep Line)
- **What it is:** Reordering queries into a convenient monotonic sequence when all queries are known upfront and do not mutate state.
- **How it works:** Sorting both `intervals` (by `left`) and `queries` (by value) lets a single forward pointer advance through `intervals` exactly once across all queries.
- **Key operations & costs:** Sorting `n` intervals takes `O(n log n)`; sorting `m` indexed queries takes `O(m log m)`; sweeping the interval pointer across all queries takes `O(n)` total pointer moves.

---

## 2. Problem Reframing
- **In plain English:** You are given a collection of closed integer ranges and a list of point lookups. For each lookup point, find the length of the shortest range that contains it, or report `-1` if no range covers it.
- **Input → Output:** Given `intervals` (list of `[left, right]`, length `right - left + 1`) and `queries` (list of integers), return a list of integers in the **original order of `queries`**, where each entry is the minimum size among all intervals satisfying `left <= q <= right`, or `-1` if none exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Different queries are independent" & all queries given upfront | Queries can be processed **offline** — sort them in ascending order and restore original positions via saved indices |
| `1 <= len(intervals), len(queries) <= 10^5` | `O(n * m)` (`10^10`) will TLE; aim for `O(n log n + m log m)` |
| `1 <= left <= right <= 10^7`, `1 <= queries[j] <= 10^7` | Coordinate space is too wide to iterate point-by-point (`10^7` sweep array is wasteful/slow); process only event points |
| Need the **smallest size** among currently active (`left <= q <= right`) intervals | Maintain active candidates in a **min-heap** keyed by `(size, right)` |

**What this rules out:**
- **Merging intervals:** Merging overlapping intervals destroys individual interval lengths, whereas we specifically need the shortest single interval covering each query.
- **Binary search on intervals:** Sorting intervals by size breaks monotonicity of `left`/`right`, and sorting by `left` gives no order on `right` or size, so you cannot binary search directly for the minimum covering length.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** For each query `q`, scan all intervals and take `min(right - left + 1)` over those with `left <= q <= right` (or sort by `left` and scan from index `0` until `left > q`).
- **Counterexample / Bottleneck:** Suppose `intervals` has `10^5` copies of `[1, 10^7]` and `queries` has `10^5` copies of `5 * 10^6`. Even with early stopping on `left > q`, every query still scans all `10^5` intervals, performing `10^10` iterations and timing out.
- **Secondary trap (greedy eager cleanup):** Trying to scan the heap to remove every interval with `right < q` turns each step into `O(n)` again; lazy eviction at the heap root is required to keep amortized `O(log n)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** An interval `[left, right]` covers query `q` iff it has **started** (`left <= q`) and has **not ended** (`right >= q`). Once queries are processed in ascending order, "has started" is monotonic (once an interval enters, it never needs to re-enter) and "has ended" is also monotonic (once `right < q`, it will remain expired for every future `q' >= q` and can be permanently discarded).
- **State / Invariant:** Right before answering sorted query `q`:
  1. `next_interval` points to the first interval with `left > q` — every interval with `left <= q` has already been pushed into `candidates`.
  2. Every entry in `candidates` is `(right - left + 1, right)`.
  3. After popping while `candidates[0][1] < q`, the top element `candidates[0]` (if any) is guaranteed to satisfy `left <= q <= right` and have the minimum possible size among all covering intervals.
- **Transition / Progression:** Expired intervals buried deeper in the heap are harmless: they have a larger (or equal) size than a valid interval at the root, so they cannot change the current answer, and they will be popped before they can ever become the root for a later query.

---

## 6. Visual Dry Run
Trace on **Example 1**: `intervals = [[1,4],[2,4],[3,6],[4,4]]`, `queries = [2,3,4,5]`.

Sorted intervals: `0:[1,4] (sz 4)`, `1:[2,4] (sz 3)`, `2:[3,6] (sz 4)`, `3:[4,4] (sz 1)`.
Indexed sorted queries: `(2, idx 0), (3, idx 1), (4, idx 2), (5, idx 3)`.

```text
Query (val, idx) | Newly Pushed (left <= val) | Popped (right < val)       | Heap Top (sz, right) | answer[idx]
-----------------+----------------------------+----------------------------+----------------------+------------
(2, idx 0)       | (4,4), (3,4)               | none (top right=4 >= 2)    | (3, 4)               | 3
(3, idx 1)       | (4,6)                      | none (top right=4 >= 3)    | (3, 4)               | 3
(4, idx 2)       | (1,4)                      | none (top right=4 >= 4)    | (1, 4)               | 1
(5, idx 3)       | none                       | (1,4), (3,4), (4,4)        | (4, 6)               | 4
```

Key decision at `q = 5`: `(1, 4)`, `(3, 4)`, and `(4, 4)` all had smaller/equal sizes, but each has `right = 4 < 5`. Lazy popping flushes all three from the top until `(4, 6)` surfaces, giving `answer[3] = 4`. Final result: `[3, 3, 1, 4]`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Sort `intervals` in ascending order of `left` (default tuple/list sort).
   - Allocate `answer` filled with `-1`, matching `len(queries)`.
   - Create an empty min-heap `candidates` and a pointer `next_interval = 0`.
2. **Main loop (offline query sweep):**
   - Build and sort pairs of `(query_value, original_index)` in ascending order of `query_value`.
   - Iterate through each `(value, original_index)`.
3. **Update / Transition:**
   - **Admit:** While `next_interval < len(ordered)` and `ordered[next_interval][0] <= value`, compute `size = right - left + 1`, push `(size, right)` onto `candidates`, and increment `next_interval`.
   - **Evict:** While `candidates` is non-empty and its root's `right < value`, pop the root.
   - **Record:** If `candidates` is non-empty, set `answer[original_index]` to the root's `size`.
4. **Finalize:**
   - Return `answer` (any uncovered query automatically retains `-1`).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-point interval `[x, x]` has size `x - x + 1 = 1` (not `0`); query `q = x` must match it (`left <= q` and `right >= q`, so evict strictly on `right < q`).
  - Duplicate query values (e.g. `queries = [4, 4]`): the second `4` pushes no new intervals, pops nothing extra, and reads the exact same heap top — writing into its own `original_index` works seamlessly.
  - All intervals expire before a large query: heap empties completely, leaving `-1` in `answer`.
- **Implementation traps:**
  - **Off-by-one on expiration:** Using `<=` instead of `<` when popping (`candidates[0][1] <= value`) wrongly discards intervals whose right endpoint equals `value`.
  - **Forgetting original indices:** Appending answers directly while iterating sorted queries returns them in sorted order instead of the input `queries` order.
  - **Wrong heap key order:** Pushing `(right, size)` instead of `(size, right)` turns the heap into an earliest-ending heap rather than a smallest-size heap, giving the wrong answer when a longer interval ends earlier than a shorter one (e.g., for `q = 3` with `[1, 4]` of size `4` and `[3, 5]` of size `3`, `[1, 4]` ends earlier but `[3, 5]` is smaller).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `253. Meeting Rooms II` | Not in repo | Also sorts intervals by start time and uses a min-heap for active intervals, but keys the heap by end time to count overlap rather than minimum size |
| `502. IPO` | Not in repo | Same monotonic unlock-pointer + heap pattern (`cost <= current` pushes candidates; heap picks best active item), but greedily pops the chosen item once used |
| `1697. Checking Existence of Edge Length Limited Paths` | Not in repo | Same offline query sorting technique (sort queries with original indices, advance a monotonic pointer, write answers back), paired with Union-Find instead of a heap |
| `56. Merge Intervals` | `run 56` | Shares the sort-by-start sweep setup, but merges overlaps into union ranges instead of querying individual interval lengths |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is it safe to pop expired intervals (`right < q`) *only* from the top of the min-heap rather than scanning the entire heap?
2. What two fields are stored in each heap tuple, in what exact order, and why does `left` not need to be stored in the heap?
3. Why must queries be paired with their original indices before sorting, and how does the algorithm behave when duplicate queries appear?

</details>
