# Preface: 268. Missing Number

> **Topic:** `bit-manipulation` · **Difficulty:** Easy · **Core Pattern:** Bitwise XOR Cancellation (Index–Value Pairing)

---

## 1. Prerequisites & Core Concepts
### Bitwise XOR Self-Cancellation
- **What it is:** Exclusive OR (`^`) is a bitwise operator whose algebraic properties turn any collection of paired numbers plus one unpaired number into the unpaired number alone—without sorting or extra memory.
- **How it works:** Three fundamental identities drive the entire solution:
  - **Self-inverse:** `x ^ x = 0` — any value XORed with itself vanishes completely.
  - **Identity:** `x ^ 0 = x` — XORing with zero leaves a value unchanged.
  - **Commutativity & Associativity:** `a ^ b ^ c = c ^ a ^ b` — the order in which numbers arrive does not matter, so matching pairs cancel even when scattered arbitrarily across an array.
- **Key operations & costs:**
  - `acc ^= x` — fold an integer into the XOR accumulator: `O(1)`
  - Single pass pairing each index with its array value: `O(n)` time, `O(1)` space
- **Python toolkit:** No standard-library imports are required—only Python's built-in bitwise XOR (`^`), `len()`, and `enumerate()`.
  - `for index, value in enumerate(nums):` yields every index `0, 1, ..., n - 1` alongside `nums[index]` in a single readable pass, leaving only the upper bound `n = len(nums)` to include explicitly.

---

## 2. Problem Reframing
- **In plain English:** You are given `n` distinct integers drawn from the `n + 1` values `{0, 1, 2, ..., n}`, so exactly one value from that full range is missing. Find the missing value in `O(n)` time and `O(1)` extra space.
- **Input → Output:** Given a list `nums` of `n` distinct integers (`1 <= n <= 10^4`, `0 <= nums[i] <= n`), return the sole integer in `[0, n]` absent from `nums`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "distinct integers chosen from `[0, n]`... Exactly one integer is absent" | You know the **exact complete set** `[0, n]`; combining it with `nums` creates pairs for every present number and a singleton for the missing one. |
| `1 <= n <= 10^4` with follow-up "`O(n)` time and `O(1)` extra space" | Rules out `O(n^2)` membership scans, `O(n log n)` sorting, and `O(n)` hash sets; points directly to XOR cancellation (or Gauss's sum). |
| Array indices are `0 .. n - 1` while values span `0 .. n` | Indices already supply `n` of the `n + 1` expected integers for free—only `n` itself needs to be seeded into the accumulator. |

**What this rules out:**
- **Hash set (`set(nums)`):** Runs in `O(n)` time, but uses `O(n)` extra space—failing the `O(1)` space follow-up.
- **Sorting + index mismatch scan:** Takes `O(n log n)` time and mutates the input array.
- **Gauss's sum (`n * (n + 1) // 2 - sum(nums)`):** Also `O(n)` time and `O(1)` space (and safe in Python's arbitrary-precision ints), whereas XOR avoids integer overflow completely in fixed-width languages (like 32-bit C++/Java) and generalizes directly to bit-manipulation problems.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Time/Space Trap):** Either scan `for candidate in range(n + 1): if candidate not in nums:` (`O(n^2)` time, up to `~10^8` operations for `n = 10^4`) or build `present = set(nums)` (`O(n)` extra space).
- **Subtle XOR Bug (Off-by-One Trap):** Initializing `missing = 0` and XORing only `index` and `value` inside `enumerate(nums)`, forgetting to include `n = len(nums)`.
  - **Counterexample 1:** `nums = [0, 1]` (`n = 2`, missing `2`).
    - Forgetting `n` computes `(0 ^ 0) ^ (1 ^ 1) = 0` — returns `0` instead of `2`!
  - **Counterexample 2:** `nums = [3, 0, 1]` (`n = 3`, missing `2`).
    - Forgetting `n` computes `(0 ^ 1 ^ 2) ^ (3 ^ 0 ^ 1) = 2 ^ 3 = 1` — because `3` was never paired with an index `3`, it fails to cancel and corrupts the answer!

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Imagine combining two multisets: the **complete reference set** `{0, 1, ..., n}` and the **actual array** `nums`. Every number that is present appears **twice** (once in `{0..n}`, once in `nums`), while the single missing number appears **once** (only in `{0..n}`). XORing all `2n + 1` numbers cancels every present pair (`x ^ x = 0`) and leaves the missing number standing alone!
- **State / Invariant:** After processing the first `k` elements (`0 <= k <= n`):
  - `missing` holds `n ^ (0 ^ 1 ^ ... ^ (k - 1)) ^ (nums[0] ^ nums[1] ^ ... ^ nums[k - 1])`.
