# Preface: 239. Sliding Window Maximum

> **Topic:** `sliding-window` · **Difficulty:** Hard · **Core Pattern:** Monotonic Decreasing Deque (Fixed-Size Sliding Window)

---

## 1. Prerequisites & Core Concepts

### Fixed-Size Sliding Window
- **What it is:** A contiguous subarray `[left, right]` of fixed length `k` that advances one index at a time across an array of length `n`, producing `n - k + 1` windows.
- **How it works:** Instead of rebuilding window state from scratch at every position, each shift performs two incremental updates: one element enters at `right`, and one element expires at `right - k`.
- **Key operations & costs:** Advancing the window boundaries is `O(1)` per step; overall time depends on how quickly the auxiliary data structure can insert, expire, and query the window maximum.

### Monotonic Decreasing Deque
- **What it is:** A double-ended queue storing *indices* whose corresponding values in `nums` are kept in strictly decreasing order from front to back.
- **How it works:** Because the deque supports `O(1)` pops at *both* ends, it solves two opposite problems simultaneously: the front evicts indices that have slid out of the window (oldest first), while the back evicts smaller or equal values that are permanently dominated by the newly arriving element.
- **Key operations & costs:**
  - `append(x)` (push back): `O(1)`
  - `pop()` (evict dominated back): `O(1)`
  - `popleft()` (evict expired front): `O(1)`
  - `d[0]` / `d[-1]` (peek front / back): `O(1)`
  - Amortized cost across all `n` elements: `O(n)` total, because each index is pushed once and popped at most once.
- **Python toolkit:**
```python
from collections import deque
```
  - Use `deque()` rather than a Python `list` because `list.pop(0)` is `O(k)`, whereas `deque.popleft()` is `O(1)`.
  - Store **indices** (not raw values) inside the deque so you can test both window expiration (`candidates[0] <= right - k`) and value dominance (`nums[candidates[-1]] <= value`).
  - Use built-in `enumerate(nums)` to unpack `(right, value)` cleanly on each step.

---

## 2. Problem Reframing
- **In plain English:** Slide a fixed frame of width `k` across an integer array one index at a time, and record the largest number visible inside the frame at every valid position.
- **Input → Output:** Given `nums` (`list[int]`) and window size `k` (`int`), return a `list[int]` of length `len(nums) - k + 1` where entry `i` is `max(nums[i : i + k])`. Because `1 <= k <= len(nums)`, there is always at least one valid window.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "window containing `k` consecutive entries moves ... shifting right by one" | Fixed-size sliding window over `[right - k + 1, right]` |
| `1 <= len(nums) <= 10^5` and `1 <= k <= len(nums)` | `O(n * k)` brute force hits `~2.5 * 10^9` operations when `k = n / 2` (TLE); need `O(n)` or `O(n log n)` |
| "Return the maximum entry in every window" (an extremum, not an arbitrary rank) | Older elements smaller than a newer element can *never* become the maximum again -> monotonic deque dominance pruning |
| Negative numbers allowed (`-10^4 <= nums[i] <= 10^4`) | Never initialize max trackers to `0`; compare array elements directly via stored indices |

**What this rules out:**
- **Plain sliding window with a single `cur_max` variable:** Adding a new element updates `cur_max` in `O(1)`, but when `cur_max` exits the left edge, you have no way to know the *next* largest element without rescanning `O(k)`.
- **One-ended monotonic stack:** A stack only pops from the back, so it cannot drop expired indices sitting at the front once they fall past `right - k`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Recompute `max(nums[i : i + k])` for every window, or maintain a max-heap of `(-val, idx)` with lazy deletion.
- **Counterexample / Bottleneck:**
  - *Direct `max()` per window:* On `nums = [1, 2, ..., 100000]` with `k = 50000`, there are `50,001` windows and each scan touches `50,000` elements — roughly `2.5 * 10^9` comparisons (`O(n * k)`), which times out.
  - *Max-heap with lazy deletion:* Works in `O(n log n)` time and `O(n)` space, because a strictly decreasing input like `[100000, 99999, ..., 1]` keeps the largest element on top for `k` steps while stale smaller entries pile up inside the heap. The monotonic deque eliminates the `log n` factor and caps auxiliary space at `O(k)`.
  - *Tracking only `(max_val, second_max_val)`:* Breaks immediately on `nums = [5, 4, 3, 2, 1], k = 3` — once `5` and `4` expire in consecutive windows, you also needed `3`, `2`, etc. You need the entire chain of future-relevant decreasing candidates.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Suppose index `i < j` are both inside the current window, and `nums[i] <= nums[j]`. Index `i` is strictly worse than `j` in *every* way: it has a smaller (or equal) value **and** it will expire from the window earlier than `j`. Therefore `i` can never be the maximum of the current window or any future window — delete it immediately and permanently.
- **State / Invariant:** After processing index `right`, the deque `candidates` guarantees three properties:
  1. **In-window:** Every index `idx` in `candidates` satisfies `right - k < idx <= right`.
  2. **Order:** Indices increase strictly from front to back (`candidates[0] < candidates[1] < ...`).
  3. **Strict value decrease:** `nums[candidates[0]] > nums[candidates[1]] > ... > nums[candidates[-1]]`.
  - Consequence: `candidates[0]` is always the index of the maximum element in the current window.
