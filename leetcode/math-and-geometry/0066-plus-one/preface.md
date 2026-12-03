# Preface: 66. Plus One

> **Topic:** `math-and-geometry` · **Difficulty:** Easy · **Core Pattern:** Right-to-Left Carry Propagation

---

## 1. Prerequisites & Core Concepts
### Positional Base-10 Arithmetic & Carry Propagation
- **What it is:** Representing a nonnegative integer as an array of decimal digits (most significant digit at index `0`, least significant digit at index `n - 1`) and performing addition directly on the digits without converting to a numeric type.
- **How it works:** Adding `1` only changes the rightmost digit unless that digit is `9`. Whenever a `9` receives a carry of `1`, it wraps to `0` and passes a carry of `1` one position to the left. The first digit `< 9` absorbs the carry and stops the cascade immediately.
- **Key operations & costs:**
  - Reverse index traversal (`n - 1` down to `0`): `O(n)` worst-case, `O(1)` when the last digit `< 9`
  - In-place element update (`digits[i] += 1` or `digits[i] = 0`): `O(1)`
  - Prepending a leading `1` on overflow (`[1] + digits`): `O(n)` (occurs only when every digit is `9`)
- **Python toolkit:** This problem uses only Python built-ins (`list`, `range`).
  - `range(len(digits) - 1, -1, -1)` walks valid indices backward from the least significant digit (`n - 1`) to the most significant digit (`0`) without allocating a reversed copy.
  - `[1] + digits` builds a new list with a leading `1` in `O(n)` time when all digits overflowed to `0`.
  - Modifying `digits` in place avoids extra memory in every non-overflow case; note the prompt explicitly allows mutating the input list.

---

