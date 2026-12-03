# Preface: 981. Time Based Key-Value Store

> **Topic:** `binary-search` · **Difficulty:** Medium · **Core Pattern:** Hash Map + Upper-Bound Binary Search

---

## 1. Prerequisites & Core Concepts
### Hash Map of Chronological Lists
- **What it is:** A dictionary mapping each `key: str` to a dynamic list of `(timestamp, value)` records representing that key's write history.
- **How it works:** Because the problem guarantees that timestamps passed to `set` are **strictly increasing globally**, every new `(timestamp, value)` appended to `history[key]` is automatically larger than all previous timestamps for that key. Each key's list stays **sorted by timestamp for free** without ever sorting or inserting in the middle.
- **Key operations & costs:**
  - `set(key, value, timestamp)`: Hash lookup + list `.append(...)` → amortized `O(1)` time.
  - Space across `N` calls to `set`: `O(N)` total entries stored.

### Upper-Bound Binary Search (Largest Timestamp `<= query`)
- **What it is:** A half-open `[left, right)` binary search that finds the **first index** whose timestamp is strictly greater than `timestamp` (the *upper bound*). The entry immediately before that index (`left - 1`) is the latest record with `record_ts <= timestamp`.
- **How it works:** Because timestamps in `records` are strictly increasing, `records[i][0] <= timestamp` is `True` for a prefix `[0, left)` and `False` for the suffix `[left, len(records))`. Binary search locates the boundary `left` in `O(log m)` time, where `m` is the number of entries stored for `key`.
- **Key operations & costs:**
  - `get(key, timestamp)`: `O(1)` dict lookup + `O(log m)` binary search, `O(1)` auxiliary space.
- **Python toolkit:**
```python
from collections import defaultdict
from bisect import bisect_right
```
  - **Built-ins (`dict.setdefault` / `dict.get`):** You can use a plain `dict` with `self.history.setdefault(key, []).append((timestamp, value))` and `self.history.get(key, [])` (as in `solution.md`), avoiding mutating the dict on missing `get` lookups — whereas `defaultdict(list)` should be accessed via `self.history.get(key)` on reads so misses don't allocate empty lists.
  - **`bisect_right`:** Finds the exact same insertion index `left` as the manual upper-bound loop (`bisect_right(records, timestamp, key=lambda r: r[0])` in Python 3.10+, or on a parallel list of timestamps). Writing the 6-line manual `[left, right)` binary search is equally clean and makes the invariant explicit.

---

## 2. Problem Reframing
- **In plain English:** Design a versioned key-value store. Writes arrive in strictly increasing timestamp order and save `(key, value)` at that time. Reads ask for the value of `key` as of any `timestamp` — meaning the most recent write to `key` at or before `timestamp` (or `""` if `key` had not been written yet).
- **Input → Output:**
  - `set(key, value, timestamp)` → returns `None`, stores the versioned value.
  - `get(key, timestamp)` → returns the `value` with the maximum stored `ts <= timestamp` for `key`, or `""` if `key` has no entry with `ts <= timestamp` (including when `key` was never set).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Timestamps of **all** `set` calls are strictly increasing" | Huge gift: per-key lists stay sorted on simple `O(1)` append — no balanced BST (`TreeMap`) or sorting needed! |
| "largest stored timestamp **at most** the query time" | Classic **floor / predecessor query** (`<= target`), solved cleanly via upper-bound binary search minus 1. |
| "Queries may ask about any valid timestamp, including times earlier than prior queries" | You cannot discard older history or use a single moving pointer; you must retain all versions per key and support random-access lookups. |
| Up to `2 * 10^5` total `set` and `get` calls; `timestamp <= 10^7` | Linear scan per `get` is `O(N^2)` (~`10^10` ops, TLE); indexing by timestamp array up to `10^7` per key blows up memory. Target `O(1)` `set` + `O(log m)` `get`. |

**What this rules out:**
- **Linear backward scan on `get`:** Worst case (`10^5` `set`s on one key followed by `10^5` `get`s for timestamp `1`) degrades to `O(N^2)` and TLEs.
- **Direct timestamp-indexed array per key:** `timestamp` goes up to `10^7` with sparse writes across many keys, causing massive memory waste and TLE on initialization.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Store `history[key]` as a list of `(timestamp, value)` pairs and scan backward from the newest entry on every `get(key, timestamp)` until finding `ts <= timestamp`.
- **Counterexample / Bottleneck:**
  - Perform `100,000` calls `set("k", "v", t)` for `t = 2, 3, ..., 100001`.
  - Then perform `100,000` calls `get("k", 1)` (asking for an earlier timestamp).
  - Every `get` scans all `100,000` entries backward before returning `""`, totaling `10^10` comparisons → Time Limit Exceeded.
- **Secondary trap (using exact-match binary search):** If you only check `records[mid][0] == timestamp`, queries like `get("foo", 3)` when only `[(1, "bar"), (4, "bar2")]` exist fail to return `"bar"`. You need the **predecessor** (`<=`), not exact equality (`==`).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Strictly increasing `set` timestamps turn a seemingly dynamic "ordered map per key" problem into an append-only sorted array per key. Once each key's history is a sorted array, any predecessor query (`max ts <= query`) is just an upper-bound binary search: find the first record with `ts > query`, then step back one slot.
- **State / Invariant:**
  - `self.history[key]` holds `[(ts_0, val_0), (ts_1, val_1), ...]` with `ts_0 < ts_1 < ...`.
  - During `get(key, timestamp)`, maintain a **half-open** interval `[left, right)` initialized to `[0, len(records))` with invariants:
    - Every index `i < left` has `records[i][0] <= timestamp`.
    - Every index `i >= right` has `records[i][0] > timestamp`.
