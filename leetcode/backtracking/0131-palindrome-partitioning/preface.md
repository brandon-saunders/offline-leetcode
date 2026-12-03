# Preface: 131. Palindrome Partitioning

> **Topic:** `backtracking` · **Difficulty:** Medium · **Core Pattern:** Backtracking + Precomputed 2D Palindrome DP

---

## 1. Prerequisites & Core Concepts
### Backtracking for String Partitioning
- **What it is:** A depth-first search that splits a string left-to-right by choosing the ending index `end` of the next valid piece, appending that substring to `path`, and recursing on the unread suffix `end + 1`.
- **How it works:** Every complete path that reaches `start == len(s)` represents one valid full partition of `s`. Backtracking pops the last substring on return so all branches share a single mutable `path` list.
- **Key operations & costs:**

| Operation | Complexity | Purpose |
| --- | --- | --- |
| Palindrome lookup `pal[start][end]` | O(1) | Check whether `s[start:end + 1]` is a valid cut |
| Slice & append `s[start:end + 1]` | O(k) for piece length `k` | Extend active partition |
| Leaf snapshot `path.copy()` | O(n) total strings | Record a completed partition at `start == n` |
| Full search | O(n · 2ⁿ) time, O(n²) aux space | Up to 2ⁿ⁻¹ partitions (all chars equal) |

### 2D Interval DP (Palindrome Lookup Table)
- **What it is:** A bottom-up boolean table `pal[left][right]` that stores `True` iff the substring `s[left:right + 1]` is a palindrome.
- **How it works:** A substring `s[left..right]` is a palindrome iff its endpoints match (`s[left] == s[right]`) and either its length is ≤ 2 (`right - left < 2`) or its inner substring `s[left + 1..right - 1]` is already known to be a palindrome. Filling `left` *downward* from `n - 1` to `0` ensures `pal[left + 1][right - 1]` is computed before `pal[left][right]` reads it.
- **Key operations & costs:** O(n²) time and O(n²) space upfront, eliminating repeated O(n) palindrome scans during backtracking.
- **Python toolkit:** No standard-library imports are needed—pure Python built-ins suffice:
  - `[[False] * size for _ in range(size)]` creates `size` independent boolean rows (never use `[[False] * size] * size`, which aliases every row to the same list).
  - `range(size - 1, -1, -1)` iterates `left` downward so shorter inner intervals are ready before outer intervals query them.
  - `path.copy()` snapshots the partition at `start == size` without aliasing future mutations.

---

## 2. Problem Reframing
- **In plain English:** Cut string `s` into one or more contiguous, non-empty pieces so that every piece reads the same forward and backward, and collect *all* such ways to cut the entire string.
- **Input → Output:** `s: str` (lowercase English letters, length `1..16`) → `list[list[str]]` containing every valid palindrome partition of `s` (order does not matter; at least one partition always exists since every single character is a palindrome).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "Return every possible partition" | Exhaustive enumeration of all valid cut sequences → backtracking over split points. |
| `1 <= len(s) <= 16` | A string of length `n` has 2ⁿ⁻¹ ways to place cuts; for `n = 16`, 2¹⁵ = 32,768 partitions max, matching O(n · 2ⁿ). |
| Same substring `s[i..j]` gets checked from many different prefixes | Overlapping palindrome subproblems → precompute a 2D boolean DP table in O(n²) for O(1) lookups during DFS. |
| Every single character is a palindrome | Every input has at least the all-single-character partition, so no "impossible" empty result case exists. |

**What this rules out:**
- **Greedy longest-palindrome cutting:** Fails immediately because the problem asks for *all* valid partitions, not just one (and even for minimum cuts, taking the longest palindrome prefix is suboptimal—e.g., on `"aaabaa"`, taking `"aaa"` forces 3 pieces `"aaa" | "b" | "aa"` instead of 2 pieces `"a" | "aabaa"`).
- **Pure DP without backtracking:** Pure DP efficiently counts partitions or finds minimum cuts, but enumerating all partitions still requires exploring the exponential decision tree.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Run backtracking and test each candidate slice `s[start:end + 1]` on the fly via two pointers or `sub == sub[::-1]`.
- **Counterexample / Bottleneck:** Consider `s = "a" * 16`.
  - Every prefix of length 8 can be partitioned in 2⁷ = 128 distinct ways, and *all 128 branches* arrive at `start = 8` and re-verify the exact same suffix substrings (`s[8:9]`, `s[8:10]`, …, `s[8:16]`) over and over again.
  - Using `sub == sub[::-1]` additionally allocates a fresh reversed string slice for every failed and successful candidate across thousands of nodes.
  - Precomputing `pal[left][right]` once in `16² = 256` O(1) operations turns every palindrome test inside the backtracking tree into a single O(1) table lookup.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Decouple *palindromicity* (only O(n²) distinct substrings exist!) from *partition enumeration* (up to 2ⁿ⁻¹ combinations of cuts). Once `pal[left][right]` is precomputed in O(n²), backtracking only asks "which valid cut endpoints `end >= start` start at `start`?" and never re-inspects characters inside a substring.
- **State / Invariant:**
  - **DP invariant:** After the outer loop finishes row `left`, `pal[left][right]` is `True` iff `s[left:right + 1]` is a palindrome for all `right >= left`.
  - **DFS invariant:** In `visit(start)`, `path` is a valid palindrome partition of the prefix `s[:start]`, and `start` is the next uncovered character index.
