# Solution: Unique Paths

## Baseline
- Every interior cell can be entered only from the cell directly above or the cell directly to its left, so its path count is the sum of those two counts.
- Every cell on the first row and first column has exactly one unique path.
- Maintain a single 1D array `ways` of length `n` initialized to `1` to represent the first row.
- For each subsequent row, scan columns `1` to `n - 1` left to right and update `ways[col] += ways[col - 1]`.
- Return `ways[-1]` after processing all `m` rows.

## Complexity
**Time**: O(m · n)
- The outer loop runs `m - 1` times and the inner loop runs `n - 1` times.
- Each cell update performs a single O(1) addition, giving O(m · n) total time.

```python
for _ in range(1, m):            # O(m) rows
    for col in range(1, n):      # O(n) columns
        ways[col] += ways[col - 1]  # O(1) update
```

**Space**: O(n)
- Only a single 1D list of `n` integers is kept in memory and updated in place across rows.
- No recursion stack or full `m × n` table is allocated.

```python
ways = [1] * n  # O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        def dfs(row: int, col: int) -> int:
            # Out of bounds yields no valid path
            if row >= m or col >= n:
                return 0
            # Reached the bottom-right destination
            if row == m - 1 and col == n - 1:
                return 1
            # Sum paths going down and going right
            return dfs(row + 1, col) + dfs(row, col + 1)

        return dfs(0, 0)

# Time:  O(2^(m + n)) — each step branches into two recursive calls along paths of length m + n - 2
# Space: O(m + n)     — recursion stack depth equals the path length
```

</details>

<details>
<summary>Optimized: 2D Dynamic Programming</summary>

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # dp[r][c] = number of unique paths to cell (r, c); border cells have 1 path
        dp = [[1] * n for _ in range(m)]

        for row in range(1, m):
            for col in range(1, n):
                # Paths to (row, col) come from above or from the left
                dp[row][col] = dp[row - 1][col] + dp[row][col - 1]

        return dp[-1][-1]

# Time:  O(m · n) — computes each cell in the m × n table once in O(1)
# Space: O(m · n) — stores the full m × n DP table
```

</details>

<details>
<summary>Optimized: Space-Optimized 1D DP</summary>

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # First row has 1 path to every column
        ways = [1] * n

        for _ in range(1, m):
            for col in range(1, n):
                # ways[col] holds the count from above; ways[col - 1] holds the updated count from the left
                ways[col] += ways[col - 1]

        return ways[-1]

# Time:  O(m · n) — visits each of the (m - 1) × (n - 1) interior cells once
# Space: O(n)     — maintains only a single row of length n
```

</details>

## Bonus
### Combinatorics
- Every valid path from `(0, 0)` to `(m - 1, n - 1)` consists of exactly `m - 1` down moves and `n - 1` right moves, for `m + n - 2` moves in total.
- Counting unique paths reduces to choosing which `m - 1` (or `n - 1`) positions in the move sequence go down, which equals the binomial coefficient `C(m + n - 2, min(m, n) - 1)`.
- Computing `math.comb(m + n - 2, min(m, n) - 1)` directly avoids iterating over the grid or storing DP state.

**Time**: O(min(m, n)) — computes the binomial coefficient in min(m, n) - 1 multiplications and divisions
**Space**: O(1) — uses only constant auxiliary space

<details>
<summary>Combinatorics</summary>

```python
import math


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Any path makes (m - 1) down moves and (n - 1) right moves; choose which steps go down
        return math.comb(m + n - 2, min(m, n) - 1)

# Time:  O(min(m, n)) — computes the binomial coefficient in min(m, n) - 1 multiplications/divisions
# Space: O(1)         — uses only constant auxiliary space
```

</details>
