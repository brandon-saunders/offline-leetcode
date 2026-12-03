# Preface: 238. Product of Array Except Self

> **Topic:** `arrays-and-hashing` · **Difficulty:** Medium · **Core Pattern:** Prefix & Suffix Products (In-Place Output Accumulation)

---

## 1. Prerequisites & Core Concepts

### Exclusive Prefix & Suffix Products
- **What it is:** Splitting the product of "every element except `nums[i]`" into two independent, contiguous parts: the product of all elements strictly to the **left** of `i` (exclusive prefix product) and the product of all elements strictly to the **right** of `i` (exclusive suffix product).
- **How it works:** Because multiplication is associative and commutative, excluding index `i` is identical to multiplying the left prefix by the right suffix. Each side builds incrementally in O(1) per index using a single multiplication — no division ever needed.
- **Key operations & costs:**
  - Build exclusive prefix products (left → right pass): O(n) time
  - Fold exclusive suffix products (right → left pass): O(n) time
  - Per-element arithmetic: O(1) time

### Space Compression via Two-Pass Output Accumulation
- **What it is:** Eliminating separate `prefix` and `suffix` arrays by storing prefix products directly inside the returned `answer` array during the forward pass, then multiplying suffix products into `answer` during the backward pass using a single running scalar.
- **How it works:** Once `answer[i]` holds `prefix[i]`, scanning right-to-left only needs the single running scalar `right_product` for the suffix to the right of `i`, cutting auxiliary space from O(n) down to O(1).
- **Python toolkit:**
  - Uses Python built-ins only (`list`, `enumerate`, and `range`).
  - `[1] * len(nums)` initializes the output array with the multiplicative identity `1`.
  - `range(len(nums) - 1, -1, -1)` iterates indices cleanly in reverse from `n - 1` down to `0` inclusive.

---

## 2. Problem Reframing
- **In plain English:** For every index `i` in `nums`, compute the product of all other numbers in the array without using division, in linear time and constant extra space (not counting the returned array).
- **Input → Output:** Given `nums: list[int]` (`2 <= len(nums) <= 10^5`, `-30 <= nums[i] <= 30`), return `answer: list[int]` of the same length where `answer[i]` equals $\prod_{j \neq i} \text{nums}[j]$.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "product of every entry ... except the entry at index `i`" + "do not use division" | Classic exclusive prefix × suffix decomposition: split around `i` into `left` and `right` products. |
| `2 <= len(nums) <= 10^5` and "Use `O(n)` time" | Rules out O(n²) brute force (~10¹⁰ multiplications); requires a constant number of linear passes. |
| "Every prefix product, suffix product, and required answer fits in a signed 32-bit integer" | Explicit structural cue confirming prefix/suffix products are well-defined and overflow-free. |
| "Can you use `O(1)` auxiliary space when the returned array does not count?" | Repurpose `answer` to hold prefix products first, then fold in a scalar `right_product` on a reverse pass. |

**What this rules out:**
- **Total-product division (`total // nums[i]`):** Explicitly forbidden by the prompt *and* crashes with division-by-zero whenever `0` appears in `nums`.
- **Sliding window:** The elements multiplied for index `i` are two disconnected ranges (`[0..i-1]` and `[i+1..n-1]`), not a single contiguous window.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Total product ÷ self):** Multiply all numbers into `total`, then compute `answer[i] = total // nums[i]`.
  - **Why it fails:** Aside from violating the no-division rule, zeroes break it immediately.
  - **Counterexample:** `nums = [-1, 1, 0, -3, 3]` (Example 2). Here `total = 0`. At index `2` (`nums[2] = 0`), `total // nums[2]` raises `ZeroDivisionError`, yet the true product of all other elements is `(-1) × 1 × (-3) × 3 = 9`!
- **Second trap (Brute force):** Re-multiplying all `j != i` for every `i` avoids division and handles zeroes, but takes O(n²) time (~10¹⁰ operations at `n = 10^5`) → TLE.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Excluding index `i` splits the array cleanly into everything before `i` and everything after `i`:
  $$\text{answer}[i] = \left(\prod_{j=0}^{i-1} \text{nums}[j]\right) \times \left(\prod_{j=i+1}^{n-1} \text{nums}[j]\right)$$
  Using `1` as the empty product (when nothing is to the left of `0` or to the right of `n - 1`), both products update in O(1) as you sweep across the array. Zeroes propagate naturally with zero special cases!
- **State / Invariant:**
  - **Forward pass (`i = 0 → n - 1`):** Before processing `i`, `left_product` equals the product of all elements strictly before `i` (`nums[0..i - 1]`). After the forward pass, `answer[i]` holds that exact exclusive prefix product.
  - **Backward pass (`i = n - 1 → 0`):** Before processing `i`, `right_product` equals the product of all elements strictly after `i` (`nums[i + 1..n - 1]`). Multiplying `answer[i] *= right_product` combines prefix and suffix into the exact final answer.
