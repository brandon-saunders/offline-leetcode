# Preface: 312. Burst Balloons

> **Topic:** `2d-dp` · **Difficulty:** Hard · **Core Pattern:** Interval DP (Reverse-Order / Last-Element Split)

---

## 1. Prerequisites & Core Concepts
### Interval Dynamic Programming
- **What it is:** A DP paradigm where each state represents an optimal answer over a contiguous range `(left, right)` of an array, built by combining answers from strictly smaller sub-ranges.
- **How it works:** Instead of processing elements strictly left-to-right, Interval DP solves all ranges of width `2`, then width `3`, and so on up to the full array. For each range `(left, right)`, we pick a pivot index `last` inside the range that splits it into two independent sub-ranges `(left, last)` and `(last, right)`.
- **Key operations & costs:**
  - Number of states `(left, right)` over a padded array of length `n + 2`: `O(n²)`
  - Transitions per state (trying every interior split `last`): `O(n)`
  - Total time: `O(n³)` · Total space: `O(n²)`
- **Python toolkit:**
```python
from functools import cache  # Optional: memoizes top-down dp(left, right) cleanly
```
  - For the bottom-up table, only Python built-ins are needed: `values = [1] + nums + [1]` pads both boundaries without mutating `nums`, and `[[0] * size for _ in range(size)]` allocates independent rows (never `[[0] * size] * size`, which aliases rows).
  - If writing the top-down version first to verify the recurrence, `@cache` automatically memoizes `(left, right)` tuples in `O(1)` average lookup time.

---

## 2. Problem Reframing
- **In plain English:** You have a row of numbered balloons and must burst all of them in some order. Bursting a balloon yields the product of its own value and its two nearest remaining neighbors (treating out-of-bounds ends as `1`), and removing it causes those two neighbors to become adjacent. Find the maximum total coins you can collect.
- **Input → Output:** An integer array `nums` of length `n` (`0 <= nums[i] <= 100`) → a single non-negative integer representing the maximum total coins obtainable across all `n!` burst orders.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "choosing the order" + "removing a balloon makes its two remaining neighbors adjacent" | Local choices alter neighbor relationships; breaking the array at the *last* action decouples subproblems into independent intervals. |
| `1 <= n <= 300` | `O(n³)` is right in the sweet spot (`300³ = 2.7 × 10⁷` lightweight operations, ~half that because `left < right`), whereas `O(2ⁿ)` or `O(n!)` is impossible. |
| Score of an action depends on two boundary endpoints (`left * x * right`) | Open-interval DP `dp[left][right]` naturally keeps the two boundary values fixed while everything strictly between them is resolved. |

**What this rules out:**
- **Greedy selection:** Local coin payoffs interact across future merges; neither bursting the smallest balloon nor grabbing the largest immediate product is globally optimal.
- **Standard prefix/suffix 1D DP:** Knowing the best score for `nums[0..i]` does not tell you what neighbor sits to the right of `i` when balloons are popped in arbitrary order.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Either (a) greedily burst the smallest balloon or the one giving the largest immediate coins, or (b) write recursive DP choosing which balloon `k` to burst *first*.
- **Counterexample / Bottleneck:**
  - **Greedy "burst smallest first" fails** on `nums = [2, 4, 2]`: bursting a `2` first gives `1*2*4 = 8` → `[4, 2]`, then `4*2*1 = 8` → `[4]`, then `1*4*1 = 4` (total `20`). Bursting `4` first gives `2*4*2 = 16` → `[2, 2]`, then `1*2*2 = 4` → `[2]`, then `2` (total `22`).
  - **Greedy "highest immediate product" fails** on `nums = [3, 1, 5, 8]`: immediate payoffs are `[3, 15, 40, 40]`; bursting `5` first gives `40`, then `1` (`24`), then `3` (`24`), then `8` (`8`) for total `96`, far below the optimal `167`.
  - **DP choosing the *first* burst fails to decompose:** If you burst `nums[k]` first, `nums[k - 1]` and `nums[k + 1]` become adjacent, so the left half and right half now depend on each other's surviving elements — forcing `O(2ⁿ)` subset states instead of `O(n²)` intervals.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Flip time backward! Instead of asking *"which balloon do we burst first?"*, ask *"which balloon `last` is the **very last** one burst strictly inside the open interval `(left, right)`?"* Because `last` stays alive until every other balloon in `(left, right)` is gone, it acts as an immovable wall separating `(left, last)` from `(last, right)`. Neither side ever interacts with the other, and when `last` is finally burst, its surviving neighbors are guaranteed to be `values[left]` and `values[right]`.
- **State / Invariant:**
  - Pad the array as `values = [1] + nums + [1]` (length `size = n + 2`), where indices `0` and `size - 1` are virtual sentinel balloons that are never burst.
  - `dp[left][right]` = maximum coins obtainable by bursting **every balloon strictly between** indices `left` and `right` (assuming `values[left]` and `values[right]` remain unburst throughout).
  - Base case: whenever `right - left <= 1`, there are no balloons strictly between `left` and `right`, so `dp[left][right] = 0`.
- **Transition / Progression:**
  - For each candidate `last` in `range(left + 1, right)`:
    `candidate = dp[left][last] + dp[last][right] + values[left] * values[last] * values[right]`.
  - Because `(left, last)` and `(last, right)` both have strictly smaller width than `(left, right)`, filling `dp` by increasing `width = right - left` from `2` up to `size - 1` guarantees every subproblem is already solved when needed.

