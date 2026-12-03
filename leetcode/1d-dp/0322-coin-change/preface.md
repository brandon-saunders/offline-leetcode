# Preface: 322. Coin Change

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** Bottom-Up Unbounded Knapsack (1D Min-Cost DP)

---

## 1. Prerequisites & Core Concepts
### Bottom-Up 1D Dynamic Programming (Unbounded Knapsack)
- **What it is:** A tabulation technique that builds optimal answers for every sub-target `0, 1, ..., amount` from smallest to largest, storing each best result in a 1D table `dp`. "Unbounded" means each item (coin denomination) can be reused arbitrarily many times.
- **How it works:** Instead of recursively branching over every possible coin sequence (re-solving the same remaining sums exponentially many times), we compute each `dp[total]` once by looking back `coin` steps to already-solved smaller totals `dp[total - coin]`. Because `total - coin < total` for every positive coin, bottom-up order guarantees the needed subproblems are ready when we read them.
- **Key operations & costs:**
  - Table allocation & sentinel fill (`amount + 1` entries): `O(amount)` time and space
  - Single state transition (`min` over `n` coins): `O(n)` time per sub-target
  - Total DP build (`amount` states × `n` coins): `O(amount · n)` time, `O(amount)` space
- **Python toolkit:**
  This problem uses only Python built-ins (`list`, `range`, `min`)—no standard-library imports are needed.
  - `[0] + [unreachable] * amount` allocates a flat `amount + 1` table in one expression with `dp[0] = 0`.
  - Using the integer sentinel `unreachable = amount + 1` (since even all-`1` coins take at most `amount` coins) avoids `float("inf")` type mixing and stays pure `int` arithmetic.
  - Guarding `if coin <= total:` before indexing prevents Python's negative-index wraparound (`dp[-1]`), which would silently read from the end of the table instead of raising an error.

---

## 2. Problem Reframing
- **In plain English:** Given a set of positive coin values with unlimited supply of each, find the fewest coins whose values add up to exactly `amount`. If no combination can reach `amount`, report that it is impossible.
- **Input → Output:** `coins: list[int]` (denominations) and `amount: int` (target sum) → minimum coin count as an `int`, returning `0` when `amount == 0` and `-1` when `amount` cannot be formed.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Smallest number of coins" + "unlimited supply of every listed denomination" | Optimization over repeated choices → Unbounded Knapsack DP (or shortest path on a state graph `0..amount`). |
| `len(coins) <= 12` and `amount <= 10^4` | `amount · len(coins) <= 1.2 × 10^5` operations—comfortably fast for `O(amount · n)` DP; `O(n^amount)` backtracking will immediately time out. |
| Coins can be arbitrary positive integers up to `2^31 - 1` | Not a canonical currency system (like US coins), so greedy fails; also individual coins may exceed `amount` and must be skipped. |
| "Zero coins suffice for a target of zero" | Explicit base case `dp[0] = 0`, anchoring bottom-up transitions. |

**What this rules out:**
- **Greedy (always pick largest coin `<= remaining`):** Fails whenever denominations are non-canonical (see Section 4).
- **Backtracking / DFS without memoization:** Recomputes the same remaining sums along different orderings (e.g., `1 + 2` vs `2 + 1`), exploding to `O(n^amount)`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Sort `coins` in descending order and greedily take as many of the largest coin as fit before moving to smaller denominations—the strategy we use with real-world quarters, dimes, nickels, and pennies.
- **Counterexample / Bottleneck:**
  - Input: `coins = [1, 3, 4]`, `amount = 6`.
  - **Greedy trace:** Picks `4` (rem `2`) → `1` (rem `1`) → `1` (rem `0`) → **3 coins** (`4 + 1 + 1`).
  - **Optimal answer:** `3 + 3` → **2 coins**.
  - Even worse, greedy can claim an answer is impossible when one exists: for `coins = [2, 5]`, `amount = 6`, greedy takes `5` (rem `1`), gets stuck, and returns `-1`, missing `2 + 2 + 2` (3 coins).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Any optimal way to make `total` must have *some* last coin `c ∈ coins`. Removing that single coin leaves an optimal way to make `total - c`. Therefore, the best count for `total` is simply `1` plus the best count among all reachable predecessors `total - c`.
- **State / Invariant:**
  - `dp[total]` = minimum number of coins required to sum to `total`, or `unreachable` (`amount + 1`) if `total` cannot currently be formed.
  - Base case: `dp[0] = 0` (zero coins make sum `0`).
  - Invariant: Before computing `dp[total]`, every `dp[t]` for `0 <= t < total` already holds its true global minimum.
- **Transition / Progression:**
  - For each `total` from `1` to `amount`, try every `coin` in `coins` with `coin <= total`:
    `dp[total] = min(dp[total], dp[total - coin] + 1)`.
  - Because `coin >= 1`, `total - coin` is strictly less than `total`, so ascending order (`1 -> amount`) ensures `dp[total - coin]` is finalized before it is read. (Note: for minimization, iterating coins in the outer loop vs. inner loop yields the exact same result because `min` is idempotent and order-independent.)

