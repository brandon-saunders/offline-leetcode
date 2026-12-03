# Preface: 22. Generate Parentheses

> **Topic:** `stack` · **Difficulty:** Medium · **Core Pattern:** Constrained Backtracking (Catalan Tree)

---

## 1. Prerequisites & Core Concepts
### Backtracking with Prefix Pruning
- **What it is:** Depth-first exploration of a decision tree that builds candidate solutions one choice at a time and abandons any branch the instant it violates a structural constraint.
- **How it works:** Maintain a mutable partial sequence (`path`, acting as an explicit character stack) alongside lightweight state counters. At each step, push a legal choice, recurse, and pop the choice upon returning so the same buffer is reused across all branches.
- **Key operations & costs:**
  - Push / pop character on `path`: `O(1)`
  - Snapshot completed sequence (`"".join(path)`): `O(n)` per valid result
  - Total valid leaves generated: `C_n = (1 / (n + 1)) * C(2n, n)` (the `n`-th Catalan number), so total time is `O(n * C_n)` and auxiliary space (excluding output) is `O(n)` for recursion depth `2n`.
- **Python toolkit:** This problem uses only Python built-ins (`list`, `str.join`)—no standard-library imports are needed.
  - Using a shared `list` (`path.append(...)` / `path.pop()`) avoids allocating a new immutable string at every recursive call; join into a `str` only at the leaf (`len(path) == 2 * n`).
  - Passing immutable integer counters (`opened`, `closed`) as recursion arguments keeps undo logic clean—only `path` needs explicit `.pop()`.

---

## 2. Problem Reframing
- **In plain English:** Given `n`, enumerate every distinct well-formed string consisting of `n` opening `'('` and `n` closing `')'` parentheses, where no prefix ever has more `')'` than `'('`.
- **Input → Output:** An integer `n` (`1 <= n <= 8`) → a list of all `C_n` distinct valid parenthesis strings of length `2n` (in any order).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return every distinct well-formed string" | Exhaustive generation (all valid solutions), not counting or optimizing—points directly to **backtracking / DFS**. |
| `1 <= n <= 8` | Exponential / Catalan output size is expected (`C_8 = 1,430` strings, max length `16`). |
| Only one bracket type (`(` and `)`) | Prefix validity depends solely on two counts (`opened` and `closed`), not a full bracket-matching stack. |
| Every valid string has fixed length `2n` | Recursion tree has uniform leaf depth `2n`, with at most two branching choices per node. |

**What this rules out:**
- **Greedy construction:** We must produce *all* valid strings, not a single optimal one.
- **Unpruned bitmask / brute-force enumeration:** Generating all `2^(2n)` strings and filtering at the leaves visits `65,536` leaves for `n = 8` instead of `1,430` (~46× wasted work) and pays an extra `O(n)` validation scan on every invalid leaf.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (Generate-and-test brute force):** Generate every binary string of length `2n` over `{'(', ')'}` and validate each completed string with a balance check.
  - **Bottleneck:** Even for `n = 8`, this creates `2^16 = 65,536` full-length candidates, of which over `97.8%` are invalid (e.g., any branch starting with `')'` wastes `2^15 = 32,768` leaves before discovering the very first character was illegal).
- **Second instinct (Only capping both counts at `n`):** Allowing `')'` whenever `closed < n` instead of `closed < opened`.
  - **Counterexample:** For `n = 2`, allowing `')'` when `opened = 0, closed = 0` or `opened = 1, closed = 1` generates invalid strings like `")()("` and `"())("`—both have 2 openers and 2 closers, yet dip to negative balance mid-string.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A string of `n` `'('` and `n` `')'` is well-formed if and only if *every prefix* satisfies `0 <= closed <= opened <= n`. Enforcing those two inequalities before every recursive step guarantees that **every path reaching length `2n` is valid and unique**, with zero dead-end subtrees.
- **State / Invariant:**
  - `path` holds the current valid prefix of length `opened + closed`.
  - `opened` is the number of `'('` in `path`, with `0 <= opened <= n`.
  - `closed` is the number of `')'` in `path`, with `0 <= closed <= opened`.
  - Because `opened - closed >= 0` holds at every node, there are always `opened - closed` unmatched `'('` available to pair with future `')'`.
