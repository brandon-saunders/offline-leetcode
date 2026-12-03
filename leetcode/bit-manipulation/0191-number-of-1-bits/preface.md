# Preface: 191. Number of 1 Bits

> **Topic:** `bit-manipulation` · **Difficulty:** Easy · **Core Pattern:** Brian Kernighan's Bit-Clearing Trick (`n & (n - 1)`)

---

## 1. Prerequisites & Core Concepts
### Brian Kernighan's Algorithm (Lowest-Set-Bit Clearing)
- **What it is:** A classic bitwise identity—`n & (n - 1)`—that turns off (clears) the rightmost `1` bit of any positive integer `n` in a single `O(1)` operation, leaving all higher bits untouched.
- **How it works:** Subtracting `1` from `n` borrows across every trailing `0` up to the lowest `1` bit: that lowest `1` flips to `0`, all trailing `0`s to its right flip to `1`, and every bit to its left stays identical. When you bitwise-AND `n` with `n - 1`, the unchanged upper prefix survives, while the lowest `1` bit (`1 & 0 = 0`) and all flipped trailing bits (`0 & 1 = 0`) become `0`.
- **Key operations & costs:**
  - `n & (n - 1)` — clear the least significant set bit: `O(1)`
  - `n & 1` and `n >>= 1` — inspect and drop the rightmost bit (brute-force bit scan): `O(1)` per bit, `O(log n)` total
  - Repeated `n &= n - 1` until `n == 0` — counts set bits in `O(k)` time, where `k` is the number of `1` bits (`k <= 31` for positive 32-bit signed integers, so `O(1)` in fixed width)
- **Python toolkit:** No standard-library imports are required—only Python's built-in bitwise AND (`&`), subtraction (`-`), and `while` loop.
  - Because `n` is guaranteed positive (`1 <= n <= 2^31 - 1`), `n` stays non-negative throughout and converges strictly to `0`.
  - Python 3.10+ also provides a built-in `int.bit_count()` method (`n.bit_count()`) implemented in C, which is great to know for real-world Python code, though interviews expect you to derive and write the bitwise algorithm yourself.

---

## 2. Problem Reframing
- **In plain English:** Given a positive integer `n`, count how many bits in its binary representation are equal to `1` (its Hamming weight or popcount).
- **Input → Output:** Given an integer `n` in `[1, 2^31 - 1]`, return a single integer in `[1, 31]` representing the number of set (`1`) bits in `n`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "number of bits equal to `1`" / "Hamming weight" | Direct cue for bit-counting; zero bits carry no information and should ideally be skipped rather than inspected one by one. |
| `1 <= n <= 2^31 - 1` (positive 32-bit integer) | Both bit-scanning (`O(log n)`) and Kernighan (`O(k)`) are `O(1)` in fixed width, but Kernighan minimizes loop iterations for sparse inputs. |
| "Follow-up: If the function is called many times, how could you optimize it?" | Signals precomputing an 8-bit lookup table (256 entries) so each 32-bit integer is summed in 4 table lookups (`O(1)` with no loop). |

**What this rules out:**
- **String conversion (`bin(n).count('1')`):** Easy one-liner, but allocates a binary string and scans every bit including zeros; doesn't demonstrate bitwise mastery in an interview.
- **Fixed 32-iteration loop (`for _ in range(32)`):** Wastes iterations on leading zeros—for `n = 11` (`1011`), a fixed 32-bit loop does 28 unnecessary steps after `n` is already `0`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Shift `n` right one bit at a time (`while n: count += n & 1; n >>= 1`), checking every bit position from bit 0 up to the highest set bit.
- **Counterexample / Bottleneck:** Consider a sparse power of two such as `n = 128` (`10000000`, Example 2) or `n = 2^30 = 1073741824` (`1` followed by 30 zeros).
  - Bit-by-bit right shifting runs **8 iterations** for `128` and **31 iterations** for `2^30`, spending almost every step inspecting `0` bits.
  - Brian Kernighan's `n &= n - 1` runs **1 iteration** for both `128` and `2^30` (`10000000 & 01111111 = 00000000`), doing work strictly proportional to the number of `1` bits `k`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You don't need to ask "is this bit a `1`?" at every bit position. Instead, repeatedly **erase the rightmost `1` bit** with `n &= n - 1` and count how many erasures it takes to turn `n` into `0`.
