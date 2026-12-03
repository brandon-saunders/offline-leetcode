# Preface: 70. Climbing Stairs

> **Topic:** `1d-dp` · **Difficulty:** Easy · **Core Pattern:** 1D Bottom-Up DP with Rolling Variables (Fibonacci Recurrence)

---

## 1. Prerequisites & Core Concepts

### 1D Bottom-Up Dynamic Programming (Linear Recurrence)
- **What it is:** A technique for counting or optimizing over sequential states where each state `dp[k]` is built directly from a small, fixed window of earlier states.
- **How it works:** Instead of re-exploring every decision tree branch from scratch, identify the last move that can reach state `k`. Partitioning all valid sequences by their final move turns a combinatorial counting problem into an additive recurrence computed once per step from `0` up to `n`.
- **Key operations & costs:**
  - Full DP table: `O(n)` time, `O(n)` space.
  - Space-optimized rolling variables (when `dp[k]` only reads `dp[k - 1]` and `dp[k - 2]`): `O(n)` time, `O(1)` space.
  - Bonus (2×2 Matrix Exponentiation): `O(log n)` time, `O(1)` space by expressing the linear recurrence as a matrix power.
- **Python toolkit:** No standard-library imports are needed — only Python built-ins:
  - Simultaneous tuple unpacking `older, newer = newer, older + newer` evaluates the right-hand side first, updating both rolling variables cleanly without a temporary variable.
  - `range(2, n + 1)` handles `n = 1` automatically (producing an empty range so the loop runs `0` times and immediately returns `newer = 1`).
  - Python's arbitrary-precision `int` never overflows (even beyond 32-bit or 64-bit limits).

---

## 2. Problem Reframing
- **In plain English:** Count how many distinct ordered sequences of `1`s and `2`s sum to `n`. Order matters: `1 + 2` and `2 + 1` are two different ways to reach step `3`.
- **Input → Output:** Given a positive integer `n` (`1 <= n <= 45`), return the integer number of distinct move sequences that land exactly on step `n`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "how many different move sequences" + "order of moves" matters | Counting ordered paths/sequences — classic additive 1D DP where disjoint last moves sum together. |
| "either one step or two steps" | State `k` only depends on `k - 1` and `k - 2` (fixed lookback of 2), allowing `O(1)` space with two rolling variables. |
| `1 <= n <= 45` | Exponential `O(2^n)` recursion (`~2⁴⁵ ≈ 3.5 × 10¹³`) will time out, while `O(n)` takes at most 44 iterations. (45 is also the largest `n` whose Fibonacci-like count `1,836,311,903` fits in a signed 32-bit integer.) |

**What this rules out:**
- **Backtracking / enumerating sequences:** You are asked for the *count*, not the sequences themselves; generating `1.8 × 10⁹` paths for `n = 45` is impossible within time limits.
- **Unordered coin-change combinations:** Treating `1 + 2` and `2 + 1` as identical (iterating coins in the outer loop) undercounts because this problem explicitly distinguishes move order.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (1 — Plain recursion):** Write `climb(n) = climb(n - 1) + climb(n - 2)` with base cases `n <= 1 -> 1`.
  - **Bottleneck:** Without memoization or tabulation, the recursion tree recomputes the same subproblems exponentially many times (`O(2^n)`). For `n = 45`, `climb(3)` alone is recomputed hundreds of millions of times, causing a timeout.
- **First instinct (2 — Counting combinations instead of permutations):** Count how many `2`-steps you can fit (`0` up to `n // 2`) and return `n // 2 + 1`.
  - **Counterexample:** For `n = 3`, this gives `3 // 2 + 1 = 2` (for zero `2`s and one `2`), missing that `{1, 2}` has two distinct orderings (`1 + 2` and `2 + 1`), so the true answer is `3`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Look at the *very last* move of any valid sequence landing on step `k` (`k >= 2`). There are only two mutually exclusive possibilities:
  1. The last move was a **1-step** from step `k - 1` (there are `ways[k - 1]` ways to get there).
  2. The last move was a **2-step** from step `k - 2` (there are `ways[k - 2]` ways to get there).
  Because these two sets of sequences end differently, they cannot overlap and cover every valid sequence to step `k`.
