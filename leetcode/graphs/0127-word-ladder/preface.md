# Preface: 127. Word Ladder

> **Topic:** `graphs` · **Difficulty:** Hard · **Core Pattern:** Unweighted Shortest Path (BFS on Implicit Graph)

---

## 1. Prerequisites & Core Concepts

### Breadth-First Search (BFS) on an Implicit Graph
- **What it is:** A level-by-level graph traversal where edges are not pre-stored in an adjacency list, but generated on demand from the current state.
- **How it works:** Starting from `beginWord` at distance `1`, BFS explores every word reachable in `d` single-letter edits before exploring any word at distance `d + 1`. Because every edit has unit cost (`1`), the first time BFS reaches `endWord` is guaranteed to be along a shortest transformation sequence.
- **Key operations & costs:**
  - Enqueue / dequeue a frontier state (`deque`): $O(1)$
  - Membership check & mark visited (`set.remove`): $O(L)$ average (hashing a string of length `L`)
  - Generate all 1-letter neighbors of a word of length `L`: $25 \cdot L$ candidates, $O(L^2)$ total string construction + lookup
- **Python toolkit:**
```python
from collections import deque
```
  - `deque([(beginWord, 1)])` provides $O(1)$ `popleft()` and `append()`, avoiding the $O(N)$ shift cost of `list.pop(0)`.
  - Built-in `set(wordList)` turns the dictionary into an $O(1)$-expected-lookup unvisited pool; calling `remaining.remove(candidate)` upon discovery doubles as a visited marker so no word is enqueued twice.
  - Iterating over `"abcdefghijklmnopqrstuvwxyz"` with string slicing `word[:i] + letter + word[i + 1:]` constructs each single-character neighbor cleanly without mutating immutable Python `str` objects.

---

## 2. Problem Reframing
- **In plain English:** Treat every valid word as a node in an unweighted undirected graph, with an edge between two words whenever they differ in exactly one character position. Find the shortest path length (counted in **words**, not edges) from `beginWord` to `endWord`.
- **Input → Output:** Given `beginWord`, `endWord`, and a list of distinct dictionary words `wordList` (all of equal length `L`), return the minimum number of words in a valid transformation from `beginWord` to `endWord` (inclusive), or `0` if `endWord` is unreachable or absent from `wordList`.

---

## 3. Problem Signals & Pattern Recognition
| Signal in the Problem | What It Tells You |
| --- | --- |
| "minimum number of words in a transformation" where every step changes 1 letter | Unweighted shortest-path problem — every edge has equal cost `1`, which is BFS's exact specialty |
| `1 <= len(wordList) <= 5000` (`N`) vs `1 <= len(beginWord) <= 10` (`L`) | `L` is tiny (`<= 10`) while `N` is large (`<= 5000`). Generating $25 \cdot L \le 250$ candidate strings per word beats comparing against $N = 5000$ dictionary words ($O(N \cdot L^2)$ vs $O(N^2 \cdot L)$) |
| "`beginWord` itself need not be listed", every subsequent word must be in `wordList` | `wordList` defines the legal vertices; `endWord` not in `wordList` means immediate `0` |

**What this rules out:**
- **DFS / Backtracking:** DFS explores deep paths first and does not guarantee shortest paths without exhausting all paths (exponential time).
- **Dijkstra's Algorithm:** All transitions cost `1`; a priority queue adds an unnecessary $\log N$ factor when a plain FIFO `deque` already pops states in non-decreasing distance order.

---

## 4. The Trap: Why the Obvious Approach Fails
- **First instinct:** Pre-build an explicit adjacency list (or scan all remaining words at each BFS pop) by comparing every pair of words to see if they differ by 1 letter.
- **Counterexample / Bottleneck:** When `N = 5000` and `L = 10`, checking all pairs performs $\binom{5000}{2} \approx 1.25 \times 10^7$ string comparisons of length 10 ($\sim 1.25 \times 10^8$ character checks) — $O(N^2 \cdot L)$ time, which easily times out or becomes needlessly slow. By contrast, substituting `25` letters across `L = 10` positions generates at most `250` candidates per popped word, capping work at $O(N \cdot L^2)$ ($\sim 1.25 \times 10^6$ operations).
- **Second subtle trap (marking visited on pop instead of discovery):** If you wait to remove a word from `remaining` until it is *popped* from the queue, multiple words on the same BFS level can enqueue the same next-level word repeatedly, blowing up queue size and re-expanding identical words.

---

## 5. Core Intuition & Invariant
- **The "Aha!" insight:** Because `L <= 10` and the alphabet has only `26` letters, a word's neighborhood is tiny and enumerable on the fly. Checking `candidate in remaining` via a hash set discovers edges in $O(L)$ without ever comparing two unrelated dictionary words.
- **State / Invariant:**
  - `remaining`: the exact set of dictionary words not yet discovered by BFS. Once a word is discovered at shortest distance `d`, no later path can reach it faster, so deleting it immediately from `remaining` is both safe and optimal.
  - `queue`: holds `(word, length)` pairs in non-decreasing order of `length`, where `length` is the number of words along a shortest valid path from `beginWord` to `word`.
