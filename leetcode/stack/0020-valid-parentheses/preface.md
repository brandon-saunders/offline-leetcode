# Preface: 20. Valid Parentheses

> **Topic:** `stack` · **Difficulty:** Easy · **Core Pattern:** LIFO Stack Matching

---

## 1. Prerequisites & Core Concepts
### Stack (Last-In, First-Out)
- **What it is:** A linear container where items are added and removed strictly from one end (the *top*), like a stack of plates.
- **How it works:** Properly nested structures obey a strict LIFO discipline: the *most recently opened* unmatched bracket must always be the *first* one closed. Pushing openers onto a stack keeps the currently innermost open scope at the top for instant validation.
- **Key operations & costs:**
  - Push to top (`stack.append(x)`): `O(1)` amortized
  - Pop from top (`stack.pop()`): `O(1)`
  - Peek top (`stack[-1]`): `O(1)`
  - Empty check (`not stack`): `O(1)`
- **Python toolkit:** This problem uses only Python built-ins (`list`, `dict`, and `str`)—no standard-library imports are needed.
  - A plain `list` serves as an idiomatic stack via `.append()` and `.pop()`.
  - A small `dict` mapping each closing bracket to its expected opening bracket (`{")": "(", "]": "[", "}": "{"}`) eliminates repetitive `if/elif` chains and provides `O(1)` lookup.
  - Checking `not stack` before calling `stack.pop()` guards against `IndexError` on unmatched closing brackets.

---

## 2. Problem Reframing
- **In plain English:** Given a string composed solely of `()`, `[]`, and `{}`, verify that every opening bracket is closed by the exact same bracket type and that no two pairs interleave or cross each other.
- **Input → Output:** A non-empty string `s` of length `1` to `10^4` → a boolean (`True` if the entire string is balanced and properly nested, `False` otherwise).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Every closing bracket must match an earlier opening bracket of the same kind" | Need to remember previously seen openers and look up their matching partner in `O(1)`. |
| "Pairs must be properly nested: a pair cannot cross another pair" | Strict LIFO dependency—the innermost unmatched opener must close first, pointing directly to a **stack**. |
| `1 <= s.length <= 10^4` | `O(n)` time and `O(n)` space easily pass; `O(n^2)` repeated string replacement passes barely or risks TLE on larger inputs and wastes allocations. |
| Three distinct bracket types (`()`, `[]`, `{}`) | Scalar balance counters cannot track relative nesting order across different types; an explicit ordered history is required. |

**What this rules out:**
- **Single or per-type integer counters:** Tracking separate counts for `(`, `[`, and `{` fails on interleaved strings like `"([)]"` because all counts return to `0` even though the nesting is invalid.
- **Two pointers from both ends:** Valid strings do not have to be symmetric around the center (e.g., `"()[]{}"` is valid even though `s[0]` does not match `s[-1]`).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Logic trap — per-type counters):** Maintain three counters (`round`, `square`, `curly`), incrementing on openers and decrementing on closers, verifying none go negative and all end at `0`.
  - **Counterexample:** `s = "([)]"`
    - After `(`: `round=1, square=0`
    - After `[`: `round=1, square=1`
    - After `)`: `round=0, square=1` (non-negative, so counters allow it!)
    - After `]`: `round=0, square=0` → wrongly returns `True`, even though `)` prematurely crossed `[`.
- **Second instinct (Performance trap — repeated pair deletion):** Repeatedly strip adjacent `"()"`, `"[]"`, and `"{}"` substrings until the string stops shrinking.
  - **Bottleneck:** On deeply nested input like `"((((...))))"` of length `n = 10^4`, each pass removes only the innermost pair and reallocates the entire string, taking `n / 2` passes × `O(n)` work = `O(n^2)` time (~`5 × 10^7` char copies).

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** At any point while scanning `s` from left to right, the only opener eligible to be matched by the next closing bracket is the *most recently opened* bracket that has not yet been closed.
- **State / Invariant:**
  - `stack` holds all opening brackets seen so far in `s[0..i]` that have not yet been matched, ordered from outermost (bottom) to innermost (top).
  - Every prefix already popped from `stack` formed a valid, self-contained nested pair.