- **State / Invariant:**
  - `ways[k]` = number of distinct move sequences that reach step `k`.
  - Base cases: `ways[0] = 1` (one "do nothing" sequence to stand at ground level) and `ways[1] = 1` (only `[1]`).
  - Rolling-variable invariant before computing step `k`: `older == ways[k - 2]` and `newer == ways[k - 1]`.
- **Transition / Progression:**
  - Recurrence: `ways[k] = ways[k - 1] + ways[k - 2]`.
  - Bottom-up order (`k = 2, 3, ..., n`) guarantees both `k - 2` and `k - 1` are finalized before `k` is computed, and shifting `(older, newer) -> (newer, older + newer)` preserves the invariant in `O(1)` space.

---

## 6. Visual Dry Run
Tracing `n = 4` (illustrating 3 full transitions beyond `n = 1`):

```text
Init (before loop): older = 1 (ways[0]), newer = 1 (ways[1])

step k | older (ways[k-2]) | newer (ways[k-1]) | ways[k] = older + newer | new (older, newer) | valid sequences
-------+-------------------+-------------------+-------------------------+--------------------+-----------------------------------
  2    |        1          |        1          |       1 + 1 = 2         |      (1, 2)        | 1+1, 2
  3    |        1          |        2          |       1 + 2 = 3         |      (2, 3)        | 1+1+1, 1+2, 2+1
  4    |        2          |        3          |       2 + 3 = 5         |      (3, 5)        | 1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2

Return newer = 5
```

Key decision at `k = 4`: the `3` sequences ending at step `3` each append `+1`, and the `2` sequences ending at step `2` each append `+2`, giving `3 + 2 = 5` disjoint sequences with zero double-counting.

---

## 7. Implementation Blueprint
1. **Initialize:** Set two rolling counters `older = 1` (representing `ways[0]`) and `newer = 1` (representing `ways[1]`).
2. **Main loop:** Iterate `step` from `2` through `n` inclusive.
3. **Update / Transition:** Simultaneously advance `older` to `newer` and `newer` to `older + newer`.
4. **Finalize:** Return `newer`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n = 1`: `range(2, 2)` is empty, so the loop does not execute and `newer = 1` is returned directly.
  - `n = 2`: one iteration produces `1 + 1 = 2`.
  - `n = 45`: returns `1,836,311,903` in `44` loop iterations.
- **Implementation traps:**
  - **Off-by-one Fibonacci indexing:** Standard Fibonacci has `F(0) = 0, F(1) = 1, F(2) = 1`, whereas Climbing Stairs has `ways[0] = 1, ways[1] = 1, ways[2] = 2` (shifted by one: `ways[n] = F(n + 1)`). Initializing `older = 0, newer = 1` returns `ways[n - 1]` instead of `ways[n]`.
  - **Sequential assignment bug:** Writing `older = newer` on one line followed by `newer = older + newer` on the next doubles `newer` (`2 * newer`) instead of adding the previous `older`. Use simultaneous tuple unpacking or a temporary variable.
  - **Forgetting `n + 1` in `range(2, n + 1)`:** Stopping at `range(2, n)` skips step `n` and returns `ways[n - 1]`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `746. Min Cost Climbing Stairs` | `run 746` | Same 1- or 2-step transitions and two rolling variables, but takes `min` of costs instead of summing counts. |
| `91. Decode Ways` | `run 91` | Same 1-step / 2-step Fibonacci structure, except each transition is conditional on whether the 1- or 2-digit slice is a valid letter code. |
| `198. House Robber` | `run 198` | Same `O(1)`-space two-variable rolling DP (`dp[i - 1]` and `dp[i - 2]`), optimizing maximum loot under a no-adjacent constraint. |
| `377. Combination Sum IV` | Not in repo | Generalizes Climbing Stairs from fixed step sizes `{1, 2}` to an arbitrary array of step sizes `nums`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `ways[0] = 1` (and not `0`) the right base case, and how does it make `ways[2] = ways[1] + ways[0]` work cleanly?
2. Why can the two groups of paths reaching step `k` (via a 1-step vs. via a 2-step) be added without worrying about overlap?
3. How can you compute the answer in `O(log n)` time if `n` were `10⁹` instead of `45`?

</details>
