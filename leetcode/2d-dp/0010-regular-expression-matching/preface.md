# Preface: 10. Regular Expression Matching

> **Topic:** `2d-dp` · **Difficulty:** Hard · **Core Pattern:** 2D String Matching DP (Top-Down Memoization / Bottom-Up Table)

---

## 1. Prerequisites & Core Concepts
### 2D Dynamic Programming on Two Strings (Suffix/Prefix States)
- **What it is:** A table or memoized recursion indexed by two pointers `(i, j)` — one in the input string `s` and one in the pattern `p` — where each state represents whether the remaining suffixes `s[i:]` and `p[j:]` (top-down) or prefixes `s[:i]` and `p[:j]` (bottom-up) match.
- **How it works:** Instead of re-evaluating the same `(i, j)` alignment across exponentially many `*` repetition choices, each `(i, j)` pair is solved once and cached. Because `*` always modifies the *preceding* character, lookahead (`p[j + 1] == "*"`) in top-down DP naturally treats `x*` as an indivisible two-character token.
- **Key operations & costs:**
  - Number of states: `(m + 1) * (n + 1)` where `m = len(s)` and `n = len(p)`.
  - Transition work per state: `O(1)` (at most two recursive branches).
  - Total time: `O(m · n)` · Total space: `O(m · n)`.
- **Python toolkit:**
```python
from functools import cache
```
  - `@cache` wraps an inner function `match(i, j)` with an unbounded hash-table memo keyed by its hashable `(int, int)` arguments, eliminating manual dictionary boilerplate.
  - Short-circuit `or` / `and` avoids exploring the second branch once a valid match is found or `first_match` is `False`.
  - If writing the bottom-up table instead, allocate `[[False] * (n + 1) for _ in range(m + 1)]` (never `[[False] * (n + 1)] * (m + 1)`, which aliases every row to the same list).

---

## 2. Problem Reframing
- **In plain English:** Decide whether a regex pattern `p` (supporting `.` for any single character and `x*` for zero or more copies of `x`) can match the *entire* string `s` from start to finish, not just a substring.
- **Input → Output:** Given lowercase string `s` and pattern `p` (where every `*` is guaranteed to follow a letter or `.`), return a boolean (`True` if a full match exists, `False` otherwise).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "matches **all of** `s`" with `.` and `x*` repetition | Whole-string alignment with variable-length tokens — a classic two-pointer DP state `(i, j)` |
| `1 <= len(s) <= 20`, `1 <= len(p) <= 20` | Even `O(m · n)` is at most `441` states, whereas unmemoized `O(2^(m + n))` recursion can still time out on adversarial `a*a*a*...b` patterns |
| `*` allows **zero or more** copies of the *preceding* element | Every `x*` creates a binary choice (skip `x*` vs. consume one matching char and keep `x*`), producing overlapping `(i, j)` subproblems |

**What this rules out:**
- **Single-pass greedy two pointers:** Unlike Wildcard Matching (`44`), `x*` can interact with subsequent identical tokens (e.g., `a*a`), and backtracking without memoization is exponential.
- **Sliding window / KMP:** Pattern tokens have variable length (`0, 1, 2, ...`) and full-string anchoring, not fixed substring matching.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Scan `s` and `p` greedily left to right, letting every `x*` consume as many matching characters from `s` as possible; or write plain backtracking recursion without caching.
- **Counterexample / Bottleneck:**
  - **Greedy fails on** `s = "aa"`, `p = "a*a"`: if `a*` greedily eats both `'a'`s, `s` is exhausted while the trailing literal `'a'` remains unmatched, falsely returning `False` (the valid match uses `a*` for one `'a'` and literal `'a'` for the second). Similarly, `s = "ab"`, `p = ".*b"` fails if `.*` consumes `"ab"`.
  - **Unmemoized recursion blows up on** `s = "aaaaaaaaaaaaaaaaaaaa"` (20 `'a'`s), `p = "a*a*a*a*a*a*a*a*a*b"`: each `a*` branches into skip vs. consume, revisiting the same `(i, j)` suffixes exponentially many times before discovering the trailing `'b'` can never match.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Treat `p[j]` together with a following `*` as a single unit `x*`. You never need a loop trying `0, 1, 2, ...` repetitions explicitly — `x*` either matches **0** characters (advance `j` by `2`) or, if `p[j]` matches `s[i]`, consumes **1** character from `s` and stays at `j` so the same `x*` can decide again!
- **State / Invariant:** `match(i, j)` returns `True` if and only if suffix `p[j:]` matches suffix `s[i:]`. Both indices satisfy `0 <= i <= len(s)` and `0 <= j <= len(p)`. Notice `i == len(s)` is still a valid recursive state because remaining pattern tokens like `a*b*` can match the empty suffix `""`.
- **Transition / Progression:**
  - Compute `first_match = (i < len(s)) and (p[j] == "." or p[j] == s[i])`.
  - If `j + 1 < len(p)` and `p[j + 1] == "*"`: return `match(i, j + 2)` (zero occurrences) **or** (`first_match` and `match(i + 1, j)`) (one-or-more occurrences).
  - Otherwise (plain letter or `.`): return `first_match` and `match(i + 1, j + 1)`.
  - Every recursive step strictly increases `i + j` (either `j` grows by 2, `i` grows by 1, or both grow by 1), guaranteeing a DAG with no cycles.

