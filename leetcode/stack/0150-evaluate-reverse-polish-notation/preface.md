# Preface: 150. Evaluate Reverse Polish Notation

> **Topic:** `stack` · **Difficulty:** Medium · **Core Pattern:** Operand Stack (Postfix Expression Evaluation)

---

## 1. Prerequisites & Core Concepts

### Operand Stack for Postfix (RPN) Evaluation
- **What it is:** A Last-In, First-Out (LIFO) stack that holds evaluated numeric values awaiting an upcoming operator.
- **How it works:** In Reverse Polish Notation (postfix), every binary operator appears *immediately after* its two operands (which may themselves be results of earlier sub-expressions). Scanning left to right, each number is pushed onto the stack; each operator pops the two most recently completed values, combines them, and pushes the result back as a single operand for outer operators.
- **Key operations & costs:**
  - Push a parsed integer (`append`): `O(1)` amortized.
  - Pop the two operands (`pop` twice): `O(1)`.
  - Single pass over `n` tokens: `O(n)` time, `O(n)` space (at most `(n + 1) // 2` operands live on the stack at once).
- **Python toolkit:** Uses Python built-ins only — no standard-library imports are needed.
  - A plain `list` acts as the stack (`values.append(...)`, `values.pop()`, `values[0]`).
  - `int(token)` parses both positive and negative integer strings like `"-11"`.
  - Membership check `token in ("+", "-", "*", "/")` cleanly distinguishes operators from numbers (unlike `str.isdigit()`, which fails on negative numbers).
  - Integer truncate-toward-zero division: compute `abs(left) // abs(right)` and negate when `(left < 0) != (right < 0)` (avoids Python's floor-toward-`−∞` `//` behavior and avoids floating-point rounding).

---

## 2. Problem Reframing
- **In plain English:** Given a list of tokens forming a valid postfix arithmetic expression with `+`, `-`, `*`, and `/` (where division truncates toward zero), compute and return its final integer value.
- **Input → Output:** Given `tokens: list[str]` of length `1 <= n <= 10^4` (guaranteed valid, no division by zero), return an `int` equal to the expression's value.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "An operator follows its two operands; those operands may themselves be expressions" | Classic LIFO structure: the two most recently finished sub-expressions sit directly at the top of a stack when their operator arrives. |
| `1 <= tokens.length <= 10^4` | Demands an `O(n)` single-pass solution; repeated list-splicing reductions (`O(n^2)`) do unnecessary shifting. |
| "Division truncates toward zero, not toward negative infinity" | Explicit warning against using Python's `left // right` directly on negative quotients. |
| No parentheses or operator-precedence rules | Evaluation order is 100% determined by token position — no operator stack or precedence lookahead is needed. |

**What this rules out:**
- **Operator-precedence parsing (Shunting-Yard / Basic Calculator II):** Postfix notation has already eliminated ambiguity and precedence; you never defer an operator — you execute it immediately.
- **Recursion / AST construction:** You *could* parse right-to-left recursively into an expression tree, but an iterative stack achieves the same `O(n)` time with zero call-stack overflow risk on `n = 10^4`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Performance trap — Repeated in-place list reduction):** Scanning `tokens` from the left for the first operator, replacing the 3-element slice `[left, right, op]` with `[res]`, and repeating works, but each slice replacement shifts up to `O(n)` trailing elements. Over `O(n)` reductions, that degrades to `O(n^2)` time.
- **Second instinct (Correctness traps — Pop order & Python `//`):**
  1. **Swapped operands:** Popping `left = stack.pop()` then `right = stack.pop()` reverses `-` and `/`. On `["4", "13", "5", "/", "+"]`, it computes `5 / 13 = 0` instead of `13 / 5 = 2`, returning `4` instead of `6`.
  2. **Floor division `//` on negative numbers:** In Example 3, an intermediate step computes `6 / -132`. Truncating toward zero yields `0`, so `10 * 0 + 17 + 5 = 22`. Python's `6 // -132` floors to `-1`, producing `10 * (-1) + 17 + 5 = 12` (wrong!).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Because every valid sub-expression collapses to a single number before any operator outside it can be read, the stack *always* represents the list of fully evaluated sub-expressions waiting to be consumed by future operators.
