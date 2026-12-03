# Preface: 371. Sum of Two Integers

> **Topic:** `bit-manipulation` · **Difficulty:** Medium · **Core Pattern:** Bitwise Carry Propagation (32-Bit Two's Complement)

---

## 1. Prerequisites & Core Concepts
### Binary Half-Adder (XOR + AND-Shift)
- **What it is:** The hardware-level mechanism CPUs use to add two binary numbers using only logic gates.
- **How it works:** Adding two single bits `x` and `y` splits cleanly into two independent parts:
  - **Sum bit without carry:** `x ^ y` (`0+0=0`, `0+1=1`, `1+0=1`, `1+1=0`).
  - **Carry bit into the next column:** `(x & y) << 1` (only `1+1` produces a carry, which belongs one bit position to the left).
  Applying this bit-parallel across an entire integer transforms `a + b` into `(a ^ b) + ((a & b) << 1)`. Repeating until the carry becomes `0` finishes the addition without ever using `+` or `-`.
- **Key operations & costs:**
  - Carry-free sum: `value ^ carry` — O(1)
  - Carry generation & shift: `(value & carry) << 1` — O(1)
  - Full addition on 32-bit integers: at most 32 iterations — O(1) time, O(1) space

### 32-Bit Two's Complement in Python
- **What it is:** Fixed-width signed integer representation where negative numbers have bit 31 (the sign bit, `0x80000000`) set, and `-x` is represented as `2^32 - x` (all bits inverted plus 1).
- **How it works:** In C++/Java, 32-bit `int` arithmetic naturally overflows and discards bit 32, so `(-1) + 1` wraps to `0` and terminates. **Python integers have arbitrary precision**—conceptually an infinite string of leading `1` bits for negative numbers—so carries never overflow off the top unless we explicitly clamp values to 32 bits with `& 0xFFFFFFFF`.
- **Python toolkit:** No standard-library imports are needed; Python built-in bitwise operators and hexadecimal literals handle 32-bit masking directly.
  - `mask = 0xFFFFFFFF` (32 ones: `2^32 - 1`) extracts the low 32 bits of any Python integer—including negative ones (`-1 & 0xFFFFFFFF == 0xFFFFFFFF`).
  - `0x80000000` (`1 << 31`) tests the 32-bit sign bit: if `value & 0x80000000` is nonzero, the 32-bit pattern represents a negative number.
  - `~(value ^ mask)` converts a 32-bit negative unsigned pattern back into a signed Python `int`: `value ^ mask` flips the low 32 bits (turning all higher bits to `0`), and `~` flips *all* infinite bits back—restoring Python's infinite leading `1`s! (Check: for `0xFFFFFFFF`, `~(0xFFFFFFFF ^ 0xFFFFFFFF) = ~0 = -1`.)

---

## 2. Problem Reframing
- **In plain English:** Compute `a + b` for two signed integers (possibly negative or zero) using only bitwise operations, without `+` or `-`.
- **Input → Output:** Two integers `a, b` in `[-1000, 1000]` → their signed integer sum `a + b`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "without using the `+` or `-` operators" | Must simulate binary addition directly via XOR (sum without carry) and AND + left shift (carry propagation). |
| `-1000 <= a, b <= 1000` | Inputs and their sum (`[-2000, 2000]`) easily fit inside a signed 32-bit integer, so 32-bit two's complement masking is exact with zero true overflow. |
| Negative inputs allowed in Python | Requires explicit 32-bit masking (`0xFFFFFFFF`) during the loop and sign restoration (`~(value ^ mask)`) afterward. |

**What this rules out:**
- **Looping `b` times to increment/decrement `a`:** Still needs `+ 1` or `- 1`, which violates the operator restriction.
- **Unmasked bitwise loop in Python:** Works for non-negative `a, b`, but hangs forever whenever a negative number causes a carry past bit 31.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Unmasked Python XOR/AND loop):** Write `while b: a, b = a ^ b, (a & b) << 1; return a` directly, mirroring C++/Java solutions.
- **Counterexample (`a = -1, b = 1`):**
  - In Python, `-1` acts as `...11111111₂` (infinitely many leading `1`s).
  - Step 1: `a & b = 1`, `a ^ b = -2 (...11111110₂)`, `b = 2 (...00000010₂)`.
  - Step 2: `a & b = 2`, `a ^ b = -4 (...11111100₂)`, `b = 4 (...00000100₂)`.
  - Step `k`: `b = 2^k` keeps marching left forever because there is no 32-bit ceiling to drop the carry out of! Result: **Time Limit Exceeded (infinite loop)**.
- **Second trap (Forgetting to decode the sign bit):** Even after masking with `0xFFFFFFFF`, `a = -2, b = 1` finishes with `value = 0xFFFFFFFF`. Returning `value` directly gives `4294967295` instead of `-1`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Addition is just repeated carry-free summation (`^`) plus shifting carries one bit left (`(&) << 1`). In a fixed 32-bit ring (modulo `2^32`), two's complement makes addition of positive and negative integers use the **exact same bit-level loop**—no separate subtraction logic is needed.
- **State / Invariant:**
  - `value` and `carry` are always 32-bit unsigned integers in `[0, 2^32 - 1]`.
  - **Loop invariant:** `(value + carry) mod 2^32 == (a + b) mod 2^32` holds before and after every iteration.
  - Each iteration shifts `carry` left by at least 1 bit (appending a trailing `0`), so the lowest set bit of `carry` strictly moves left each step. After at most 32 steps, all `1`s in `carry` have been pushed past bit 31 and masked away, guaranteeing `carry == 0`.
