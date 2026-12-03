# Solution: Edit Distance

## Baseline
- Define `dp[i][j]` as the minimum number of edits to convert `word1[:i]` into `word2[:j]`.
- When `word1[i - 1] == word2[j - 1]`, no edit is needed and `dp[i][j] = dp[i - 1][j - 1]`.
- Otherwise, take `1` plus the minimum of deletion (`dp[i - 1][j]`), insertion (`dp[i][j - 1]`), and replacement (`dp[i - 1][j - 1]`).
- Because each row depends only on the previous row and the current row's left neighbor, keep only two 1D rows of length `n + 1`.
- Return the last entry of the rolling row after processing all characters of `word1`.

## Complexity
**Time**: O(m · n)
- Let `m = len(word1)` and `n = len(word2)`.
- The nested loops evaluate all `m × n` character pairs, doing O(1) work per pair.

```python
for i, source in enumerate(word1, 1):      # O(m)
    current = [i]
    for j, target in enumerate(word2, 1):  # O(n)
        ...                                # O(1) transition
```

**Space**: O(n)
- Only the previous row and current row, each of length `n + 1`, are stored at any time.
- No recursion stack or full `(m + 1) × (n + 1)` matrix is allocated.

```python
previous = list(range(len(word2) + 1))  # O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        def dfs(i: int, j: int) -> int:
            # If one prefix is exhausted, insert/delete all remaining characters of the other
            if i == len(word1):
                return len(word2) - j
            if j == len(word2):
                return len(word1) - i
            # Matching characters cost 0 edits
            if word1[i] == word2[j]:
                return dfs(i + 1, j + 1)
            # Try delete, insert, and replace
            return 1 + min(
                dfs(i + 1, j),      # delete word1[i]
                dfs(i, j + 1),      # insert word2[j]
                dfs(i + 1, j + 1),  # replace word1[i] with word2[j]
            )

        return dfs(0, 0)

# Time:  O(3^(m + n)) — each mismatch branches into three recursive edit operations
# Space: O(m + n)     — recursion stack depth is at most m + n
```

</details>

<details>
<summary>Optimized: 2D Dynamic Programming</summary>

```python
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        # dp[i][j] = min edits to convert word1[:i] to word2[:j]
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Base cases: converting to or from an empty string
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    # Delete, insert, or replace
                    dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])

        return dp[m][n]

# Time:  O(m · n) — fills each cell of the (m + 1) × (n + 1) table once
# Space: O(m · n) — stores the full 2D DP table
```

</details>

<details>
<summary>Optimized: Space-Optimized 1D DP</summary>

```python
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Base row: converting empty word1 to prefixes of word2
        previous = list(range(len(word2) + 1))

        for i, source in enumerate(word1, 1):
            # First column: converting word1[:i] to empty word2 takes i deletions
            current = [i]
            for j, target in enumerate(word2, 1):
                if source == target:
                    current.append(previous[j - 1])
                else:
                    # Min of delete (previous[j]), insert (current[j - 1]), replace (previous[j - 1])
                    current.append(1 + min(previous[j], current[j - 1], previous[j - 1]))
            previous = current

        return previous[-1]

# Time:  O(m · n) — processes all m × n character pairs in O(1) each
# Space: O(n)     — keeps only the previous and current rows of length n + 1
```

</details>
