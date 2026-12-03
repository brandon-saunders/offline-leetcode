# Solution: Set Matrix Zeroes

## Baseline
- Use the first cell of each row (`matrix[r][0]`) and each column (`matrix[0][c]`) as in-place markers indicating whether that row or column should be zeroed.
- Before modifying any markers, record two booleans (`clear_top` and `clear_left`) for whether the original first row or first column already contained a zero.
- Scan the interior cells `(1..rows-1, 1..cols-1)` and whenever `matrix[r][c] == 0`, set both `matrix[r][0]` and `matrix[0][c]` to `0`.
- Make a second pass over the interior, zeroing `matrix[r][c]` if either its row marker `matrix[r][0]` or column marker `matrix[0][c]` is `0`.
- Finally, zero out the first row if `clear_top` is true and the first column if `clear_left` is true.

## Complexity
**Time**: O(m · n)
- Checking the first row and column takes O(m + n) time.
- Both interior passes visit every cell in the `(m - 1) × (n - 1)` submatrix once with O(1) work per cell, giving O(m · n) total time.

```python
for r in range(1, rows):                  # O(m) rows
    for c in range(1, cols):              # O(n) cols -> O(m * n) per pass
        if matrix[r][c] == 0:
            matrix[r][0] = matrix[0][c] = 0
```

**Space**: O(1)
- Row and column markers are stored inside the existing first row and first column of `matrix`.
- Only two boolean flags (`clear_top`, `clear_left`) and loop indices are allocated.

```python
clear_top = any(value == 0 for value in matrix[0])
clear_left = any(matrix[r][0] == 0 for r in range(rows))  # O(1) auxiliary flags
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        zero_rows, zero_cols = set(), set()

        # Pass 1: record all rows and columns that contain a zero
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    zero_rows.add(r)
                    zero_cols.add(c)

        # Pass 2: zero every cell whose row or column was recorded
        for r in range(rows):
            for c in range(cols):
                if r in zero_rows or c in zero_cols:
                    matrix[r][c] = 0

# Time:  O(m * n) — two full passes over the m × n matrix
# Space: O(m + n) — stores sets of zero row and column indices
```

</details>

<details>
<summary>Optimized: First Row and Column as Markers</summary>

```python
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])

        # Remember whether the first row or first column originally had a zero
        clear_top = any(value == 0 for value in matrix[0])
        clear_left = any(matrix[r][0] == 0 for r in range(rows))

        # Use first row and first column to mark zeroed rows and columns
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][c] == 0:
                    matrix[r][0] = matrix[0][c] = 0

        # Zero interior cells based on their row and column markers
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0

        # Zero the first row and/or first column last so markers stay intact during interior clearing
        if clear_top:
            for c in range(cols):
                matrix[0][c] = 0
        if clear_left:
            for r in range(rows):
                matrix[r][0] = 0

# Time:  O(m * n) — constant number of passes over the m × n matrix
# Space: O(1)     — reuses the first row and column as markers plus two boolean flags
```

</details>
