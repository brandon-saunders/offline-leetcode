# Preface: 300. Longest Increasing Subsequence

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** Patience Sorting (Greedy Tails + Binary Search)

---

## 1. Prerequisites & Core Concepts
### 1D DP vs. Greedy Tail Compression (Patience Sorting)
- **What it is:** A classic DP problem that starts with an `O(n^2)` recurrence (`dp[i]` = longest increasing subsequence ending at `i`) and upgrades to `O(n log n)` by compressing all subsequences of the same length into a single best representative: their **smallest possible ending value**.
- **How it works:** Maintain an array `tails` where `tails[k]` is the minimum tail of *any* strictly increasing subsequence of length `k + 1` seen so far. Because a longer strictly increasing subsequence cannot end with a value smaller than or equal to the best tail of a shorter one, `tails` is **always strictly sorted ascending**. That sortedness unlocks binary search (`bisect_left`) for every incoming number.
- **Key operations & costs:**

| Operation | Cost | Notes |
| --- | --- | --- |
| Find first `tails[idx] >= num` via `bisect_left` | `O(log n)` | Works because `tails` is strictly increasing |
| Append `num` (extends LIS length by `1`) | `O(1)` amortized | Happens when `idx == len(tails)` |
| Overwrite `tails[idx] = num` | `O(1)` | Shrinks the best tail for length `idx + 1` |
| Full pass over `nums` | `O(n log n)` time, `O(n)` space | Optimal; beats `O(n^2)` DP follow-up |

### Binary Search (`bisect_left`)
- **What it is:** Lower-bound binary search on a sorted list — finds the leftmost index where inserting `x` preserves sorted order (equivalently, the first index `idx` with `tails[idx] >= x`).
- **How it works:** Halves the search interval each step in `O(log k)` comparisons (`k = len(tails)`). Choosing `bisect_left` (not `bisect_right`) is critical for **strictly** increasing subsequences: if `x` equals an existing tail, `bisect_left` lands on that exact slot and replaces it with itself (no length gain), whereas `bisect_right` would wrongly treat equal values as increasing.
- **Python toolkit:**
```python
from bisect import bisect_left
```
  - `idx = bisect_left(tails, num)` returns `len(tails)` when `num` is strictly greater than every element in `tails`, and otherwise returns the smallest index where `tails[idx] >= num`.
  - Keep `tails` as a plain Python `list`; never insert in the middle (which is `O(n)`) — only `append` at the end or overwrite `tails[idx]` in place (`O(1)`).

---

