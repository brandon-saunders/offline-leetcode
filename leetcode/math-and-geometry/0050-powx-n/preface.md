# Preface: 50. Pow(x, n)

> **Topic:** `math-and-geometry` · **Difficulty:** Medium · **Core Pattern:** Iterative Binary Exponentiation (Exponentiation by Squaring)

---

## 1. Prerequisites & Core Concepts
### Binary Exponentiation (Exponentiation by Squaring)
- **What it is:** A divide-and-conquer / bit-decomposition technique for computing $x^n$ in $O(\log |n|)$ multiplications instead of $O(|n|)$.
- **How it works:** Any non-negative integer $n$ can be written in binary as $n = \sum b_k 2^k$ where each bit $b_k \in \{0, 1\}$. Therefore:
  $$x^n = x^{\sum b_k 2^k} = \prod_{b_k = 1} x^{2^k}$$
  By repeatedly squaring a running `base` ($x \to x^2 \to x^4 \to x^8 \to \dots$) while halving the exponent `power` ($n \to \lfloor n/2 \rfloor \to \dots$), we read the bits of `power` from least significant to most significant and multiply `answer` by `base` whenever the current bit is `1` (`power` is odd).
- **Key operations & costs:**
  - Loop iterations: $\lfloor \log_2 |n| \rfloor + 1 \le 32$ for 32-bit signed exponents → $O(\log |n|)$ time.
  - Auxiliary memory: three scalar variables (`base`, `power`, `answer`) → $O(1)$ space (versus $O(\log |n|)$ stack space for recursion).
- **Python toolkit:** This problem needs only Python built-ins (no stdlib imports required):
  - `power % 2` (or `power & 1`): tests whether the current least-significant bit of `power` is `1`.
  - `power //= 2` (or `power >>= 1`): shifts `power` right by one bit, halving it toward `0`.
  - Python `int` has arbitrary precision, so negating `n = -2**31` (`-n = 2**31`) never overflows in Python (though it *would* overflow a 32-bit signed integer in C++/Java — worth keeping in mind for interviews).

---

## 2. Problem Reframing
- **In plain English:** Compute $x^n$ for a floating-point base `x` and a 32-bit signed integer exponent `n` (which may be negative, zero, or over two billion) in logarithmic time.
- **Input → Output:** A float `x` and an integer `n` (with `-2**31 <= n <= 2**31 - 1`, and either `x != 0` or `n > 0`) → the float value of $x^n$ (using $x^{-k} = (1/x)^k$ when `n < 0`, and $x^0 = 1.0$).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "compute the real number `x` raised to the integer exponent `n`" | Associative repeated operation (`*`) over an integer count → binary exponentiation applies directly. |
| `-2**31 <= n <= 2**31 - 1` ($\approx \pm 2.1 \times 10^9$) | An $O(|n|)$ loop performs billions of steps and hits TLE; you must reduce the exponent exponentially ($O(\log |n|)$, at most 32 steps). |
| "Negative exponents mean reciprocals." | Normalize negative `n` upfront by inverting the base (`1.0 / x`) and flipping the exponent (`-n`), unifying all cases into a single non-negative exponent loop. |

**What this rules out:**
- **Linear multiplication loop (`for _ in range(abs(n))`):** Takes up to $2^{31}$ iterations — guaranteed Time Limit Exceeded.
- **Using `x ** n` or `math.pow(x, n)`:** Defeats the purpose of implementing `myPow` from scratch.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Multiply `answer = 1.0` by `base` inside a loop running `|n|` times.
- **Counterexample / Bottleneck:** For `x = 1.000000001, n = 2147483647` ($2^{31} - 1$), the linear loop requires over 2.14 billion floating-point multiplications — completely timing out (and accumulating far more floating-point rounding error). With binary exponentiation, `2147483647` has 31 bits, so it finishes in just **31 iterations**.
- **Secondary trap (overflow on final squaring):** Even in binary exponentiation, blindly squaring `base *= base` *after* `power` has already become `0` can fail on extreme inputs like `x = 1e-100, n = -2` (or very small `x` with large negative `n`), where `base` is close to the IEEE-754 float limit (~$1.8 \times 10^{308}$) and one unneeded final square overflows to `inf` or raises `OverflowError`. Guarding `if power: base *= base` avoids this completely.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Squaring the base doubles the exponent it represents: $x^{2k} = (x^2)^k$, and for odd exponents $x^{2k+1} = x \cdot (x^2)^k$. Each step halves the remaining exponent, cutting the problem size in half every iteration.
- **State / Invariant:** At the start of every iteration of `while power:`, the three variables maintain the exact product invariant:
  $$\text{answer} \times \text{base}^{\text{power}} = x^n$$
  - Initially (after normalizing `n < 0`): `answer = 1.0`, `base = x` (or `1.0 / x`), `power = |n|`, so $1.0 \times \text{base}^{|n|} = x^n$.
  - If `power` is odd (`power = 2k + 1`): multiplying `answer *= base` absorbs one factor of `base`, leaving `base` raised to `2k`.
  - Halving `power //= 2` (to `k`) and squaring `base *= base` (to `base²`) preserves the invariant because $(\text{base}^2)^k = \text{base}^{2k}$.
  - When `power == 0`, the invariant reads $\text{answer} \times \text{base}^0 = \text{answer} = x^n$.
