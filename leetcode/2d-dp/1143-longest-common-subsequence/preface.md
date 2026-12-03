# Preface: 1143. Longest Common Subsequence

> **Topic:** `2d-dp` · **Difficulty:** Medium · **Core Pattern:** Two-String Prefix DP (Space-Optimized Rolling Rows)

---

## 1. Prerequisites & Core Concepts

### Two-Sequence Prefix Dynamic Programming
- **What it is:** A 2D DP pattern that aligns prefixes `text1[:i]` and `text2[:j]` across an `(m + 1) × (n + 1)` grid, where row `0` and column `0` represent empty prefixes with answer `0`.
- **How it works:** At any pair `(i, j)`, comparing the last characters `text1[i - 1]` and `text2[j - 1]` yields two crisp cases: if they match, consume both and extend the diagonal `(i - 1, j - 1)` by `1`; if they differ, discard one character from either string and take the better of top `(i - 1, j)` or left `(i, j - 1)`.
- **Key operations & costs:**
  - Full 2D DP table: `O(m · n)` time, `O(m · n)` space.
  - Space-optimized rolling-row DP: `O(m · n)` time, `O(min(m, n))` space.
  - Unmemoized recursion: `O(2^(m + n))` time.
- **Python toolkit:**
  - No standard-library imports are needed—the optimal solution uses only built-in Python primitives:
    - Tuple swap `if len(text1) < len(text2): text1, text2 = text2, text1` puts the shorter string on the columns so rolling rows take `O(min(m, n))` space.
    - `enumerate(text2, 1)` pairs 1-based DP column index `j` directly with character `second = text2[j - 1]`, eliminating `j - 1` indexing mistakes on the string.
    - `[0] * (len(text2) + 1)` allocates each zero-initialized rolling row in `O(min(m, n))` time.

### Rolling-Row Space Compression
- **What it is:** Collapsing an `(m + 1) × (n + 1)` DP table into two 1D arrays (`previous` and `current`) of length `n + 1`.
- **How it works:** Computing `current[j]` only reads `previous[j - 1]` (diagonal), `previous[j]` (above), and `current[j - 1]` (just computed to the left). Once a row finishes, rebinding `previous = current` discards older rows safely.

---

## 2. Problem Reframing
- **In plain English:** Given two strings, find the length of the longest sequence of characters that appears in both strings in the same relative left-to-right order (characters do not need to be contiguous).
- **Input → Output:** `text1: str`, `text2: str` → `int`, the maximum length of a common subsequence (`0` if they share no characters).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| Compare two strings for an optimal **subsequence** (order matters, gaps allowed) | Classic two-string prefix DP with state `(i, j)` over prefixes `text1[:i]` and `text2[:j]`. |
| `1 <= len(text1), len(text2) <= 1000` | `m · n <= 10^6` fits comfortably in `O(m · n)` time; exponential `O(2^(m + n))` recursion times out immediately. |
| Only the length (not the actual string) is requested | No backtracking pointers needed, unlocking `O(min(m, n))` rolling-row space compression. |
| Match consumes both ends; mismatch skips one side | Clean 3-neighbor dependency (`prev[j - 1]`, `prev[j]`, `curr[j - 1]`). |

