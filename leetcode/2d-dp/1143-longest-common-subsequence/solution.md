# Solution: Longest Common Subsequence

## Baseline
- Define `dp[i][j]` as the LCS length of the first `i` characters of `text1` and the first `j` characters of `text2`.
- When `text1[i - 1] == text2[j - 1]`, extend the diagonal subproblem with `1 + dp[i - 1][j - 1]`.
- When the characters differ, take the better of skipping either character: `max(dp[i - 1][j], dp[i][j - 1])`.
- Because each row only depends on the previous row and the current row's left neighbor, compress the 2D table into two 1D rows.
- Place the shorter string along the columns so the rolling rows use O(min(m, n)) space.

## Complexity
**Time**: O(m · n)
- Every pair of prefixes `(i, j)` for `1 ≤ i ≤ m` and `1 ≤ j ≤ n` is computed once.
- Each cell performs O(1) work (one character comparison and at most one `max`).

```python
for first in text1:                      # O(m) rows
    current = [0] * (len(text2) + 1)
    for j, second in enumerate(text2, 1):  # O(n) columns
        current[j] = previous[j - 1] + 1 if first == second else max(previous[j], current[j - 1])
```

**Space**: O(min(m, n))
- Swapping ensures `text2` is the shorter string of length `min(m, n)`.
- Only two 1D arrays (`previous` and `current`) of length `min(m, n) + 1` are kept in memory.

```python
if len(text1) < len(text2):
    text1, text2 = text2, text1
previous = [0] * (len(text2) + 1)  # O(min(m, n)) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        def dfs(i: int, j: int) -> int:
            # Base case: reached the end of either string
            if i == len(text1) or j == len(text2):
                return 0
            # Matching characters must be part of the optimal extension
            if text1[i] == text2[j]:
                return 1 + dfs(i + 1, j + 1)
            # Otherwise, skip one character from either string
            return max(dfs(i + 1, j), dfs(i, j + 1))

        return dfs(0, 0)

# Time:  O(2^(m + n)) — each mismatch branches into two recursive calls
# Space: O(m + n)     — maximum recursion stack depth
```

</details>

<details>
<summary>Optimized: 2D Dynamic Programming</summary>

```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        # dp[i][j] = LCS length of text1[:i] and text2[:j]
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[m][n]

# Time:  O(m · n) — fills an (m + 1) × (n + 1) table with O(1) work per cell
# Space: O(m · n) — stores the full 2D DP table
```

</details>

<details>
<summary>Optimized: Space-Optimized DP</summary>

```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Keep the shorter string on the columns to minimize row size
        if len(text1) < len(text2):
            text1, text2 = text2, text1

        previous = [0] * (len(text2) + 1)

        for first in text1:
            current = [0] * (len(text2) + 1)
            for j, second in enumerate(text2, 1):
                if first == second:
                    current[j] = previous[j - 1] + 1
                else:
                    current[j] = max(previous[j], current[j - 1])
            previous = current

        return previous[-1]

# Time:  O(m · n)      — visits every character pair once
# Space: O(min(m, n))  — stores only the previous and current DP rows
```

</details>
