# Preface: 136. Single Number

> **Topic:** `bit-manipulation` · **Difficulty:** Easy · **Core Pattern:** Bitwise XOR Pair Cancellation

---

## 1. Prerequisites & Core Concepts
### Bitwise XOR (`^`) Algebraic Properties
- **What it is:** Bitwise XOR compares two integers bit by bit, outputting `1` where the bits differ and `0` where they match. Crucially, XOR behaves as addition modulo 2 independently at every bit position.
- **How it works:** Four algebraic laws turn XOR into an `O(1)`-space pair annihilator:
  1. **Self-inverse:** `a ^ a = 0` (any number XORed with itself vanishes).
  2. **Identity:** `a ^ 0 = a` (XORing with `0` preserves any number).
  3. **Commutativity:** `a ^ b = b ^ a` (order does not matter).
  4. **Associativity:** `(a ^ b) ^ c = a ^ (b ^ c)` (grouping does not matter).
  Because of laws 3 and 4, XORing every element of an array produces the exact same result as grouping equal pairs side-by-side — every pair cancels to `0`, leaving only the unpaired singleton.
- **Key operations & costs:**
  - Single bitwise XOR `unpaired ^= value`: `O(1)` per element.
  - Full pass over `n` elements: `O(n)` time, `O(1)` auxiliary space.
- **Python toolkit:** Only Python's built-in bitwise XOR operator (`^` / `^=`) on `int` is needed — no standard-library imports apply.
  - Python's arbitrary-precision `int` treats negative integers as infinite-width two's complement under bitwise operators, so `-5 ^ -5 == 0` and `-5 ^ 0 == -5` work seamlessly with zero sign-handling special cases.

---

## 2. Problem Reframing
- **In plain English:** Given an array where every integer appears twice except one lonely integer that appears once, find and return that lone integer in linear time and constant extra space.
- **Input → Output:** A nonempty integer list `nums` (odd length, with `(n - 1) / 2` pairs and `1` singleton) → the single unpaired integer (which may be negative, zero, or positive).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "every other value occurs **exactly twice**" | Parity (mod 2) cancellation — bitwise XOR annihilates pairs (`x ^ x = 0`). |
| "linear time and use only constant extra space" | Rules out sorting (`O(n log n)`) and hash maps/sets (`O(n)` space); demands an `O(1)`-state streaming accumulator. |
| "`1 <= nums.length <= 3 * 10^4`", values in `[-3 * 10^4, 3 * 10^4]` | Quadratic `O(n^2)` scans (~`9 × 10^8` ops) are too slow; negative values exist, so any bit trick must handle signed ints cleanly (XOR does!). |

**What this rules out:**
- **Hash set / frequency map (`Counter`):** Runs in `O(n)` time, but uses up to `(n + 1) / 2` entries (`O(n)` space), violating the `O(1)` extra space requirement.
- **Sort and compare neighbors:** Uses `O(1)` extra space (if in-place), but takes `O(n log n)` time, violating the linear-time requirement.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Track seen numbers in a hash set (inserting on first sight, removing on second sight), or sort `nums` and check adjacent pairs, or count each element with a nested loop.
- **Counterexample / Bottleneck:**
  - **Nested loop scan:** On `nums` of length `n = 30,000`, checking each element against all others takes `~9 × 10^8` comparisons (`O(n^2)` time).
  - **Hash set (`seen`):** On `[1, 2, 3, ..., 15000, 15001, 1, 2, ..., 15000]`, all `15,001` distinct elements are live in `seen` simultaneously before any removal occurs — `O(n)` space, violating the `O(1)` space requirement.
  - **Naive arithmetic sum (`2 * sum(set(nums)) - sum(nums)`):** Still requires building `set(nums)` in `O(n)` space!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** You never need to know *which* elements you have seen — you only need to track the **bit-by-bit parity** of how many times each bit has been `1` across the array. Every duplicate value flips the exact same bits twice (net change `0`), so the final parity bitmask is literally the binary representation of the unique number.
- **State / Invariant:**
  - `unpaired`: equals the bitwise XOR of all elements processed so far (`nums[0] ^ nums[1] ^ ... ^ nums[i]`).
  - Any value seen an **even** number of times so far contributes `0` to `unpaired`; any value seen an **odd** number of times contributes itself.
- **Transition / Progression:**
  - Start with `unpaired = 0` (the XOR identity).
  - Fold each `value` in `nums` into `unpaired` via `unpaired ^= value`.
  - Order of traversal does not matter because XOR is commutative and associative; once all elements are visited, all pairs have cancelled out and `unpaired` holds the sole singleton.

---

## 6. Visual Dry Run
Trace on **Example 2** (`nums = [4, 1, 2, 1, 2]`), where pairs are interleaved:

```text
Init: unpaired = 0 (000₂)

Step | value | value (bin) | Operation         | unpaired (bin) | unpaired (dec) | Active odd-count values
-----+-------+-------------+-------------------+----------------+----------------+------------------------
  1  |   4   |    100      | 000 ^ 100 = 100   |      100       |       4        | {4}
  2  |   1   |    001      | 100 ^ 001 = 101   |      101       |       5        | {4, 1}
  3  |   2   |    010      | 101 ^ 010 = 111   |      111       |       7        | {4, 1, 2}
  4  |   1   |    001      | 111 ^ 001 = 110   |      110       |       6        | {4, 2}   (1s cancelled!)
  5  |   2   |    010      | 110 ^ 010 = 100   |      100       |       4        | {4}      (2s cancelled!)

Result: unpaired = 4.
```

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Set `unpaired = 0`.
2. **Main loop:**
   - Iterate through every `value` in `nums`.
3. **Update / Transition:**
   - Update `unpaired ^= value`.
4. **Finalize:**
   - Return `unpaired`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-element array (`nums = [1]` or `nums = [-7]`): `0 ^ value = value` returns immediately.
  - Singleton is `0` (e.g., `nums = [5, 0, 5]`): pairs cancel to `0`, `0 ^ 0 = 0` works seamlessly.
  - All negative numbers (e.g., `nums = [-3, -1, -3]`): `-3 ^ -3 = 0`, `0 ^ -1 = -1` works automatically under Python's two's-complement bitwise XOR.
- **Implementation traps:**
  - **Initializing `unpaired = 1` instead of `0`:** `1` is NOT the XOR identity (`x ^ 1` flips the least significant bit of the final answer). Always initialize to `0`.
  - **Applying XOR when multiplicity is 3 (or any odd count):** XOR only cancels **even** multiplicities (`x ^ x ^ x = x`). If duplicates appear 3 times, switch to mod-3 bit counting (`137. Single Number II`).

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `137. Single Number II` | Not in repo | Generalizes pair cancellation (mod 2 via XOR) to triple cancellation (mod 3 via per-bit counting or a two-bitmask state machine). |
| `260. Single Number III` | Not in repo | Extends XOR cancellation to **two** unique numbers by partitioning `nums` on a bit where the two singletons differ (`diff & -diff`). |
| `268. Missing Number` | `run 268` | Applies the exact same XOR cancellation trick across array values and indices `0..n` to find the single missing integer. |
| `1442. Count Triplets That Can Form Two Arrays of Equal XOR` | Not in repo | Uses the same XOR self-cancellation property (`a ^ b == 0` iff `a == b`) over prefix XORs. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Which four algebraic properties of XOR guarantee that interleaved pairs cancel out regardless of their positions in `nums`?
2. Why does XOR work on negative integers in Python without any sign-bit adjustments?
3. What happens if every duplicate appears **three** times instead of twice, and why does plain XOR fail?

</details>
