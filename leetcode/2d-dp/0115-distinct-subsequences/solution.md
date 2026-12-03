# Solution: Distinct Subsequences

## Baseline
- Return `0` immediately if `len(t) > len(s)` since a shorter string cannot contain a longer subsequence.
- Define `dp[i][j]` as the number of distinct subsequences of `s[:i]` that equal `t[:j]`, with `dp[i][0] = 1` for the empty target.
- Every character `s[i - 1]` can always be skipped (`dp[i - 1][j]`), and if it matches `t[j - 1]`, it can also extend `dp[i - 1][j - 1]`.
- Compress the table to a 1D array `counts` of length `len(t) + 1` and iterate `length` from `len(t)` down to `1` so each source character is used at most once.
- Return `counts[-1]` after scanning all characters of `s`.

## Complexity
**Time**: O(m · n)
- Let `m = len(s)` and `n = len(t)`.
- For each of the `m` characters in `s`, the inner loop inspects all `n` target positions in O(1) each.

```python
for char in s:                         # O(m)
    for length in range(len(t), 0, -1):  # O(n)
        if char == t[length - 1]:
            counts[length] += counts[length - 1]
```

**Space**: O(n)
- Only a single 1D array `counts` of length `n + 1` is stored in memory.
- Scanning target lengths in reverse updates `counts` in place without a second row or recursion stack.

```python
counts = [0] * (len(t) + 1)  # O(n) auxiliary space
counts[0] = 1
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        def dfs(i: int, j: int) -> int:
            # Matched all characters of t
            if j == len(t):
                return 1
            # Exhausted s before finishing t
            if i == len(s):
                return 0
            # Option 1: skip s[i]
            total = dfs(i + 1, j)
            # Option 2: match s[i] with t[j] when equal
            if s[i] == t[j]:
                total += dfs(i + 1, j + 1)
            return total

        return dfs(0, 0)

# Time:  O(2^m) — each character in s can be either skipped or matched
# Space: O(m)   — recursion stack depth is at most len(s) = m
```

</details>

<details>
<summary>Optimized: 2D Dynamic Programming</summary>

```python
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        if n > m:
            return 0

        # dp[i][j] = number of subsequences of s[:i] equal to t[:j]
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        # Empty target t[:0] has 1 subsequence from any prefix of s
        for i in range(m + 1):
            dp[i][0] = 1

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                # Always include the ways that skip s[i - 1]
                dp[i][j] = dp[i - 1][j]
                # Add ways that match s[i - 1] with t[j - 1]
                if s[i - 1] == t[j - 1]:
                    dp[i][j] += dp[i - 1][j - 1]

        return dp[m][n]

# Time:  O(m · n) — fills every cell in the (m + 1) × (n + 1) table once
# Space: O(m · n) — stores the full 2D DP table
```

</details>

<details>
<summary>Optimized: Space-Optimized 1D DP</summary>

```python
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        if len(t) > len(s):
            return 0

        # counts[j] = number of subsequences of processed s prefix equal to t[:j]
        counts = [0] * (len(t) + 1)
        counts[0] = 1

        for char in s:
            # Iterate backward so counts[length - 1] still reflects the previous s prefix
            for length in range(len(t), 0, -1):
                if char == t[length - 1]:
                    counts[length] += counts[length - 1]

        return counts[-1]

# Time:  O(m · n) — processes m source characters across n target positions
# Space: O(n)     — maintains a single 1D count array of length n + 1
```

</details>
