# Preface: 72. Edit Distance

> **Topic:** `2d-dp` · **Difficulty:** Medium · **Core Pattern:** 2D Sequence Alignment DP (Levenshtein Distance / Two-Row Compression)

---

## 1. Prerequisites & Core Concepts
### 2D String Dynamic Programming (Levenshtein Alignment)
- **What it is:** A table `dp[i][j]` measuring the minimum number of single-character edits (insert, delete, replace) needed to transform prefix `word1[:i]` into prefix `word2[:j]`.
- **How it works:** Comparing the last characters of the two prefixes (`word1[i - 1]` and `word2[j - 1]`) immediately reduces the problem to one of three smaller subproblems: matching/replacing both characters (diagonal), deleting from `word1` (above), or inserting into `word1` (left). Because row `i` only reads row `i - 1` (`previous`) and the already-built prefix of row `i` (`current`), keeping just two 1D rows drops space from `O(m · n)` to `O(n)`.
- **Key operations & costs:**
  - Time: `O(m · n)` where `m = len(word1)` and `n = len(word2)` — `O(1)` transition per character pair.
  - Space: `O(n)` using two rolling 1D rows (`previous` and `current`) of length `n + 1`.
- **Python toolkit:** Uses only Python built-ins (`list`, `range`, `enumerate`, `min`):
  - `previous = list(range(len(word2) + 1))` constructs base row `0` (`[0, 1, 2, ..., n]`) in one expression.
  - `enumerate(word1, 1)` and `enumerate(word2, 1)` provide 1-based DP indices alongside each character cleanly.
  - Building `current = [i]` and using `current.append(...)` makes `current[j - 1]` (left neighbor), `previous[j]` (above), and `previous[j - 1]` (diagonal) crystal clear without manual diagonal-saving swaps.

---

## 2. Problem Reframing
- **In plain English:** Find the minimum number of single-character insertions, deletions, or replacements (each costing 1) required to turn `word1` into `word2`.
- **Input → Output:** Given two lowercase strings `word1` and `word2` (either or both may be empty), return the minimum integer edit distance.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "fewest single-character operations" to transform `word1` into `word2` | Minimum-cost alignment between two sequences — canonical 2D prefix DP |
| `0 <= len(word1), len(word2) <= 500` | `m · n <= 2.5 × 10^5` fits easily in `O(m · n)` time; empty strings (`len == 0`) are valid edge cases |
| Three local edits (insert, delete, replace) each costing `1` | Each `(i, j)` cell depends only on `(i - 1, j)`, `(i, j - 1)`, and `(i - 1, j - 1)` |

**What this rules out:**
- **Longest Common Subsequence (LCS) alone:** LCS only accounts for insertions and deletions (each mismatch effectively costs `2`), ignoring that a single replacement costs `1`.
- **Unmemoized recursion:** Trying all 3 edits at every mismatch branches as `O(3^(m + n))`, exploding far before length `500`.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Compute the Longest Common Subsequence (LCS) of `word1` and `word2`, keep the LCS characters fixed, and delete/insert all remaining characters (`len(word1) + len(word2) - 2 * LCS`); or run unmemoized recursive DFS trying all 3 operations.
- **Counterexample / Bottleneck:**
  - **LCS formula fails right on Example 1:** `word1 = "horse"`, `word2 = "ros"`.
    - The longest common subsequence has length `2` (`"os"` or `"rs"` — `"ros"` is not a subsequence because `'r'` appears after `'o'` in `"horse"`).
    - Delete+insert gives `5 + 3 - 2 * 2 = 4` edits, whereas true Edit Distance is `3` (`horse → rorse → rose → ros`), because replacing `'h'` with `'r'` costs `1` instead of `2`!
    - Even simpler: `word1 = "a"`, `word2 = "b"` has LCS `0`, giving `1 + 1 = 2` instead of `1`.
  - **Unmemoized DFS blows up:** At length `500`, `O(3^(m + n))` recomputes identical `(i, j)` suffix pairs exponentially many times.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Align the final characters of `word1[:i]` and `word2[:j]`:
  - If `word1[i - 1] == word2[j - 1]`, they match for **free**: `dp[i][j] = dp[i - 1][j - 1]`.
  - If they differ, we must perform **1** edit to resolve the mismatch, choosing the cheapest of three exact subproblems:
    1. **Delete** `word1[i - 1]`: transform `word1[:i - 1]` → `word2[:j]` (`previous[j]`, directly above).
    2. **Insert** `word2[j - 1]`: transform `word1[:i]` → `word2[:j - 1]` (`current[j - 1]`, directly left).
    3. **Replace** `word1[i - 1]` with `word2[j - 1]`: transform `word1[:i - 1]` → `word2[:j - 1]` (`previous[j - 1]`, upper-left diagonal).
