# Preface: 198. House Robber

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** 1D Take-or-Skip DP (Space-Optimized Rolling State)

---

## 1. Prerequisites & Core Concepts
### 1D Linear Dynamic Programming (Take-or-Skip Recurrence)
- **What it is:** A sequential decision-making technique where each position faces a binary choice — *include* the current element (respecting a cooldown/adjacency constraint) or *skip* it — and optimal substructure lets us build the global best from smaller prefixes.
- **How it works:** Instead of re-exploring overlapping suffixes recursively in `O(2^n)` time, we define `dp[i]` as the best achievable total using only the first `i` elements. Because `dp[i]` depends exclusively on the immediately preceding two states (`dp[i - 1]` and `dp[i - 2]`), the entire `O(n)` table collapses into two rolling integer variables (`two_back` and `previous`), achieving `O(1)` space.
- **Key operations & costs:**

| Operation | Cost | Notes |
| --- | --- | --- |
| Compute `current = max(previous, two_back + value)` | `O(1)` | Compares skipping vs. robbing current house |
| Shift rolling window `(two_back, previous) = (previous, current)` | `O(1)` | Advances state without storing prior DP entries |
| Full pass over `nums` | `O(n)` time, `O(1)` space | Single left-to-right sweep |

- **Python toolkit:** No standard-library imports are needed — this problem uses only Python built-ins:
  - `max(a, b)` cleanly expresses the skip-vs-take choice at each house.
  - Tuple unpacking (`two_back, previous = previous, current`) shifts both rolling states in one atomic step without a temporary variable.
  - Iterating directly with `for value in nums:` avoids index arithmetic and handles all lengths (`n >= 1`) uniformly.

---

## 2. Problem Reframing
- **In plain English:** Given a row of non-negative numbers, pick a subset of positions with the largest possible sum such that no two chosen positions are directly adjacent.
- **Input → Output:** Given `nums: list[int]` (`1 <= len(nums) <= 100`, all `nums[i] >= 0`), return an `int` representing the maximum sum of a non-adjacent subset. If all houses hold `0`, the answer is `0`; if there is one house, return `nums[0]`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "greatest total" + "without selecting neighboring houses" | Optimization over a linear sequence with a local exclusion constraint → classic 1D take-or-skip DP |
| `1 <= len(nums) <= 100` | Exponential `O(2^n)` recursion (`2^100` calls) will TLE immediately; `O(n)` DP runs in nanoseconds |
| `0 <= nums[i] <= 400` | Non-negative values mean taking an extra valid house never hurts, and empty prefix base cases safely start at `0` |
| Choice at index `i` only restricts index `i - 1` | Fixed lookback of `2` steps → DP table compresses to `O(1)` rolling state |

**What this rules out:**
- **Parity / alternating sums (odd vs. even indices):** An optimal selection may legitimately skip *two* houses in a row to reach a larger value (e.g., `[2, 1, 1, 2]`).
- **Greedy largest-first selection:** Picking the single largest house can block two neighboring houses whose combined value is strictly greater.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. *Odd vs. even parity check:* Sum all even-indexed houses, sum all odd-indexed houses, and take the max.
  2. *Greedy highest-value first:* Repeatedly rob the richest available house and cross out its neighbors.
  3. *Unmemoized DFS:* Branch into `skip(i + 1)` vs. `nums[i] + rob(i + 2)`.
- **Counterexample / Bottleneck:**
  - **Parity fails on `nums = [2, 1, 1, 2]`:** Even indices (`0, 2`) give `2 + 1 = 3`; odd indices (`1, 3`) give `1 + 2 = 3`. The true optimum skips both middle houses (`0, 3`) for `2 + 2 = 4`.
  - **Greedy fails on `nums = [6, 7, 6]`:** Greedy grabs `7`, locking out both `6`s for a total of `7`, whereas taking indices `0` and `2` yields `6 + 6 = 12`.
  - **Plain DFS blows up:** At `n = 100`, overlapping subproblems cause `O(2^n)` (~Fibonacci `F_100`) calls and immediate TLE.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** At house `i`, you do *not* need to remember which exact subset of earlier houses was robbed — only the maximum loot achievable from the prefix ending at `i - 1` and the prefix ending at `i - 2`.
- **State / Invariant:** Before processing house `i` (with money `value = nums[i]`):
  - `previous` = maximum loot obtainable from houses `0..i-1` (whether or not house `i - 1` was robbed).
  - `two_back` = maximum loot obtainable from houses `0..i-2`.
