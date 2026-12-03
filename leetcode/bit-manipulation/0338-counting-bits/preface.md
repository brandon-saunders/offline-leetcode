# Preface: 338. Counting Bits

> **Topic:** `bit-manipulation` · **Difficulty:** Easy · **Core Pattern:** 1D DP + Bit Shift (LSB Recurrence)

---

## 1. Prerequisites & Core Concepts
### Bitwise Right Shift & Parity Extraction
- **What it is:** Splitting a non-negative integer's binary representation into two pieces: its upper bits (`x >> 1`, equal to `x // 2`) and its least significant bit (`x & 1`, equal to `x % 2`).
- **How it works:** Shifting an integer right by 1 bit drops its rightmost bit and shifts every remaining bit one slot to the right without changing how many `1`s those remaining bits contain. Checking `x & 1` isolates the exact bit that was dropped (`0` if `x` is even, `1` if `x` is odd).
- **Key operations & costs:**
  - Drop least significant bit: `x >> 1` — O(1)
  - Read least significant bit: `x & 1` — O(1)
  - Brian Kernighan's bit-clearing trick (for brute-force comparison): `x &= x - 1` clears the lowest set bit — O(1) per set bit
- **Python toolkit:** No standard-library imports are needed (and the prompt forbids built-in popcount functions like `int.bit_count()`).
  - Preallocate a fixed-size list with `[0] * (n + 1)` so `counts[0] = 0` is already initialized and index `value` writes in O(1) without dynamic resizing.
  - Parenthesize `(value & 1)` when adding to another expression, because `+` has **higher** precedence than `&` in Python (`a + b & 1` parses as `(a + b) & 1`, which is a classic bug!).

### Bottom-Up 1D Dynamic Programming
- **What it is:** Computing `dp[i]` sequentially from `i = 1` to `n` by reusing an already-solved smaller subproblem `dp[j]` where `j < i`.
- **How it works:** Because `value >> 1` is strictly less than `value` for every `value >= 1`, filling the output array left-to-right guarantees `counts[value >> 1]` is already computed when we reach `value`.

---

