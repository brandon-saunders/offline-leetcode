# Preface: 7. Reverse Integer

> **Topic:** `bit-manipulation` · **Difficulty:** Medium · **Core Pattern:** Digit-by-Digit Accumulation with Overflow Precheck

---

## 1. Prerequisites & Core Concepts
### Fixed-Width Signed 32-Bit Arithmetic & Negative-Space Normalization
- **What it is:** A 32-bit signed two's-complement integer spans `[-2^31, 2^31 - 1]`, i.e. `[-2147483648, 2147483647]`. Notice the asymmetry: the negative side holds one extra value (`-2^31`) whose positive counterpart (`+2^31`) does not exist in 32 bits.
- **How it works:** Converting any positive input `x` to `-x` maps the entire domain safely into `[-2^31, 0]` with zero risk of overflow. You then extract digits from least significant to most significant and check whether `result * 10 + digit` would drop below the negative bound *before* performing the arithmetic.
- **Key operations & costs:**
  - Extract least-significant decimal digit & truncate toward zero: `O(1)` per digit.
  - Pre-multiplication overflow guard: `O(1)` comparisons against `INT_MIN // 10` (`-214748364`) and the last allowed digit (`-8` for negative inputs, `-7` for positive inputs).
  - Total across `d = floor(log10 |x|) + 1 <= 10` digits: `O(log10 |x|)` time, `O(1)` space.
- **Python toolkit:** Only Python built-in `int` arithmetic (`%`, `//`, `*`, `+`, `-`) is needed — no standard-library imports apply.
  - **Critical Python gotcha:** Python's `//` floors toward `-∞` and `%` takes the sign of the divisor (`10`), so `-123 % 10 == 7` and `-123 // 10 == -13` (not `-3` and `-12`!).
  - To extract a nonpositive last digit in `[-9, 0]` and truncate toward `0` for negative `x`: take `digit = x % 10`; if `digit != 0`, subtract `10` so `digit` is in `[-9, -1]`; then `(x - digit) // 10` is exact division with no remainder.
  - Because Python integers have arbitrary precision, they will silently exceed 32-bit bounds without overflowing — you must enforce the precheck manually rather than catching an overflow after the fact.

---

## 2. Problem Reframing
- **In plain English:** Reverse the base-10 digits of a 32-bit signed integer while keeping its original sign, dropping any leading zeros that appear after reversal. If the reversed number cannot fit inside a 32-bit signed integer, return `0` without ever storing a value outside `[-2^31, 2^31 - 1]`.
- **Input → Output:** A single signed 32-bit integer `x` → the digit-reversed 32-bit signed integer, or `0` if reversing `x` would overflow `[-2^31, 2^31 - 1]`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Reverse the decimal digits ... preserving its sign" | Pop digits right-to-left (mod 10 / div 10) and push them left-to-right (`result * 10 + digit`). |
| "`-2^31 <= x <= 2^31 - 1`" and "cannot store a 64-bit ... integer" | Cannot reverse into a 64-bit int or string-to-int and compare afterward; must precheck bounds *before* multiplying by `10`. |
| Asymmetric range `[-2^31, 2^31 - 1]` | Work in negative space so `-2^31` never overflows on negation, and distinguish the last-digit limit (`-8` vs `-7`). |

**What this rules out:**
- **String reversal (`int(str(abs(x))[::-1])`):** Allocates `O(log10 |x|)` extra space and materializes a value wider than 32 bits before checking bounds, violating the 32-bit storage rule.
- **Post-hoc overflow check (`if result < -2**31 or result > 2**31 - 1`):** Relies on 64-bit / arbitrary-precision arithmetic to hold an already-overflowed number.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Convert `x` to positive with `abs(x)`, extract digits via `x % 10` and `x // 10`, or work directly on negative `x` using Python's `%` and `//`.
- **Counterexample / Bottleneck:**
  - **Negating `INT_MIN`:** For `x = -2147483648` (`-2^31`), `abs(x)` produces `2147483648`, which immediately overflows 32-bit signed storage (`INT_MAX = 2147483647`) before the loop even starts.
  - **Python's floor division on negative numbers:** For `x = -123`, naive `-123 % 10` gives `7` (not `-3`) and `-123 // 10` gives `-13` (not `-12`). Worse, once `x` reaches `-1`, `-1 // 10 == -1` causes an **infinite loop**.
  - **Checking overflow after multiplying:** On `x = 1534236469`, the reversed value `9646324351` exceeds `2^31 - 1`; computing `964632435 * 10` first would already overflow a 32-bit register.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Flip positive numbers into negative space instead of flipping negative numbers into positive space. Every valid 32-bit input fits safely in `[-2^31, 0]`, and multiplying by `10` plus adding a nonpositive digit is monotonic (strictly moving toward `-∞`), so a two-line precheck against `-214748364` catches every possible overflow one step *before* it happens.