## 2. Problem Reframing
- **In plain English:** You are given a large nonnegative integer written out as an array of single decimal digits. Increment the number by `1` and return the resulting array of digits.
- **Input → Output:** Given `digits: list[int]` of length `1..100` (each `0..9`, no leading zeroes except `[0]`), return `list[int]` representing the value `+ 1` (which has length `n`, or `n + 1` if every digit was `9`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "most significant digit first" + "Add one" | Carry flows right-to-left (least significant to most significant), so traverse from `len(digits) - 1` down to `0`. |
| `1 <= len(digits) <= 100` | Value can reach `10^100 - 1`, far beyond 64-bit integers (`~1.8 * 10^19`); operate directly on digits rather than fixed-width integer conversion. |
| Incrementing specifically by `1` (not an arbitrary number) | The carry is always either `1` or `0`; once absorbed by any digit `< 9`, no remaining prefix digits can ever change, enabling immediate early return. |

**What this rules out:**
- **String/integer round-trip conversion:** Converting `digits -> str -> int -> +1 -> str -> digits` works in Python only because Python has arbitrary-precision ints, still costs `O(n^2)` in base conversion (`str`/`int` on big decimals) and `O(n)` extra space, and fails outright in fixed-width integer languages.
- **Two-pass or explicit `carry` variable loops:** Because you only add `1`, you do not need `divmod` or a separate `carry` variable—any digit `< 9` absorbs the carry and terminates the loop immediately.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Join the digits into an integer, add `1`, and split it back into digits—or simply increment `digits[-1]` and handle `digits[-1] == 10` as a one-off case.
- **Counterexample / Bottleneck:**
  - Single-digit carry check fails on chained nines: for `digits = [1, 9, 9]`, carrying only once leaves `[1, 10, 0]` instead of `[2, 0, 0]`; for `digits = [9, 9]`, the carry ripples past index `0` and requires growing the array to `[1, 0, 0]`.
  - Integer conversion (`int("".join(...))`) overflows 64-bit signed integers as soon as `len(digits) >= 19` (e.g., `100` digits is `10^99`), and in Python incurs `O(n^2)` decimal-binary conversion overhead plus `O(n)` temporary strings.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Adding `1` to a decimal number flips a contiguous suffix of trailing `9`s into `0`s and increments the single digit immediately to the left of that suffix by `1`. Every digit further left is completely untouched.
- **State / Invariant:** At step `index` during the right-to-left scan:
  - Every position `j > index` was originally `9` and has already been set to `0`.
  - There is an active carry of `1` entering position `index`.
- **Transition / Progression:**
  - If `digits[index] < 9`, adding the incoming carry of `1` produces no new carry (`<= 9`), so incrementing `digits[index]` restores the exact final answer—return immediately.
  - If `digits[index] == 9`, adding `1` yields `10`, so set `digits[index] = 0` and let the invariant hold for `index - 1`.
  - If the loop exhausts all indices, every digit was `9` and is now `0`; prepending `1` produces `10^n`.

---

## 6. Visual Dry Run
Case A — Example 1 (`digits = [1, 2, 3]`):
```text
index = 2: digits[2] = 3 < 9  -->  increment to 4, return [1, 2, 4] immediately (O(1) work!)
```

Case B — Multi-digit carry (`digits = [1, 9, 9]`):
```text
Start:     [1, 9, 9]       incoming carry = 1
                  ^ index = 2: digit is 9 -> set to 0, carry continues left
Step 1:    [1, 9, 0]
               ^    index = 1: digit is 9 -> set to 0, carry continues left
Step 2:    [1, 0, 0]
            ^       index = 0: digit is 1 < 9 -> increment to 2, RETURN!
Result:    [2, 0, 0]
```

Case C — Example 3 / All-nines overflow (`digits = [9]`):
```text
Start:     [9]             incoming carry = 1
            ^ index = 0: digit is 9 -> set to 0, loop finishes
After loop: [0]            all digits were 9 -> prepend 1
Result:    [1, 0]
```

---

## 7. Implementation Blueprint
1. **Initialize:** No auxiliary data structures are needed; prepare a backward loop index from `len(digits) - 1` down to `0` inclusive.
2. **Main loop:** Inspect `digits[index]` at each step from right to left.
3. **Update / Transition:**
   - If `digits[index] < 9`, increment `digits[index]` by `1` and immediately return `digits`.
   - Otherwise (`digits[index] == 9`), overwrite `digits[index]` with `0` and continue to `index - 1`.
4. **Finalize:** Reaching the line after the loop means every original digit was `9` and has been turned into `0`; return a new list with `1` prepended in front of `digits`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `digits = [0]`: `0 < 9` on the first iteration -> returns `[1]`.
  - `digits = [9]` or `[9, 9, ..., 9]` (length `100`): entire array becomes zeroes, requiring length `n + 1` output `[1, 0, ..., 0]`.
  - Trailing zeroes like `[1, 0, 0]`: stops immediately at the last digit (`0 < 9`) -> `[1, 0, 1]`.
- **Implementation traps:**
  - **Off-by-one in backward `range`:** Writing `range(len(digits) - 1, 0, -1)` skips index `0` and fails on `[9]` or `[8]`; the stop argument must be `-1` so index `0` is included.
  - **Forgetting the all-nines return:** Returning `digits` after the loop instead of `[1] + digits` produces `[0, 0]` for `[9, 9]`.
  - **Using `digits.insert(0, 1)` vs `[1] + digits`:** Both are `O(n)`, so either is fine, though `[1] + digits` is concise and avoids mutating while returning a fresh list.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `2. Add Two Numbers` | `run 2` | Same digit-by-digit carry propagation, but adds two arbitrary-length numbers stored in linked lists (so carry can occur at every position). |
| `43. Multiply Strings` | `run 43` | Extends grade-school base-10 digit arithmetic and carry handling to full multiplication of two large numbers. |
| `7. Reverse Integer` | `run 7` | Manipulates base-10 digits directly while reasoning carefully about overflow and digit boundaries. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why can we return immediately the first time we encounter a digit strictly less than `9`?
2. What invariant holds for every index to the right of the current pointer during the backward scan, and what does it mean if the loop finishes without returning?
3. Why is converting `digits` to an integer and back a poor habit even though Python supports arbitrary-precision integers?

</details>