- **State / Invariant:** After processing `tokens[0..i]`, `values` contains the integer results of all unconsumed operands and completed sub-expressions in their exact left-to-right order. In particular, whenever an operator is encountered, `values[-1]` is guaranteed to be its **right** operand and `values[-2]` is guaranteed to be its **left** operand.
- **Transition / Progression:**
  - Read `token` left to right.
  - Number token → push `int(token)` (increases stack size by `1`).
  - Operator token → pop `right`, then pop `left`, compute `left op right`, and push the result (net stack size decreases by `1`).
  - Because a valid binary expression with `k` operators has `k + 1` numbers, the stack finishes with exactly `1` element: the answer.

---

## 6. Visual Dry Run
Using Example 3: `tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]`

| Step | Token | Action | Stack (`values`) After Step |
| --- | --- | --- | --- |
| 1 | `"10"` | Push `10` | `[10]` |
| 2 | `"6"` | Push `6` | `[10, 6]` |
| 3 | `"9"` | Push `9` | `[10, 6, 9]` |
| 4 | `"3"` | Push `3` | `[10, 6, 9, 3]` |
| 5 | `"+"` | Pop `right=3`, `left=9` → `9 + 3 = 12` | `[10, 6, 12]` |
| 6 | `"-11"` | Push `-11` | `[10, 6, 12, -11]` |
| 7 | `"*"` | Pop `right=-11`, `left=12` → `12 * -11 = -132` | `[10, 6, -132]` |
| 8 | `"/"` | Pop `right=-132`, `left=6` → `abs(6) // abs(-132) = 0` *(truncates to 0!)* | `[10, 0]` |
| 9 | `"*"` | Pop `right=0`, `left=10` → `10 * 0 = 0` | `[0]` |
| 10 | `"17"` | Push `17` | `[0, 17]` |
| 11 | `"+"` | Pop `right=17`, `left=0` → `0 + 17 = 17` | `[17]` |
| 12 | `"5"` | Push `5` | `[17, 5]` |
| 13 | `"+"` | Pop `right=5`, `left=17` → `17 + 5 = 22` | `[22]` |

Key decision at Step 8: `right` is popped *first* (`-132`) and `left` *second* (`6`), and integer truncation toward zero gives `0` instead of Python's `6 // -132 == -1`. Final return value: `values[0] = 22`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty list `values = []` to serve as the operand stack.
2. **Main loop:** Iterate through each `token` in `tokens` left to right.
   - If `token` is not one of `"+", "-", "*", "/"`: convert it with `int(token)`, push it onto `values`, and continue to the next token.
3. **Evaluate operator:**
   - Pop `right = values.pop()` first, then `left = values.pop()`.
   - Compute `left + right`, `left - right`, `left * right`, or truncated division: `quotient = abs(left) // abs(right)`, negating `quotient` if `(left < 0) != (right < 0)`.
   - Push the computed integer back onto `values`.
4. **Finalize:** Return `values[0]` (the sole remaining element on the stack).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-token expression such as `["42"]` or `["-7"]`: loop pushes one number, executes zero operators, returns `values[0]`.
  - Negative operands (`"-11"`) and zero numerators (`["0", "3", "/"]` → `0`, not `-0` issues; in Python `-0 == 0`).
  - Intermediate values approaching signed 32-bit bounds (`±2^31 - 1`), even though individual input tokens are in `[-200, 200]`.
- **Implementation traps:**
  - **Using `token.isdigit()` to detect numbers:** `"-11".isdigit()` is `False` in Python because of the leading `"-"`. Always test membership in the 4-operator set/tuple instead.
  - **Wrong pop order:** Always assign the *first* `pop()` to `right` and the *second* `pop()` to `left`.
  - **Using `left // right` for division:** Python's `//` floors toward `-∞` (`-3 // 2 == -2` instead of `-1`). Use `abs(left) // abs(right)` with an XOR sign check `(left < 0) != (right < 0)` so division stays exact in integer arithmetic.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `227. Basic Calculator II` | Not in repo | Evaluates *infix* expressions with the same four operators and truncate-toward-zero division, requiring precedence handling instead of postfix order. |
| `394. Decode String` | Not in repo | Uses a stack to hold pending outer context while inner sub-expressions are evaluated and pushed back. |
| `20. Valid Parentheses` | `run 20` | Foundational LIFO stack problem showing how inner structures always resolve before enclosing ones. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. When you pop two operands for `"-"` or `"/"`, which pop gives `left` and which gives `right`?
2. Why does `token.isdigit()` fail on this problem, and how should you classify tokens instead?
3. Why does Python's `left // right` give the wrong answer on `6 / -132`, and how do you truncate division toward zero using pure integer math?

</details>