---

## 6. Visual Dry Run
Tracing top-down `match(i, j)` on `s = "aab"`, `p = "c*a*b"` (exercises zero-match skip, repeated consumption, and literal end):

```text
s = "a a b"   (indices 0, 1, 2; len = 3)
p = "c * a * b" (indices 0..4;  len = 5)

Call          s[i:]   p[j:]    p[j+1]=='*'?  first_match  Decision
────────────────────────────────────────────────────────────────────────────────
match(0, 0)   "aab"   "c*a*b"  Yes ('c*')    False        Skip 'c*' -> match(0, 2)
match(0, 2)   "aab"   "a*b"    Yes ('a*')    True         Try skip: match(0, 4)
  match(0, 4) "aab"   "b"      No            False        Returns False
                                                          Key decision: fallback to
                                                          consume 1 'a' -> match(1, 2)
match(1, 2)   "ab"    "a*b"    Yes ('a*')    True         Try skip: match(1, 4)
  match(1, 4) "ab"    "b"      No            False        Returns False
                                                          Consume 1 'a' -> match(2, 2)
match(2, 2)   "b"     "a*b"    Yes ('a*')    False        Skip 'a*' -> match(2, 4)
match(2, 4)   "b"     "b"      No            True         Consume both -> match(3, 5)
match(3, 5)   ""      ""       j == len(p)   —            i == len(s) (3==3) -> True
────────────────────────────────────────────────────────────────────────────────
Unwinds True -> match(2,4)=T -> match(2,2)=T -> match(1,2)=T -> match(0,2)=T -> True
```

---

## 7. Implementation Blueprint
1. **Initialize:** Define a memoized recursive helper `match(i, j)` decorated with `@cache` inside `isMatch(s, p)`.
2. **Base case:** When `j == len(p)`, the pattern is exhausted — return `i == len(s)` (do *not* stop early when `i == len(s)` alone, because remaining `x*` pairs in `p[j:]` can still match empty).
3. **Evaluate current character match:** Set `first_match` to true iff `i < len(s)` and `p[j]` is either `"."` or equal to `s[i]`.
4. **Branch on lookahead `*`:**
   - If `j + 1 < len(p)` and `p[j + 1] == "*"`: return true if skipping `x*` succeeds (`match(i, j + 2)`) **or** if `first_match` holds and consuming one character succeeds (`match(i + 1, j)`).
   - Otherwise: return `first_match` and `match(i + 1, j + 1)`.
5. **Finalize:** Kick off and return `match(0, 0)`. *(Equivalently, a bottom-up `(m + 1) × (n + 1)` boolean table initializes `dp[0][0] = True` and row 0 for `x*` prefixes, then fills `dp[i][j]` with the mirrored transitions.)*

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Trailing `x*` after `s` is fully consumed, e.g. `s = "a"`, `p = "ab*c*"` → must return `True`.
  - Pattern longer or shorter than `s`, e.g. `s = "a"`, `p = "a*a*a*"` (`True`) vs. `s = "aa"`, `p = "a"` (`False`).
  - `.*` matching mixed characters, e.g. `s = "ab"`, `p = ".*"` (`True`) and `s = "ab"`, `p = ".*c"` (`False`).
- **Implementation traps:**
  - **Stopping when `i == len(s)`:** Returning `j == len(p)` as soon as `i == len(s)` fails on `s = "a", p = "ab*"`. Only `j == len(p)` is a terminal base case; guard `s[i]` accesses via `i < len(s)` inside `first_match`.
  - **Checking `p[j] == "*"` instead of lookahead `p[j + 1] == "*"`:** In top-down recursion, landing directly on `*` loses the preceding character. Always inspect `p[j + 1]` and jump by `j + 2` when skipping.
  - **Bottom-up row-0 initialization:** If implementing bottom-up DP, forgetting to propagate `dp[0][j] = dp[0][j - 2]` when `p[j - 1] == "*"` breaks patterns like `p = "a*b*c"` on `s = "c"`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `44. Wildcard Matching` | Not in repo | Direct sibling; `?` acts like `.`, but `*` matches any sequence independently instead of repeating the preceding character (`j - 1` vs. `j - 2`). |
| `97. Interleaving String` | `run 97` | Same 2D boolean `(i, j)` memoization/DP over string prefixes/suffixes with branching choices. |
| `115. Distinct Subsequences` | `run 115` | Same two-string 2D DP state space, but sums match counts instead of OR-ing booleans. |
| `72. Edit Distance` | `run 72` | Classic two-string 2D DP minimizing edit operations rather than testing boolean pattern equivalence. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is `i == len(s)` *not* a valid early base case in `match(i, j)`, whereas `j == len(p)` is?
2. When `p[j + 1] == "*"`, what are the exact two recursive calls and what condition guards the second one?
3. Why does staying at `j` (`match(i + 1, j)`) cover 1, 2, 3, ... repetitions of `x*` without needing an explicit loop?

</details>