## 2. Problem Reframing
- **In plain English:** For every integer `i` from `0` up to `n`, compute the number of `1`s in `i`'s binary form (its Hamming weight / popcount) without calling a built-in popcount helper, and do it in a single O(n) pass.
- **Input → Output:** `n: int` (`0 <= n <= 10^5`) → `list[int]` of length `n + 1`, where `ans[i]` is the set-bit count of `i` (for `n = 0`, returns `[0]`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "for every integer from `0` through `n`" (dense prefix range, not a single number) | Results for smaller integers can be cached in the output array itself and reused via DP rather than recomputing each number from scratch. |
| "Follow-up: ... `O(n log n)` time. Can you fill the list in a single pass with `O(n)` time?" | Each `ans[i]` must be computed in O(1) time from an earlier entry `ans[j]` (`j < i`). |
| `0 <= n <= 10^5` | Linear O(n) pass does ~10⁵ array writes and O(1) bitwise ops—fast and uses O(1) auxiliary space beyond the required output list. |

**What this rules out:**
- **Per-number bit-counting loops (`while x: x &= x - 1`):** Works independently for each number, but takes O(log n) per number → O(n log n) total, missing the O(n) follow-up.
- **Built-in `i.bit_count()` or `bin(i).count("1")`:** Explicitly prohibited by the problem statement ("Do not use a built-in population-count function").

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Loop `value` from `0` to `n` and run a `while x:` loop (either shifting right bit-by-bit or clearing the lowest set bit with `x &= x - 1`) to count `1`s independently for every integer.
- **Bottleneck:** Counting every number from scratch throws away overlapping work. For example, `10` (`1010₂`) and `11` (`1011₂`) share the exact same prefix `101₂` as `5` (`101₂`), yet the loop recounts all bits of `101₂` over and over. Across `0..n`, there are `Θ(n log n)` total bit positions (roughly `(n / 2) * log₂(n)` set bits), so independent counting is O(n log n) instead of O(n).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Write any positive integer `value` in binary as `(upper bits)(last bit)`. The upper bits are literally the integer `value >> 1`, and the last bit is `value & 1`. Therefore, the number of `1`s in `value` is simply the number of `1`s in `value >> 1`, plus `1` if `value` is odd (or `0` if even).
- **State / Invariant:**
  - `counts[i]` stores the exact number of `1` bits in the binary representation of `i`.
  - Base case: `counts[0] = 0` (zero has no `1` bits).
  - Invariant before iteration `value`: `counts[0..value - 1]` are all finalized and accurate.
- **Transition / Progression:**
  - For `value = 1, 2, ..., n`:
    `counts[value] = counts[value >> 1] + (value & 1)`
  - Since `value >= 1`, `0 <= value >> 1 < value`, so the lookup always hits a previously computed cell in ascending order. *(Note: `counts[value & (value - 1)] + 1` is an equivalent O(1) recurrence that strips the lowest `1` bit instead of the rightmost bit.)*

---

## 6. Visual Dry Run
Input: `n = 5` (Example 2)

```text
Init: counts = [0, 0, 0, 0, 0, 0]   (counts[0] = 0 is the base case)

value | binary | value >> 1 (binary) | value & 1 | recurrence                       | counts[value]
------+--------+---------------------+-----------+----------------------------------+--------------
  0   |   0    | —                   | —         | base case                        | 0
  1   |   1    | 0  (0)              | 1         | counts[0] + 1 = 0 + 1            | 1
  2   |  10    | 1  (1)              | 0         | counts[1] + 0 = 1 + 0            | 1
  3   |  11    | 1  (1)              | 1         | counts[1] + 1 = 1 + 1            | 2
  4   | 100    | 2  (10)             | 0         | counts[2] + 0 = 1 + 0            | 1
  5   | 101    | 2  (10)             | 1         | counts[2] + 1 = 1 + 1            | 2
```

Notice how `4` (`100₂`) and `5` (`101₂`) both look up `counts[2]` (`10₂` → `1` set bit) and only differ by their trailing bit (`0` vs `1`).  
Final output: `[0, 1, 1, 2, 1, 2]`.

---

## 7. Implementation Blueprint
1. **Initialize:** Allocate `counts` of length `n + 1` filled with `0`s (establishing the base case `counts[0] = 0`).
2. **Main loop:** Iterate `value` sequentially from `1` through `n` inclusive (`range(1, n + 1)`).
3. **Transition:** Set `counts[value]` to `counts[value >> 1] + (value & 1)`.
4. **Finalize:** Return `counts`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n = 0`: the array has length `1` (`[0]`); `range(1, 1)` executes zero iterations and returns `[0]` cleanly.
  - `n = 1`: returns `[0, 1]`; `1 >> 1` is `0`, which relies on `counts[0] == 0`.
  - Powers of two (`n = 2, 4, 8, ...`): even numbers have LSB `0`, so `2^k` shifts down to `2^(k-1)` repeatedly and always evaluates to `1`.
- **Implementation traps:**
  - **Missing parentheses around `value & 1`:** Writing `counts[value >> 1] + value & 1` evaluates `(counts[value >> 1] + value) & 1` because `+` binds tighter than `&`, producing only `0`s and `1`s! Always write `counts[value >> 1] + (value & 1)`.
  - **Off-by-one array length:** The output must include both `0` and `n`, so its length is `n + 1` (not `n`) and the loop upper bound is `n + 1` in `range(1, n + 1)`.
  - **Using `bin(i).count("1")` or `i.bit_count()`:** Violates the problem rule against built-in population-count helpers (and `bin()` also costs O(log n) per number).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `191. Number of 1 Bits` | `run 191` | Computes the set-bit count for a *single* integer using bit manipulation (`x & (x - 1)`), whereas 338 amortizes across `0..n` with DP. |
| `190. Reverse Bits` | `run 190` | Uses the same `>> 1` and `& 1` primitives to peel off the least significant bit, shifting bits into a reversed accumulator instead of counting them. |
| `70. Climbing Stairs` | `run 70` | Shares the exact bottom-up 1D DP structure filling `dp[i]` from earlier indices; here the dependency jumps back to `i >> 1` rather than `i - 1` and `i - 2`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `counts[value >> 1]` guaranteed to be computed before `counts[value]` for every `value >= 1`?
2. What bug happens in Python if you write `counts[value >> 1] + value & 1` without parentheses?
3. What is the alternative O(1) DP recurrence that uses `value & (value - 1)` instead of `value >> 1`, and why does it also work?

</details>
