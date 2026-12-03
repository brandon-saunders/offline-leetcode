# Preface: 121. Best Time to Buy and Sell Stock

> **Topic:** `sliding-window` · **Difficulty:** Easy · **Core Pattern:** One-Pass Prefix Minimum (Two-Pointer / Sliding Window)

---

## 1. Prerequisites & Core Concepts

### Prefix Minimum Tracking (Sliding Window / Two-Pointer View)
- **What it is:** A single left-to-right scan that remembers the smallest value seen strictly before the current index (`min_price`) while testing each element as the right endpoint (`price`).
- **How it works:** Viewed as a sliding window `[buy, sell]`, the right pointer `sell` advances one day at a time. Whenever a new day is cheaper than `prices[buy]`, jumping `buy = sell` strictly dominates the old buy day for *every* future sell day—no earlier buy day can ever beat a lower price available today. That eliminates the inner loop entirely.
- **Key operations & costs:**
  - Single pass over `n` prices: `O(n)` time
  - Constant arithmetic (`price - min_price`) and `min`/`max` comparisons per step: `O(1)`
  - Auxiliary memory (two scalars `min_price` and `best`): `O(1)` space
- **Python toolkit:**
  This problem uses Python built-ins only—no standard-library imports are required.
  - `min(a, b)` and `max(a, b)`: cleanly express state transitions in `O(1)` time.
  - `prices[0]` as initial `min_price` (safe because constraint guarantees `len(prices) >= 1`), or `float("inf")` if generalizing to possibly empty inputs.
  - Note on slicing: iterating `for price in prices:` (or using an index / `itertools.islice`) avoids allocating a copy of `prices[1:]`, keeping auxiliary space strictly `O(1)`—even `prices[0] - prices[0] == 0` is harmless on day 0.

---

## 2. Problem Reframing
- **In plain English:** Given an array of daily prices, pick two indices `i < j` to maximize `prices[j] - prices[i]`. If every earlier-to-later pair loses money (or there is only one day), make no transaction and return `0`.
- **Input → Output:** Given a nonempty integer list `prices`, return a non-negative integer representing the maximum profit from at most one buy followed strictly later by one sell (`0` if no profit is possible).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "buy ... on one day and sell it on a strictly later day" | Directional order constraint `i < j`; we cannot sort `prices` or blindly take `max(prices) - min(prices)` |
| "at most one transaction" | Only one `(buy, sell)` pair needed—no multi-transaction DP state machine required |
| `1 <= len(prices) <= 10^5` | Eliminates `O(n²)` all-pairs comparison (~5 × 10⁹ pairs); targets `O(n)` single pass |
| "return ... 0 if no profitable transaction exists" | Clamp answer floor at `0` so strictly decreasing sequences return `0`, never a negative loss |

**What this rules out:**
- **Sorting the array:** Destroys chronological order (`buy < sell`).
- **Greedy sum of all positive day-to-day gains (LC 122):** Only valid when unlimited transactions are allowed; here we are capped at one buy and one sell.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:**
  1. *Brute force:* Check every pair `(buy, sell)` with `buy < sell`.
  2. *Global extrema shortcut:* Compute `max(prices) - min(prices)`.
- **Counterexample / Bottleneck:**
  - *Brute force bottleneck:* For `n = 10^5`, testing all `n(n - 1) / 2` pairs requires ~5 × 10⁹ iterations → TLE.
  - *Global extrema fails on `[2, 4, 1]`:*
    - `max(prices) = 4` (day 1) and `min(prices) = 1` (day 2), giving `4 - 1 = 3`—invalid because day 2 occurs *after* day 1. Even knowing the global minimum index doesn't help here, because the true optimal transaction (`buy = 2`, `sell = 4`, profit `2`) doesn't use the global minimum `1` at all!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Fix the **sell day** `j` instead of guessing the buy day first. If you sell on day `j`, the indisputably best buy day `i < j` is the one with the **lowest price seen before day `j`**. So we never need to remember the entire history—only the single running minimum price!
- **State / Invariant:**
  - `min_price`: equals `min(prices[0..j-1])` right before processing day `j` (the cheapest valid buy price strictly before day `j`).
  - `best`: the maximum profit achievable from any valid pair `(i, k)` with `0 <= i < k <= j`, floored at `0`.