- **Transition / Progression:**
  - Compute `sources = value & carry` *before* overwriting `value`, because both `value` and `carry` depend on the pre-update values.
  - Update `value ^= carry` and `carry = (sources << 1) & mask`.
  - When `carry == 0`, `value` holds the exact 32-bit two's complement representation of `a + b`.

---

## 6. Visual Dry Run
Example 2: `a = 2, b = 3` (showing lowest 4 bits for clarity; upper 28 bits are `0`):
```text
Init:   value = 2 (0010),  carry = 3 (0011)

Iter 1: sources = value & carry = 0010 & 0011 = 0010 (2)
        value   = value ^ carry = 0010 ^ 0011 = 0001 (1)   <-- bits without carry
        carry   = (0010 << 1) & mask          = 0100 (4)   <-- carry moved to bit 2

Iter 2: sources = value & carry = 0001 & 0100 = 0000 (0)
        value   = value ^ carry = 0001 ^ 0100 = 0101 (5)
        carry   = (0000 << 1) & mask          = 0000 (0)   <-- loop terminates!

Sign check: value & 0x80000000 == 0 (non-negative) -> return 5.
```

Negative check: `a = -2, b = 1` (32-bit hex):
```text
Init:   value = -2 & 0xFFFFFFFF = 0xFFFFFFFE
        carry =  1 & 0xFFFFFFFF = 0x00000001

Iter 1: sources = 0xFFFFFFFE & 0x00000001 = 0x00000000
        value   = 0xFFFFFFFE ^ 0x00000001 = 0xFFFFFFFF
        carry   = (0 << 1) & 0xFFFFFFFF   = 0x00000000     <-- loop terminates!

Sign check: 0xFFFFFFFF & 0x80000000 != 0 (negative!)
Decode:     ~(0xFFFFFFFF ^ 0xFFFFFFFF) = ~0 = -1           -> return -1.
```

---

## 7. Implementation Blueprint
1. **Initialize:** Set `mask = 0xFFFFFFFF`, then clamp both inputs to 32-bit representations: `value = a & mask` and `carry = b & mask`.
2. **Main loop:** Repeat while `carry` is nonzero:
   - Compute `sources = value & carry` (all bit positions that generate a carry).
   - Update `value` in place with `value ^= carry` (sum bits without carry).
   - Shift the carries left by 1 and clamp to 32 bits: `carry = (sources << 1) & mask`.
3. **Decode sign:** Check whether bit 31 is set via `value & 0x80000000`.
4. **Finalize:** If bit 31 is set, return `~(value ^ mask)` to restore Python's signed negative integer; otherwise return `value`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `a = 0` or `b = 0`: if `b == 0`, the loop runs 0 times and immediately handles positive or negative `a`.
  - Additive inverses (`a = -5, b = 5`): carries ripple all the way up to bit 31 and then bit 32 is masked off by `& 0xFFFFFFFF`, leaving `value = 0` and `carry = 0`.
  - Both negative (`a = -1000, b = -1000`): produces `-2000`, well above `-2^31` (`-2147483648`), so no 32-bit signed overflow occurs.
- **Implementation traps:**
  - **Mutating `value` before computing `sources`:** If you write `value ^= carry` first and then `carry = (value & carry) << 1`, you compute carries from the *updated* `value` instead of the original pair—wrong answer!
  - **Forgetting `& mask` on `carry = (sources << 1) & mask`:** Without masking inside the loop, negative + positive sums (like `-1 + 1`) push `carry` past bit 31 and loop forever.
  - **Forgetting `& mask` on the initial `a` and `b`:** If `b` is negative and unmasked initially, `value & carry` produces bits above bit 31 on the very first step.
  - **Using `~value` instead of `~(value ^ mask)`:** `~value` equals `-(value + 1)`, which for `0xFFFFFFFF` (`4294967295`) returns `-4294967296` instead of `-1`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `29. Divide Two Integers` | Not in repo | Also forbids standard arithmetic operators (`*`, `/`, `%`) and relies on bit shifts plus careful 32-bit signed range handling. |
| `190. Reverse Bits` | `run 190` | Operates on fixed 32-bit integer layouts in Python using bitwise shifts and masks, reinforcing 32-bit boundary thinking. |
| `136. Single Number` | `run 136` | Exercises the foundational XOR properties (`x ^ 0 = x`, `x ^ x = 0`) that power carry-free bitwise addition here. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the unmasked loop `while b: a, b = a ^ b, (a & b) << 1` hang in Python for `a = -1, b = 1`?
2. Why is the loop guaranteed to terminate in at most 32 iterations once `carry` is masked with `0xFFFFFFFF`?
3. How does `~(value ^ 0xFFFFFFFF)` convert a negative 32-bit pattern like `0xFFFFFFFE` back into Python's `-2`?

</details>
