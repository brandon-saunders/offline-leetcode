# Preface: 763. Partition Labels

> **Topic:** `greedy` · **Difficulty:** Medium · **Core Pattern:** Last-Occurrence Greedy / Horizon Tracking

---

## 1. Prerequisites & Core Concepts

### Hash Map (Last-Occurrence Table)
- **What it is:** A lookup dictionary mapping each distinct character in `s` to the largest index at which it appears.
- **How it works:** Scanning `s` left to right and assigning `last[char] = i` overwrites earlier indices automatically, leaving each character's rightmost position after one pass.
- **Key operations & costs:**
  - Build table over string of length `n`: `O(n)` time, `O(1)` space (at most 26 lowercase English letters).
  - Query `last[char]`: `O(1)` average and worst-case time.
- **Python toolkit:** Uses Python built-ins only (`dict` comprehension, `enumerate`, `max`, `list`).
  - `{char: i for i, char in enumerate(s)}` builds the last-occurrence map cleanly in one expression because later indices overwrite earlier ones for duplicate keys.
  - `enumerate(s)` yields `(index, char)` pairs directly so you never need manual index increments.

### Greedy Horizon Tracking (Implicit Interval Merging)
- **What it is:** A single-pass sweep that maintains a running right boundary `end` representing the farthest index the current partition is forced to reach.
- **How it works:** Every character `c` implicitly spans the closed interval `[first[c], last[c]]`. Any partition containing `c` must cover all the way to `last[c]`. As you scan forward, every character encountered may push `end` further right; the moment your cursor `i` catches up to `end`, no character seen so far appears again to the right, so cutting immediately is both valid and optimal.
- **Key operations & costs:**
  - Extend boundary per character (`max`): `O(1)` time.
  - Full sweep over `n` characters: `O(n)` time, `O(1)` auxiliary space.

---

## 2. Problem Reframing
- **In plain English:** Cut a string `s` into as many non-empty contiguous chunks as possible such that no letter appears in two different chunks. Each chunk must be self-contained: if a letter shows up inside a chunk, every single copy of that letter in `s` must live inside that same chunk.
- **Input → Output:** Given a lowercase string `s` (`1 <= len(s) <= 500`), return a `list[int]` of chunk lengths in left-to-right order whose sum equals `len(s)`. A valid partition always exists (at worst, the entire string is one chunk of length `len(s)`).

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "as many nonempty contiguous parts as possible" | Maximize the count of cuts → greedy: make a cut at the *earliest* valid index. |
| "each letter occurring in at most one part" | Every occurrence of letter `c` must stay together → any chunk containing `c` cannot end before `last[c]`. |
| `1 <= s.length <= 500`, lowercase English letters only | Alphabet size is fixed at 26, so a hash map of character positions uses `O(1)` space; `O(n)` two-pass time is ideal. |
| Contiguous parts whose concatenation recovers `s` | Sequential left-to-right scan with `start`/`end` pointers rather than subset or rearrangement logic. |

**What this rules out:**
- **Dynamic Programming:** We do not need to try all split points and compare counts; closing a chunk as early as legally possible never hurts future chunks (a later cut only merges chunks and reduces the count).
- **Explicit Interval Sorting:** While each letter defines an interval `[first[c], last[c]]`, scanning `s` in order already visits intervals in ascending order of `first[c]`, so sorting is unnecessary.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct (wrong greedy):** Cut as soon as the *current* character is at its last occurrence (`i == last[s[i]]`), without tracking earlier characters still active in the chunk.
- **Counterexample:** `s = "abac"`
  - At `i = 1` (`'b'`), `last['b'] == 1`. Cutting immediately yields `["ab", "ac"]`, which is **invalid** because `'a'` appears in both parts (`last['a'] == 2`).
  - The correct partition must wait until `i = 2`, yielding `["aba", "c"]` → `[3, 1]`.