- **Transition / Progression:**
  - **DP build:** Loop `left` from `n - 1` down to `0`, and `right` from `left` to `n - 1`. Set `pal[left][right]` to `True` iff `s[left] == s[right]` and (`right - left < 2` or `pal[left + 1][right - 1]`).
  - **DFS:** If `start == n`, snapshot `path.copy()` into `answer`. Otherwise, for each `end` from `start` to `n - 1`, if `pal[start][end]` is `True`, push `s[start:end + 1]`, recurse `visit(end + 1)`, and pop.

---

## 6. Visual Dry Run
Input: `s = "aab"` (`size = 3`, indices `0:'a', 1:'a', 2:'b'`).

**Phase 1 — Precompute `pal[left][right]` (bottom-up, `left = 2, 1, 0`):**

```text
left=2: pal[2][2] = T ("b")
left=1: pal[1][1] = T ("a"),  pal[1][2] = F ("ab": 'a' != 'b')
left=0: pal[0][0] = T ("a"),  pal[0][1] = T ("aa": 'a'=='a', 1-0 < 2),
        pal[0][2] = F ("aab": 'a' != 'b')

      r=0  r=1  r=2
l=0 [  T,   T,   F  ]
l=1 [  F,   T,   F  ]
l=2 [  F,   F,   T  ]
```

**Phase 2 — Backtrack from `visit(0)`:**

```text
visit(start=0), path=[]
├── end=0: pal[0][0]=T ("a") -> push "a", visit(1), path=["a"]
│   ├── end=1: pal[1][1]=T ("a") -> push "a", visit(2), path=["a","a"]
│   │   └── end=2: pal[2][2]=T ("b") -> push "b", visit(3), path=["a","a","b"]
│   │       start == 3 --> RECORD ["a", "a", "b"]
│   │       pop "b"
│   │   pop "a"
│   └── end=2: pal[1][2]=F ("ab") -> skip (O(1) lookup)
│   pop "a"
├── end=1: pal[0][1]=T ("aa") -> push "aa", visit(2), path=["aa"]
│   └── end=2: pal[2][2]=T ("b") -> push "b", visit(3), path=["aa","b"]
│       start == 3 --> RECORD ["aa", "b"]
│       pop "b"
│   pop "aa"
└── end=2: pal[0][2]=F ("aab") -> skip (O(1) lookup)

Result: [["a", "a", "b"], ["aa", "b"]]
```

Key decision: At `start=0`, both `end=0` (`"a"`) and `end=1` (`"aa"`) pass the O(1) table lookup and branch, while `end=2` (`"aab"`) is skipped without scanning characters.

---

## 7. Implementation Blueprint
1. **Initialize:** Let `size = len(s)`. Allocate a `size × size` boolean grid `pal` filled with `False`. Initialize empty `answer` and `path` lists.
2. **Precompute DP table:** Iterate `left` from `size - 1` down to `0`, and `right` from `left` to `size - 1`. Set `pal[left][right]` to `True` when `s[left] == s[right]` and (`right - left < 2` or `pal[left + 1][right - 1]`).
3. **Backtrack / Transition:** Define `visit(start)`. If `start == size`, append `path.copy()` to `answer` and return. Otherwise loop `end` from `start` to `size - 1`: whenever `pal[start][end]` is `True`, append `s[start:end + 1]` to `path`, recurse with `visit(end + 1)`, and pop from `path`.
4. **Finalize:** Call `visit(0)` and return `answer`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single character (`s = "a"`): returns `[["a"]]`.
  - All identical characters (`s = "aaaa"`): every substring is a palindrome, producing all `2^(n-1) = 8` partitions.
  - No multi-character palindromes (`s = "abcd"`): returns only `[["a", "b", "c", "d"]]`.
- **Implementation traps:**
  - **Filling `left` forward (`0..n-1`) instead of backward (`n-1..0`):** `pal[left + 1][right - 1]` would still be `False` (uncomputed), silently breaking all palindromes of length ≥ 3 (like `"aba"` or `"abba"`).
  - **Row aliasing in 2D list creation:** Writing `[[False] * size] * size` causes every row write to corrupt all other rows.
  - **Off-by-one in `right - left < 2` vs `<= 2`:** Both `< 2` (covers lengths 1 and 2, since length 3 checks `pal[left+1][left+1]` which is always `True`) and `<= 2` (covers lengths 1, 2, 3) are valid when `s[left] == s[right]`; however, forgetting `< 2` altogether makes length-2 palindromes like `"aa"` read `pal[left+1][left]` (below the diagonal, which is `False`)!
  - **Slicing `s[start:end]` instead of `s[start:end + 1]`:** Since `pal[start][end]` is inclusive of `end`, the Python slice must end at `end + 1`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `93. Restore IP Addresses` | Not in repo | Same left-to-right string-partitioning backtracking pattern, but bounded to exactly 4 numeric segments of length 1–3. |
| `5. Longest Palindromic Substring` | `run 5` | Uses the same palindrome substring structure (`s[l] == s[r]` + inner palindrome), asking for the single longest palindrome rather than all partitions. |
| `647. Palindromic Substrings` | `run 647` | Counts all `True` entries in the exact same `pal[left][right]` table (no backtracking needed). |
| `139. Word Break` | `run 139` | Same string-partitioning structure with a validity predicate on `s[start:end+1]`, but asks only for boolean feasibility (solved in 1D DP) instead of enumerating all partitions. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must the outer loop of the `pal[left][right]` DP table run from `n - 1` down to `0` instead of `0` to `n - 1`?
2. What breaks if you drop `right - left < 2` from the palindrome recurrence and write only `s[left] == s[right] and pal[left + 1][right - 1]`?
3. What is the maximum number of palindrome partitions for a string of length `n`, and what input achieves it?

</details>
