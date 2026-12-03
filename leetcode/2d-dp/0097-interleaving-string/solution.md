# Solution: Interleaving String

## Baseline
- Immediately return `False` if `len(s1) + len(s2) != len(s3)`.
- Define `dp[i][j]` as whether `s1[:i]` and `s2[:j]` can interleave to form `s3[:i + j]`.
- Transition `dp[i][j]` to `True` if `s3[i + j - 1]` matches `s1[i - 1]` with `dp[i - 1][j]` true, or matches `s2[j - 1]` with `dp[i][j - 1]` true.
- Compress the table to a single 1D boolean array `dp` of length `len(s2) + 1`, updating left to right for each character of `s1`.
- Return `dp[-1]` after processing all prefixes.

## Complexity
**Time**: O(m · n)
- Let `m = len(s1)` and `n = len(s2)`.
- After the O(1) length check, the nested loops evaluate all `(m + 1) × (n + 1)` prefix pairs in O(1) each.

```python
for i in range(1, len(s1) + 1):        # O(m)
    dp[0] = dp[0] and s1[i - 1] == s3[i - 1]
    for j in range(1, len(s2) + 1):    # O(n)
        char = s3[i + j - 1]
        dp[j] = (dp[j] and s1[i - 1] == char) or (dp[j - 1] and s2[j - 1] == char)
```

**Space**: O(n)
- Only a single 1D boolean array `dp` of length `n + 1` is maintained in memory.
- No recursion stack or full 2D table is allocated.

```python
dp = [False] * (len(s2) + 1)  # O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        def dfs(i: int, j: int) -> bool:
            # All characters from s1, s2, and s3 have been matched
            if i == len(s1) and j == len(s2):
                return True
            k = i + j
            # Try taking the next character from s1
            if i < len(s1) and s1[i] == s3[k] and dfs(i + 1, j):
                return True
            # Try taking the next character from s2
            if j < len(s2) and s2[j] == s3[k] and dfs(i, j + 1):
                return True
            return False

        return dfs(0, 0)

# Time:  O(2^(m + n)) — branches up to two ways at each character of s3 when both sources match
# Space: O(m + n)     — recursion stack depth equals len(s3) = m + n
```

</details>

<details>
<summary>Optimized: 2D Dynamic Programming</summary>

```python
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        if m + n != len(s3):
            return False

        # dp[i][j] = True if s1[:i] and s2[:j] can form s3[:i + j]
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        # Fill first row (using only s2) and first column (using only s1)
        for j in range(1, n + 1):
            dp[0][j] = dp[0][j - 1] and s2[j - 1] == s3[j - 1]
        for i in range(1, m + 1):
            dp[i][0] = dp[i - 1][0] and s1[i - 1] == s3[i - 1]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                char = s3[i + j - 1]
                dp[i][j] = (
                    (dp[i - 1][j] and s1[i - 1] == char)
                    or (dp[i][j - 1] and s2[j - 1] == char)
                )

        return dp[m][n]

# Time:  O(m · n) — fills every cell of the (m + 1) × (n + 1) table once
# Space: O(m · n) — stores the full 2D boolean DP table
```

</details>

<details>
<summary>Optimized: Space-Optimized 1D DP</summary>

```python
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False

        # Initialize row 0 using only prefixes of s2
        dp = [False] * (len(s2) + 1)
        dp[0] = True
        for j in range(1, len(s2) + 1):
            dp[j] = dp[j - 1] and s2[j - 1] == s3[j - 1]

        for i in range(1, len(s1) + 1):
            # Update column 0 using only prefixes of s1
            dp[0] = dp[0] and s1[i - 1] == s3[i - 1]
            for j in range(1, len(s2) + 1):
                char = s3[i + j - 1]
                # Old dp[j] is from above (s1); updated dp[j - 1] is from the left (s2)
                dp[j] = (dp[j] and s1[i - 1] == char) or (dp[j - 1] and s2[j - 1] == char)

        return dp[-1]

# Time:  O(m · n) — visits all (m + 1) × (n + 1) states in O(1) each
# Space: O(n)     — maintains a single 1D boolean array of length len(s2) + 1
```

</details>
