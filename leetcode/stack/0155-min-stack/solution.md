# Solution: Min Stack

## Baseline
- Store `(value, prefix_min)` pairs on a single stack so every entry remembers the minimum of all elements from the bottom through that depth.
- On `push(val)`, compute `minimum = min(val, top_min)` (or `val` if empty) and append `(val, minimum)`.
- On `pop()`, simply pop the top pair, which automatically restores the previous prefix minimum.
- Return `stack[-1][0]` for `top()` and `stack[-1][1]` for `getMin()`, handling duplicate minima without extra logic.

## Complexity
**Time**: O(1)
- Every operation (`push`, `pop`, `top`, `getMin`) performs a constant number of list operations at the end of the stack.

```python
def push(self, val: int) -> None:
    minimum = min(val, self.entries[-1][1]) if self.entries else val
    self.entries.append((val, minimum))  # O(1) amortized
```

**Space**: O(n)
- Each of the `n` live elements on the stack stores one value and one prefix minimum.

```python
self.entries = []  # Stores n (value, prefix_min) pairs
```

## Code
<details>
<summary>Brute Force</summary>

```python
class MinStack:
    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        # Linear scan across all elements to find the minimum
        return min(self.stack)

# Time:  O(1) for push/pop/top, O(n) for getMin
# Space: O(n) — stores n elements in the stack
```

</details>

<details>
<summary>Optimized: Value-Min Pair Stack</summary>

```python
class MinStack:
    def __init__(self):
        self.entries = []  # Stack of (value, current_min) pairs

    def push(self, val: int) -> None:
        minimum = min(val, self.entries[-1][1]) if self.entries else val
        self.entries.append((val, minimum))

    def pop(self) -> None:
        self.entries.pop()

    def top(self) -> int:
        return self.entries[-1][0]

    def getMin(self) -> int:
        return self.entries[-1][1]

# Time:  O(1) — all four operations run in constant time
# Space: O(n) — stores one (value, prefix_min) pair per live element
```

</details>
