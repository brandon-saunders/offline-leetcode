# Preface: 309. Best Time to Buy and Sell Stock with Cooldown

> **Topic:** `2d-dp` · **Difficulty:** Medium · **Core Pattern:** Finite State-Machine DP (3-State `O(1)` Space)

---

## 1. Prerequisites & Core Concepts
### Finite State-Machine Dynamic Programming
- **What it is:** A DP formulation where each time step (day) transitions among a small, fixed set of mutually exclusive states — here, `hold`, `sold`, and `ready` — each storing the maximum achievable net balance ending the day in that state.
- **How it works:** Instead of looking backward across arbitrary previous sell days, we encode the 1-day cooldown rule directly into the state graph: selling forces you into `sold` (where buying is forbidden), and `sold` can only transition into `ready` on the next day. Because each day depends only on the three scalar values from yesterday, the entire DP compresses to `O(1)` space.
- **Key operations & costs:**
  - Top-down memoization over `(day, holding)`: `O(n)` time, `O(n)` space (`2n` states, jumping to `day + 2` on sell).
  - Bottom-up state-machine DP: `O(n)` time, `O(1)` space (one pass, three scalar updates per day).
- **Python toolkit:**
```python
from functools import lru_cache
```
  - `@lru_cache(maxsize=None)` memoizes the top-down `dfs(day, holding)` recurrence automatically in `O(n)` time if you build the recursive formulation first.
  - For the optimal `O(1)`-space state machine, only Python built-ins are needed: `float("-inf")` for unreachable initial states, and simultaneous tuple unpacking (`hold, sold, ready = (...)`) so all three transitions read strictly yesterday's values without temporary variables.

---

## 2. Problem Reframing
- **In plain English:** Given daily stock prices, make as many buy-then-sell trades as you want (holding at most one share at a time) to maximize total profit, with one catch: after any day you sell, you are locked out of buying on the immediately following day.
- **Input → Output:** An integer list `prices` of length `1..5000` → a non-negative integer giving the maximum achievable profit (`0` if no profitable trade exists).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Any number of complete buy-then-sell transactions" + "following day is a cooldown day" | A fixed, local constraint between consecutive days — ideal for a small finite state machine rather than a `k`-budget table. |
| `1 <= len(prices) <= 5000`, `0 <= prices[i] <= 1000` | `O(n)` is optimal and effortless; `O(n^2)` is borderline/unnecessary, and `O(2^n)` action branching times out. |
| Selling restricts *only* the very next day's action (no buying on `day + 1`) | Splitting the "not holding" status into **just sold today (`sold`)** vs. **free to buy (`ready`)** captures the entire history in 3 scalars. |

