# Preface: 518. Coin Change II

> **Topic:** `2d-dp` · **Difficulty:** Medium · **Core Pattern:** Unbounded Knapsack Counting (1D Combination DP)

---

## 1. Prerequisites & Core Concepts
### Unbounded Knapsack (Combination Counting) DP
- **What it is:** A dynamic programming pattern for counting the number of **unordered** multisets (combinations) that sum to a target `amount` when each item type can be chosen any number of times (`0, 1, 2, ...`).
- **How it works:** In the full 2D view, `dp[i][t]` counts combinations summing to `t` using only the first `i` coin denominations:
  - Exclude coin `i`: `dp[i - 1][t]` ways.
  - Include at least one copy of coin `i`: `dp[i][t - coin]` ways (same row `i`, allowing reuse!).
  Because row `i` only needs the previous row's value at the same column `t` and the *current* row's value at an earlier column `t - coin`, we compress to a single 1D array `ways[t]` by putting `coin` in the **outer loop** and iterating `total` **forward** from `coin` to `amount`.
- **Key operations & costs:**
  - Outer loop over `n` coins × inner loop over up to `amount` subtotals: `O(n · amount)` time
  - Single 1D DP array of length `amount + 1`: `O(amount)` space
- **Python toolkit:**
  - Uses only Python built-ins — no standard-library imports are needed.
  - Key idioms: `ways = [0] * (amount + 1)` with `ways[0] = 1`, and `range(coin, amount + 1)` so `total - coin` is always non-negative (and automatically skipped when `coin > amount`).

---

