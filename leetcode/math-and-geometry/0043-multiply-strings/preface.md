# Preface: 43. Multiply Strings

> **Topic:** `math-and-geometry` · **Difficulty:** Medium · **Core Pattern:** Place-Value Digit Array + Deferred Carry Propagation

---

## 1. Prerequisites & Core Concepts
### Positional Number Systems & Grade-School Multiplication
- **What it is:** A decimal string represents a polynomial in base 10: a digit at offset $p$ from the right contributes $d \cdot 10^p$. Multiplying two numbers multiplies every digit pair and sums their contributions by exponent (place value).
- **How it works:** If `num1` has length $m$ and `num2` has length $n$, their product has at most $m + n$ digits (since $(10^m - 1)(10^n - 1) < 10^{m+n}$). Instead of building and adding $n$ shifted partial-product strings, we allocate a single integer array `places` of size $m + n$, accumulate every pairwise product `d1 * d2` straight into its target slot `places[i + j + 1]`, and normalize all carries in one right-to-left sweep at the end.
- **Key operations & costs:**
  - Allocate `m + n` digit slots: $O(m + n)$ time and space.
  - Pairwise digit accumulation (`m * n` pairs): $O(m \cdot n)$ time, $O(1)$ per pair.
  - Single right-to-left carry propagation: $O(m + n)$ time.
  - String assembly & leading-zero stripping: $O(m + n)$ time.
- **Python toolkit:** This problem needs only Python built-ins (no stdlib imports required):
  - `ord(ch) - ord("0")`: converts a single ASCII digit character `'0'..'9'` to its integer value `0..9` without converting whole strings via `int()`.
  - `divmod(total, 10)`: returns `(carry, digit)` — i.e., `(total // 10, total % 10)` — in one call during carry propagation.
  - `"".join(map(str, places)).lstrip("0") or "0"`: joins integer digits into a string, strips any leading zeros, and falls back to `"0"` if stripping leaves an empty string (e.g., when the product is zero).

---

