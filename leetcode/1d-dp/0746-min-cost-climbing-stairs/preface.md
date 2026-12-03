# Preface: 746. Min Cost Climbing Stairs

> **Topic:** `1d-dp` · **Difficulty:** Easy · **Core Pattern:** Bottom-Up 1D DP (Rolling Variables)

---

## 1. Prerequisites & Core Concepts
### Bottom-Up 1D Dynamic Programming with Constant-Space Rolling State
- **What it is:** A linear DP formulation where each state `dp[i]` depends only on a fixed number of immediately preceding states (`dp[i - 1]` and `dp[i - 2]`). Because earlier values are never queried again, the entire `O(n)` table collapses into two integer variables.
- **How it works:** Define `dp[i]` cleanly as the **minimum cost to arrive at step `i` (before paying `cost[i]`)**. Since you can start at step `0` or step `1` for free, `dp[0] = 0` and `dp[1] = 0`. Every step `i >= 2` — including the virtual "top" at `i = len(cost)` — uses the exact same transition without special cases.
- **Key operations & costs:**
  - Per-step recurrence (`min` of 2 sums): `O(1)`
  - Single pass from `i = 2` to `n`: `O(n)` time
  - Two rolling variables (`two_back`, `one_back`): `O(1)` space
- **Python toolkit:** This optimal solution uses only Python built-ins (`range`, `len`, `min`, and tuple unpacking) — no standard-library imports are needed.
  - Loop `for i in range(2, len(cost) + 1):` so the final iteration evaluates `i == len(cost)` (the top floor beyond the last step).
  - Advance both rolling states atomically with `two_back, one_back = one_back, curr`.

---

## 2. Problem Reframing
- **In plain English:** You are climbing a staircase of `n` steps numbered `0` to `n - 1`, aiming to land on the top floor at position `n` (which costs `0`). Starting on step `0` or step `1` is free, and whenever you **leave** step `k`, you pay `cost[k]` to jump either `+1` or `+2` steps forward. Find the minimum total toll paid to reach position `n`.
- **Input → Output:** An array of non-negative integers `cost` (`2 <= len(cost) <= 1000`, `0 <= cost[i] <= 999`) → a single integer giving the minimum cost to reach index `len(cost)`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "minimum total payment" + "move up either 1 or 2 steps" | Shortest-path / optimization over a 1D DAG with in-degree 2 → classic 1D DP. |
| "reach the top, the position at index `len(cost)`" | Target state is `dp[n]`, one index **past** the end of `cost`, and has no toll of its own. |
| `2 <= cost.length <= 1000` | Even `O(n)` with `O(n)` table passes easily; rolling variables upgrade it to optimal `O(1)` space. |

**What this rules out:**
- **Greedy ("always pick the cheaper of the next 1 or 2 steps"):** A slightly more expensive step now can let you leap completely over a huge cost two steps ahead.
- **Dijkstra / BFS:** The graph is already topologically sorted left-to-right (`0 -> 1 -> ... -> n`), so a simple linear scan beats a priority queue.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Start at the cheaper of `cost[0]` and `cost[1]`, and at each position greedily jump to whichever of `i + 1` or `i + 2` has the smaller cost.
- **Counterexample / Bottleneck:** Consider `cost = [0, 1, 2, 2]` (top is index `4`):
  - **Greedy:** Picks index `0` (`cost 0 < 1`). From `0`, compares `cost[1] = 1` vs. `cost[2] = 2` and steps to `1` (pays `0 + 1 = 1`). From `1`, must land on either `2` or `3` (both cost `2`) before reaching the top → total `0 + 1 + 2 = 3`.
  - **Optimal:** Starts at `0` (pays `0`), jumps **2 steps** straight to `2` (pays `2`), and jumps **2 steps** to the top (index `4`) → total `0 + 2 = 2`.
  - Meanwhile, naive recursion (`dfs(n)` calling `dfs(n - 1)` and `dfs(n - 2)` without memoization) branches `O(2ⁿ)` and times out well before `n = 1000`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** There are only **two** ways to land on position `i` (`i >= 2`):
  1. Arrive at `i - 1` optimally, pay `cost[i - 1]`, and take a 1-step hop.
  2. Arrive at `i - 2` optimally, pay `cost[i - 2]`, and take a 2-step hop.
  Because `cost[k] >= 0` and earlier choices don't restrict future step sizes, the problem has optimal substructure: the cheapest path to `i` must build on the cheapest path to either `i - 1` or `i - 2`.
- **State / Invariant:**
  - `dp[i]` = minimum cost to **stand on** step `i` (before paying `cost[i]` to leave it).
  - In rolling form at the start of iteration `i`:
    - `two_back` holds `dp[i - 2]`.
    - `one_back` holds `dp[i - 1]`.
