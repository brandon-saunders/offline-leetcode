# Solution: Valid Parentheses

## Baseline
- Use a stack to track unmatched opening brackets in last-in, first-out order.
- Iterate through each character in `s` and push opening brackets `(`, `[`, `{` onto the stack.
- On a closing bracket, return `False` immediately if the stack is empty or its top does not match the closing bracket's expected opening pair.
- After processing the entire string, return `True` only if the stack is empty.

## Complexity
**Time**: O(n)
- Each character in `s` is visited once and causes at most one O(1) stack push or pop.

```python
for char in s:  # O(n) iterations, O(1) stack operation per character
    if char in "([{":
        stack.append(char)
    elif not stack or stack.pop() != matches[char]:
        return False
```

**Space**: O(n)
- In the worst case (all opening brackets), the stack holds all `n` characters of `s`.

```python
stack = []  # Up to O(n) unmatched opening brackets
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isValid(self, s: str) -> bool:
        prev_len = -1

        # Repeatedly remove adjacent matching bracket pairs until no more exist
        while len(s) != prev_len:
            prev_len = len(s)
            s = s.replace("()", "").replace("[]", "").replace("{}", "")

        return len(s) == 0

# Time:  O(n²) — up to n/2 passes, each scanning and rebuilding the string in O(n)
# Space: O(n)  — string replacements allocate new strings of length up to n
```

</details>

<details>
<summary>Optimized: Stack</summary>

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matches = {")": "(", "]": "[", "}": "{"}

        for char in s:
            if char in "([{":
                # Push unmatched opening bracket
                stack.append(char)
            elif not stack or stack.pop() != matches[char]:
                # Closing bracket has no matching opening bracket on top
                return False

        # Valid only if every opening bracket was matched
        return not stack

# Time:  O(n) — single pass with O(1) stack push/pop per character
# Space: O(n) — stack stores up to n unmatched opening brackets
```

</details>