- **Transition / Progression:** At every step `i`, **record/multiply into `answer[i]` FIRST, and only THEN update the running product by `nums[i]`**. Updating the accumulator first would contaminate `answer[i]` with `nums[i]` itself.

---

## 6. Visual Dry Run
Trace on Example 1: `nums = [1, 2, 3, 4]` (`answer` starts as `[1, 1, 1, 1]`):

```text
--- Forward Pass (left_product starts at 1) ---
i | nums[i] | Write answer[i] = left | New left (left * nums[i]) | answer
--+---------+------------------------+---------------------------+--------------
0 |    1    | answer[0] = 1          | 1 * 1 = 1                 | [1, 1, 1, 1]
1 |    2    | answer[1] = 1          | 1 * 2 = 2                 | [1, 1, 1, 1]
2 |    3    | answer[2] = 2          | 2 * 3 = 6                 | [1, 1, 2, 1]
3 |    4    | answer[3] = 6          | 6 * 4 = 24                | [1, 1, 2, 6]

--- Backward Pass (right_product starts at 1) ---
i | nums[i] | answer[i] *= right     | New right (right * nums[i])| answer
--+---------+------------------------+----------------------------+----------------
3 |    4    | 6 * 1  = 6             | 1 * 4  = 4                 | [1, 1, 2, 6]
2 |    3    | 2 * 4  = 8             | 4 * 3  = 12                | [1, 1, 8, 6]
1 |    2    | 1 * 12 = 12            | 12 * 2 = 24                | [1, 12, 8, 6]
0 |    1    | 1 * 24 = 24            | 24 * 1 = 24                | [24, 12, 8, 6]

Final answer: [24, 12, 8, 6]
```

Quick check on Example 2 (`nums = [-1, 1, 0, -3, 3]`):
- After forward pass: `answer = [1, -1, -1, 0, 0]` (note `answer[2]` holds `(-1) * 1 = -1` *before* `0` is multiplied into `left_product`).
- Backward pass at `i = 2`: `right_product = (-3) * 3 = -9`, so `answer[2] = (-1) * (-9) = 9`, while all other positions multiply by `0` → `[0, 0, 9, 0, 0]`.

---

## 7. Implementation Blueprint
1. **Initialize:** Allocate `answer = [1] * len(nums)`.
2. **Forward pass (prefixes):** Set `left_product = 1`. Loop `i` from `0` to `len(nums) - 1`: assign `answer[i] = left_product`, then multiply `left_product *= nums[i]`.
3. **Backward pass (suffixes):** Set `right_product = 1`. Loop `i` from `len(nums) - 1` down to `0`: multiply `answer[i] *= right_product`, then multiply `right_product *= nums[i]`.
4. **Finalize:** Return `answer`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Minimum length `len(nums) == 2` (e.g., `[a, b]`): Produces `[b, a]` cleanly.
  - Exactly one zero (`[-1, 1, 0, -3, 3]`): Only the zero's slot stays nonzero; handled automatically with no `if` branches.
  - Two or more zeroes (`[0, 4, 0]`): Every index has at least one zero outside it → `[0, 0, 0]`.
  - Negative numbers: Parity of negative signs multiplies out naturally without special logic.
- **Implementation traps:**
  - **Swapping write and update order:** Multiplying `left_product *= nums[i]` *before* setting `answer[i] = left_product` builds an *inclusive* prefix product (including `nums[i]` itself).
  - **Overwriting instead of multiplying in pass 2:** Writing `answer[i] = right_product` instead of `answer[i] *= right_product` wipes out all prefix products from pass 1!
  - **Initializing accumulators to `0`:** Zero is the additive identity, not the multiplicative identity; starting `left_product` or `right_product` at `0` collapses the whole output to zeroes.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `42. Trapping Rain Water` | `run 42` | Classic prefix-max and suffix-max decomposition around every index `i` (can also be compressed to O(1) space). |
| `152. Maximum Product Subarray` | `run 152` | Also tracks running products across zeroes and negatives, but optimizes a contiguous subarray via DP instead of excluding index `i`. |
| `304. Range Sum Query 2D - Immutable` | Not in repo | Applies prefix accumulation to 2D rectangles to answer range queries in O(1) without recomputing. |
| `135. Candy` | Not in repo | Uses the same two-pass pattern (one forward sweep, one backward sweep) to combine left-neighbor and right-neighbor constraints. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the prefix × suffix approach handle one zero and multiple zeroes automatically without special-case branches?
2. Why must `answer[i]` be written/multiplied *before* updating `left_product` or `right_product` with `nums[i]`?
3. How do we reduce auxiliary space from O(n) (two separate prefix/suffix arrays) to O(1) excluding the output array?

</details>
