# Preface: 416. Partition Equal Subset Sum

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** 0/1 Knapsack Subset Sum (1D Backward-Iterated Boolean DP)

---

## 1. Prerequisites & Core Concepts
### 0/1 Knapsack Subset Sum (Space-Optimized 1D DP)
- **What it is:** A boolean dynamic programming pattern that tracks which subset sums `0..target` can be formed when each input element may be used **at most once** (either taken or skipped—hence "0/1").
- **How it works:** Conceptually, a 2D table `dp[i][s]` asks whether the first `i` elements can sum to `s`, depending only on the previous row `dp[i - 1][s]` (skip) and `dp[i - 1][s - num]` (take). We compress this into a single 1D array `dp[s]` by updating sums **from right to left (`target` down to `num`)**: when computing `dp[s]`, `dp[s - num]` has not been touched in the current element's pass yet, so it still holds the previous row's value.
- **Key operations & costs:**
  - Odd-sum parity check (`sum(nums) % 2`): `O(n)` time
  - Per-element backward sweep over `target` down to `num`: `O(target)` time
  - Total DP build (`n` elements × `target` sums): `O(n · target)` time, `O(target)` space (where `target = sum(nums) // 2`)
- **Python toolkit:**
  This problem uses only Python built-ins (`list`, `sum`, `range`)—no standard-library imports are needed.
  - `range(target, num - 1, -1)` iterates `s` backwards from `target` down to `num` inclusive (and does zero iterations automatically if `num > target`).
  - **Bonus idiom (Bitset DP):** Python's arbitrary-precision `int` can pack the entire boolean array into one bitmask `reachable = 1` (bit `0` set). Each element updates all reachable sums at once via `reachable |= reachable << num`, and `(reachable >> target) & 1` checks the answer at C word-level speed (`O(n · target / w)`).

---

## 2. Problem Reframing
- **In plain English:** Determine whether we can split `nums` into two disjoint groups with the exact same total. Because the two groups together contain every element, both must equal half of the total sum—so the problem reduces to: **does any subset of `nums` sum to `total // 2`?**
- **Input → Output:** `nums: list[int]` of positive integers → `True` if a subset sums to `sum(nums) / 2` (requiring `sum(nums)` to be even), otherwise `False`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Separated into two subsets with the same sum" | Equivalent to subset sum with `target = sum(nums) // 2` (and instant `False` if `sum(nums)` is odd). |
| "Each array position must belong to exactly one subset" | Every element is chosen `0` or `1` times → **0/1 Knapsack** (not unbounded). |
| `1 <= nums.length <= 200`, `1 <= nums[i] <= 100` | `sum(nums) <= 20,000`, so `target <= 10,000`. `n · target <= 2 × 10^6` fits easily in `O(n · target)` DP, while `O(2^n)` backtracking (`2^200`) is completely infeasible. |

**What this rules out:**
- **Greedy balancing (sorting and placing each item into the lighter bucket):** Fails on simple small inputs (see Section 4).
- **Forward-iterated 1D DP (`s` from `num` to `target`):** Reuses the same element multiple times within one pass (unbounded knapsack), producing false positives.
- **Unmemoized take/skip recursion:** `O(2^n)` blows up immediately for `n` up to `200`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Greedy):** Sort `nums` descending and repeatedly add the next largest number to whichever of the two subsets currently has the smaller sum.
- **Counterexample for Greedy:**
  - Input: `nums = [5, 4, 3, 3, 3]` (total = `18`, `target = 9`).
  - **Greedy trace:** `5 -> A(5)`, `4 -> B(4)`, `3 -> B(7)`, `3 -> A(8)`, `3 -> B(10)` → subsets sum to `8` and `10` → returns **`False`**.
  - **True answer:** **`True`** — `[5, 4]` (sum `9`) and `[3, 3, 3]` (sum `9`).
- **Second trap (Forward 1D DP loop):**
  - Input: `nums = [1, 2, 5]` (total = `8`, `target = 4`).
  - If `s` iterates **forward** (`1 -> 4`) for `num = 1`, setting `dp[1] = True` immediately feeds into `dp[2]`, then `dp[3]`, then `dp[4] = True`—reusing the single `1` four times and falsely returning **`True`** (true answer is **`False`**).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Once `total = sum(nums)` is even, you don't need to track *both* subsets—choosing any subset summing to `target = total // 2` forces the complement to sum to `target` automatically. Tracking just the boolean reachability of every sum `0..target` turns an exponential subset search into a bounded table sweep.