## 2. Problem Reframing
- **In plain English:** Given a list of distinct positive coin denominations (each in unlimited supply) and a target `amount`, count how many distinct combinations of coins add up to `amount`. Two ways that use the same coins in different orders (like `1 + 2` and `2 + 1`) count as only **one** combination.
- **Input → Output:** An integer `amount` (`0 <= amount <= 5000`) and distinct positive integers `coins` (`1 <= len(coins) <= 300`, `1 <= coins[i] <= 5000`) → a non-negative integer count of valid combinations (`0` if unreachable; `1` when `amount == 0`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "number of **combinations**" + "Coin order does not distinguish combinations" | Unordered counting → **`coins` MUST be the outer loop** so coins are introduced in a fixed canonical order. |
| "Each denomination is available in unlimited quantity" | Unbounded knapsack → **inner `total` loop MUST iterate forward** so the current coin can be reused multiple times. |
| `len(coins) <= 300`, `amount <= 5000` | `n · amount <= 1.5 × 10⁶` simple integer additions — comfortably fast in `O(n · amount)` time and `O(amount)` space. |

**What this rules out:**
- **Outer `total` / inner `coin` loop:** Counts *permutations* (ordered sequences like `1+2` and `2+1` separately), which overcounts combinations.
- **Backward inner `total` loop:** Restricts each coin to at most one copy (0/1 knapsack), which undercounts when coins can be repeated.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Copy the loop structure from `322. Coin Change` or `377. Combination Sum IV` — put `total` in the outer loop (`1..amount`) and iterate over all `coins` inside.
- **Counterexample / Bottleneck:**
  - **Swapped loops (outer `total`, inner `coin`) fail** on `amount = 3, coins = [1, 2]`:
    - True combinations: `{1+1+1}` and `{1+2}` → answer is `2`.
    - Outer-`total` loop computes: `ways[1] = 1` (`[1]`), `ways[2] = ways[1] + ways[0] = 2` (`[1,1]`, `[2]`), `ways[3] = ways[2] + ways[1] = 3` — counting `[1,2]` and `[2,1]` as separate sequences (WRONG: returns `3` instead of `2`).
  - **Backward inner loop fails** on the same input `amount = 3, coins = [1, 2]`: each coin can only be used once, so `{1+1+1}` is missed and it returns `1` instead of `2`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** To guarantee every multiset of coins is counted **exactly once**, enforce a canonical ordering: decide how many copies of `coins[0]` to use, then how many copies of `coins[1]`, and so on. Because `coins[0]` can never be added *after* `coins[1]`, `1 + 2` is generated once and `2 + 1` is never generated at all.
- **State / Invariant:**
  - After the outer loop finishes processing the first `i` coins, `ways[t]` equals the exact number of unordered combinations summing to `t` built exclusively from `coins[:i]`.
  - Base case: `ways[0] = 1` (exactly one combination — using zero coins — sums to `0`).
- **Transition / Progression:**
  - For a fixed `coin`, sweeping `total` **forward** from `coin` to `amount` executes `ways[total] += ways[total - coin]`.
  - Before the update, `ways[total]` holds combinations using **zero** copies of `coin`.
  - `ways[total - coin]` has *already* been updated for the current `coin`, so it holds combinations using **zero or more** copies of `coin`; adding one more `coin` yields all combinations using **one or more** copies of `coin`.
  - Summing those two disjoint cases gives the exact updated count for `ways[total]`.

---

## 6. Visual Dry Run
Example 1: `amount = 5, coins = [1, 2, 5]`.

```text
Init:    ways = [1, 0, 0, 0, 0, 0]   (index = total 0..5)

coin = 1 (total 1 -> 5):
  t=1: 0 + ways[0](1) = 1    (1)
  t=2: 0 + ways[1](1) = 1    (1+1)
  t=3: 0 + ways[2](1) = 1    (1+1+1)
  t=4: 0 + ways[3](1) = 1    (1+1+1+1)
  t=5: 0 + ways[4](1) = 1    (1+1+1+1+1)
         ways = [1, 1, 1, 1, 1, 1]

coin = 2 (total 2 -> 5):
  t=2: 1 + ways[0](1) = 2    adds (2)
  t=3: 1 + ways[1](1) = 2    adds (1+2)
  t=4: 1 + ways[2](2) = 3    adds (1+1+2), (2+2)  <-- reuses newly updated ways[2]!
  t=5: 1 + ways[3](2) = 3    adds (1+1+1+2), (1+2+2)
         ways = [1, 1, 2, 2, 3, 3]

coin = 5 (total 5 -> 5):
  t=5: 3 + ways[0](1) = 4    adds (5)
         ways = [1, 1, 2, 2, 3, 4]

Answer: ways[5] = 4   ({1+1+1+1+1}, {1+1+1+2}, {1+2+2}, {5})
```

---

## 7. Implementation Blueprint
1. **Initialize:** Allocate `ways = [0] * (amount + 1)` and set `ways[0] = 1`.
2. **Outer loop (canonical coin order):** Iterate over each `coin` in `coins`.
3. **Inner loop (forward for unlimited reuse):** Iterate `total` from `coin` up to `amount` inclusive (`range(coin, amount + 1)`), adding `ways[total - coin]` into `ways[total]`.
4. **Finalize:** Return `ways[amount]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `amount == 0`: `ways = [1]`, inner loops (`range(coin, 1)`) do not run because `coins[i] >= 1` → returns `1` (the empty combination).
  - Coin larger than `amount` (e.g. `amount = 3, coins = [5]`): `range(5, 4)` is empty, safely skipped without bounds errors → returns `0`.
  - Unreachable amount (e.g. `amount = 3, coins = [2]`): `ways[3]` remains `0` → returns `0`.
- **Implementation traps:**
  - **Loop-order mix-up (the #1 bug on this problem):**
    - Outer `coin` + Inner `total` forward → **Unbounded combinations** (this problem).
    - Outer `coin` + Inner `total` backward → **0/1 combinations** (`494. Target Sum`).
    - Outer `total` + Inner `coin` → **Unbounded permutations** (`377. Combination Sum IV`).
  - **Setting `ways[0] = 0`:** Causes every transition `ways[total] += ways[total - coin]` to keep adding `0`, returning `0` for all inputs.
  - **Stopping inner loop at `amount` exclusive (`range(coin, amount)`):** Misses computing `ways[amount]` itself; must be `amount + 1`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `322. Coin Change` | `run 322` | Same unbounded coin supply, but minimizes coin count (`min`) instead of counting combinations (`+=`), so loop order doesn't change the answer there. |
| `377. Combination Sum IV` | Not in repo | Direct loop-order contrast: puts `target` in the outer loop and `nums` in the inner loop to count ordered permutations instead of unordered combinations. |
| `494. Target Sum` | `run 494` | Direct 0/1 contrast: keeps items in the outer loop to avoid permutations, but sweeps the inner `subtotal` loop backward so each item is used at most once. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does placing `coins` in the outer loop count combinations whereas placing `total` in the outer loop counts permutations?
2. Why must the inner `total` loop move **forward** (`coin` to `amount`) here instead of backward?
3. What should `ways[0]` be initialized to, and what does `change(0, [1, 2, 5])` return as a result?

</details>
