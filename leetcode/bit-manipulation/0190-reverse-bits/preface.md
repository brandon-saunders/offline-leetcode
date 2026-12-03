# Preface: 190. Reverse Bits

> **Topic:** `bit-manipulation` · **Difficulty:** Easy · **Core Pattern:** Fixed-Width Bit-by-Bit Shifting (and Butterfly Bit Swap)

---

## 1. Prerequisites & Core Concepts
### Bitwise Shift & Mask Operations (Fixed 32-Bit Width)
- **What it is:** Bitwise operators manipulate an integer's individual binary digits directly without converting to strings or arrays. For fixed-width problems, every integer is treated as an exact 32-bit sequence—including leading zeros that Python normally omits when displaying numbers.
- **How it works:** Think of an integer as a 32-slot conveyor belt of bits. Using `& 1` reads the rightmost bit (the least significant bit, LSB), `>> 1` slides the source belt right to discard the consumed bit, `<< 1` makes room at the right end of an accumulator belt, and `|` places the extracted bit into that newly opened slot.
- **Key operations & costs:**
  - `n & 1` — extract the LSB (`0` or `1`): `O(1)`
  - `n >>= 1` — logical right shift by 1 (drops LSB, divides non-negative `n` by 2): `O(1)`
  - `acc <<= 1` — left shift by 1 (opens a `0` at bit position 0): `O(1)`
  - `acc | bit` — set bit 0 of `acc` to `bit` (after shifting `acc` left): `O(1)`
- **Python toolkit:** No standard-library imports are required—only Python's built-in bitwise operators (`&`, `|`, `<<`, `>>`) and `range(32)`.
  - Python integers have arbitrary precision (no automatic 32-bit wraparound), so you must explicitly control the 32-bit width via a fixed loop count (`range(32)`) or explicit 32-bit hex masks (e.g., `0xFFFF0000`).
  - For debugging only, `f"{n:032b}"` formats `n` as a zero-padded 32-character binary string without the `0b` prefix.

### Divide-and-Conquer Butterfly Bit Swap (Bonus Optimization)
- **What it is:** A branchless parallel reversal that recursively swaps adjacent bit blocks of halving sizes: 16-bit halves, 8-bit bytes, 4-bit nibbles, 2-bit pairs, and 1-bit neighbors.
- **How it works:** Complementary repeating hex masks isolate the left and right sub-blocks simultaneously across the entire 32-bit word (`0xFFFF0000` / `0x0000FFFF`, down to `0xAAAAAAAA` / `0x55555555`). Shifting left blocks right and right blocks left, then ORing them together, reverses all 32 bits in `log₂(32) = 5` constant-time steps.

---

