# Solution: Valid Parenthesis String

## Baseline
- Track the range `[low, high]` of possible unmatched `(` counts after each prefix of `s`.
- On `(`, increment both `low` and `high`; on `)`, decrement both; on `*`, decrement `low` and increment `high`.
- If `high < 0`, too many `)` have appeared even under the most generous interpretation, so return `False` immediately.
- Clamp `low = max(0, low)` after each step since a valid prefix cannot have a negative unmatched count.
- Return `low == 0` at the end to confirm a balanced interpretation exists.

## Complexity
**Time**: O(n)
- The algorithm scans `s` once from left to right, doing O(1) work per character.

```python
for char in s:           # O(n) iterations
    if char == "(":      # O(1) bound updates
        low += 1
        high += 1
```

**Space**: O(1)
- Only two integer bounds (`low` and `high`) are stored throughout the scan.

```python
low = high = 0  # O(1) auxiliary state
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def checkValidString(self, s: str) -> bool:
        n = len(s)

        def dfs(i: int, open_count: int) -> bool:
            if open_count < 0:
                return False
            if i == n:
                return open_count == 0
            if s[i] == "(":
                return dfs(i + 1, open_count + 1)
            if s[i] == ")":
                return dfs(i + 1, open_count - 1)
            # '*' can act as '(', ')', or empty string
            return (
                dfs(i + 1, open_count + 1)
                or dfs(i + 1, open_count - 1)
                or dfs(i + 1, open_count)
            )

        return dfs(0, 0)

# Time:  O(3ⁿ) — each '*' branches into up to 3 recursive calls
# Space: O(n)  — recursion stack depth up to n
```

</details>

<details>
<summary>Optimized: Top-Down DP (Memoization)</summary>

```python
from functools import lru_cache


class Solution:
    def checkValidString(self, s: str) -> bool:
        n = len(s)

        @lru_cache(maxsize=None)
        def dfs(i: int, open_count: int) -> bool:
            if open_count < 0:
                return False
            if i == n:
                return open_count == 0
            if s[i] == "(":
                return dfs(i + 1, open_count + 1)
            if s[i] == ")":
                return dfs(i + 1, open_count - 1)
            return (
                dfs(i + 1, open_count + 1)
                or dfs(i + 1, open_count - 1)
                or dfs(i + 1, open_count)
            )

        return dfs(0, 0)

# Time:  O(n²) — at most O(n²) states (i, open_count), each computed in O(1)
# Space: O(n²) — memoization table plus O(n) recursion stack
```

</details>

<details>
<summary>Optimized: Greedy Range Tracking</summary>

```python
class Solution:
    def checkValidString(self, s: str) -> bool:
        low = high = 0

        for char in s:
            if char == "(":
                low += 1
                high += 1
            elif char == ")":
                low -= 1
                high -= 1
            else:
                # '*' can decrease open count (')'), keep it (empty), or increase it ('(')
                low -= 1
                high += 1

            # Even treating every '*' as '(' cannot balance the ')' seen so far
            if high < 0:
                return False
            # Negative unmatched counts are invalid prefixes, so clamp low to 0
            low = max(0, low)

        return low == 0

# Time:  O(n) — single linear pass over the string
# Space: O(1) — tracks only low and high integer bounds
```

</details>
