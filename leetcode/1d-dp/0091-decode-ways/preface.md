# Preface: 91. Decode Ways

> **Topic:** `1d-dp` · **Difficulty:** Medium · **Core Pattern:** Conditional 1D Prefix DP with Rolling Variables

---

## 1. Prerequisites & Core Concepts

### Conditional 1D Prefix DP
- **What it is:** A bottom-up dynamic programming pattern where `dp[end]` counts the valid ways to partition a string prefix `s[:end]`, adding contributions only from transitions that satisfy validity rules.
- **How it works:** At each prefix length `end`, you look back at the last 1 character (`s[end - 1]`) and the last 2 characters (`s[end - 2:end]`). Unlike unconditional Climbing Stairs, either or both transitions can be blocked (for example, `'0'` cannot stand alone, and `'27'` or `'06'` cannot form a 2-digit letter).
- **Key operations & costs:**
  - Full prefix DP array: `O(n)` time, `O(n)` space.
  - Space-optimized rolling variables (`two_back`, `previous`): `O(n)` time, `O(1)` space, since `dp[end]` reads only `dp[end - 1]` and `dp[end - 2]`.
- **Python toolkit:** No standard-library imports are needed — only Python built-ins:
  - Fixed-width string slicing `s[end - 2:end]` + `int(...)` parses a 2-character window in `O(1)` time.
  - Chained comparison `10 <= int(s[end - 2:end]) <= 26` simultaneously enforces both the upper bound (`<= 26`) **and** the no-leading-zero rule (`>= 10`, rejecting `"00"` through `"09"`).
  - Simultaneous tuple shift `two_back, previous = previous, current` advances the 2-step rolling window cleanly.

---

## 2. Problem Reframing
- **In plain English:** Given a string of digits, count how many distinct ways you can partition the entire string into tokens of length `1` (`"1"`–`"9"`) or length `2` (`"10"`–`"26"`), with no leading zeros allowed on any token.
- **Input → Output:** Given a digit string `s` (`1 <= len(s) <= 100`), return the integer count of valid full-string decodings, or `0` if no valid partition exists.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "count the ways to split the entire string" | Counting partitions of a sequence points directly to additive 1D prefix DP. |
| Tokens are either 1 digit (`1..9`) or 2 digits (`10..26`) | Each prefix length `end` depends strictly on `end - 1` and `end - 2` — a gated Fibonacci recurrence solvable in `O(1)` space. |
| `1 <= len(s) <= 100` | Unmemoized recursion branches up to `O(2^n)` (`2¹⁰⁰` is astronomical), whereas `O(n)` DP finishes in `<= 100` steps. |
| "A code cannot start with zero" | Transitions must be conditionally gated: `s[end - 1] != "0"` for 1-digit and `10 <= val <= 26` for 2-digit. |

**What this rules out:**
- **Backtracking / DFS enumeration:** You only need the total count (which can reach `~2 × 10⁹` within 32-bit signed range), not the decoded strings themselves.
- **Greedy left-to-right pairing:** Choosing 1-digit vs. 2-digit greedily cannot count all valid splits and can even miss the only valid split (e.g., `"110"` must be split as `(1, 10)`, not `(11, 0)`).

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (1 — Unmemoized DFS):** Recursively try taking 1 digit and (if valid) 2 digits from index `i`.
  - **Bottleneck:** Overlapping suffixes cause `O(2^n)` blowup. On `s = "111...1"` (length `50`), every position branches into 2 calls, requiring `> 10¹⁰` recursive calls.
- **First instinct (2 — Checking only `int(pair) <= 26` for the 2-digit transition):** Forgetting the lower bound `>= 10` when validating `s[end - 2:end]`.
  - **Counterexample:** On `s = "106"`, at `end = 3`, `s[1:3] = "06"` parses to `int("06") = 6 <= 26`. Without checking `>= 10`, you mistakenly add `dp[1] = 1` (treating `"06"` as `'F'`) on top of `dp[2] = 1` (from `(10, 6)`), returning `2` instead of `1`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Every valid decoding of the prefix `s[:end]` ends with either a valid 1-digit code (`s[end - 1]`) or a valid 2-digit code (`s[end - 2:end]`). Those two sets of decodings are disjoint, so `dp[end]` is simply the sum of whichever of `dp[end - 1]` and `dp[end - 2]` have a valid trailing token.
- **State / Invariant:**
  - `dp[end]` = number of valid ways to decode the first `end` characters `s[:end]`, with `dp[0] = 1` (the empty prefix has one trivial decoding).
  - Rolling-variable invariant at the start of iteration `end` (`1 <= end <= n`):
    - `previous == dp[end - 1]`
    - `two_back == dp[end - 2]` (initialized to `0` for `end = 1`, where `end >= 2` is false anyway).