- **State / Invariant:**
  - `dp[s]` = `True` iff some subset of the elements processed *so far* sums to `s`.
  - Base case: `dp[0] = True` (the empty subset sums to `0`); all `dp[1..target] = False`.
  - Invariant: During the pass for element `num`, iterating `s` from `target` down to `num` guarantees `dp[s - num]` still reflects reachability **before** `num` was considered, so `num` can be included at most once.
- **Transition / Progression:**
  - For each `num` in `nums`, for `s` from `target` down to `num`:
    if `dp[s - num]` is `True`, mark `dp[s] = True`.
  - Early exit: as soon as `dp[target]` becomes `True` after processing an element, return `True` immediately.

---

## 6. Visual Dry Run
Input (Example 1): `nums = [1, 5, 11, 5]` → `total = 22` (even) → `target = 11`.

```text
Init: reachable sums = {0}
      dp[0..11] = [T, F, F, F, F, F, F, F, F, F, F, F]

num | s sweep (downward) | Newly flipped to True (via s - num) | Reachable sums (<= 11)
----+--------------------+-------------------------------------+------------------------
 1  | 11 down to 1       | s=1  (dp[0]=T)                      | {0, 1}
 5  | 11 down to 5       | s=6  (dp[1]=T), s=5  (dp[0]=T)      | {0, 1, 5, 6}
11  | 11 down to 11      | s=11 (dp[0]=T)  <-- target hit!     | {0, 1, 5, 6, 11}

dp[11] is True -> early return True   ([11] vs [1, 5, 5])
```

Key decision at `num = 5`: Sweeping `s` downward checks `s = 10` *before* `dp[5]` becomes `True`, preventing `5` from pairing with itself (`5 + 5 = 10`) before the second `5` is even processed.

---

## 7. Implementation Blueprint
1. **Initialize:** Compute `total = sum(nums)`. If `total` is odd, return `False` immediately. Set `target = total // 2`, allocate boolean list `dp` of length `target + 1` filled with `False`, and set `dp[0] = True`.
2. **Main loop:** Iterate over each `num` in `nums` (outer loop). Inside, iterate `s` backwards from `target` down to `num` inclusive.
3. **Update / Transition:** If `dp[s - num]` is `True`, set `dp[s] = True`. After the inner loop for `num`, if `dp[target]` is `True`, return `True` early.
4. **Finalize:** After all elements are processed, return `dp[target]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Odd total sum (e.g., `nums = [1, 2, 3, 5]`, sum `11`, or single element `[7]`): Caught immediately by `total % 2 != 0` → `False`.
  - A single element exceeds `target` (e.g., `nums = [1, 1, 10]`, `target = 6`): `range(6, 9, -1)` is empty so `10` is safely skipped; `dp[6]` remains `False`.
  - Two identical elements `[5, 5]`: `target = 5`; first `5` sets `dp[5] = True` and returns `True`.
- **Implementation traps:**
  - **Iterating `s` forward instead of backward:** Turns 0/1 knapsack into unbounded knapsack and reuses elements multiple times in one pass.
  - **Off-by-one lower bound in `range`:** Using `range(target, num, -1)` stops at `num + 1` and misses `s == num` (which reads `dp[0]`). The stop argument must be `num - 1`.
  - **Forgetting the odd-sum check:** Integer division `11 // 2 = 5` would look for a subset summing to `5` (which `[1, 2, 3, 5]` *does* have!), falsely returning `True` when the complement sums to `6`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `494. Target Sum` | `run 494` | Reduces via algebra to 0/1 knapsack subset sum *counting* (same backward loop, summing ways instead of OR-ing booleans). |
| `698. Partition to K Equal Sum Subsets` | Not in repo | Generalizes `2` equal subsets to `k` equal subsets; 1D subset sum is no longer enough, requiring backtracking or bitmask DP. |
| `518. Coin Change II` | `run 518` | Unbounded knapsack counting—uses the exact opposite inner-loop direction (forward `s`) because items can be reused. |
| `322. Coin Change` | `run 322` | Unbounded knapsack minimization vs. 0/1 knapsack boolean reachability. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does iterating `s` backwards from `target` down to `num` prevent an element from being used twice, and what small input fails if you iterate forwards?
2. Why must you check `total % 2 != 0` before running `target = total // 2`?
3. How does the Bitset DP optimization (`reachable |= reachable << num`) encode the exact same state transition in a single Python integer?

</details>