- **Transition / Progression:** `power` is a non-negative integer that strictly decreases by at least half every iteration (`power //= 2`), guaranteeing termination in $\lfloor \log_2 |n| \rfloor + 1$ steps.

---

## 6. Visual Dry Run
Trace on Example 1: `x = 2.0, n = 10` (in binary, $10 = 1010_2 = 2^3 + 2^1$).

```text
Init: base = 2.0, power = 10 (1010₂), answer = 1.0
Invariant check: answer * base^power = 1.0 * 2^10 = 1024.0

Step | power (bin) | odd? | answer update      | new power | base update          | Invariant check
-----+-------------+------+--------------------+-----------+----------------------+-------------------------
  1  | 10 (1010₂)  | No   | answer = 1.0       | 5 (101₂)  | base = 2.0² = 4.0    | 1.0 * 4^5   = 1024.0
  2  |  5 ( 101₂)  | Yes  | answer = 1.0 * 4.0 | 2 ( 10₂)  | base = 4.0² = 16.0   | 4.0 * 16^2  = 1024.0
  3  |  2 (  10₂)  | No   | answer = 4.0       | 1 (  1₂)  | base = 16.0² = 256.0 | 4.0 * 256^1 = 1024.0
  4  |  1 (   1₂)  | Yes  | answer = 4.0 * 256 | 0 (  0₂)  | power == 0 -> skip!  | 1024.0 * b^0 = 1024.0

Loop terminates (power == 0). Return answer = 1024.0.
```

Notice the key decision on Step 2 and Step 4: `answer` only absorbs `base` when the least-significant bit of `power` is `1`, effectively computing $2^{2^1} \cdot 2^{2^3} = 4 \cdot 256 = 1024$ in 4 steps instead of 10.

---

## 7. Implementation Blueprint
1. **Normalize the exponent:** If `n < 0`, set `base = 1.0 / x` and `power = -n`; otherwise set `base = x` and `power = n`. Initialize `answer = 1.0`.
2. **Loop while `power > 0`:**
   - **Absorb odd bit:** If `power % 2 == 1`, multiply `answer` by `base`.
   - **Halve and square:** Integer-divide `power` by `2`. If `power` is still nonzero, square `base` (`base *= base`).
3. **Finalize:** Return `answer`. (When `n == 0`, the loop executes zero times and immediately returns `1.0`.)

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n == 0` (including negative `x` like `x = -5.0, n = 0`): loop never runs, correctly returns `1.0`.
  - `n == -2**31` (`-2147483648`): Python handles `-n` natively without overflow; in fixed 32-bit languages you must widen to 64-bit before negating.
  - `x == 0.0` with `n > 0`: `0.0` is never inverted because the constraint guarantees `n > 0` whenever `x == 0`; returns `0.0`.
  - `x == -1.0` with `n = -2**31` (even) vs `n = 2**31 - 1` (odd): returns `1.0` and `-1.0` respectively in 31–32 steps.
- **Implementation traps:**
  - **Calling `fast_pow(base, power // 2)` twice in a recursive version:** Writing `fast_pow(x, n // 2) * fast_pow(x, n // 2)` turns $O(\log n)$ back into $O(n)$! Always store `half = fast_pow(...)` once — or better, use the $O(1)$-space iterative loop.
  - **Using `/` instead of `//` for halving `power`:** Float division produces non-integer `power` and an infinite loop.
  - **Forgetting `if power:` before `base *= base`:** Can trigger unnecessary floating-point overflow on the very last iteration when `base` won't be used again.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `29. Divide Two Integers` | Not in repo | Uses the exact same binary doubling/halving paradigm to compute integer division in $O(\log |n|)$ instead of $O(|n|)$ repeated subtraction. |
| `191. Number of 1 Bits` | `run 191` | Directly practices scanning an integer's binary bits via parity checks and right-shifts — the same bit traversal driving iterative binary exponentiation. |
| `43. Multiply Strings` | `run 43` | Another foundational arithmetic operator implemented from scratch with strict constraints against built-in shortcuts. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. State the loop invariant relating `answer`, `base`, and `power` in iterative binary exponentiation, and verify it holds for both odd and even `power`.
2. Why does the iterative implementation beat the recursive one in space complexity, and what bug happens if a recursive version doesn't cache `half`?
3. Why is it good practice to guard `base *= base` with `if power:` after doing `power //= 2`?

</details>