- **State / Invariant:**
  - `negative`: records whether the original `x` was `< 0`.
  - `x <= 0`: the remaining unprocessed digits (in negative space).
  - `result <= 0`: the negated reversal of all digits extracted so far, guaranteed to stay within `[limit, 0]` where `limit = -2147483648` if `negative` else `-2147483647`.
  - `last_allowed`: `-8` if `negative` else `-7` (the units digit of `limit`).
- **Transition / Progression:**
  - Each iteration removes the rightmost digit of `x` (yielding `digit ∈ [-9, 0]`) and truncates `x` toward `0`.
  - Before computing `result * 10 + digit`, verify `result > -214748364`, or (`result == -214748364` and `digit >= last_allowed`). If violated, the next state would fall below `limit`, so immediately return `0`.
  - Because `|x|` strictly shrinks by a factor of `10` each step, the loop terminates in at most `10` iterations.

---

## 6. Visual Dry Run
Trace on **Example 1** (`x = 123`), then inspect an overflow trigger (`x = 1534236469`):

```text
Example 1: x = 123
Init: negative = False, x = -123, last_allowed = -7, result = 0

Step |  x (in) | x % 10 | digit | x (next) | Precheck vs -214748364 | result
-----+---------+--------+-------+----------+------------------------+-------
  1  |   -123  |   7    |  -3   |   -12    | 0 > -214748364   (OK)  |   -3
  2  |    -12  |   8    |  -2   |    -1    | -3 > -214748364  (OK)  |  -32
  3  |     -1  |   9    |  -1   |     0    | -32 > -214748364 (OK)  | -321

Loop ends (x == 0). negative is False -> return -(-321) = 321.

Overflow check example: x = 1534236469 (normalized to -1534236469)
After 9 digits: result = -964632435, remaining x = -1 -> next digit = -1
Precheck: result (-964632435) < -214748364  --> OVERFLOW! Return 0 before * 10.
```

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Record `negative = (x < 0)`.
   - If `x > 0`, negate `x` so `x <= 0`.
   - Set `last_allowed = -8` if `negative` else `-7`, and initialize `result = 0`.
2. **Main loop:**
   - Loop while `x != 0`:
     - Extract the nonpositive units digit: compute `digit = x % 10`; if `digit != 0`, adjust `digit -= 10`.
     - Truncate `x` toward zero: set `x = (x - digit) // 10`.
3. **Update / Transition (with precheck):**
   - If `result < -214748364`, return `0`.
   - If `result == -214748364` and `digit < last_allowed`, return `0`.
   - Safely advance: `result = result * 10 + digit`.
4. **Finalize:**
   - Return `result` if `negative` else `-result`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `x = 0`: loop executes `0` times and returns `0`.
  - `x = 120` / `-1200`: trailing zeros become leading zeros in `result` (`0 * 10 + 0 = 0`) and naturally vanish (`21`, `-21`).
  - `x = -2147483648` (`-2^31`): stays negative throughout; overflows on the 10th digit (`-846384741 < -214748364`) and returns `0`.
  - `x = 2147483647` (`2^31 - 1`): overflows on the 10th digit (`-746384741 < -214748364`) and returns `0`.
  - `x = 1463847412` and `-1463847412`: reverse to `2147483641` and `-2147483641`, hitting `result == -214748364` right before the final digit `-1` — both are valid and must NOT return `0`.
- **Implementation traps:**
  - **Forgetting `if digit:` before `digit -= 10`:** When `x = -120`, `x % 10 == 0`. Subtracting `10` unconditionally turns `0` into `-10` and corrupts both `digit` and `x`.
  - **Using the same `last_allowed` for both signs:** Allowing `-8` for positive inputs would let `result = -2147483648` slip through and then overflow when negated back to `+2147483648` at the end.
  - **Checking overflow only after updating `result`:** Violates the 32-bit storage constraint.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `29. Divide Two Integers` | Not in repo | Same signed 32-bit `-2^31` asymmetry solved by normalizing into negative space and prechecking before overflow. |
| `190. Reverse Bits` | `run 190` | Same pop-from-right, push-to-left reversal loop, operating in base 2 with bit shifts instead of base 10. |
| `66. Plus One` | `run 66` | Base-10 digit-by-digit arithmetic without delegating to large-integer or string shortcuts. |
| `43. Multiply Strings` | `run 43` | Simulates base-10 arithmetic manually when native fixed-width integer types cannot hold the result. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do we convert positive inputs to negative rather than taking `abs(x)`?
2. In Python, why does naive `x % 10` and `x // 10` break on negative numbers, and how do you extract a nonpositive last digit while truncating toward zero?
3. What exact precheck condition prevents 32-bit overflow before `result = result * 10 + digit`, and why does `last_allowed` differ between positive and negative inputs?

</details>