- **Transition / Progression:** As `right` advances from `0` to `n - 1`, first evict any expired index from the front (`candidates[0] <= right - k`), then evict all dominated indices from the back (`nums[candidates[-1]] <= nums[right]`), and append `right`. Once `right >= k - 1`, the first full window has formed, so `nums[candidates[0]]` is appended to the answer on every step.

---

## 6. Visual Dry Run
Input: `nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3`

```text
right | val | Window [L..R]  | Pop Front (<= R-k) | Pop Back (<= val)     | Deque idx (vals)       | Output
------+-----+----------------+--------------------+-----------------------+------------------------+-------
  0   |  1  | [1]            | -                  | -                     | [0] (1)                | -
  1   |  3  | [1, 3]         | -                  | pop 0 (1<=3)          | [1] (3)                | -
  2   | -1  | [1, 3, -1]     | -                  | -                     | [1, 2] (3, -1)         | 3
  3   | -3  | [3, -1, -3]    | -                  | -                     | [1, 2, 3] (3, -1, -3)  | 3
  4   |  5  | [-1, -3, 5]    | popleft 1 (1<=1)*  | pop 3 (-3), pop 2 (-1)| [4] (5)                | 5
  5   |  3  | [-3, 5, 3]     | -                  | -                     | [4, 5] (5, 3)          | 5
  6   |  6  | [5, 3, 6]      | -                  | pop 5 (3), pop 4 (5)  | [6] (6)                | 6
  7   |  7  | [3, 6, 7]      | -                  | pop 6 (6)             | [7] (7)                | 7
```

*Key decision at `right = 4` (`val = 5`):* Index `1` (value `3`) was the previous maximum, and it now falls outside `[2..4]` (`1 <= 4 - 3`), so `popleft()` evicts it first. Then `5` dominates both `-3` and `-1` from the back, clearing the deque down to `[4]`.

Final output: `[3, 3, 5, 5, 6, 7]`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty `deque` (`candidates`) to store indices and an empty list (`answer`) for window maxima.
2. **Main loop:** Iterate `right, value` over `enumerate(nums)`.
3. **Update / Transition:**
   - **Expire front:** While `candidates` is non-empty and `candidates[0] <= right - k`, pop from the left (`popleft`). (In fact at most one index expires per step, so `if` also works, though `while` makes the invariant self-enforcing.)
   - **Prune dominated back:** While `candidates` is non-empty and `nums[candidates[-1]] <= value`, pop from the right (`pop`).
   - **Insert current:** Append `right` to the back of `candidates`.
   - **Record maximum:** If `right >= k - 1`, append `nums[candidates[0]]` to `answer`.
4. **Finalize:** Return `answer` after the loop finishes.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `k = 1`: Every element is its own window; the deque stays at size 1 and returns a copy of `nums`.
  - `k = len(nums)`: Only one window exists (`right == k - 1` triggers on the final index); returns `[max(nums)]`.
  - **All equal values** (e.g., `[5, 5, 5, 5], k = 2`): Using `<=` (not `<`) when popping from the back keeps the newer duplicate and prevents the deque from filling unnecessarily, while still preserving the exact maximum.
  - **Strictly decreasing array** (e.g., `[5, 4, 3, 2, 1], k = 3`): Nothing ever pops from the back; the deque reaches its maximum size `k` and relies entirely on front expiration.
- **Implementation traps:**
  - **Storing values instead of indices:** If you store values in the deque, you cannot tell whether a duplicate value at the front has actually exited the window or is a newer copy still inside `[right - k + 1, right]`.
  - **Wrong expiration boundary:** The leftmost valid index is `right - k + 1`, so an index is expired when `idx <= right - k` (equivalently `idx < right - k + 1`). Writing `idx < right - k` leaves a stale maximum in the deque for one extra step.
  - **Recording before the first full window:** Only append to `answer` once `right >= k - 1`, otherwise the output will contain `k - 1` extra prefix maxima.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit` | Not in repo | Uses *two* monotonic deques (decreasing for max, increasing for min) inside a variable-size sliding window instead of a fixed width `k`. |
| `480. Sliding Window Median` | Not in repo | Fixed-size sliding window asking for the median instead of the maximum; dominance pruning no longer works, so it switches to dual heaps with lazy deletion. |
| `739. Daily Temperatures` | `run 739` | Uses a one-ended monotonic stack with the same dominance-pruning logic, but without a sliding window expiration boundary at the front. |
| `84. Largest Rectangle in Histogram` | `run 84` | Applies monotonic dominance pruning to find nearest smaller boundaries in `O(n)` total time. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is it safe to pop an older element from the back of the deque when its value is `<=` the newly arriving element, and why must the deque store *indices* instead of values?
2. What exact condition determines that `candidates[0]` has expired from the window ending at `right`, and at what value of `right` do you start recording answers?
3. Why is the total runtime `O(n)` even though there are `while` loops nested inside the `for` loop?

</details>