## 2. Problem Reframing
- **In plain English:** Treat a non-negative integer `n` as a full 32-bit binary sequence padded with leading zeros on the left. Reverse the order of all 32 bits—so bit `i` moves to bit `31 - i`—and return the resulting integer.
- **Input → Output:** Given a single even integer `n` in `[0, 2^31 - 2]`, return the integer formed by reversing all 32 of its bits (if `n == 0`, return `0`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Reverse the order of all 32 bits... Include leading zeroes" | You **must** process a fixed width of 32 bit positions; terminating when `n == 0` drops leading zeros and shifts the answer to the wrong magnitude. |
| Single 32-bit integer (`0 <= n <= 2^31 - 2`) | Input width `w = 32` is constant, so a 32-step bit loop runs in `O(1)` time and `O(1)` space; a butterfly swap does it in `O(log w) = 5` steps. |
| "Follow-up: How could you optimize if called many times?" | Signals decomposing the 32-bit integer into four 8-bit chunks and caching a 256-entry byte-reversal lookup table. |

**What this rules out:**
- **String-based reversal (`f"{n:032b}"[::-1]`):** Works and is `O(1)` for fixed 32 bits, but allocates strings and performs base-2 formatting/parsing—avoid it when pure bitwise operations are cleaner and faster.
- **`while n:` bit-stripping loops (e.g., Brian Kernighan's trick):** Skipping zero bits loses positional information; here, every zero bit contributes a mandatory left-shift to the reversed result.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Mirror base-10 integer reversal by looping `while n > 0:`, popping `n & 1`, shifting it into `reversed_value`, and stopping once `n` becomes `0`.
- **Counterexample / Bottleneck:** Take `n = 2` (`00000000000000000000000000000010` in 32-bit binary).
  - Stopping when `n == 0` runs only 2 iterations: pops `0`, then pops `1`, and returns `1` (`...0001`).
  - The true 32-bit reversal moves bit 1 to bit 30 (`01000000000000000000000000000000`), which equals `1073741824`.
  - Stopping early omits the 30 leading zeros of `n`, which are supposed to become 30 **trailing** zeros in the output—shrinking the result by a factor of `2^30`!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Reversing bits is just **popping from the right end of `n` and pushing onto the right end of `reversed_value`**—exactly 32 times. The first bit popped (original bit 0) gets left-shifted 31 times by subsequent iterations, naturally landing at bit 31.
- **State / Invariant:** After `k` iterations (`0 <= k <= 32`):
  - `reversed_value` holds the exact reversal of the lowest `k` bits of the original `n` in its lowest `k` bit positions.
  - `n` holds the remaining `32 - k` upper bits of the original input (with implicit leading zeros above them).
- **Transition / Progression:** Each step shifts `reversed_value` left by 1 (preserving all previously placed bits while opening bit 0), injects `n & 1` into bit 0, and shifts `n` right by 1. Running strictly 32 times guarantees that even after `n` becomes `0`, the remaining iterations push trailing zeros into `reversed_value` until all bits reach their mirrored positions `31 - i`.

---

## 6. Visual Dry Run
Tracing Example 1: `n = 43261596` (`00000010_10010100_00011110_10011100`), target = `964176192`.

```text
Iter | Extracted (n & 1) | reversed_value (binary built so far)    | Remaining n (high bits)
-----+-------------------+-----------------------------------------+----------------------------------
init | -                 | 0                                       | 00000010_10010100_00011110_10011100
  1  | 0                 | 0                                       | 00000010_10010100_00011110_1001110
  2  | 0                 | 00                                      | 00000010_10010100_00011110_100111
  3  | 1                 | 001                                     | 00000010_10010100_00011110_10011
  4  | 1                 | 0011                                    | 00000010_10010100_00011110_1001
  5  | 1                 | 00111                                   | 00000010_10010100_00011110_100
  6  | 0                 | 001110                                  | 00000010_10010100_00011110_10
  7  | 0                 | 0011100                                 | 00000010_10010100_00011110_1
  8  | 1                 | 00111001  (= 57; low byte reversed!)    | 00000010_10010100_00011110
 ... | (iters 9..24)     | 00111001_01111000_00101001              | 00000010
 25  | 0                 | 00111001_01111000_00101001_0            | 00000001
 26  | 1                 | 00111001_01111000_00101001_01 (15065253)| 00000000  <-- n hits 0 here!
27-32| 0 (six times)     | 00111001_01111000_00101001_01000000     | 00000000  <-- 6 trailing zeros added
```

**Key decision at iter 26 → 32:** Even though `n` reaches `0` after iteration 26 (`reversed_value = 15065253`), continuing through iteration 32 shifts those 6 leading zeros of `n` in as trailing zeros (`15065253 << 6 = 964176192`).

---

## 7. Implementation Blueprint
1. **Initialize:** Set an accumulator `reversed_value` to `0`.
2. **Main loop:** Loop strictly 32 times (one iteration per bit position from bit 0 to bit 31, never stopping early when `n` becomes `0`).
3. **Update / Transition:**
   - Shift `reversed_value` left by 1 to make room at its least significant bit.
   - Extract the least significant bit of `n` using bitwise AND with `1` and combine it into `reversed_value` using bitwise OR.
   - Shift `n` right by 1 to expose the next bit for the following iteration.
4. **Finalize:** After all 32 iterations complete, return `reversed_value`. *(For the follow-up with many calls, precompute a 256-entry lookup table for 8-bit reversals, split `n` into 4 bytes via shifts and `& 0xFF`, and reassemble the reversed bytes in reverse order.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n = 0` → all 32 bits are `0`; output is `0`.
  - `n = 2147483644` (`2^31 - 4`, Example 2) → bits 31, 1, 0 are `0` and bits 2..30 are `1`; reversed has bits 31, 30, 0 as `0` and bits 1..29 as `1` (`1073741822`).
  - `n = 2^31 - 2` (maximum input under the constraints) → `0111...1110` is a palindrome in 32 bits, so reversing it returns `2^31 - 2` unchanged.
- **Implementation traps:**
  - **Operator precedence bug:** In Python, `<<` has **higher** precedence than `|`, and `&` has **higher** precedence than `|`, so `(reversed_value << 1) | (n & 1)` works—but `reversed_value << 1 + (n & 1)` is a classic trap because `+` binds tighter than `<<`! Always parenthesize shift and mask expressions explicitly.
  - **Shifting `reversed_value` after ORing instead of before:** Shifting left *after* inserting the bit adds one extra shift on iteration 32, doubling the answer! Always shift left *before* inserting `n & 1`.
  - **Butterfly swap mask typo:** In the bonus divide-and-conquer solution, mixing up `0xCCCCCCCC` (`1100...`) with `0x33333333` (`0011...`) or forgetting to mask before left-shifting in Python leaks bits above bit 31 because Python integers do not truncate at 32 bits.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `7. Reverse Integer` | `run 7` | Uses the exact same pop-and-push reversal loop, but in base 10 (`% 10`, `* 10`, `// 10`) with variable length and overflow checks instead of fixed 32-bit width. |
| `191. Number of 1 Bits` | `run 191` | Also inspects the bits of a 32-bit integer, but only counts set bits—so it can jump over zeros with `n & (n - 1)`, which 190 cannot do. |
| `201. Bitwise AND of Numbers Range` | Not in repo | Also shifts bits right and reconstructs them with left shifts, but strips differing low-order bits rather than reversing all 32 positions. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does terminating the loop with `while n:` fail on `n = 2`, and what happens to `n`'s leading zeros in the correct 32-iteration loop?
2. Why must you left-shift `reversed_value` *before* ORing `(n & 1)` rather than after?
3. How does the butterfly divide-and-conquer approach reverse 32 bits in 5 steps, and how would you optimize `reverseBits` if it is called millions of times?

</details>
