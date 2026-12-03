# Solution: Two Sum II - Input Array Is Sorted

## Baseline
- Initialize `left` at the start and `right` at the end of the sorted `numbers` array.
- Compute `total = numbers[left] + numbers[right]` and return `[left + 1, right + 1]` on a match.
- If `total < target`, increment `left` since the current left value cannot reach `target` even with the largest remaining partner.
- If `total > target`, decrement `right` since the current right value exceeds `target` even with the smallest remaining partner.

## Complexity
**Time**: O(n)
- Each iteration strictly shrinks the search window `[left, right]` by moving one pointer inward.
- At most `n - 1` iterations occur with O(1) work per step, giving O(n) total time.

```python
while left < right:          # at most n - 1 iterations
    total = numbers[left] + numbers[right]
    if total < target:
        left += 1
    else:
        right -= 1
```

**Space**: O(1)
- Only two index pointers (`left`, `right`) and a scalar sum are stored, meeting the constant-space requirement.

```python
left, right = 0, len(numbers) - 1  # O(1) auxiliary pointers
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n = len(numbers)

        # Check every pair of distinct indices
        for i in range(n - 1):
            for j in range(i + 1, n):
                if numbers[i] + numbers[j] == target:
                    return [i + 1, j + 1]

        return []

# Time:  O(n²) — nested loops test up to n(n - 1) / 2 pairs
# Space: O(1)  — only loop indices are stored
```

</details>

<details>
<summary>Optimized: Two Pointers</summary>

```python
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]  # Problem expects 1-based indices
            if total < target:
                left += 1   # Sum too small; discard smallest candidate
            else:
                right -= 1  # Sum too large; discard largest candidate

        return []

# Time:  O(n) — pointers converge across the array in a single linear pass
# Space: O(1) — only two integer pointers are stored
```

</details>
