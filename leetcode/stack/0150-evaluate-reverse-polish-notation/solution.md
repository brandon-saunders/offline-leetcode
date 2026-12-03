# Solution: Evaluate Reverse Polish Notation

## Baseline
- Scan `tokens` left to right using a stack to store evaluated integer operands.
- When a token is a number, parse it as an integer and push it onto the stack.
- When a token is an operator (`+`, `-`, `*`, `/`), pop the right operand first and the left operand second to preserve operation order.
- Compute `left op right` — truncating division toward zero rather than using Python's floor division `//` — and push the result back onto the stack.
- After processing all tokens, return the single remaining value on the stack.

## Complexity
**Time**: O(n)
- Each of the `n` tokens is processed once with O(1) stack push, pop, and arithmetic operations.

```python
for token in tokens:          # O(n) tokens
    if token not in ops:
        stack.append(int(token))
    else:
        right = stack.pop()   # O(1)
        left = stack.pop()    # O(1)
```

**Space**: O(n)
- The stack holds at most `(n + 1) / 2` integer operands before operators reduce them.

```python
stack = []  # Stores up to O(n) pending operands
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        # Repeatedly find the leftmost operator and replace (left, right, op) in place
        items = list(tokens)
        ops = {"+", "-", "*", "/"}

        while len(items) > 1:
            for i, token in enumerate(items):
                if token in ops:
                    left = int(items[i - 2])
                    right = int(items[i - 1])
                    if token == "+":
                        res = left + right
                    elif token == "-":
                        res = left - right
                    elif token == "*":
                        res = left * right
                    else:
                        res = int(left / right)  # Truncate toward zero
                    items[i - 2:i + 1] = [str(res)]
                    break

        return int(items[0])

# Time:  O(n²) — O(n) reductions, each scanning and splicing the list in O(n)
# Space: O(n)  — copies the token list
```

</details>

<details>
<summary>Optimized: Stack</summary>

```python
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        values = []

        for token in tokens:
            if token not in ("+", "-", "*", "/"):
                values.append(int(token))
                continue

            # Pop right operand first, then left operand
            right = values.pop()
            left = values.pop()

            if token == "+":
                value = left + right
            elif token == "-":
                value = left - right
            elif token == "*":
                value = left * right
            else:
                # Truncate division toward zero without float precision issues
                value = abs(left) // abs(right)
                if (left < 0) != (right < 0):
                    value = -value

            values.append(value)

        return values[0]

# Time:  O(n) — single pass over all n tokens with O(1) work per token
# Space: O(n) — stack stores pending operands
```

</details>
