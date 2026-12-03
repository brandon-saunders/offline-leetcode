# 79. Word Search

Medium

Return whether `word` can be spelled by a path through the rectangular character grid `board`. Consecutive cells must share an edge (up, down, left, or right). A path cannot use the same cell twice. Letter case matters.

### Examples 1–3

All three examples use `board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]`:

| Row / column (zero-based) | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| 0 | A | B | C | E |
| 1 | S | F | C | S |
| 2 | A | D | E | E |

1. **Input:** the board above, `word = "ABCCED"`  
   **Output:** `true`  
   **Explanation:** a path is `(0,0) → (0,1) → (0,2) → (1,2) → (2,2) → (2,1)`.
2. **Input:** the board above, `word = "SEE"`  
   **Output:** `true`  
   **Explanation:** a path is `(1,3) → (2,3) → (2,2)`.
3. **Input:** the board above, `word = "ABCB"`  
   **Output:** `false`  
   **Explanation:** the apparent `A → B → C → B` path would reuse the B cell.

### Constraints

- `m == len(board)` and `n == len(board[i])` for every row.
- `1 <= m, n <= 6`.
- `1 <= len(word) <= 15`.
- The grid and word contain only uppercase and lowercase English letters.

**Follow-up:** How could you prune the search to handle a larger board faster?

Source: [LeetCode](https://leetcode.com/problems/word-search/) · [public statement mirror](https://leetcode.doocs.org/en/lc/79/).