**What this rules out:**
- **Sliding window / two pointers:** Subsequences allow arbitrary gaps and branching choices on mismatches; a single pointer pass cannot backtrack when an early match blocks a longer later sequence.
- **Longest Common Substring DP:** Substring resets `dp[i][j] = 0` on mismatch, whereas Subsequence carries forward `max(dp[i - 1][j], dp[i][j - 1])`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Scan `text1` left-to-right and greedily match each character with its earliest unused occurrence in `text2` after the last matched index.
- **Counterexample / Bottleneck:**
  - Take `text1 = "cab"`, `text2 = "abc"`:
    - **Greedy** matches `'c'` at index `2` of `text2`. Now no characters remain to the right of index `2`, so `'a'` and `'b'` cannot match. Greedy outputs `1` (`"c"`).
    - **Optimal** skips `'c'` and matches `"ab"`, giving length `2`.
  - **Brute-force DFS** branches into `2` calls on every mismatch, hitting `O(2^(m + n))` time on strings with few matches.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Compare the current last characters `text1[i - 1]` and `text2[j - 1]`:
  - **If they match:** It is *never* suboptimal to pair them together—using them extends the best LCS of the remaining prefixes `text1[:i - 1]` and `text2[:j - 1]` by `1`. (If an optimal solution didn't match them directly, re-pairing them cannot shorten the LCS.)
  - **If they differ:** They cannot *both* be the final character of the same common subsequence. Therefore, at least one of them is unused, so the optimal answer is the better of dropping `text1[i - 1]` or dropping `text2[j - 1]`.
- **State / Invariant:** After processing `i` characters of `text1`, `previous[j]` holds the exact LCS length of `text1[:i]` and `text2[:j]`, with `previous[0] = 0` (empty `text2` prefix).
- **Transition / Progression:**
  - Base state: `previous = [0] * (len(text2) + 1)` (empty `text1` prefix has LCS `0` with every prefix of `text2`).
  - For each character `first` of `text1` and each `(j, second)` of `text2` (`1`-indexed):
    - If `first == second`: `current[j] = previous[j - 1] + 1`
    - Else: `current[j] = max(previous[j], current[j - 1])`
  - Scanning `j` left-to-right ensures `current[j - 1]` is ready before `current[j]` needs it, while `previous` stays untouched.

---

## 6. Visual Dry Run
Trace on **Example 1**: `text1 = "abcde"`, `text2 = "ace"` (`len(text1) = 5 >= len(text2) = 3`, so no swap needed).

```text
Columns j:        0("")  1('a')  2('c')  3('e')
Initial previous: [ 0,     0,      0,      0 ]

first = 'a':
  j=1 ('a'=='a'): prev[0] + 1 = 1
  j=2 ('a'!='c'): max(prev[2]=0, curr[1]=1) = 1
  j=3 ('a'!='e'): max(prev[3]=0, curr[2]=1) = 1
  -> previous =   [ 0,     1,      1,      1 ]

first = 'b':      (no matches; copies max of top/left)
  -> previous =   [ 0,     1,      1,      1 ]

first = 'c':
  j=1 ('c'!='a'): max(prev[1]=1, curr[0]=0) = 1
  j=2 ('c'=='c'): prev[1] + 1 = 1 + 1 = 2   <-- diagonal match extends "a" -> "ac"
  j=3 ('c'!='e'): max(prev[3]=1, curr[2]=2) = 2
  -> previous =   [ 0,     1,      2,      2 ]

first = 'd':      (no matches)
  -> previous =   [ 0,     1,      2,      2 ]

first = 'e':
  j=1 ('e'!='a'): max(prev[1]=1, curr[0]=0) = 1
  j=2 ('e'!='c'): max(prev[2]=2, curr[1]=1) = 2
  j=3 ('e'=='e'): prev[2] + 1 = 2 + 1 = 3   <-- diagonal match extends "ac" -> "ace"
  -> previous =   [ 0,     1,      2,      3 ]

Answer: previous[-1] = 3
```

---

## 7. Implementation Blueprint
1. **Initialize:**
   - If `len(text1) < len(text2)`, swap `text1` and `text2` so `text2` is the shorter string.
   - Create `previous = [0] * (len(text2) + 1)`.
2. **Main loop:**
   - Iterate `first` over each character of `text1`.
   - Allocate a fresh row `current = [0] * (len(text2) + 1)`.
3. **Update / Transition:**
   - Iterate `j, second` over `enumerate(text2, 1)`:
     - If `first == second`, set `current[j] = previous[j - 1] + 1`.
     - Otherwise, set `current[j] = max(previous[j], current[j - 1])`.
   - After finishing the row, set `previous = current`.
4. **Finalize:** Return `previous[-1]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single-character strings (`"a"` vs `"a"` → `1`; `"a"` vs `"b"` → `0`).
  - Completely disjoint alphabets (Example 3 `"abc"` vs `"def"` → `0`): every entry stays `0`.
  - Identical strings (Example 2 `"abc"` vs `"abc"` → `3`): diagonal increments by `1` at every step.
  - Highly asymmetric lengths (e.g., `len(text1) = 1000, len(text2) = 1`): swapping keeps auxiliary space to just `2` integers.
- **Implementation traps:**
  - **Double-counting the same character:** When `first == second`, you *must* add `1` to `previous[j - 1]` (diagonal), **not** `max(previous[j], current[j - 1]) + 1`. Adding to `current[j - 1]` or `previous[j]` can reuse the same character twice (e.g., matching `"a"` against `"aa"` would wrongly yield `2`).
  - **Forgetting the `+ 1` sentinel column:** Indexing a `len(text2)`-sized array without a leading `0` column forces messy `j == 0` boundary checks.
  - **Overwriting diagonal in a single-row optimization:** If you try to use a single 1D array instead of `previous` and `current`, updating `dp[j - 1]` overwrites the diagonal needed by `dp[j]` unless you explicitly save `old_diag`. Using two rows avoids this bug cleanly while keeping `O(min(m, n))` space.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `72. Edit Distance` | `run 72` | Same two-string prefix DP grid and `O(min(m, n))` rolling rows, minimizing insert/delete/replace operations instead of maximizing matches. |
| `516. Longest Palindromic Subsequence` | Not in repo | Directly reducible to `LCS(s, reverse(s))`, or solved via interval DP on a single string. |
| `115. Distinct Subsequences` | `run 115` | Same two-string prefix table, but counts the *number* of matching subsequences (sum transitions) rather than max length. |
| `1312. Minimum Insertion Steps to Make a String Palindrome` | Not in repo | Equivalent to `len(s) - LCS(s, reverse(s))`, showing how LCS underpins palindrome edit problems. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does matching `first == second` use `previous[j - 1] + 1` instead of `max(previous[j], current[j - 1]) + 1`?
2. Why does swapping `text1` and `text2` when `len(text1) < len(text2)` reduce space complexity from `O(n)` to `O(min(m, n))`?
3. What minimal two-string counterexample breaks the greedy "match earliest occurrence" strategy?

</details>