- **State / Invariant:** After outer iteration `i`, `previous[j]` holds the exact minimum edits to convert `word1[:i]` into `word2[:j]` for all `0 <= j <= len(word2)`.
- **Transition / Progression:**
  - Base row `i = 0`: converting `""` into `word2[:j]` requires `j` insertions → `previous = [0, 1, ..., n]`.
  - Base column `j = 0`: converting `word1[:i]` into `""` requires `i` deletions → start each row with `current = [i]`.
  - Sweep `j` left to right from `1` to `n` so `current[j - 1]` is ready before computing `current[j]`, then swap `previous = current`.

---

## 6. Visual Dry Run
Tracing rolling rows on Example 1 (`word1 = "horse"`, `word2 = "ros"`):

```text
          j=0("")  j=1("r")  j=2("ro")  j=3("ros")
───────────────────────────────────────────────────────────────
i=0 ""      0         1          2          3      <- base: j insertions
i=1 "h"     1         1          2          3      <- (1,1): replace h->r (0+1=1)
i=2 "ho"    2         2          1          2      <- (2,2): 'o'=='o' match! diag=1
i=3 "hor"   3         2          2          2      <- (3,2): delete 'r' (above=1)+1=2
                                                      (3,3): replace r->s (diag=1)+1=2
i=4 "hors"  4         3          3          2      <- (4,3): 's'=='s' match! diag=2
i=5 "horse" 5         4          4          3      <- (5,3): delete 'e' (above=2)+1=3
───────────────────────────────────────────────────────────────
Return previous[-1] = 3   (horse -> rorse -> rose -> ros)
```

---

## 7. Implementation Blueprint
1. **Initialize base row:** Set `previous = list(range(len(word2) + 1))` to represent converting empty `word1` into every prefix of `word2`.
2. **Outer loop over `word1`:** For each 1-indexed `(i, source)` in `enumerate(word1, 1)`:
   - Start a new row `current = [i]` (converting `word1[:i]` to `""` takes `i` deletions).
3. **Inner loop over `word2`:** For each 1-indexed `(j, target)` in `enumerate(word2, 1)`:
   - If `source == target`: append `previous[j - 1]` (zero-cost match).
   - Else: append `1 + min(previous[j], current[j - 1], previous[j - 1])` (delete, insert, replace).
4. **Advance & finalize:** Set `previous = current` at the end of each outer loop; after all rows finish, return `previous[-1]`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Both strings empty (`"", ""`) → `0` (outer loop does not run, `previous[-1]` is `previous[0] = 0`).
  - One string empty (`"abc", ""` or `"", "abc"`) → length of the non-empty string.
  - Identical strings (`"abc", "abc"`) → `0` (follows the main diagonal of free matches).
  - Completely disjoint strings (`"abc", "def"`) → `max(m, n)` (replace the overlap, insert/delete the rest).
- **Implementation traps:**
  - **Mixing up `i` and `j` base cases:** Row `0` must be `[0, 1, ..., n]` and column `0` must be `[0, 1, ..., m]` — initializing either border to `0` treats inserting/deleting prefixes as free!
  - **Adding `1` even when characters match:** If `source == target`, the cost is `previous[j - 1]` (not `1 + ...`). Note also that `previous[j - 1]` is always `<= 1 + min(previous[j], current[j - 1])` because adjacent DP cells differ by at most `1`, so taking the diagonal directly is provably optimal.
  - **Forgetting `previous = current`:** Leaving `previous` stuck on row `0` produces wrong results for every row after the first.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1143. Longest Common Subsequence` | `run 1143` | Sibling two-string DP without replacements; maximizes shared characters rather than minimizing edits. |
| `115. Distinct Subsequences` | `run 115` | Same two-string `(i, j)` DP grid, but counts ways to match `t` using deletions only. |
| `1312. Minimum Insertion Steps to Make a String Palindrome` | Not in repo | Minimum single-character edits to transform a string, reducible to LCS / 2D DP. |
| `44. Wildcard Matching` | Not in repo | Same two-string 2D DP with 1D rolling-row compression, returning a boolean match instead of an edit count. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. In `1 + min(previous[j], current[j - 1], previous[j - 1])`, which edit operation (delete, insert, replace) corresponds to each of the three entries?
2. Why does the LCS formula `len(word1) + len(word2) - 2 * LCS` fail to compute Edit Distance? Give a minimal counterexample.
3. Why is taking `previous[j - 1]` unconditionally optimal whenever `word1[i - 1] == word2[j - 1]`?

</details>