- **Transition / Progression:**
  - Base cases: `dp[0] = 0`, `dp[1] = 0` (starting at step 0 or step 1 costs nothing).
  - Recurrence for `i = 2, 3, ..., n`:
    `curr = min(one_back + cost[i - 1], two_back + cost[i - 2])`
  - Shift `two_back, one_back = one_back, curr`. After `i = n`, `one_back` equals `dp[n]`.

---

## 6. Visual Dry Run
Trace on Example 2: `cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]` (`n = 10`)

```text
Init: two_back (dp[0]) = 0,  one_back (dp[1]) = 0

 i  | from i-1 (one_back + cost[i-1]) | from i-2 (two_back + cost[i-2]) | curr (dp[i]) | (two_back, one_back)
----+---------------------------------+---------------------------------+--------------+---------------------
 2  |  0 + 100 = 100                  |  0 + 1   = 1                    |      1       | (0, 1)
 3  |  1 + 1   = 2                    |  0 + 100 = 100                  |      2       | (1, 2)
 4  |  2 + 1   = 3                    |  1 + 1   = 2                    |      2       | (2, 2)  <-- 2-step jump
 5  |  2 + 1   = 3                    |  2 + 1   = 3                    |      3       | (2, 3)
 6  |  3 + 100 = 103                  |  2 + 1   = 3                    |      3       | (3, 3)  <-- skips cost[5]=100
 7  |  3 + 1   = 4                    |  3 + 100 = 103                  |      4       | (3, 4)
 8  |  4 + 1   = 5                    |  3 + 1   = 4                    |      4       | (4, 4)
 9  |  4 + 100 = 104                  |  4 + 1   = 5                    |      5       | (4, 5)  <-- skips cost[8]=100
10  |  5 + 1   = 6                    |  4 + 100 = 104                  |      6       | (5, 6)  <-- top floor!

Final answer = one_back = 6
```

---

## 7. Implementation Blueprint
1. **Initialize:** Set `two_back = 0` and `one_back = 0` (representing `dp[0]` and `dp[1]`).
2. **Main loop:** Iterate `i` from `2` through `len(cost)` inclusive (`range(2, len(cost) + 1)`).
3. **Transition:** Compute `curr = min(one_back + cost[i - 1], two_back + cost[i - 2])`, then update `two_back, one_back = one_back, curr`.
4. **Finalize:** Return `one_back`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Minimum length `n = 2` (e.g., `cost = [10, 15]`): loop runs once for `i = 2`, comparing `0 + 15` and `0 + 10` → returns `10`.
  - Zero-cost steps (`cost = [0, 0, 0, 0]`): returns `0` cleanly since `0 <= cost[i]`.
  - Equal costs (`cost = [5, 5, 5]`): starting at index `1` and taking a 2-step hop to index `3` pays only `5`, not `10`.
- **Implementation traps:**
  - **Stopping the loop at `len(cost) - 1` instead of `len(cost)`:** The top is at index `n`, **beyond** the last step. Stopping at `n - 1` returns the cost to reach the last step without paying to leave it (fails on `[10, 15, 20]`).
  - **Confusing "cost to arrive at `i`" with "cost to leave `i`":** Mixing the two definitions causes double-counting or missing the final step's toll. Pick the "arrive at `i`" definition (`dp[0] = dp[1] = 0`, answer is `dp[n]`) and keep it consistent.
  - **Indexing `cost[i]` instead of `cost[i - 1]` and `cost[i - 2]`:** Throws an `IndexError` when `i == len(cost)` because the top floor has no entry in `cost`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `70. Climbing Stairs` | `run 70` | Identical 1-or-2-step staircase transitions, but sums the number of ways (`dp[i-1] + dp[i-2]`) instead of taking a weighted `min`. |
| `198. House Robber` | `run 198` | Same `O(1)`-space two-variable rolling 1D DP (`two_back`, `one_back`), maximizing non-adjacent values instead of minimizing step cost. |
| `740. Delete and Earn` | Not in repo | Reduces to the same 2-state rolling 1D DP after aggregating duplicate values into a points array. |
| `64. Minimum Path Sum` | Not in repo | Generalizes minimum-cost transitions from a 1D staircase to a 2D grid moving right or down. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Under the state definition `dp[i] = min cost to arrive at step i`, why are both `dp[0]` and `dp[1]` initialized to `0`, and why does the loop run up to `len(cost)` inclusive?
2. Give a small array `cost` where greedily moving to the cheaper of `i + 1` and `i + 2` produces a suboptimal total.
3. How would the base cases and final return expression change if you instead defined `dp[i]` as the minimum cost to reach **and pay for** step `i`?

</details>