- **Transition / Progression:**
  - Branch 1 (Place `'('`): legal iff `opened < n`. Advances state to `(opened + 1, closed)`.
  - Branch 2 (Place `')'`): legal iff `closed < opened`. Advances state to `(opened, closed + 1)`.
  - Because each decision point picks either `'('` or `')'` at position `len(path)`, two different branches differ at their first diverging index—so duplicates are structurally impossible without needing a `set`.

---

## 6. Visual Dry Run
Tracing the constrained recursion tree for `n = 2` (target length `2n = 4`):

```text
State format: (opened, closed) "path"

(0,0) ""
 └── [opened < 2] push '(' → (1,0) "("           (cannot push ')': closed == opened)
      ├── [opened < 2] push '(' → (2,0) "(("
      │    └── [closed < 2] push ')' → (2,1) "(()"   (cannot push '(': opened == 2)
      │         └── [closed < 2] push ')' → (2,2) "(())"  ★ LEN=4 → RECORD "(())"
      │
      └── [closed < 1] push ')' → (1,1) "()"
           └── [opened < 2] push '(' → (2,1) "()("   (cannot push ')': closed == opened)
                └── [closed < 2] push ')' → (2,2) "()()"  ★ LEN=4 → RECORD "()()"

Output: ["(())", "()()"]
```

Key decision at `(1, 1) "()"`: even though `closed = 1 < n`, placing `')'` is immediately blocked because `closed < opened` is false (`1 < 1` is false), preventing the invalid prefix `"())"`.

---

## 7. Implementation Blueprint
1. **Initialize:** Create an empty `answers` list to collect completed strings and an empty `path` list to hold characters of the current prefix.
2. **Base case (inside recursive helper `backtrack(opened, closed)`):** When `len(path) == 2 * n`, join `path` into a string, append it to `answers`, and return.
3. **Update / Transition:**
   - If `opened < n`: append `'('` to `path`, recurse with `(opened + 1, closed)`, then pop from `path`.
   - If `closed < opened`: append `')'` to `path`, recurse with `(opened, closed + 1)`, then pop from `path`.
4. **Finalize:** Invoke `backtrack(0, 0)` and return `answers`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `n = 1` (minimum constraint): only one branch `(0,0) → (1,0) → (1,1)` executes, returning `["()"]`.
  - `n = 8` (maximum constraint): produces `C_8 = 1,430` strings of length `16`; recursion depth is `16`, well within Python's default recursion limit (`1000`).
- **Implementation traps:**
  - **Forgetting to backtrack (`path.pop()`):** Leaving characters in the shared `path` list corrupts sibling branches and causes `len(path)` to overshoot `2n`.
  - **Checking `closed < n` instead of `closed < opened`:** Allows closing brackets before any matching opener exists, producing invalid strings like `")("`.
  - **Appending `path` directly without copying/joining:** Appending the mutable list itself or forgetting `"".join(path)` stores references or character lists instead of strings.
  - **Checking `opened == n and closed == n` vs `len(path) == 2 * n`:** Both are equivalent under the invariants, since `closed <= opened <= n` forces `opened == closed == n` whenever `opened + closed == 2n`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `20. Valid Parentheses` | `run 20` | Validates a given multi-type bracket string using an explicit stack instead of generating all single-type sequences. |
| `96. Unique Binary Search Trees` | Not in repo | Counts the exact same `n`-th Catalan number `C_n`, but asks only for the count (solved via 1D DP) rather than enumerating structures. |
| `78. Subsets` | `run 78` | Shares the exact same `append → recurse → pop` backtracking template on a mutable `path` list without prefix-balance constraints. |
| `39. Combination Sum` | `run 39` | Uses the same state-pruned backtracking pattern, pruning by remaining sum instead of `(opened, closed)` balance. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. What are the exact two guard conditions that determine whether `'('` or `')'` can be appended next during backtracking?
2. Why does this recursion never generate duplicate strings and never hit a dead end that fails to reach length `2n`?
3. How many strings are in the output for a given `n`, and why is auxiliary space `O(n)` even though total output size grows exponentially?

</details>