- **Transition / Progression:** Pop the oldest `(word, length)` from `queue`. For every position `i` and every letter `ch != word[i]`, form `candidate`. If `candidate` is in `remaining`, either it equals `endWord` (return `length + 1` immediately) or we remove it from `remaining` and enqueue `(candidate, length + 1)`.
  - *(Optional speedup in `solution.md`)*: **Bidirectional BFS** expands from both `{beginWord}` and `{endWord}` simultaneously, always expanding the smaller frontier set, stopping when the two frontiers intersect.

---

## 6. Visual Dry Run
Example 1: `beginWord = "hit"`, `endWord = "cog"`, `wordList = ["hot","dot","dog","lot","log","cog"]`

```text
Init: remaining = {hot, dot, dog, lot, log, cog}   queue = [(hit, 1)]

Step 1: pop ("hit", 1)
  try *it, h*t, hi*  --> hits "hot" in remaining
  remove "hot", enqueue ("hot", 2)
  remaining = {dot, dog, lot, log, cog}            queue = [(hot, 2)]

Step 2: pop ("hot", 2)
  try *ot, h*t, ho*  --> hits "dot" and "lot" in remaining
  remove "dot", "lot"; enqueue ("dot", 3), ("lot", 3)
  remaining = {dog, log, cog}                      queue = [(dot, 3), (lot, 3)]

Step 3: pop ("dot", 3)
  *ot tries "lot" -> NOT in remaining (already claimed! no duplicate)
  do* hits "dog"  -> remove "dog", enqueue ("dog", 4)
  remaining = {log, cog}                           queue = [(lot, 3), (dog, 4)]

Step 4: pop ("lot", 3)
  lo* hits "log"  -> remove "log", enqueue ("log", 4)
  remaining = {cog}                                queue = [(dog, 4), (log, 4)]

Step 5: pop ("dog", 4)
  *og hits "cog"  -> candidate == endWord!
  return 4 + 1 = 5   (path: hit -> hot -> dot -> dog -> cog)
```

---

## 7. Implementation Blueprint
1. **Initialize:** Convert `wordList` to a hash set `remaining`. If `endWord` is not in `remaining`, return `0` immediately. Discard `beginWord` from `remaining` (in case it appears in `wordList`) and initialize a FIFO `deque` containing `(beginWord, 1)`.
2. **Main loop:** While the queue is non-empty, pop `(word, length)` from the left.
3. **Update / Transition:** Iterate over each index `i` and character `old_char` of `word`, and for every lowercase letter `letter != old_char`:
   - Build `candidate` by replacing index `i` with `letter`.
   - If `candidate` is not in `remaining`, skip it.
   - If `candidate == endWord`, return `length + 1` right away.
   - Otherwise, remove `candidate` from `remaining` immediately and append `(candidate, length + 1)` to the queue.
4. **Finalize:** If the queue empties without finding `endWord`, no valid transformation exists — return `0`.

---

## 8. Edge Cases & Common Pitfalls
- **Boundary inputs:**
  - `endWord` absent from `wordList` (Example 2) → must return `0` even if `endWord` differs from `beginWord` by 1 letter.
  - `beginWord` *is* present in `wordList` → call `remaining.discard(beginWord)` (not `remove`, which raises `KeyError` when absent) so BFS never steps back onto `beginWord`.
  - Single-character words (`L = 1`, e.g., `"a" -> "c"` with `["c"]`) → `beginWord` transforms in 1 step, returning `2`.
- **Implementation traps:**
  - **Counting edges instead of words:** Starting distance at `0` returns `4` instead of `5` on Example 1. The prompt asks for the number of **words**, so seed `(beginWord, 1)`.
  - **Late visited marking:** Removing from `remaining` on pop instead of on discovery causes redundant queue entries and TLE on dense word graphs.
  - **Forgetting `if letter == old_char: continue`:** Not wrong if `word` is already removed from `remaining`, but skipping it avoids wasted string allocations.

---

## 9. Related Problems in This Repo
| Problem | Repo Shortcut | How It Connects / Differs |
| --- | --- | --- |
| `1091. Shortest Path in Binary Matrix` | Not in repo | Same unweighted BFS counting **vertices** (starting at length `1`), but on an explicit 8-directional grid instead of an implicit string graph. |
| `815. Bus Routes` | Not in repo | Shortest-path BFS where enumerating all pairwise node edges is too costly; shifts the implicit graph abstraction to routes/stops. |
| `994. Rotting Oranges` | `run 994` | Same level-by-level BFS shortest-distance invariant, differing in starting from multiple simultaneous sources rather than one `beginWord`. |

---

## 10. Recall Check (For Future Review)
<details>
<summary>Test yourself before re-reading</summary>

1. Why is generating `25 * L` character substitutions faster than checking all `N` words in `wordList` for a 1-letter difference, and what constraint makes that true?
2. Why must you remove a discovered word from `remaining` immediately when enqueuing it rather than when popping it from the queue?
3. What is the initial `length` paired with `beginWord`, and why should you use `remaining.discard(beginWord)` instead of `remaining.remove(beginWord)`?

</details>