- **Transition / Progression:**
  - At day `j` with `price = prices[j]`:
    1. Evaluate selling today: `candidate = price - min_price`, and set `best = max(best, candidate)`.
    2. Update the running buy floor for future days: `min_price = min(min_price, price)`.
  - Even if you swap steps (1) and (2), when `price < min_price` step (1) yields `0` after the update, which still cannot beat `best >= 0`—so the invariant holds either way. Checking profit first makes the "strictly earlier buy" intent crystal clear.

---

## 6. Visual Dry Run
Input: `prices = [7, 1, 5, 3, 6, 4]` (Example 1)

```text
Init: min_price = 7 (day 0), best = 0

Day | price | min_price (before) | price - min_price | best | min_price (after) | Note
----+-------+--------------------+-------------------+------+-------------------+---------------------------
 1  |   1   |         7          |       -6          |  0   |         1         | New cheapest buy day!
 2  |   5   |         1          |        4          |  4   |         1         | Buy @1, sell @5 -> 4
 3  |   3   |         1          |        2          |  4   |         1         | Worse than best (4)
 4  |   6   |         1          |        5          |  5   |         1         | Buy @1, sell @6 -> 5 (peak)
 5  |   4   |         1          |        3          |  5   |         1         | Worse than best (5)

Final Output: 5
```

Quick check on the trap input `prices = [2, 4, 1]`:
```text
Init: min_price = 2, best = 0
Day 1 (price=4): 4 - 2 = 2 -> best = 2, min_price = 2
Day 2 (price=1): 1 - 2 = -1 -> best = 2, min_price = 1  (new min comes too late, best=2 preserved!)
Final Output: 2
```

---

## 7. Implementation Blueprint
1. **Initialize:** Set `min_price = prices[0]` and `best = 0`.
2. **Main loop:** Scan each subsequent `price` in `prices` from left to right.
3. **Update / Transition:**
   - Compute today's best possible profit `price - min_price` and update `best = max(best, price - min_price)`.
   - Update `min_price = min(min_price, price)` so future days can buy at today's price if it's cheaper.
4. **Finalize:** Return `best`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single day `prices = [5]` → no strictly later sell day exists; loop does not improve `best`, returns `0`.
  - Strictly decreasing prices `[7, 6, 4, 3, 1]` → every `price - min_price < 0`; `best` stays `0`.
  - All equal prices `[3, 3, 3]` → profit is `0`.
  - Zero prices (`prices[i] = 0`, allowed by `0 <= prices[i] <= 10^4`) → e.g. `[0, 5]` gives `5`; don't treat `0` as falsy (`if not min_price` would be a bug!).
- **Implementation traps:**
  - **Initializing `best = -inf`:** Causes decreasing arrays like `[7, 6, 4, 3, 1]` to return `-1` instead of `0`. Always initialize `best = 0`.
  - **Updating `max_price` globally instead of computing profit on the fly:** Tracking `min_price` and `max_price` independently allows `max_price` from an *earlier* day to pair with a *later* `min_price`.
  - **Extra space from slicing `prices[1:]`:** In Python, `prices[1:]` allocates an `O(n)` copy of the list. Looping directly over `prices` (starting from day 0, where `prices[0] - prices[0] == 0`) or by index keeps true `O(1)` space.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `122. Best Time to Buy and Sell Stock II` | Not in repo | Allows unlimited transactions—instead of one global `(min_price, price)` span, greedily sum every positive day-over-day increase. |
| `309. Best Time to Buy and Sell Stock with Cooldown` | `run 309` | Adds unlimited transactions plus a 1-day cooldown after selling, elevating the single scalar tracker into a 3-state DP. |
| `188. Best Time to Buy and Sell Stock IV` | Not in repo | Generalizes from 1 transaction to at most `k` transactions via DP over `(transaction_count, holding_state)`. |
| `53. Maximum Subarray` | `run 53` | Mathematically equivalent! Taking adjacent differences `d[i] = prices[i] - prices[i-1]` turns LC 121 into finding the maximum subarray sum of `d` (Kadane's algorithm). |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does `max(prices) - min(prices)` fail? Give a 3-element counterexample where the global minimum isn't even part of the optimal answer.
2. What exact invariant does `min_price` maintain just before evaluating day `j`?
3. How can this problem be rewritten as Maximum Subarray (`53. Maximum Subarray`)?

</details>
