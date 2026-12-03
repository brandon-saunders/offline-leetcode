# Solution: Word Search

## Baseline
- Immediately reject if `len(word) > m * n` or if `board` lacks enough occurrences of any character in `word`.
- Try every cell `(r, c)` as a starting point for a depth-first backtracking search matching `word[index:]`.
- At each step, return `False` if out of bounds or `board[r][c] != word[index]`, and return `True` upon matching the final character.
- Mark the current cell in place with a sentinel (e.g., `"#"`) before exploring its four orthogonal neighbors, then restore its original character on backtrack.

## Complexity
**Time**: O(m · n · 3ᴸ)
- Up to `m · n` starting cells are tried, where `m` and `n` are the board dimensions and `L = len(word)`.
- From each matched cell, the first step branches at most 4 ways and every subsequent step branches at most 3 ways (cannot revisit the previous cell), giving O(3ᴸ) per start.
- Frequency pre-checking takes O(m · n + L), which is dominated by the search.

```python
for r in range(rows):                         # O(m * n) starting cells
    for c in range(cols):
        if dfs(r, c, 0):                      # O(3^L) branching per start
            return True
```

**Space**: O(L)
- Marking visited cells in place avoids a separate visited set, leaving only O(L) recursion stack space for a word of length `L`.
- The character frequency counters hold at most 52 English letters, which is O(1) space.

```python
saved = board[r][c]
board[r][c] = "#"                             # in-place visited mark, O(1) extra space
# ... recurse up to depth L ...               # O(L) call stack
board[r][c] = saved
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int, index: int, visited: set[tuple[int, int]]) -> bool:
            if not (0 <= r < rows and 0 <= c < cols):
                return False
            if (r, c) in visited or board[r][c] != word[index]:
                return False
            if index == len(word) - 1:
                return True

            # Copy visited set for each branch instead of backtracking in place
            next_visited = visited | {(r, c)}
            return any(
                dfs(r + dr, c + dc, index + 1, next_visited)
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
            )

        return any(dfs(r, c, 0, set()) for r in range(rows) for c in range(cols))

# Time:  O(m · n · L · 3ᴸ) — copies the visited set of size up to L at each DFS step
# Space: O(L²)             — up to L recursion frames each holding a visited set of size up to L
```

</details>

<details>
<summary>Optimized: Backtracking with Pruning</summary>

```python
from collections import Counter


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        if len(word) > rows * cols:
            return False

        # Prune immediately if the board does not contain enough of any required character
        available = Counter(ch for row in board for ch in row)
        if any(count > available[ch] for ch, count in Counter(word).items()):
            return False

        def dfs(r: int, c: int, index: int) -> bool:
            if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[index]:
                return False
            if index == len(word) - 1:
                return True

            # Mark cell as visited in place and restore after exploring neighbors
            saved = board[r][c]
            board[r][c] = "#"
            found = (
                dfs(r + 1, c, index + 1)
                or dfs(r - 1, c, index + 1)
                or dfs(r, c + 1, index + 1)
                or dfs(r, c - 1, index + 1)
            )
            board[r][c] = saved
            return found

        return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))

# Time:  O(m · n · 3ᴸ) — O(m · n) starts, each branching at most 3 ways per step up to depth L
# Space: O(L)          — recursion stack of depth at most L (plus O(1) alphabet counters)
```

</details>