- **State / Invariant:** At the start of each iteration:
  - `count` equals the exact number of `1` bits already stripped from the original `n`.
  - The current `n` holds the exact remaining uncounted `1` bits in their original positions (so `count + popcount(current n) == popcount(original n)`).
- **Transition / Progression:** Whenever `n != 0`, `n` has at least one set bit. Applying `n &= n - 1` strictly clears the lowest set bit (strictly reducing the number of `1` bits by 1) and increments `count` by 1. Because each step removes one `1` bit, the loop terminates in exactly `k` steps when `n == 0`.

---

## 6. Visual Dry Run
Tracing Example 1: `n = 11` (binary `1011`), expected output = `3`.

```text
Step | Current n (bin) | n - 1 (bin) | n & (n - 1) (bin) | Cleared Bit | count
-----+-----------------+-------------+-------------------+-------------+------
init | 11  (1011)      | -           | -                 | -           | 0
  1  | 11  (1011)      | 10  (1010)  | 10  (1010)        | bit 0       | 1
  2  | 10  (1010)      |  9  (1001)  |  8  (1000)        | bit 1       | 2
  3  |  8  (1000)      |  7  (0111)  |  0  (0000)        | bit 3       | 3
done |  0  (0000)      | (loop ends) | -                 | -           | 3
```

**Key decision at Step 3:** When `n = 8` (`1000`), subtracting `1` borrows across bit 2 (a `0`) all the way to bit 3, producing `7` (`0111`). ANDing `1000 & 0111` jumps straight past the zero at bit 2 and clears bit 3 in a single step!

---

## 7. Implementation Blueprint
1. **Initialize:** Set an integer counter `count` to `0`.
2. **Main loop:** Repeat while `n` is nonzero (`n != 0`).
3. **Update / Transition:**
   - Clear the lowest set bit of `n` by replacing `n` with `n & (n - 1)`.
   - Increment `count` by `1`.
4. **Finalize:** Once `n` becomes `0`, return `count`. *(For the many-calls follow-up, precompute a 256-entry lookup table `table[b]` storing the bit count of each 8-bit byte `0..255`, then sum `table[n & 0xFF]`, `table[(n >> 8) & 0xFF]`, `table[(n >> 16) & 0xFF]`, and `table[(n >> 24) & 0xFF]`.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n = 1` (minimum allowed input) → `1 & 0 = 0`, returns `1` in 1 step.
  - `n = 2^k` (any power of two, e.g., `128`) → `n & (n - 1) == 0` immediately; returns `1` in 1 step. (This is also the classic `O(1)` test for whether a positive integer is a power of two!)
  - `n = 2^31 - 1` (`2147483647`, 31 consecutive `1` bits) → worst case for Kernighan's trick: runs 31 iterations and returns `31`.
  - `n = 0` (outside constraints here, but good defensive practice) → `while n:` never enters and cleanly returns `0`.
- **Implementation traps:**
  - **Confusing `n & (n - 1)` with `n & -n`:** `n & (n - 1)` *clears* the lowest set bit (reducing `n` toward `0`), whereas `n & -n` *isolates* the lowest set bit as a power of two. Writing `n &= -n` keeps only one bit and causes an infinite loop!
  - **Negative integers in Python (if generalizing beyond constraints):** Because Python uses infinite two's complement for negative ints (conceptually infinite leading `1`s), `while n:` with `n >>= 1` loops forever on negative `n` (`-1 >> 1 == -1`), and `n & (n - 1)` requires masking with `n &= 0xFFFFFFFF` first if working with unsigned 32-bit interpretations of negative inputs.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `338. Counting Bits` | `run 338` | Directly generalizes 191 to compute the Hamming weight of *every* number from `0` to `n` in `O(n)` total time using DP with `dp[i] = dp[i & (i - 1)] + 1`. |
| `201. Bitwise AND of Numbers Range` | Not in repo | Reuses the exact same `x &= x - 1` Kernighan bit-clearing trick to strip set bits from `right` until `right <= left`. |
| `190. Reverse Bits` | `run 190` | Complementary 32-bit manipulation problem where every zero bit's position matters, preventing you from skipping zeros. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does `n & (n - 1)` always clear the lowest set bit without altering any bits above it?
2. On what kind of input does Brian Kernighan's algorithm outperform bit-by-bit shifting the most, and what is its worst-case number of iterations for `1 <= n <= 2^31 - 1`?
3. How would you optimize `hammingWeight` if it were invoked millions of times in a tight loop?

</details>