---

## 6. Visual Dry Run
Input: `nums = [3, 1, 5, 8]` → `values = [1, 3, 1, 5, 8, 1]` (indices `0..5`, `size = 6`).

```text
width = 2 (single interior balloon; subintervals have width 1 -> value 0):
  (0,2) last=1 (val 3): 0 + 0 + 1*3*1 =  3   => dp[0][2] =  3
  (1,3) last=2 (val 1): 0 + 0 + 3*1*5 = 15   => dp[1][3] = 15
  (2,4) last=3 (val 5): 0 + 0 + 1*5*8 = 40   => dp[2][4] = 40
  (3,5) last=4 (val 8): 0 + 0 + 5*8*1 = 40   => dp[3][5] = 40

width = 3 (two interior balloons):
  (0,3): last=1 -> 0 + dp[1][3](15) + 1*3*5(15) =  30  <-- best
         last=2 -> dp[0][2](3) + 0  + 1*1*5(5)  =   8
         => dp[0][3] = 30
  (1,4): last=2 -> 0 + dp[2][4](40) + 3*1*8(24) =  64
         last=3 -> dp[1][3](15) + 0 + 3*5*8(120)= 135  <-- best
         => dp[1][4] = 135
  (2,5): last=3 -> 0 + dp[3][5](40) + 1*5*1(5)  =  45
         last=4 -> dp[2][4](40) + 0 + 1*8*1(8)  =  48  <-- best
         => dp[2][5] = 48

width = 4:
  (0,4): max(last=1: 0+135+24=159, last=2: 3+40+8=51, last=3: 30+0+40=70) => 159
  (1,5): max(last=2: 0+48+3=51,  last=3: 15+40+15=70, last=4: 135+0+24=159) => 159

width = 5 (full padded interval (0,5)):
  last=1 (val 3): 0   + dp[1][5](159) + 1*3*1(3) = 162
  last=2 (val 1): 3   + dp[2][5](48)  + 1*1*1(1) =  52
  last=3 (val 5): 30  + dp[3][5](40)  + 1*5*1(5) =  75
  last=4 (val 8): 159 + 0             + 1*8*1(8) = 167  <-- winner!

Answer: dp[0][5] = 167  (corresponds to bursting 1 -> 5 -> 3 -> 8)
```

---

## 7. Implementation Blueprint
1. **Initialize:** Build `values = [1] + nums + [1]` with `size = len(values)`, and allocate a `size × size` table `dp` filled with `0`s (so all empty intervals with `right - left <= 1` already equal `0`).
2. **Outer loops (interval enumeration):** Loop `width` from `2` to `size - 1`, and for each `width`, loop `left` from `0` to `size - width - 1`, setting `right = left + width`.
3. **Transition (choose last balloon):** Initialize `best = 0`. Loop `last` from `left + 1` to `right - 1`, compute `values[left] * values[last] * values[right] + dp[left][last] + dp[last][right]`, and keep the maximum. Store `dp[left][right] = best`.
4. **Finalize:** Return `dp[0][size - 1]` (or `dp[0][-1]`), representing all original balloons strictly between the two sentinel `1`s.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single balloon (`nums = [k]`): `values = [1, k, 1]`, `size = 3`, only `width = 2`, `(left, right) = (0, 2)`, `last = 1` → returns `1 * k * 1 = k`.
  - Zero-value balloons (`0 <= nums[i] <= 100`): Zeros are allowed and produce `0` coins when burst (and `0` for neighbors if still alive). Keeping them in `values` handles them automatically without special cases.
- **Implementation traps:**
  - **Open vs. closed interval confusion:** With open intervals `(left, right)`, `last` ranges strictly inside `range(left + 1, right)`, and subintervals are `(left, last)` and `(last, right)` — **not** `(left, last - 1)` and `(last + 1, right)`, because `last` itself serves as the unburst boundary for both subproblems.
  - **Wrong product neighbors:** When bursting `last` last inside `(left, right)`, its neighbors are `values[left]` and `values[right]` — **not** `values[last - 1]` and `values[last + 1]`, which were already burst earlier.
  - **Wrong loop order:** Iterating `left` ascending and `right` ascending fails because `dp[last][right]` requires a *larger* `left` index; always iterate by increasing `width` (or `left` descending, `right` ascending).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1039. Minimum Score Triangulation of Polygon` | Not in repo | Nearly identical `O(n³)` interval DP: picking vertex `k` inside `(i, j)` splits into `(i, k)` + `(k, j)` + `values[i] * values[k] * values[j]`, minimizing instead of maximizing. |
| `1000. Minimum Cost to Merge Stones` | Not in repo | Interval DP over contiguous subarrays where the cost of a range is paid when its sub-ranges finally merge together. |
| `516. Longest Palindromic Subsequence` | Not in repo | Uses the same interval-width DP progression over `(left, right)`, but transitions in `O(1)` at the endpoints rather than scanning an interior split `last`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does choosing which balloon to burst *last* inside `(left, right)` make the left and right subproblems independent, whereas choosing which balloon to burst *first* does not?
2. When `last` is burst inside the open interval `(left, right)`, which two indices provide its neighbor values, and what are the exact index bounds of its two subproblems?
3. Why must we pad `nums` with `1` on both ends, and in what order must `(left, right)` states be filled in the bottom-up table?

</details>