- **Transition / Progression:**
  - Start with `current = 0`.
  - If `s[end - 1] != "0"`, add `previous` (`dp[end - 1]`).
  - If `end >= 2` and `10 <= int(s[end - 2:end]) <= 26`, add `two_back` (`dp[end - 2]`).
  - Shift `(two_back, previous) = (previous, current)`.
  - Notice that if an unresolvable zero appears (like `"00"` or `"30"`), `current` becomes `0` and naturally propagates `0` to the end — no separate early-exit special cases are required.

---

## 6. Visual Dry Run
Tracing `s = "11106"` (from the prompt — exercises every branch including `'0'`, `"10"`, and `"06"`):

```text
Init: two_back = 0, previous = 1 (dp[0] = 1)

end | prefix  | 1-digit (valid?) | 2-digit (valid?) | current = dp[end] | next (two_back, previous)
----+---------+------------------+------------------+-------------------+--------------------------
 1  | "1"     | "1" (yes: +1)    | n/a (end < 2)    | 1                 | (1, 1)
 2  | "11"    | "1" (yes: +1)    | "11" (yes: +1)   | 1 + 1 = 2         | (1, 2)
 3  | "111"   | "1" (yes: +2)    | "11" (yes: +1)   | 2 + 1 = 3         | (2, 3)
 4  | "1110"  | "0" (NO:   0)    | "10" (yes: +2)   | 0 + 2 = 2   <--*  | (3, 2)
 5  | "11106" | "6" (yes: +2)    | "06" (NO:   0)   | 2 + 0 = 2   <--*  | (2, 2)

Return previous = 2  ->  (1, 1, 10, 6) and (11, 10, 6)
```

Key decisions:
- At `end = 4`: `'0'` kills the 1-digit path (`current = 0`), but `"10"` rescues all `two_back = 2` ways from `s[:2] = "11"`.
- At `end = 5`: `"06"` evaluates to `6`, which fails `10 <= 6 <= 26`, preventing the invalid `(1, 11, 06)` split.

---

## 7. Implementation Blueprint
1. **Initialize:** Set `two_back = 0` and `previous = 1` (representing `dp[0] = 1`).
2. **Main loop:** Iterate `end` from `1` through `len(s)` inclusive (representing prefix `s[:end]`).
3. **Update / Transition:**
   - Compute the 1-digit contribution: `current = previous` if `s[end - 1] != "0"`, else `0`.
   - Compute the 2-digit contribution: if `end >= 2` and `10 <= int(s[end - 2:end]) <= 26`, add `two_back` to `current`.
   - Advance the rolling window: `two_back, previous = previous, current`.
4. **Finalize:** Return `previous` (which holds `dp[len(s)]`).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Leading zero (`s = "0"` or `s = "06"`): at `end = 1`, `current = 0`; at `end = 2`, `"06"` is `< 10`, so `current` stays `0` -> returns `0`.
  - Unpairable zero (`s = "30"`, `s = "100"`): `'0'` fails the 1-digit check and `"30"` / `"00"` fail `10 <= val <= 26`, forcing `current = 0` and returning `0`.
  - Boundary 2-digit codes (`"10"`, `"20"`, `"26"`, `"27"`): `"10"`, `"20"`, `"26"` are valid; `"27"` is invalid as a pair (only decodes as `(2, 7)`).
  - Single nonzero digit (`s = "7"`): returns `1`.
- **Implementation traps:**
  - **Index mismatch between `dp` and `s`:** `dp[end]` corresponds to prefix `s[:end]`, whose last character is `s[end - 1]` and last two characters are `s[end - 2:end]`. Using `s[end]` causes an `IndexError` or shifts every check by one.
  - **Parsing `"06"` without checking `>= 10`:** `int("06")` is `6`, which passes `<= 26` if you forget the lower bound `10`.
  - **Overwriting `previous` before updating `two_back`:** Always update both rolling variables simultaneously so `two_back` captures the old `previous`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `639. Decode Ways II` | Not in repo | Direct Hard follow-up that introduces `*` wildcards (`1..9`), multiplying transition weights and requiring answers modulo `10⁹ + 7`. |
| `70. Climbing Stairs` | `run 70` | The unconstrained base version of this exact 1-step / 2-step rolling-variable DP recurrence. |
| `139. Word Break` | `run 139` | Generalizes fixed 1- or 2-character tokens to an arbitrary word dictionary, switching from counting ways to boolean reachability. |
| `93. Restore IP Addresses` | Not in repo | Also partitions a digit string into valid numeric codes without leading zeros, but must output all valid strings via backtracking instead of counting. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does the check `10 <= int(s[end - 2:end]) <= 26` eliminate all invalid two-digit codes — including `"00"`, `"06"`, and `"27"` — in one condition?
2. What happens to `(two_back, previous)` when the string contains `"30"` or `"00"`, and why don't you need a special early `return 0`?
3. Why is `dp[0] = 1` essential when the first two characters of `s` form a valid 2-digit code like `"12"`?

</details>