**What this rules out:**
- **Greedy daily gains (Stock II):** Capturing every positive `prices[i] - prices[i - 1]` violates cooldown whenever you need to sell and re-buy on consecutive days — and even greedy valley-to-peak selling fails because selling one day *early* can unlock a much better trough.
- **2D `(day, k)` budget DP:** Transactions are unlimited, so no transaction-count dimension is needed.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Use greedy valley-to-peak trading — ride every upward run all the way to its local peak, sell, skip the next day for cooldown, and repeat.
- **Counterexample / Bottleneck:**
  - **Example 1 itself** breaks this instinct: `prices = [1, 2, 3, 0, 2]`.
  - Greedy rides `1 → 2 → 3` to the peak on day `2` (`price = 3`) and sells for profit `2`. That forces day `3` (`price = 0`) to be a **cooldown day**, locking you out of buying at `0`. Total greedy profit: **`2`**.
  - **Optimal strategy:** Sell *early* on day `1` (`price = 2`, profit `1`), cool down on day `2` (`price = 3`), buy on day `3` (`price = 0`), and sell on day `4` (`price = 2`, profit `2`) → total profit **`3`**!
  - Similarly, on `[1, 3, 2, 5]`, selling at the local peak `3` forces cooldown on `2` (profit `2`), whereas holding right through the dip yields `5 - 1 = 4`. You cannot decide locally whether to sell, hold, or rest.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** At the end of any day, your portfolio can only be in one of **three** situations:
  1. `hold`: You currently own `1` share.
  2. `sold`: You **just sold** your share *today* (so tomorrow is your mandatory cooldown).
  3. `ready`: You own `0` shares and did **not** sell today (so you are free to buy tomorrow).
  Draw the allowed arrows from yesterday to today — every rule in the prompt is enforced automatically:
  - `hold ← max(hold, ready - price)` (keep holding, or buy today — *only* from `ready`, never from `sold`!).
  - `sold ← hold + price` (sell the share you held yesterday).
  - `ready ← max(ready, sold)` (stay resting, or finish cooldown from yesterday's sale).
- **State / Invariant:**
  - Before day `0`: `ready = 0` (start flat with `$0`), while `hold = sold = -inf` (you cannot begin holding a share or having just sold one).
  - After day `i`: each variable stores the maximum net profit achievable on `prices[:i + 1]` ending in that exact state.
- **Transition / Progression:**
  - All three assignments must happen **simultaneously** (using yesterday's values on the right-hand side). Updating them sequentially would leak today's `hold` into today's `sold` (same-day buy-and-sell) or today's `sold` into today's `ready` (bypassing cooldown).

---

## 6. Visual Dry Run
Tracing **Example 1**: `prices = [1, 2, 3, 0, 2]`:

```text
Day  Price | hold               | sold          | ready             | Key Decision
-----------+--------------------+---------------+-------------------+-------------------------------------
Init   -   | -inf               | -inf          | 0                 | Start flat and ready
 0     1   | max(-inf, 0-1)=-1  | -inf+1 = -inf | max(0,-inf) = 0   | Buy at 1 (hold = -1)
 1     2   | max(-1, 0-2) = -1  | -1+2   =  1   | max(0,-inf) = 0   | Sell at 2 -> sold = 1 (early sell!)
 2     3   | max(-1, 0-3) = -1  | -1+3   =  2   | max(0, 1)   = 1   | *Cooldown ends from day 1 -> ready=1
 3     0   | max(-1, 1-0) =  1  | -1+0   = -1   | max(1, 2)   = 2   | *Buy at 0 using ready=1 (not sold=2!)
 4     2   | max(1, 2-2)  =  1  |  1+2   =  3   | max(2, -1)  = 2   | Sell at 2 -> sold = 3
```

Notice **Day 2 → Day 3**: selling early on Day `1` (`sold = 1`) turns into `ready = 1` on Day `2`, which lets us buy at `price = 0` on Day `3` (`hold = 1 - 0 = 1`) while Day `2`'s sale (`sold = 2`) is still locked in cooldown. Final answer: `max(ready, sold) = max(2, 3) = 3`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Set `hold = float("-inf")`, `sold = float("-inf")`, and `ready = 0`.
2. **Main loop:**
   - Iterate `price` through each element of `prices` in order.
3. **Update / Transition:**
   - Compute the three next states **simultaneously** from yesterday's values:
     - `next_hold = max(hold, ready - price)`
     - `next_sold = hold + price`
     - `next_ready = max(ready, sold)`
   - Assign `(hold, sold, ready) = (next_hold, next_sold, next_ready)`.
4. **Finalize:**
   - Return `max(ready, sold)` (never `hold`, since an unsold share cannot beat having sold or never bought).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single day `prices = [1]` (Example 2) → after day `0`, `hold = -1`, `sold = -inf`, `ready = 0`; `max(ready, sold)` returns `0`.
  - Strictly decreasing prices (e.g., `[5, 4, 3, 2]`) → `ready` stays `0` while `sold` is negative; returns `0`.
  - Zero prices (`prices[i] == 0`) → handled accurately because `hold` and `sold` start at `-inf`, not `0`.
- **Implementation traps:**
  - **Sequential (non-simultaneous) updates:** Writing `hold = ...` then `sold = hold + price` on separate lines lets you buy and sell on the same day, and writing `sold = ...` then `ready = max(ready, sold)` lets you skip the 1-day cooldown completely! Always use tuple unpacking or saved `prev_*` variables.
  - **Returning only `ready` instead of `max(ready, sold)`:** If the optimal final action is selling on the very last day (as in Example 1, where `sold = 3` and `ready = 2`), returning only `ready` misses the final sale.
  - **Initializing `hold = 0` instead of `-inf`:** Permits selling a phantom share on day `0` for `prices[0]` free profit.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `122. Best Time to Buy and Sell Stock II` | Not in repo | Same unlimited-transactions setting without the cooldown, allowing a greedy 1-pass sum of upward moves. |
| `188. Best Time to Buy and Sell Stock IV` | Not in repo | Replaces the cooldown state with a transaction cap `k`, requiring `O(k)` state arrays (`cash[t]`, `hold[t]`). |
| `121. Best Time to Buy and Sell Stock` | `run 121` | Single-transaction base version of the stock family. |
| `198. House Robber` | `run 198` | Classic 1D DP with an adjacent-step cooldown ("cannot take two adjacent days"), also compressible to `O(1)` scalar states. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. What are the three states in the `O(1)`-space state machine, and why is splitting "not holding" into two states necessary?
2. Why does greedy peak-selling fail on `prices = [1, 2, 3, 0, 2]`?
3. What breaks if you update `hold`, `sold`, and `ready` on three separate sequential lines instead of simultaneously, and why must the final return value be `max(ready, sold)`?

</details>