- **Transition / Progression:**
  - Compute `mid = (left + right) // 2` (always satisfies `left <= mid < right`).
  - If `records[mid][0] <= timestamp`: `mid` and everything left of it are `<= timestamp`, so advance `left = mid + 1`.
  - Else (`records[mid][0] > timestamp`): `mid` could be the first strictly greater entry, so shrink `right = mid`.
  - When `left == right`, `left` is the exact count of records with `ts <= timestamp`. If `left == 0`, none exist (`return ""`); otherwise `records[left - 1][1]` is the answer.

---

## 6. Visual Dry Run
Following Example 1 plus an intermediate gap query `get("foo", 2)` and a missing-key query `get("bar", 1)`:

```text
1. set("foo", "bar", 1)   -> history["foo"] = [(1, "bar")]
2. get("foo", 1):
   records = [(1, "bar")], [left=0, right=1)
   mid=0: ts=1 <= 1 -> left=1. Stop (left==right==1).
   left > 0 -> return records[1-1][1] = "bar"

3. get("foo", 3):
   records = [(1, "bar")], [left=0, right=1)
   mid=0: ts=1 <= 3 -> left=1. Stop. Return "bar"

4. set("foo", "bar2", 4)  -> history["foo"] = [(1, "bar"), (4, "bar2")]
5. get("foo", 4):
   records = [(1, "bar"), (4, "bar2")], [left=0, right=2)
   mid=1: ts=4 <= 4 -> left=2. Stop. Return records[1][1] = "bar2"

6. (Extra) get("foo", 2)  — query falls strictly between 1 and 4:
   [left=0, right=2) -> mid=1: ts=4 > 2  -> right=1  ([0, 1))
   [left=0, right=1) -> mid=0: ts=1 <= 2 -> left=1   ([1, 1))
   Stop (left==1) -> return records[0][1] = "bar"

7. (Extra) get("bar", 1)  — unknown key:
   records = [], [left=0, right=0) -> loop skipped, left == 0 -> return ""
```

---

## 7. Implementation Blueprint
1. **Initialize (`__init__`):**
   - Create an empty dictionary `self.history` mapping `key -> list of (timestamp, value)` tuples.
2. **Write (`set(key, value, timestamp)`):**
   - Look up (or initialize to `[]`) the list for `key`, and append `(timestamp, value)` to the end.
3. **Read (`get(key, timestamp)`):**
   - Retrieve `records = self.history.get(key, [])`.
   - Set half-open bounds `left = 0`, `right = len(records)`.
   - While `left < right`:
     - Compute `mid = (left + right) // 2`.
     - If `records[mid][0] <= timestamp`, set `left = mid + 1`.
     - Else, set `right = mid`.
4. **Finalize (`get`):**
   - If `left == 0` (either `records` was empty or every stored timestamp exceeds `timestamp`), return `""`.
   - Otherwise, return `records[left - 1][1]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `get` on a key that was never `set`: `records` is `[]`, `left` stays `0`, returns `""`.
  - `get` with a `timestamp` smaller than the key's very first recorded timestamp (e.g., `set("a", "x", 5)`, then `get("a", 2)`): `right` shrinks down to `0`, `left == 0`, returns `""`.
  - `get` with an exact timestamp match vs. a timestamp larger than all stored timestamps: upper-bound search naturally handles both (`left` lands right after the matched or last entry).
  - Multiple `set` calls for the same key with identical values at different timestamps: all are preserved cleanly.
- **Implementation traps:**
  - **Initializing `right = len(records) - 1` with upper-bound template:** When `timestamp >= records[-1][0]`, `left` stops at `len(records) - 1` instead of `len(records)`, so `records[left - 1]` wrongly returns the second-to-last value! Upper bound MUST initialize `right = len(records)`.
  - **Using `<` instead of `<=` in `records[mid][0] <= timestamp`:** Turns upper-bound search into lower-bound search, causing exact timestamp matches to be missed (returning the *previous* timestamp's value instead).
  - **Using `defaultdict(list)` and indexing `self.history[key]` in `get`:** Silently inserts empty lists for missing keys, wasting memory on unknown-key queries. Use `.get(key, [])` on reads.
  - **Comparing full tuples with `bisect_right(records, (timestamp, ""))`:** Fails on exact timestamp matches because any non-empty string `val > ""`, making `(timestamp, val) > (timestamp, "")`! Use `key=lambda r: r[0]`, a sentinel like `chr(127)` / parallel arrays, or the manual binary search loop.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1146. Snapshot Array` | Not in repo | Nearly identical design pattern: stores append-only `(snap_id, val)` histories per index and answers historical queries with upper-bound binary search. |
| `34. Find First and Last Position of Element in Sorted Array` | Not in repo | Practices the exact lower-bound / upper-bound (`[left, right)`) binary search templates used here. |
| `704. Binary Search` | `run 704` | Exact-match binary search baseline; contrasts directly with `TimeMap`'s predecessor (`<=`) search where the queried timestamp may not exist in the array. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Which constraint allows `set` to run in amortized `O(1)` time without sorting or using a balanced binary search tree?
2. Why must the upper-bound binary search initialize `right = len(records)` instead of `len(records) - 1`, and what does `left == 0` mean after the loop ends?
3. What subtle bug happens if you replace `records[mid][0] <= timestamp` with `records[mid][0] < timestamp`?

</details>
