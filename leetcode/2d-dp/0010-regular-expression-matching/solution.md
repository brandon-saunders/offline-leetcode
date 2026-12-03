# Solution: Regular Expression Matching

## Baseline
- Define `match(i, j)` as whether suffix `p[j:]` matches suffix `s[i:]`, and memoize each `(i, j)` pair to avoid recomputing overlapping subproblems.
- When `j == len(p)`, return `i == len(s)` since an exhausted pattern matches only an exhausted string.
- Check `first_match`: whether `i < len(s)` and `p[j]` equals either `s[i]` or `.`.
- If `p[j + 1] == "*"`, either skip the `x*` token (`match(i, j + 2)`) or, when `first_match` holds, consume one character while keeping `j` (`match(i + 1, j)`).
- Otherwise require `first_match` and advance both pointers (`match(i + 1, j + 1)`).

## Complexity
**Time**: O(m · n)
- Let `m = len(s)` and `n = len(p)`.
- There are at most `(m + 1) * (n + 1)` distinct `(i, j)` states, and each state is computed once in O(1) time.

```python
@cache
def match(i: int, j: int) -> bool:    # at most (m + 1) * (n + 1) states
    ...                               # O(1) work per state
```

**Space**: O(m · n)
- The memoization cache stores up to `(m + 1) * (n + 1)` boolean entries, and the recursion stack adds at most O(m + n).

```python
@cache  # stores up to (m + 1) * (n + 1) cached results
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        def match(i: int, j: int) -> bool:
            if j == len(p):
                return i == len(s)

            first_match = i < len(s) and (p[j] == "." or p[j] == s[i])

            # If followed by '*', either skip 'x*' or consume one matching char
            if j + 1 < len(p) and p[j + 1] == "*":
                return match(i, j + 2) or (first_match and match(i + 1, j))

            return first_match and match(i + 1, j + 1)

        return match(0, 0)

# Time:  O(2^(m + n)) — '*' can branch into two recursive calls repeatedly without caching
# Space: O(m + n)     — recursion call stack depth up to m + n
```

</details>

<details>
<summary>Optimized: Top-Down Memoization</summary>

```python
from functools import cache


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        @cache
        def match(i: int, j: int) -> bool:
            if j == len(p):
                return i == len(s)

            first_match = i < len(s) and (p[j] == "." or p[j] == s[i])

            # '*' matches zero occurrences (j + 2) or one+ occurrences (i + 1, stay at j)
            if j + 1 < len(p) and p[j + 1] == "*":
                return match(i, j + 2) or (first_match and match(i + 1, j))

            return first_match and match(i + 1, j + 1)

        return match(0, 0)

# Time:  O(m · n) — each (i, j) suffix pair is solved at most once in O(1)
# Space: O(m · n) — memoization cache holds up to (m + 1) * (n + 1) states (plus O(m + n) stack)
```

</details>

<details>
<summary>Optimized: Bottom-Up Dynamic Programming</summary>

```python
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        # dp[i][j] = whether s[:i] matches p[:j]
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        # Patterns like "a*", "a*b*" can match an empty string
        for j in range(2, n + 1):
            if p[j - 1] == "*":
                dp[0][j] = dp[0][j - 2]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if p[j - 1] == "*":
                    # Zero occurrences of preceding char
                    dp[i][j] = dp[i][j - 2]
                    # One or more occurrences if preceding char matches s[i - 1]
                    if p[j - 2] == "." or p[j - 2] == s[i - 1]:
                        dp[i][j] = dp[i][j] or dp[i - 1][j]
                elif p[j - 1] == "." or p[j - 1] == s[i - 1]:
                    dp[i][j] = dp[i - 1][j - 1]

        return dp[m][n]

# Time:  O(m · n) — fills an (m + 1) × (n + 1) DP table in O(1) per cell
# Space: O(m · n) — stores the 2D boolean DP table
```

</details>
