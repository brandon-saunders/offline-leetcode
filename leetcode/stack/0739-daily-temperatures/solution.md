# Solution: Daily Temperatures

## Baseline
- Maintain a monotonic decreasing stack of day indices whose next warmer day has not yet been found.
- Iterate through each day `i` and its temperature `temp`.
- While the stack is nonempty and `temperatures[stack[-1]] < temp`, pop the earlier day `prev` and record `answer[prev] = i - prev`.
- Push `i` onto the stack so it can be resolved by a future warmer day.
- Return `answer` after the scan; any days still on the stack retain their default value of `0`.

## Complexity
**Time**: O(n)
- Each of the `n` day indices is pushed onto the stack once and popped at most once.
- Both the outer loop and the amortized inner `while` loop perform O(n) total operations.

```python
for i, temperature in enumerate(temperatures):          # O(n) iterations
    while pending and temperatures[pending[-1]] < temperature:  # Each index popped at most once
        previous = pending.pop()
        answer[previous] = i - previous
    pending.append(i)
```

**Space**: O(n)
- In the worst case (nonincreasing temperatures), all `n` indices remain on the stack simultaneously (excluding the O(n) output array).

```python
pending = []  # Holds up to n indices -> O(n) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n

        # For each day, scan forward until finding the first strictly warmer day
        for i in range(n):
            for j in range(i + 1, n):
                if temperatures[j] > temperatures[i]:
                    answer[i] = j - i
                    break

        return answer

# Time:  O(n²) — each of the n days may scan all remaining days
# Space: O(1)  — only loop indices are stored (excluding the O(n) output array)
```

</details>

<details>
<summary>Optimized: Monotonic Stack</summary>

```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer = [0] * len(temperatures)
        pending = []  # Indices with nonincreasing temperatures

        for i, temperature in enumerate(temperatures):
            # Resolve all earlier cooler days using today's temperature
            while pending and temperatures[pending[-1]] < temperature:
                previous = pending.pop()
                answer[previous] = i - previous
            pending.append(i)

        return answer

# Time:  O(n) — each day index is pushed once and popped at most once
# Space: O(n) — stack holds up to n indices (excluding the O(n) output array)
```

</details>
