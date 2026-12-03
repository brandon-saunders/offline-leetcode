# Solution: Spiral Matrix

## Baseline
- Maintain four inclusive boundaries (`top`, `bottom`, `left`, `right`) representing the unvisited sub-rectangle of the matrix.
- Repeatedly peel off the outer layer in clockwise order: top row left-to-right, right column top-to-bottom, bottom row right-to-left, and left column bottom-to-top.
- After traversing each edge, shrink its corresponding boundary inward by 1.
- Guard the bottom-row and left-column traversals with `top <= bottom` and `left <= right` so a single remaining row or column is not visited twice.

## Complexity
**Time**: O(m · n)
- Every cell in the `m × n` matrix is visited and appended to `result` exactly once.
- Boundary updates and loop guards take O(1) time per edge.

```python
while top <= bottom and left <= right:  # Each cell is appended once -> O(m * n) total
    for col in range(left, right + 1):
        result.append(matrix[top][col])
    top += 1
```

**Space**: O(1)
- Only four integer boundary pointers (`top`, `bottom`, `left`, `right`) are stored, excluding the O(m · n) output list.

```python
top, bottom = 0, len(matrix) - 1        # O(1) auxiliary pointers
left, right = 0, len(matrix[0]) - 1
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        rows, cols = len(matrix), len(matrix[0])
        visited = [[False] * cols for _ in range(rows)]
        directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        r = c = d = 0
        result = []

        # Walk forward and turn clockwise whenever hitting a boundary or visited cell
        for _ in range(rows * cols):
            result.append(matrix[r][c])
            visited[r][c] = True
            nr, nc = r + directions[d][0], c + directions[d][1]
            if not (0 <= nr < rows and 0 <= nc < cols) or visited[nr][nc]:
                d = (d + 1) % 4
                nr, nc = r + directions[d][0], c + directions[d][1]
            r, c = nr, nc

        return result

# Time:  O(m * n) — visits each cell once
# Space: O(m * n) — stores a separate visited grid of size m × n (excluding output)
```

</details>

<details>
<summary>Optimized: Shrinking Boundaries</summary>

```python
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        result = []

        while top <= bottom and left <= right:
            # Traverse top row from left to right
            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1

            # Traverse right column from top to bottom
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])
            right -= 1

            # Traverse bottom row from right to left if rows remain
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1

            # Traverse left column from bottom to top if columns remain
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1

        return result

# Time:  O(m * n) — each cell in the m × n matrix is appended once
# Space: O(1)     — only four boundary pointers are tracked (excluding output list)
```

</details>