## 2. Problem Reframing
- **In plain English:** Simulate manual long multiplication on two non-negative decimal strings of up to 200 digits each, returning their exact product as a decimal string without parsing either whole string into a built-in integer.
- **Input → Output:** Two digit-only strings `num1` (length $m$) and `num2` (length $n$) with no leading zeros (except `"0"`) → their product formatted as a decimal string with no leading zeros (or `"0"` if either input is `"0"`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Do not convert either complete input to an integer... Processing individual digits is allowed." | You must operate at the character/digit level and manage base-10 place values and carries explicitly. |
| `1 <= len(num1), len(num2) <= 200` | $m \cdot n \le 40{,}000$, so an $O(m \cdot n)$ nested-loop digit algorithm runs in under a millisecond; exotic $O(n \log n)$ FFT/Karatsuba multiplication is unnecessary. |
| Non-negative integers with no leading zeros | No sign-handling logic is needed, and the only zero-stripping edge case is when the entire product equals zero (`"0"`). |

**What this rules out:**
- **Direct string-to-int conversion (`str(int(num1) * int(num2))`):** Explicitly banned by the problem statement, and fails in languages with fixed-width 64-bit integers since 200 digits far exceed $2^{64} \approx 1.8 \times 10^{19}$.
- **Karatsuba / FFT multiplication:** Faster asymptotically for tens of thousands of digits, but adds heavy recursion and string-splitting overhead that hurts clarity and speed at length $\le 200$.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Mimic paper long multiplication literally — for each digit of `num2`, build a shifted partial-product string by multiplying across `num1` with carry, then run a string-addition helper to add that partial product to a running total string.
- **Counterexample / Bottleneck:** Consider `num1 = "9" * 200` and `num2 = "9" * 200`. Every digit of `num2` allocates a new shifted string of length up to $m + n$ and then runs string addition across up to $m + n$ characters, performing $O(n \cdot (m + n))$ work with repeated string allocations and two separate carry loops (one during partial multiplication, one during string addition). When $m = 1$ and $n = 200$, that brute force degrades to $O(n^2)$ instead of $O(m \cdot n) = O(n)$! Even worse, managing separate shift-padding and carry logic in two helpers makes off-by-one bugs far more likely than accumulating into a fixed `m + n` slot array.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Addition is commutative and associative, so you do **not** have to propagate carries after every single digit multiplication. You can first dump every pairwise product `num1[i] * num2[j]` into its exact place-value bucket `places[i + j + 1]` (allowing slots to temporarily exceed 9), and then sweep right-to-left once to turn all buckets into valid base-10 digits `0..9`.
- **State / Invariant:**
  - `places` has length `m + n`, indexed from `0` (most significant digit, $10^{m+n-1}$) to `m + n - 1` (units digit, $10^0$).
  - Why index `i + j + 1`? Digit `num1[i]` is at power $10^{(m-1)-i}$ and `num2[j]` is at power $10^{(n-1)-j}$. Their product sits at power $10^{(m+n-2)-(i+j)}$. In an array of length $m + n$ whose rightmost index `m + n - 1` holds $10^0$, the index for power $10^{(m+n-2)-(i+j)}$ is:
    $$(m + n - 1) - \bigl((m + n - 2) - (i + j)\bigr) = i + j + 1$$
  - Slot `0` starts at `0` and only receives overflow carry from slot `1` (needed for products like `"99" * "99" = "9801"`).
  - **Value invariant:** At every step of the carry sweep, $\sum_{k=0}^{m+n-1} \text{places}[k] \cdot 10^{(m+n-1)-k}$ stays equal to the exact product `num1 * num2`.
- **Transition / Progression:**
  - **Phase 1 (Accumulate):** Any order of `(i, j)` works because we only add to `places[i + j + 1]`.
  - **Phase 2 (Normalize carries):** Iteration order **must** be right-to-left (`k = m + n - 1` down to `1`) so carries flow from lower place values into higher place values and every slot `k >= 1` ends in `[0, 9]`.

---

## 6. Visual Dry Run
Trace on Example 2: `num1 = "123"` ($m = 3$), `num2 = "456"` ($n = 3$).
Allocate `places = [0, 0, 0, 0, 0, 0]` (indices `0..5`).

```text
Phase 1: Pairwise accumulation -> places[i + j + 1] += d1 * d2

  i, d1 | j, d2 | slot (i+j+1) | product | places [0,  1,  2,  3,  4,  5]
  ------+-------+--------------+---------+-------------------------------
  0, 1  | 0, 4  | 1            |   4     |        [0,  4,  0,  0,  0,  0]
  0, 1  | 1, 5  | 2            |   5     |        [0,  4,  5,  0,  0,  0]
  0, 1  | 2, 6  | 3            |   6     |        [0,  4,  5,  6,  0,  0]
  1, 2  | 0, 4  | 2            |   8     |        [0,  4, 13,  6,  0,  0]
  1, 2  | 1, 5  | 3            |  10     |        [0,  4, 13, 16,  0,  0]
  1, 2  | 2, 6  | 4            |  12     |        [0,  4, 13, 16, 12,  0]
  2, 3  | 0, 4  | 3            |  12     |        [0,  4, 13, 28, 12,  0]
  2, 3  | 1, 5  | 4            |  15     |        [0,  4, 13, 28, 27,  0]
  2, 3  | 2, 6  | 5            |  18     |        [0,  4, 13, 28, 27, 18]

Phase 2: Right-to-left carry sweep (k = 5 down to 1)

  k = 5: divmod(18, 10) = (1, 8) -> places[5]=8, places[4]+=1 (28)  => [0, 4, 13, 28, 28, 8]
  k = 4: divmod(28, 10) = (2, 8) -> places[4]=8, places[3]+=2 (30)  => [0, 4, 13, 30,  8, 8]
  k = 3: divmod(30, 10) = (3, 0) -> places[3]=0, places[2]+=3 (16)  => [0, 4, 16,  0,  8, 8]
  k = 2: divmod(16, 10) = (1, 6) -> places[2]=6, places[1]+=1 (5)   => [0, 5,  6,  0,  8, 8]
  k = 1: divmod( 5, 10) = (0, 5) -> places[1]=5, places[0]+=0 (0)   => [0, 5,  6,  0,  8, 8]

Phase 3: Join & strip leading zeros -> "056088".lstrip("0") or "0" => "56088"
```

---

## 7. Implementation Blueprint
1. **Initialize:** Create an integer list `places` of length `len(num1) + len(num2)` filled with `0`.
2. **Accumulate pairwise products:** Loop over index/character pairs `(i, a)` of `num1` and `(j, b)` of `num2`. Convert each character to its integer digit via `ord(ch) - ord("0")` and add their product into `places[i + j + 1]`.
3. **Propagate carries:** Loop `k` backward from `len(places) - 1` down to `1` (inclusive). Split `places[k]` into `(carry, digit)` using base-10 `divmod`, store `digit` at `places[k]`, and add `carry` to `places[k - 1]`.
4. **Finalize:** Convert each integer in `places` to a string, join them, strip leading `"0"` characters, and return `"0"` if the stripped string is empty.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Either operand is `"0"` (e.g., `"9133" * "0"`): `places` stays all zeros, so `.lstrip("0")` produces `""` — without the `or "0"` fallback, you would erroneously return `""`.
  - Single-digit operands with and without carry: `"2" * "3" = "6"` (leading zero in `places[0]`), `"9" * "9" = "81"` (both slots filled).
  - Maximum-length carry cascade: `"9" * 200` times `"9" * 200` fills all `400` slots, including `places[0]`.
- **Implementation traps:**
  - **Writing to `places[i + j]` instead of `places[i + j + 1]`:** Shifts the entire answer off by one slot and leaves no room at index `0` for the final carry out of `places[1]`.
  - **Stopping the carry loop at `k = 0` instead of `k = 1`:** Accessing `places[k - 1]` when `k == 0` wraps around in Python to `places[-1]` (the units digit!), silently corrupting the answer.
  - **Using `int(num1)` or `int(num2)`:** Violates the problem rule; only single-digit conversions (`ord(ch) - ord("0")`) are allowed.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `66. Plus One` | `run 66` | Simplest base-10 right-to-left carry propagation on a digit array; a direct warm-up for Phase 2 here. |
| `2. Add Two Numbers` | `run 2` | Digit-by-digit arithmetic with carries, but stored in reverse-order linked lists rather than decimal strings. |
| `50. Pow(x, n)` | `run 50` | Another core arithmetic primitive implemented from scratch without relying on built-in language shortcuts. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the product of an $m$-digit number and an $n$-digit number always fit inside an array of length $m + n$, and why does `num1[i] * num2[j]` land at index `i + j + 1`?
2. Why is it safe to defer all carry propagation until after both nested loops finish?
3. What happens in Python if your backward carry loop includes `k = 0`, and what happens on `"123" * "0"` if you forget the `or "0"` fallback after stripping leading zeros?

</details>
