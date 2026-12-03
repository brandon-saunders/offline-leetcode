# Solution: Palindrome Partitioning

## Baseline
- Precompute a 2D boolean DP table `pal[left][right]` indicating whether `s[left:right + 1]` is a palindrome.
- Fill `pal` bottom-up (`left` from `n - 1` down to `0`) using `s[left] == s[right] and (right - left < 2 or pal[left + 1][right - 1])`.
- Run backtracking `visit(start)` that tries every `end >= start` where `pal[start][end]` is `True`, appending `s[start:end + 1]` to `path` and recursing from `end + 1`.
- When `start == len(s)`, record `path.copy()` as a complete palindrome partition.

## Complexity
**Time**: O(n · 2ⁿ)
- Precomputing the palindrome table takes O(n²) time.
- A string of length `n` has at most `2ⁿ⁻¹` partitions (attained when all characters are identical), and copying/slicing each partition takes O(n) total work, yielding O(n · 2ⁿ) time.

```python
def visit(start: int) -> None:
    if start == size:
        answer.append(path.copy())      # O(n) copy across up to 2^(n-1) partitions
        return
    for end in range(start, size):
        if pal[start][end]:             # O(1) palindrome lookup
            path.append(s[start:end + 1])
            visit(end + 1)
            path.pop()
```

**Space**: O(n²)
- The `pal` DP table stores `n × n` booleans for O(n²) auxiliary space.
- The recursion stack and `path` add O(n) auxiliary space (excluding the O(n · 2ⁿ) output).

```python
pal = [[False] * size for _ in range(size)]  # O(n²) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        size = len(s)
        answer = []
        path = []

        def is_palindrome(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def visit(start: int) -> None:
            if start == size:
                answer.append(path.copy())
                return
            for end in range(start, size):
                # Re-checks palindrome property from scratch on every recursive call
                if is_palindrome(start, end):
                    path.append(s[start:end + 1])
                    visit(end + 1)
                    path.pop()

        visit(0)
        return answer

# Time:  O(n · 2ⁿ) — up to 2ⁿ⁻¹ partitions with O(n) work for palindrome checks and slicing
# Space: O(n)      — recursion stack and current path (excluding output)
```

</details>

<details>
<summary>Optimized: Backtracking with Precomputed Palindrome DP</summary>

```python
class Solution:
    def partition(self, s: str) -> list[list[str]]:
        size = len(s)
        # Precompute pal[left][right] = True iff s[left:right + 1] is a palindrome
        pal = [[False] * size for _ in range(size)]
        for left in range(size - 1, -1, -1):
            for right in range(left, size):
                pal[left][right] = (
                    s[left] == s[right]
                    and (right - left < 2 or pal[left + 1][right - 1])
                )

        answer = []
        path = []

        def visit(start: int) -> None:
            if start == size:
                answer.append(path.copy())
                return
            for end in range(start, size):
                if pal[start][end]:
                    path.append(s[start:end + 1])
                    visit(end + 1)
                    path.pop()

        visit(0)
        return answer

# Time:  O(n · 2ⁿ) — O(n²) DP precomputation plus O(n · 2ⁿ) backtracking and output copying
# Space: O(n²)     — n × n palindrome DP table plus O(n) recursion stack (excluding output)
```

</details>
