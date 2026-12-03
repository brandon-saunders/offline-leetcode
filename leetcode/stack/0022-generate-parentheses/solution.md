# Solution: Generate Parentheses

## Baseline
- Use backtracking to build only valid parenthesis prefixes, pruning invalid branches immediately.
- Track a mutable `path` list along with `opened` and `closed` counts of parentheses placed so far.
- Append `(` only when `opened < n`, and append `)` only when `closed < opened` so prefixes never have excess closings.
- When `len(path) == 2 * n`, join `path` into a string and add it to the result list.

## Complexity
**Time**: O(n · Cₙ)
- There are `Cₙ = (1 / (n + 1)) · C(2n, n)` valid strings (the `n`-th Catalan number), and each valid string takes O(n) time to join and copy into the result.
- Asymptotically, `Cₙ ~ 4ⁿ / (n^(3/2) · √π)`, so total time is O(4ⁿ / √n).

```python
if len(path) == 2 * n:
    answers.append("".join(path))  # O(n) string build, executed C_n times
    return
```

**Space**: O(n)
- Excluding the output list (which holds `Cₙ` strings of length `2n`), the recursion stack and `path` list each reach depth `2n`, using O(n) auxiliary space.

```python
path = []  # Max length 2n; recursion depth also 2n -> O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        answers = []
        path = []

        def is_valid(chars: list[str]) -> bool:
            balance = 0
            for ch in chars:
                balance += 1 if ch == "(" else -1
                if balance < 0:
                    return False
            return balance == 0

        def backtrack() -> None:
            if len(path) == 2 * n:
                if is_valid(path):
                    answers.append("".join(path))
                return
            for ch in ("(", ")"):
                path.append(ch)
                backtrack()
                path.pop()

        backtrack()
        return answers

# Time:  O(n * 2^(2n)) — generates all 2^(2n) strings and validates each in O(n)
# Space: O(n)          — recursion depth and path buffer of size 2n (excluding output)
```

</details>

<details>
<summary>Optimized: Backtracking</summary>

```python
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        answers = []
        path = []

        def backtrack(opened: int, closed: int) -> None:
            # Completed a valid combination of length 2n
            if len(path) == 2 * n:
                answers.append("".join(path))
                return

            # Add '(' if we have remaining opening parentheses
            if opened < n:
                path.append("(")
                backtrack(opened + 1, closed)
                path.pop()

            # Add ')' only if it can match an unmatched '('
            if closed < opened:
                path.append(")")
                backtrack(opened, closed + 1)
                path.pop()

        backtrack(0, 0)
        return answers

# Time:  O(n * C_n) — builds C_n valid strings, each joined in O(n) time
# Space: O(n)       — recursion stack and path buffer of depth 2n (excluding output)
```

</details>
