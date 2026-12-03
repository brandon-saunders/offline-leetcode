# 212. Word Search II

Hard

Given a rectangular character `board` and a list of distinct `words`, return every listed word that can be formed on the board. Return each found word once; the result may be in any order.

A word follows a sequence of cells connected horizontally or vertically. A cell cannot be used twice within the same word. Different words may use the same cells.

### Example 1

**Input:** `board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]`, `words = ["oath","pea","eat","rain"]`

| Row / column | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| 0 | o | a | a | n |
| 1 | e | t | a | e |
| 2 | i | h | k | r |
| 3 | i | f | l | v |

**Output:** `["eat","oath"]`

**Explanation:** Using zero-based coordinates, `eat` follows `(1,3) → (1,2) → (1,1)` and `oath` follows `(0,0) → (0,1) → (1,1) → (2,1)`.

### Example 2

**Input:** `board = [["a","b"],["c","d"]]`, `words = ["abcb"]`

| Row / column | 0 | 1 |
| --- | --- | --- |
| 0 | a | b |
| 1 | c | d |

**Output:** `[]`

**Explanation:** There is no legal path for the word; a previously visited cell cannot be reused.

### Constraints

- `m == len(board)` and `n == len(board[i])`.
- `1 <= m, n <= 12`.
- Board cells contain lowercase English letters.
- `1 <= len(words) <= 3 * 10^4`.
- `1 <= len(words[i]) <= 10`.
- Words contain lowercase English letters and are all distinct.

Source: [LeetCode](https://leetcode.com/problems/word-search-ii/) · [public statement mirror](https://leetcode.doocs.org/en/lc/212/).