- **Transition / Progression:**
  - Seeding `missing = len(nums)` covers the endpoint `n` that `enumerate(nums)` never visits as an index.
  - Each loop iteration folds both `index` (from `{0..n-1}`) and `value` (from `nums`) into `missing`. Because XOR is commutative and associative, order doesn't matter—once the loop finishes (`k == n`), every number in `[0, n]` has been XORed twice except the absent one.

---

## 6. Visual Dry Run
Tracing Example 1: `nums = [3, 0, 1]` (`n = 3`, expected output = `2`).

```text
Step | index | value | Operation               | missing (dec) | missing (bin) | Conceptual Uncancelled Pool
-----+-------+-------+-------------------------+---------------+---------------+-----------------------------
init | -     | -     | missing = len(nums) = 3 | 3             | 011           | {3}
  0  | 0     | 3     | ^= 0, then ^= 3         | 0             | 000           | {3, 0, 3} -> {0}
  1  | 1     | 0     | ^= 1, then ^= 0         | 1             | 001           | {0, 1, 0} -> {1}
  2  | 2     | 1     | ^= 2, then ^= 1         | 2             | 010           | {1, 2, 1} -> {2}
```

**Key observation:**
- At step 0, `value = 3` immediately cancels the initial seed `n = 3` (`3 ^ 3 = 0`).
- At step 1, `value = 0` cancels the `index = 0` folded in earlier.
- At step 2, `value = 1` cancels `index = 1`, leaving only `index = 2` (`010`) with no matching value in `nums` → returns `2`.

---

## 7. Implementation Blueprint
1. **Initialize:** Set an accumulator `missing` equal to `len(nums)` so the upper bound `n` is included in the XOR fold.
2. **Main loop:** Iterate over `(index, value)` pairs of `nums` using `enumerate(nums)`.
3. **Update / Transition:** In each iteration, XOR `index` into `missing`, and XOR `value` into `missing` (equivalently `missing ^= index ^ value`).
4. **Finalize:** After the loop finishes, return `missing`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `nums = [0]` (`n = 1`) → `missing` starts at `1`, XORs `0` and `0` → returns `1`.
  - `nums = [1]` (`n = 1`) → `missing` starts at `1`, XORs `0` and `1` → returns `0`.
  - Missing `0` (e.g., `nums = [1, 2, 3]`) → `n = 3` cancels `3`, indices `1, 2` cancel `1, 2`, leaving `index = 0` → returns `0`.
  - Missing `n` (e.g., `nums = [0, 1]`, Example 2) → indices `0, 1` cancel values `0, 1`, leaving the initial seed `n = 2` untouched → returns `2`.
- **Implementation traps:**
  - **Forgetting to seed `missing = len(nums)`:** Starting at `0` leaves out `n` from the reference range `[0, n]` and produces the wrong answer on almost every input.
  - **Accidentally seeding `len(nums) + 1`:** Off-by-one error—the inclusive range `[0, n]` ends at `n = len(nums)`, not `n + 1` (since `0` is included).
  - **Operator precedence if combining updates:** `missing ^= index ^ value` is safe because `^` is associative and `^=` evaluates its entire right-hand side first.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `136. Single Number` | `run 136` | Uses the exact same XOR cancellation engine; 136 already has pairs inside the input, whereas 268 synthesizes pairs using `[0, n]`. |
| `260. Single Number III` | Not in repo | Extends XOR cancellation to **two** unpaired numbers by partitioning on the lowest set bit of `a ^ b`. |
| `41. First Missing Positive` | Not in repo | Harder cousin where numbers can be negative, `> n`, or duplicated—breaking XOR cancellation and requiring in-place cyclic placement. |
| `287. Find the Duplicate Number` | `run 287` | Dual problem (`n + 1` numbers in `[1, n]` with a repeat); because the duplicate may appear more than twice, simple XOR fails and Floyd's cycle detection is used instead. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must the XOR accumulator start at `len(nums)` rather than `0` when looping with `enumerate(nums)`?
2. Which three algebraic properties of XOR guarantee that `nums` does not need to be sorted for all present numbers to cancel?
3. Why is XOR often preferred over Gauss's formula `n * (n + 1) // 2 - sum(nums)` in fixed-width integer languages, and when does simple XOR stop working (e.g., if two numbers are missing or one number is duplicated arbitrarily)?

</details>
