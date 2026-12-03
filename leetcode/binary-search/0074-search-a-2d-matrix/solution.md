# Solution: Search a 2D Matrix

## Baseline
- Because each row is sorted and every row starts strictly greater than the previous row's end, the entire `m × n` matrix forms one sorted sequence.
- Treat the matrix as a virtual 1D array of indices `[0, m * n - 1]` without copying any data.
- Run standard binary search over `[0, m * n - 1]`, mapping each midpoint `mid` to `(mid // n, mid % n)` via `divmod(mid, n)`.
- Return `True` if `matrix[row][col] == target`; otherwise narrow `left` or `right` until the range is exhausted and return `False`.

## Complexity
**Time**: O(log(m · n))
- Binary search runs over `m · n` virtual indices, halving the search space each iteration.
- Converting `mid` to `(row, col)` and reading `matrix[row][col]` takes O(1) time per step.

```python
left, right = 0, rows * columns - 1
while left <= right:                       # O(log(m * n)) iterations
    mid = (left + right) // 2
    row, column = divmod(mid, columns)     # O(1) coordinate mapping
```

**Space**: O(1)
- Only index variables are stored; the matrix is never flattened into a separate array.

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # Check every cell row by row
        for row in matrix:
            for value in row:
                if value == target:
                    return True
        return False

# Time:  O(m · n) — inspects up to every cell in the m × n matrix
# Space: O(1) — uses only loop variables
```

</details>

<details>
<summary>Optimized: Binary Search</summary>

```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows, columns = len(matrix), len(matrix[0])
        left, right = 0, rows * columns - 1

        while left <= right:
            mid = (left + right) // 2
            # Map 1D midpoint index back to 2D matrix coordinates
            row, column = divmod(mid, columns)
            value = matrix[row][column]

            if value == target:
                return True
            if value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False

# Time:  O(log(m · n)) — binary search over m · n virtual elements
# Space: O(1) — uses only constant index variables
```

</details>
