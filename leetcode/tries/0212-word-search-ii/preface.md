# Preface: 212. Word Search II

> **Topic:** `tries` · **Difficulty:** Hard · **Core Pattern:** Trie + Grid Backtracking with Pruning

---

## 1. Prerequisites & Core Concepts
### Trie (Prefix Tree) with Dynamic Pruning
- **What it is:** A prefix tree storing all target `words` so the board DFS can test whether the current cell path is a valid prefix of *any* remaining word in `O(1)` time per step.
- **How it works:** Instead of running a fresh grid search for each of `30,000` words, build one trie upfront and store the complete word at each terminal node. As soon as a word is found, clear its terminal marker (preventing duplicates). As DFS unwinds, if a trie node now has no remaining children or terminal word, delete it from its parent so future cells never re-enter an exhausted branch.
- **Key operations & costs:**
  - Build trie over `S` total characters: `O(S)` time and `O(S)` space.
  - Check next character / pop found word / prune empty leaf: `O(1)` expected time per operation.

### Grid Backtracking (In-Place DFS)
- **What it is:** Recursive 4-directional walk over a 2D character matrix that enforces "no cell reused within the same word" by temporarily overwriting `board[r][c]` with a sentinel (e.g., `"#"`), then restoring the original character on backtrack.
- **How it works:** Starting from each `(r, c)`, advance through the grid and the trie in lockstep. Whenever the current cell's character is not a child of the current trie node, terminate that branch immediately — pruning entire subtrees of grid paths at once.
- **Key operations & costs:**
  - From each of `m · n` cells, at most 4 first moves and 3 subsequent moves up to max word length `L`: `O(S + m · n · 4 · 3^(L - 1))` worst-case time (vastly faster with trie prefix + leaf pruning).
  - Space: `O(S + L)` for trie + recursion stack (in-place `"#"` avoids a separate `visited` matrix).
- **Python toolkit:** Uses Python built-ins only — no standard-library imports required.
  - Nested `dict` trie (`node = node.setdefault(ch, {})`) with sentinel key `""` storing the full `word` string makes terminal retrieval and deduplication one line: `completed = node.pop("", None)`.
  - Empty-dict truthiness (`if not node: del parent[ch]`) cleanly checks whether both the terminal key `""` and all child character edges have been removed.

---

## 2. Problem Reframing
- **In plain English:** Given a small `m × n` grid of lowercase letters and a large dictionary of distinct words, find every word that can be traced along orthogonally adjacent grid cells without visiting the same cell twice in one word.
- **Input → Output:** `board: list[list[str]]`, `words: list[str]` → `list[str]` containing every matched word exactly once (in any order), or `[]` if none can be formed.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| Search a grid for **up to `3 * 10^4` words** simultaneously | Running Word Search I per word multiplies cost by `W = 30,000`; invert the search to walk the board *once* guided by a Trie |
| Tiny board (`1 <= m, n <= 12`) and short words (`1 <= len(words[i]) <= 10`) | Grid DFS depth is capped at `L <= 10`, making backtracking feasible once dead prefixes are pruned |
| "Return each found word **once**" even if it appears on multiple board paths | Must clear/pop the terminal marker on first discovery rather than relying on a slow post-dedup or revisiting the same word repeatedly |
| "A cell cannot be used twice within the same word; different words may use the same cells" | Standard backtracking: mark visited before recursing, always restore on exit |

**What this rules out:**
- **Per-word DFS (Word Search I in a loop):** Repeats identical prefix traversals on the grid up to `30,000` times; guaranteed TLE on dense boards with shared prefixes (e.g., `"aaaa...b"`, `"aaaa...c"`, ...).
- **BFS / Shortest Path:** Paths cannot reuse cells, so the visited set depends on the exact path history, not just the current cell `(r, c)`.
- **Dynamic Programming on `(r, c, i)`:** Cannot memoize just `(r, c, word_index)` because reachability depends on *which* cells were already visited on the current path.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Reuse Word Search I (`exists(board, word)`) inside a loop over all `words`, or build a trie *without* pruning exhausted trie branches after finding words.
- **Counterexample / Bottleneck:**
  - *Per-word DFS bottleneck:* Take a `12 × 12` board filled with `'a'` and `words = ["aaaaaaaaab", "aaaaaaaaac", ..., "aaaaaaaaaz"]` (or `10^4` words sharing prefix `"aaaaaaaa"`). Per-word DFS re-explores thousands of `"aaaaaaaa"` paths from scratch for every single word.
  - *No-pruning Trie bottleneck:* On a `12 × 12` board full of `'a'` with `words = ["a", "aa", "aaa", ..., "aaaaaaaaaa"]`, once `"aaaaaaaaaa"` is found from cell `(0, 0)`, leaving empty trie nodes in place forces the DFS starting at the remaining 143 cells to keep walking depth-10 paths of `'a'`s only to find nothing new! Pruning empty leaves deletes the entire `"a"..."a"` chain as soon as all its words are collected, making the remaining 143 cells return in `O(1)`.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Flip the outer loop — instead of asking "for each word, is it on the board?", put all words in a single trie and ask "as I walk paths on the board, which words am I simultaneously spelling?" Then shrink the trie in real time as words are found.
- **State / Invariant:**
  - `dfs(r, c, parent)` explores paths extending from cell `(r, c)` where `parent` is the trie node matching the path *before* `(r, c)`.
  - Every cell currently on the active recursion path holds `"#"` on `board`; all other cells hold their original character.
  - A trie node remains in `parent` only if its subtree still contains at least one unfound word.