- **Transition / Progression:** At house `i`, you have two mutually exclusive options:
  1. **Skip house `i`:** Your best total remains `previous`.
  2. **Rob house `i`:** You cannot rob house `i - 1`, so you add `value` to `two_back`.
  - Therefore `current = max(previous, two_back + value)`.
  - Shift the rolling window forward: `two_back` becomes the old `previous`, and `previous` becomes `current`. Processing strictly left-to-right guarantees both dependencies are already finalized.

---

## 6. Visual Dry Run
Tracing Example 2: `nums = [2, 7, 9, 3, 1]`

```text
Step | House (val) | two_back | previous | Skip (prev) | Rob (two_back + val) | current | Decision
-----+-------------+----------+----------+-------------+----------------------+---------+-----------------
init |     —       |    0     |    0     |      —      |          —           |    —    | empty prefix = 0
  0  |  i=0 (2)    |    0     |    0     |      0      |        0 + 2 = 2     |    2    | Rob house 0
  1  |  i=1 (7)    |    0     |    2     |      2      |        0 + 7 = 7     |    7    | Rob house 1
  2  |  i=2 (9)    |    2     |    7     |      7      |        2 + 9 = 11    |   11    | Rob house 2 (+0)
  3  |  i=3 (3)    |    7     |   11     |     11      |        7 + 3 = 10    |   11    | Skip house 3
  4  |  i=4 (1)    |   11     |   11     |     11      |       11 + 1 = 12    |   12    | Rob house 4
```

- **Key decision at `i = 3` (`val = 3`):** Robbing house `3` gives `7 + 3 = 10`, which loses to keeping `previous = 11` (from houses `0` and `2`). Skipping sets both `two_back` and `previous` to `11` entering `i = 4`, allowing house `4` (`val = 1`) to legally stack onto `11` for `12` (`2 + 9 + 1`).

---

## 7. Implementation Blueprint
1. **Initialize:** Set two rolling variables `two_back = 0` and `previous = 0` (representing the best totals for `-2` and `-1` houses).
2. **Main loop:** Iterate `value` through each element of `nums` from left to right.
3. **Update / Transition:**
   - Compute `current` as the larger of `previous` (skip) and `two_back + value` (rob).
   - Advance the window: assign `two_back = previous` and `previous = current`.
4. **Finalize:** Return `previous` (which holds the best total across all `n` houses).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single house (`[5]` → `5`): loop runs once; `current = max(0, 0 + 5) = 5`, returns `5`. No special-case guard required.
  - Two houses (`[5, 2]` → `5`, `[2, 5]` → `5`): rolling loop naturally picks `max(nums[0], nums[1])`.
  - All zeros (`[0, 0, 0]` → `0`): stays `0` throughout.
- **Implementation traps:**
  - **Overwriting `previous` before saving it into `two_back`:** Doing `previous = max(previous, two_back + value)` followed by `two_back = previous` makes both variables equal to `current`, letting adjacent houses be robbed on the next iteration! Always compute `current` first or use simultaneous tuple assignment.
  - **Forgetting `dp[i]` is non-decreasing:** Because `previous` already means "best up to `i - 1`, *whether or not `i - 1` was robbed*", you do NOT need a separate `best` tracker — `previous` at the end is guaranteed to be the global maximum.
  - **Off-by-one when using a DP array:** If you write the tabulated `dp` array of size `n + 1`, remember `dp[k]` corresponds to the first `k` houses, so house `k` has value `nums[k - 1]`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `213. House Robber II` | `run 213` | Wraps the street into a circle; solved by running this exact linear DP twice (excluding first vs. last house). |
| `740. Delete and Earn` | Not in repo | Aggregates duplicate values into point buckets, turning adjacent integer values into a direct House Robber array. |
| `746. Min Cost Climbing Stairs` | `run 746` | Same 2-step rolling 1D DP window (`two_back`, `previous`), minimizing step cost instead of maximizing loot. |
| `309. Best Time to Buy and Sell Stock with Cooldown` | `run 309` | Generalizes the "one-step cooldown after an action" rule into a multi-state DP machine. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Give a 4-element input that breaks the "sum even indices vs. sum odd indices" heuristic, and explain why DP handles it.
2. What exact invariant do `two_back` and `previous` hold before processing house `i`?
3. Why does initializing `two_back = 0, previous = 0` allow the loop to handle `len(nums) == 1` and `len(nums) == 2` without any special-case `if` branches?

</details>
