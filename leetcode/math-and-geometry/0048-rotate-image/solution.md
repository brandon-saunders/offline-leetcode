# Solution: Rotate Image

## Baseline
- A 90-degree clockwise rotation maps every cell `(r, c)` to `(c, n - 1 - r)`.
- Decompose this mapping into two simple in-place operations: transpose the matrix across its main diagonal, then reverse every row.
- During transposition, only swap pairs `(r, c)` and `(c, r)` where `c > r` so each off-diagonal element is swapped once.
- Reversing each row in place completes the clockwise rotation without allocating another matrix.

## Complexity
**Time**: O(n²)
- Transposing visits the upper triangle of the `n × n` matrix, performing `n(n - 1) / 2` swaps in O(n²) time.
- Reversing all `n` rows of length `n` also takes O(n²) time, giving O(n²) total.

```python
for row in range(size):                   # O(n) rows
    for col in range(row + 1, size):      # O(n) upper-triangle columns -> O(n²) swaps
        matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]
```

**Space**: O(1)
- Both transposition and row reversal modify `matrix` directly in place using only loop indices.

```python
for row in matrix:
    row.reverse()  # in-place reversal, O(1) auxiliary space
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        size = len(matrix)
        # Allocate a copy and place each cell (r, c) at its rotated coordinate (c, n - 1 - r)
        rotated = [[0] * size for _ in range(size)]
        for r in range(size):
            for c in range(size):
                rotated[c][size - 1 - r] = matrix[r][c]

        # Copy the rotated values back into the original matrix
        for r in range(size):
            for c in range(size):
                matrix[r][c] = rotated[r][c]

# Time:  O(n²) — visits every cell twice to build and copy back the rotated matrix
# Space: O(n²) — allocates a full n × n temporary matrix
```

</details>

<details>
<summary>Optimized: Transpose and Reverse</summary>

```python
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        size = len(matrix)

        # Step 1: Transpose across the main diagonal, swapping only the upper triangle
        for row in range(size):
            for col in range(row + 1, size):
                matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]

        # Step 2: Reverse each row in place to finish the 90-degree clockwise turn
        for row in matrix:
            row.reverse()

# Time:  O(n²) — transposes upper triangle and reverses each of the n rows
# Space: O(1)  — all swaps and reversals are performed in place
```

</details>