- **Transition / Progression:**
  1. Look up `ch = board[r][c]` in `parent`; if absent, stop immediately.
  2. Step into `node = parent[ch]`. If `""` is in `node`, pop and record the word — **do not return yet**, because a longer word may continue past this node (e.g., `"eat"` and `"eaten"`).
  3. Mark `board[r][c] = "#"`, recurse on valid unvisited orthogonal neighbors with `node`, and restore `board[r][c] = ch`.
  4. Bottom-up prune: after exploring all neighbors, if `node` is now empty (`not node`), delete `parent[ch]`.

---

## 6. Visual Dry Run
Tracing Example 1: `words = ["oath", "pea", "eat", "rain"]` on the `4 × 4` board.

```text
Board:                  Initial Trie roots: 'o' -> oath, 'p' -> pea, 'e' -> eat, 'r' -> rain
  0 1 2 3
0 o a a n
1 e t a e
2 i h k r
3 i f l v

Cell (0,0) = 'o' (in root!):
  (0,0)'o' [#] -> (0,1)'a' [#] -> (1,1)'t' [#] -> (2,1)'h' [#]
    Found node[""] = "oath"! Pop "" -> result = ["oath"].
    Backtrack from (2,1): node_h is empty -> del node_t['h']
    Backtrack from (1,1): node_t is empty -> del node_a['t']
    Backtrack from (0,1): node_a is empty -> del node_o['a']
    Backtrack from (0,0): node_o is empty -> del root['o']   <-- whole "oath" branch pruned!

Cell (1,0) = 'e' (in root!):
  (1,0)'e' [#] -> neighbors are 'o','t','i' (none is 'a') -> backtrack; root['e'] stays (not empty).

Cell (1,3) = 'e' (in root!):
  (1,3)'e' [#] -> (1,2)'a' [#] -> (1,1)'t' [#]
    Found node[""] = "eat"! Pop "" -> result = ["oath", "eat"].
    Unwind & prune: del node_a['t'], del node_e['a'], del root['e'].

Remaining cells: root only has {'p', 'r'}. Neither "pea" nor "rain" completes on the board.
Final Output: ["oath", "eat"] (any order allowed).
```

---

## 7. Implementation Blueprint
1. **Initialize:** Build a nested-dictionary trie `root = {}`. For each `word` in `words`, walk/create child dicts with `setdefault`, and store `node[""] = word` at the final node. Initialize `result = []` and record `rows, cols`.
2. **DFS entry & termination (`dfs(r, c, parent)`):** Read `ch = board[r][c]`. If `ch` is not in `parent`, return immediately. Otherwise step to `node = parent[ch]`.
3. **Record, branch, and backtrack:**
   - Pop `""` from `node` (`node.pop("", None)`). If a word was present, append it to `result` (keep recursing in case longer words extend this prefix).
   - Set `board[r][c] = "#"` to prevent reusing `(r, c)` on this path.
   - For each of the 4 orthogonal neighbors `(nr, nc)` within bounds whose cell is not `"#"`, call `dfs(nr, nc, node)`.
   - Restore `board[r][c] = ch`.
   - If `node` is now an empty dict, delete `parent[ch]` to prune the exhausted branch.
4. **Finalize:** Loop over every `(r, c)` in the board and call `dfs(r, c, root)` (optional micro-guard: stop early if `not root`). Return `result`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `1 × 1` board (e.g., `[["a"]]`, `words = ["a", "b"]`): must return `["a"]` without out-of-bounds neighbor access.
  - Overlapping/prefix words in `words` (e.g., `["oa", "oath"]`): must collect `"oa"` *and* continue DFS from `'a'` to also find `"oath"`.
  - Word appearing multiple times on the board (e.g., `"aa"` on `[["a","a"],["a","a"]]`): popping `""` ensures it is appended only once.
  - Word requiring cell reuse (Example 2: `"abcb"` on `2 × 2`): `"#"` marker prevents stepping back onto `'b'`.
- **Implementation traps:**
  - **Early `return` upon finding a word:** Returning immediately after `result.append(completed)` misses every longer word sharing that prefix (e.g., finds `"app"` and drops `"apple"`).
  - **Forgetting to restore `board[r][c] = ch`:** Permanently corrupts the grid with `"#"` for all future starting cells and sibling branches.
  - **Pruning a non-empty node or mutating a dict while iterating it:** Only delete `parent[ch]` *after* returning from all 4 neighbor calls and only `if not node` (never iterate over `parent` while deleting from `parent`).
  - **Checking `board[nr][nc] in node` vs. `board[nr][nc] != "#"`:** Both prevent revisiting `"#"` (since `"#"` is never a key in the trie), but checking `!= "#"` before recursing avoids unnecessary call frames.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `79. Word Search` | `run 79` | Single-word version of this exact grid backtracking problem — no trie or multi-word pruning needed |
| `208. Implement Trie (Prefix Tree)` | `run 208` | Provides the underlying prefix tree; Word Search II adds full-word terminal storage and bottom-up leaf deletion |
| `211. Design Add and Search Words Data Structure` | `run 211` | Also pairs a trie with DFS backtracking, branching over trie children on `.` instead of 2D board neighbors |
| `648. Replace Words` | Not in repo | Uses the same nested-dict trie representation, but walks linear words rather than a 2D graph |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why must DFS *not* return immediately after finding a terminal word in the trie, and how do we still guarantee each word is added to `result` at most once?
2. What does `if not node: del parent[ch]` accomplish on backtrack, and what kind of board/dictionary input causes TLE without it?
3. Why is the time complexity `O(S + m · n · 4 · 3^(L - 1))` with base `3` instead of `4` after the first step?

</details>