- **Second instinct (brute-force scanning):** For every character `s[i]` inside the current chunk, call `s.rfind(s[i])` to scan from the right end of `s`.
- **Bottleneck:** Re-scanning the string for each character degrades runtime from `O(n)` to `O(n^2)` instead of precomputing all last positions once in `O(n)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** A prefix `[start..i]` can be closed off as a valid partition *if and only if* every character in `[start..i]` has its final occurrence at or before `i` — equivalently, `max(last[c] for c in s[start..i]) == i`.
- **State / Invariant:**
  - `last[c]`: Exact rightmost index of character `c` in `s`.
  - `start`: Inclusive starting index of the partition currently being built.
  - `end`: The minimum index where the current partition is allowed to close, equal to `max(last[s[k]] for start <= k <= i)`.
- **Transition / Progression:**
  - Moving `i` from `0` to `n - 1` inspects every character inside the active partition.
  - Updating `end = max(end, last[s[i]])` ensures no active character's tail is ever cut off.
  - Since `last[s[i]] >= i`, `end >= i` always holds. The very first index where `i == end` is the earliest legal cut; taking it maximizes the number of remaining parts, and setting `start = i + 1` starts the next independent partition.

---

## 6. Visual Dry Run
Input: `s = "ababcbacadefegdehijhklij"` (length 24)

Precomputed `last` table:
`a:8, b:5, c:7, d:14, e:15, f:11, g:13, h:19, i:22, j:23, k:20, l:21`

```text
idx:  0 1 2 3 4 5 6 7 8 | 9 10 11 12 13 14 15 | 16 17 18 19 20 21 22 23
str:  a b a b c b a c a | d  e  f  e  g  d  e |  h  i  j  h  k  l  i  j
```

| Step (`i`, `char`) | `last[char]` | `end = max(end, last)` | `i == end`? | Action / `lengths` |
| --- | --- | --- | --- | --- |
| `(0, 'a')` | `8` | `8` | No | `start = 0`, must reach at least 8 |
| `(1, 'b')` | `5` | `8` | No | `'b'` ends early, `'a'` still holds `end = 8` |
| `(2..7)` | `<= 8` | `8` | No | Note at `i=5` (`'b'`): `i == last['b']`, but `end = 8` prevents premature cut |
| `(8, 'a')` | `8` | `8` | **Yes** | Close `[0..8]` (`len = 9`), `lengths = [9]`, `start = 9` |
| `(9, 'd')` | `14` | `14` | No | New chunk starts at 9, horizon jumps to 14 |
| `(10, 'e')` | `15` | `15` | No | `'e'` extends horizon from 14 → 15 |
| `(11..14)` | `<= 15` | `15` | No | `'f'`, `'g'`, `'d'` all finish within 15 |
| `(15, 'e')` | `15` | `15` | **Yes** | Close `[9..15]` (`len = 7`), `lengths = [9, 7]`, `start = 16` |
| `(16, 'h')` | `19` | `19` | No | Horizon set to 19 |
| `(17, 'i')` | `22` | `22` | No | `'i'` extends horizon to 22 |
| `(18, 'j')` | `23` | `23` | No | `'j'` extends horizon to 23 |
| `(19..22)` | `<= 23` | `23` | No | All remaining letters end on or before 23 |
| `(23, 'j')` | `23` | `23` | **Yes** | Close `[16..23]` (`len = 8`), `lengths = [9, 7, 8]`, `start = 24` |

Final output: `[9, 7, 8]`.

---

## 7. Implementation Blueprint
1. **Initialize:**
   - Build a dictionary mapping each character in `s` to its last index in `s`.
   - Create an empty result list `lengths`, and set `start = 0` and `end = 0`.
2. **Main loop:**
   - Iterate through `s` with index `i` and character `char` from `0` to `len(s) - 1`.
3. **Update / Transition:**
   - Extend the current partition boundary to the maximum of `end` and `last[char]`.
   - If `i` equals `end`, all characters seen since `start` are complete:
     - Append the partition length `i - start + 1` to `lengths`.
     - Advance `start` to `i + 1` for the next partition.
4. **Finalize:**
   - After the loop finishes, return `lengths` (the last index `n - 1` is guaranteed to equal `end`, so the final partition is always flushed inside the loop).

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - Single character (`s = "a"`): `last['a'] = 0`, at `i = 0` we get `i == end`, returning `[1]`.
  - All distinct characters (`s = "abcd"`): Every character closes its own partition immediately, returning `[1, 1, 1, 1]`.
  - First and last characters match (`s = "eccbbbbdec"`): At `i = 0`, `end` jumps straight to `n - 1`, so only one partition `[len(s)]` is returned.
- **Implementation traps:**
  - **Off-by-one in length:** The inclusive slice `[start..i]` has length `i - start + 1`, not `i - start`.
  - **Resetting `start` wrongly:** Set `start = i + 1`, not `start = i`.
  - **Forgetting to reset `end`?** You actually do *not* need to reset `end` when closing a partition because at the next index `i + 1`, `last[s[i + 1]] >= i + 1 > old_end`, so `max(end, last[char])` naturally advances `end`.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `56. Merge Intervals` | `run 56` | Same underlying geometry: each character's `[first, last]` span is an interval, and partitions are merged intervals; `56` requires sorting arbitrary intervals first. |
| `45. Jump Game II` | `run 45` | Uses the exact same greedy horizon pattern (`farthest = max(...)`, trigger action when `i == current_end`), but counts jumps instead of collecting segment lengths. |
| `55. Jump Game` | `run 55` | Tracks a running farthest reachable boundary in one linear pass, checking reachability rather than cutting into parts. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why does closing a partition the instant `i == end` guarantee both validity (no shared letters) and optimality (maximum number of parts)?
2. Why is checking `i == last[s[i]]` insufficient for deciding when to make a cut? Give a minimal counterexample.
3. Why is the auxiliary space complexity `O(1)` rather than `O(n)` even though we build a hash map over `s`?

</details>
