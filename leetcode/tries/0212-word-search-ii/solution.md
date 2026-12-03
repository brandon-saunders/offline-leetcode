# Solution: Word Search II

## Baseline
- Insert all target `words` into a trie, storing the complete word at its terminal node so all words share prefix searches.
- Run backtracking DFS from every board cell, advancing through the board and trie in lockstep and abandoning any path not in the trie.
- When reaching a terminal trie node, append the word to the result and remove the terminal marker so the same word is never reported twice.
- Mark visited cells in-place with `#` during exploration, recurse on the four orthogonal neighbors, and restore the cell on backtrack.
- Prune any trie node that becomes empty after its subtree is exhausted so future DFS calls skip already-found branches.

## Complexity
**Time**: O(S + m · n · 4 · 3^(L - 1))
- Building the trie visits each character of every word once, taking O(S) time for `S` total characters.
- From each of the `m · n` board cells, DFS explores at most 4 initial directions and at most 3 choices at each subsequent step up to max word length `L`.
- Trie prefix checks and exhausted-subtree pruning dramatically reduce actual explored paths in practice.

```python
for r in range(rows):                         # m · n starting cells
    for c in range(cols):
        dfs(r, c, root)                       # Up to 4 · 3^(L - 1) paths per cell
```

**Space**: O(S + L)
- The trie stores at most O(S) nodes across all characters in `words`.
- Backtracking marks cells in-place on `board`, so recursion uses only O(L) stack space (excluding the output list).

```python
board[r][c] = "#"                             # In-place visited marker (O(1))
# ... recurse up to depth L ...
board[r][c] = ch                              # Restore on backtrack
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        rows, cols = len(board), len(board[0])

        def exists(word: str) -> bool:
            def dfs(r: int, c: int, i: int) -> bool:
                if i == len(word):
                    return True
                if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
                    return False

                ch = board[r][c]
                board[r][c] = "#"
                found = (
                    dfs(r + 1, c, i + 1)
                    or dfs(r - 1, c, i + 1)
                    or dfs(r, c + 1, i + 1)
                    or dfs(r, c - 1, i + 1)
                )
                board[r][c] = ch
                return found

            # Try starting the word from every board cell
            return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))

        return [word for word in words if exists(word)]

# Time:  O(W · m · n · 4 · 3^(L - 1)) — runs full backtracking separately for each of W words
# Space: O(L) — recursion stack depth up to max word length L (excluding output)
```

</details>

<details>
<summary>Optimized: Trie + Backtracking with Pruning</summary>

```python
class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        # Build a trie storing the complete word under key "" at each terminal node
        root = {}
        for word in words:
            node = root
            for ch in word:
                node = node.setdefault(ch, {})
            node[""] = word

        rows, cols = len(board), len(board[0])
        result = []

        def dfs(r: int, c: int, parent: dict) -> None:
            ch = board[r][c]
            if ch not in parent:
                return

            node = parent[ch]
            # Pop terminal word so it is recorded at most once
            completed = node.pop("", None)
            if completed is not None:
                result.append(completed)

            # Mark cell as visited for the current path
            board[r][c] = "#"
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                    dfs(nr, nc, node)
            board[r][c] = ch

            # Prune exhausted trie branches to speed up future searches
            if not node:
                del parent[ch]

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result

# Time:  O(S + m · n · 4 · 3^(L - 1)) — O(S) trie build plus shared pruned DFS over the board
# Space: O(S + L) — O(S) trie nodes plus O(L) recursion stack (excluding output)
```

</details>