## 2. Problem Reframing
- **In plain English:** Given an integer array, delete zero or more elements (keeping the relative order of what remains) so the remaining sequence strictly increases from left to right, and return the maximum possible length.
- **Input → Output:** Given `nums: list[int]` (`1 <= len(nums) <= 2500`), return an `int` (`>= 1`) representing the length of the longest strictly increasing subsequence. Equal consecutive elements are **not** allowed (`[7, 7, 7]` → `1`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "longest **strictly increasing subsequence**" (non-contiguous, order-preserving) | Classic LIS structure: either `O(n^2)` `dp[i]` or `O(n log n)` `tails` + `bisect_left` |
| `1 <= len(nums) <= 2500` + Follow-up: "Can you achieve `O(n log n)` time?" | `O(n^2)` (~`3.1 * 10^6` pairs) passes, but the follow-up directly asks for the `tails` + binary search optimization |
| "equal consecutive chosen values are not strictly increasing" | Requires strict `<` in `O(n^2)` DP and `bisect_left` (not `bisect_right`) in `O(n log n)` |
| `-10^4 <= nums[i] <= 10^4` | Values can be negative or duplicated; never assume `nums[i] > 0` or initialize sentinels to `0` |

**What this rules out:**
- **Sliding window / two pointers:** Subsequences are *not* contiguous, so dropping elements from the left does not preserve a single window property.
- **Sorting `nums` first:** Sorting destroys original index order, which is required for a subsequence.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. *Greedy left-to-right build:* Start with `nums[0]` and append any later element strictly greater than the last picked element.
  2. *Unmemoized include/skip DFS:* Branch on whether to include each element (`O(2^n)`).
  3. *Stopping at `O(n^2)` DP:* Works for `n = 2500`, but fails the `O(n log n)` follow-up (and times out on larger LIS variants like `n = 10^5`).
- **Counterexample / Bottleneck:**
  - **Greedy fails on Example 1 (`nums = [10, 9, 2, 5, 3, 7, 101, 18]`):** Picking `10` first locks out `9, 2, 5, 3, 7`, leaving only `[10, 101]` (length `2`) instead of `[2, 3, 7, 101]` (length `4`).
  - **Plain DFS blows up:** `O(2^n)` recursion times out for `n > 30`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Between two increasing subsequences of the *same* length (say `[2, 5]` and `[2, 3]`), the one with the **smaller ending value** (`3`) is strictly better — any future number that can extend `5` can also extend `3`, plus `3` can also accept `4` and `5`. So for each length `L`, we only ever need to remember the single smallest ending value `tails[L - 1]`.
- **State / Invariant:** After processing a prefix of `nums`:
  - `tails[k]` = the smallest possible ending value of any strictly increasing subsequence of length `k + 1` formed from the elements seen so far.
  - `tails` is always **strictly increasing**: `tails[0] < tails[1] < ... < tails[m - 1]`.
  - `len(tails)` = the length of the longest strictly increasing subsequence seen so far.
- **Transition / Progression:** For each `num` in `nums`, find `idx = bisect_left(tails, num)`:
  - If `idx == len(tails)`, `num` is strictly larger than every existing tail, so it extends the longest subsequence by `1`: append `num`.
  - Otherwise, `tails[idx - 1] < num <= tails[idx]` (when `idx > 0`), so `num` can form a valid length-`idx + 1` subsequence with an equal-or-smaller tail: overwrite `tails[idx] = num`.
  - **Crucial subtlety:** `tails` preserves the exact **length**, NOT necessarily an actual valid subsequence in original index order! (E.g., on `[10, 20, 5]`, `tails` ends as `[5, 20]`, whose length `2` is exact even though `5` appeared after `20`.)

---

## 6. Visual Dry Run
Tracing Example 1: `nums = [10, 9, 2, 5, 3, 7, 101, 18]`

```text
Step | num | tails before     | bisect_left(tails, num) | Action            | tails after
-----+-----+------------------+-------------------------+-------------------+------------------
  0  |  10 | []               | idx = 0 (== len)        | append 10         | [10]
  1  |   9 | [10]             | idx = 0                 | replace tails[0]  | [9]
  2  |   2 | [9]              | idx = 0                 | replace tails[0]  | [2]
  3  |   5 | [2]              | idx = 1 (== len)        | append 5          | [2, 5]
  4  |   3 | [2, 5]           | idx = 1                 | replace tails[1]  | [2, 3]
  5  |   7 | [2, 3]           | idx = 2 (== len)        | append 7          | [2, 3, 7]
  6  | 101 | [2, 3, 7]        | idx = 3 (== len)        | append 101        | [2, 3, 7, 101]
  7  |  18 | [2, 3, 7, 101]   | idx = 3                 | replace tails[3]  | [2, 3, 7, 18]

Final Answer: len(tails) = 4
```

- **Key decision at Step 4 (`num = 3`):** `3` cannot extend `[2, 5]` to length `3`, so it replaces `5` at `tails[1]`. Keeping length `2` ending in `3` leaves more room for future values (like `4` or `5`) while never shrinking `len(tails)`.
- **Key decision at Step 7 (`num = 18`):** Replaces `101` at `tails[3]` so any later element in `19..100` could extend the length-`4` subsequence to length `5`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty list `tails = []`.
2. **Main loop:** Iterate `num` through `nums` from left to right.
3. **Update / Transition:**
   - Compute `idx = bisect_left(tails, num)`.
   - If `idx == len(tails)`, append `num` to `tails`.
   - Else, overwrite `tails[idx] = num`.
4. **Finalize:** Return `len(tails)`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single element (`[42]` → `1`): appends once, returns `1`.
  - All equal elements (`[7, 7, 7, 7]` → `1`): `bisect_left([7], 7)` returns `0` every time, overwriting `tails[0] = 7` without growing `tails`.
  - Strictly decreasing (`[5, 4, 3, 2, 1]` → `1`): every element replaces `tails[0]`, final `tails = [1]`, returns `1`.
  - Negative numbers (`[-5, -2, -1]` → `3`): `tails` starts empty (no `0` sentinel), so negative values work seamlessly.
- **Implementation traps:**
  - **Using `bisect_right` instead of `bisect_left`:** `bisect_right([7], 7)` returns `1`, appending a duplicate `7` and computing the Longest *Non-Decreasing* Subsequence instead of *Strictly Increasing*.
  - **Assuming `tails` is an actual LIS:** Overwriting an earlier slot (as in `[10, 20, 5]` → `[5, 20]`) does not preserve element order; if a problem asks to *reconstruct* the actual subsequence, you must also store predecessor pointers.
  - **Using `tails.insert(idx, num)` instead of `tails[idx] = num`:** Inserting shifts elements (`O(n)`) and inflates `len(tails)` falsely — you must *replace* the tail for length `idx + 1`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `673. Number of Longest Increasing Subsequence` | Not in repo | Extends the `O(n^2)` LIS DP by maintaining both `length[i]` and `count[i]` at every index. |
| `354. Russian Doll Envelopes` | Not in repo | 2D LIS: sort width ascending and height descending, then run this exact `O(n log n)` `tails` + `bisect_left` on heights. |
| `329. Longest Increasing Path in a Matrix` | `run 329` | Strictly increasing path in a 2D grid (adjacent cells instead of arbitrary subsequence), solved with DFS + memoization. |
| `1143. Longest Common Subsequence` | `run 1143` | Classic subsequence DP over two sequences rather than one array with a strict ordering constraint. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. What exact invariant does `tails[k]` maintain, and why is `tails` guaranteed to stay strictly sorted?
2. Why must you use `bisect_left` rather than `bisect_right` for a *strictly* increasing subsequence?
3. Give a 3-element input where the final `tails` array is NOT a valid subsequence of `nums`, and explain why `len(tails)` is still the exact answer.

</details>