- **Transition / Progression:**
  - Reading left to right lets each opener wait on `stack` until its closing partner arrives.
  - When a closer appears, the top of `stack` *must* exist and *must* equal its exact opening partner; popping it removes the completed inner pair and exposes the enclosing scope underneath.
  - At the end of `s`, the invariant guarantees every bracket was properly matched if and only if `stack` is empty.

---

## 6. Visual Dry Run
Tracing **Example 4** (`s = "([])"`), then contrasting the failure point on **Example 5** (`s = "([)]"`):

```text
Example 4: s = "([])"
Step | Char | Action                      | Stack (bottom → top) | Status
-----+------+-----------------------------+----------------------+--------
init |  -   | start                       | []                   | ok
  0  | '('  | opener → push '('           | ['(']                | ok
  1  | '['  | opener → push '['           | ['(', '[']           | ok
  2  | ']'  | closer → matches top '['    | ['(']                | pop '['
  3  | ')'  | closer → matches top '('    | []                   | pop '('
end  |  -   | stack is empty → True       | []                   | VALID

Example 5: s = "([)]"
Step | Char | Action                      | Stack (bottom → top) | Status
-----+------+-----------------------------+----------------------+--------
  0  | '('  | opener → push '('           | ['(']                | ok
  1  | '['  | opener → push '['           | ['(', '[']           | ok
  2  | ')'  | closer → expects '(', top='[' | ['(', '[']         | MISMATCH → False
```

Key decision at step 2 of Example 5: even though `'('` exists deeper in the stack, it is blocked by the unclosed `'['` sitting on top, so returning `False` immediately catches the crossing pair.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty `stack` list and a lookup dictionary mapping each closing bracket `')'`, `']'`, `'}'` to its matching opening bracket `'('`, `'['`, `'{'`.
2. **Main loop:** Iterate through each character `char` in `s` from left to right.
3. **Update / Transition:**
   - If `char` is an opening bracket, push it onto `stack`.
   - Otherwise (`char` is a closing bracket): if `stack` is empty, or popping the top element does not equal the expected opening bracket from the map, return `False` immediately.
4. **Finalize:** After the loop finishes, return `True` if `stack` is empty, and `False` if any unmatched opening brackets remain.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single character (e.g., `"("` or `"]"`): length is odd, so valid pairing is impossible; empty-stack check catches `"]"` and final emptiness check catches `"("`.
  - All opening brackets (e.g., `"(([["`): loop finishes without mismatch, so forgetting the final `not stack` check would falsely return `True`.
  - Leading closing bracket (e.g., `")()"`): `stack` is empty on the very first character—popping without checking emptiness raises `IndexError`.
  - Extra closing bracket after a valid prefix (e.g., `"()]"`) : `stack` empties at index 1 and underflows at index 2.
- **Implementation traps:**
  - **Inverting the lookup map:** Mapping openers to closers instead of closers to openers is fine *only* if you push the expected closer or look up `matches[stack.pop()] == char`; mixing the two conventions causes `KeyError`.
  - **Checking odd length:** An early `if len(s) % 2: return False` is a valid micro-optimization, not a replacement for the empty-stack or final-stack checks.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `32. Longest Valid Parentheses` | Not in repo | Same single-type validity rules, but finds the longest valid contiguous substring instead of validating the whole string. |
| `22. Generate Parentheses` | `run 22` | Inverse problem: constructs all valid length-`2n` sequences via constrained backtracking rather than validating a given string. |
| `678. Valid Parenthesis String` | `run 678` | Adds wildcard `*` characters, shifting from an exact stack to tracking a min/max range of possible open counts. |
| `71. Simplify Path` | Not in repo | Applies the same LIFO push/pop discipline to Unix directory tokens (`..` pops the most recent directory). |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why do three separate balance counters fail on `"([)]"` while a stack catches it immediately?
2. What two distinct failure conditions must be checked when encountering a closing bracket, and what final condition must hold after the loop ends?
3. What is the worst-case time and space complexity of the stack approach, and what input triggers the worst-case stack size?

</details>