---

## 6. Visual Dry Run
Input: `coins = [1, 2, 5]`, `amount = 11`, `unreachable = 12`.

```text
Init: dp = [0, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12]
      idx:  0   1   2   3   4   5   6   7   8   9  10  11

total | candidate (coin -> dp[total - coin] + 1)             | dp[total]
------+------------------------------------------------------+----------
  1   | c=1 -> dp[0]+1 = 1                                   |    1
  2   | c=1 -> dp[1]+1 = 2, c=2 -> dp[0]+1 = 1               |    1
  3   | c=1 -> dp[2]+1 = 2, c=2 -> dp[1]+1 = 2               |    2
  4   | c=1 -> dp[3]+1 = 3, c=2 -> dp[2]+1 = 2               |    2
  5   | c=1 -> 3, c=2 -> 3, c=5 -> dp[0]+1 = 1   <-- 5 wins  |    1
  6   | c=1 -> dp[5]+1 = 2, c=2 -> 3, c=5 -> dp[1]+1 = 2     |    2
  7   | c=1 -> 3, c=2 -> dp[5]+1 = 2, c=5 -> dp[2]+1 = 2     |    2
  8   | c=1 -> 3, c=2 -> 3, c=5 -> dp[3]+1 = 3               |    3
  9   | c=1 -> 4, c=2 -> 3, c=5 -> dp[4]+1 = 3               |    3
 10   | c=1 -> 4, c=2 -> 4, c=5 -> dp[5]+1 = 2   <-- 5+5     |    2
 11   | c=1 -> dp[10]+1 = 3, c=2 -> 4, c=5 -> dp[6]+1 = 3    |    3

Final dp[11] = 3 (!= 12) -> return 3   (5 + 5 + 1)
```

Key decision at `total = 11`: both `dp[10] + 1` (adding `1` to `5 + 5`) and `dp[6] + 1` (adding `5` to `5 + 1`) give `3`, beating `dp[9] + 1 = 4`.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `unreachable = amount + 1`. Create `dp` of length `amount + 1` with `dp[0] = 0` and all remaining slots set to `unreachable`.
2. **Main loop:** Iterate `total` from `1` through `amount` (inclusive). Inside, iterate over each `coin` in `coins`.
3. **Update / Transition:** If `coin <= total`, update `dp[total]` to the smaller of its current value and `dp[total - coin] + 1`.
4. **Finalize:** After the loops finish, check whether `dp[amount]` is still equal to `unreachable`; if so, return `-1`, otherwise return `dp[amount]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `amount == 0`: Loop `range(1, 1)` does not execute; returns `dp[0] = 0` immediately.
  - Coin values larger than `amount` (up to `2^31 - 1`): Must be guarded by `if coin <= total:` so they are cleanly ignored.
  - Unreachable target (e.g., `coins = [2], amount = 3`): `dp[3]` stays `unreachable`, so the final check converts it to `-1`.
- **Implementation traps:**
  - **Negative indexing in Python:** Skipping the `coin <= total` check causes `dp[total - coin]` to index from the back of the list (e.g., `dp[-1]`), producing subtle wrong answers instead of an `IndexError`.
  - **Using `-1` as the initial DP sentinel:** If `dp` is initialized with `-1`, `min(dp[total], dp[total - coin] + 1)` will pick `-1` or `0` and corrupt every state. Always use an upper-bound sentinel like `amount + 1` (never `amount`, since `amount` itself is a valid answer when `coins = [1]`).
  - **Overflow check if using `unreachable + 1`:** Even if `dp[total - coin]` is `unreachable`, `unreachable + 1 > unreachable`, so `min(unreachable, unreachable + 1)` cleanly preserves `unreachable`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `279. Perfect Squares` | Not in repo | Exact same min-count unbounded knapsack DP, except the "coins" are generated implicitly as squares `1, 4, 9, ... <= n`. |
| `518. Coin Change II` | `run 518` | Counts *unordered combinations* instead of minimizing coin count; requires the outer loop to iterate over coins so order is not double-counted. |
| `377. Combination Sum IV` | Not in repo | Counts *ordered sequences* summing to `target`; uses the same outer-`total`, inner-`coin` loop structure, replacing `min` with `sum`. |
| `983. Minimum Cost For Tickets` | Not in repo | 1D min-cost DP over travel days (`1..365`) choosing among 1-, 7-, and 30-day passes instead of arbitrary denominations. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Give a concrete 3-coin counterexample where greedily picking the largest coin fails to find the minimum coin count.
2. Why is `amount + 1` a safe sentinel for `dp`, whereas `amount` or `-1` would break the algorithm?
3. What happens in Python if you forget the `if coin <= total:` guard before reading `dp[total - coin]`?

</details>
