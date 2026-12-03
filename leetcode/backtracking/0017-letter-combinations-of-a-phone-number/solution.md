# Solution: Letter Combinations of a Phone Number

## Baseline
- Map each digit `'2'`–`'9'` to its corresponding string of letters on a telephone keypad.
- Return `[]` immediately if `digits` is empty.
- Use DFS backtracking with a current `index` and mutable `path` list to choose one letter per digit.
- At each step, append a letter for `digits[index]`, recurse to `index + 1`, and pop the letter afterward to restore state.
- When `index == len(digits)`, join `path` into a string and append it to the result list.

## Complexity
**Time**: O(n · 4ⁿ)
- Each digit maps to at most 4 letters (`'7'` and `'9'`), producing at most 4ⁿ leaf combinations.
- Joining `path` into a string of length `n` takes O(n) time at each leaf.

```python
if index == len(digits):
    result.append("".join(path))     # O(n) string join per combination
    return
for letter in keys[digits[index]]:   # up to 4 branches per level
    path.append(letter)
    backtrack(index + 1)
    path.pop()
```

**Space**: O(n)
- The recursion stack reaches depth `n` and `path` holds at most `n` characters (excluding output storage).
- The digit-to-letter mapping has constant O(1) size.

```python
path: list[str] = []  # O(n) auxiliary path + O(n) recursion stack
```

## Code
<details>
<summary>Iterative Expansion</summary>

```python
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        keys = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        combinations = [""]

        # Expand every existing prefix with each letter for the next digit
        for digit in digits:
            combinations = [
                prefix + letter
                for prefix in combinations
                for letter in keys[digit]
            ]

        return combinations

# Time:  O(n · 4ⁿ) — up to 4ⁿ strings built, each costing O(n) to concatenate
# Space: O(n · 4ⁿ) — stores intermediate prefix lists up to the final layer
```

</details>

<details>
<summary>Optimized: Backtracking</summary>

```python
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        keys = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        result: list[str] = []
        path: list[str] = []

        def backtrack(index: int) -> None:
            # Base case: one letter chosen for every digit
            if index == len(digits):
                result.append("".join(path))
                return

            # Try each letter mapped to the current digit
            for letter in keys[digits[index]]:
                path.append(letter)
                backtrack(index + 1)
                path.pop()  # undo choice before trying next sibling

        backtrack(0)
        return result

# Time:  O(n · 4ⁿ) — up to 4ⁿ combinations, each joined in O(n) time
# Space: O(n)      — recursion stack and path buffer of length n (excluding output)
```

</details>
