# Solution: Valid Sudoku

## Baseline
- Maintain 9 hash sets each for rows, columns, and 3×3 sub-boxes to track digits already seen.
- Iterate over every cell `(r, c)` on the 9×9 board and skip empty `"."` cells.
- Map each cell to its 3×3 box index using `3 * (r // 3) + c // 3`.
- If the current digit already exists in its row, column, or box set, return `False` immediately.
- Otherwise add the digit to all three sets, and return `True` if the entire board passes without conflict.

## Complexity
**Time**: O(1)
- The board size is fixed at 9×9 (81 cells), so the nested loops run a constant number of iterations.
- Each filled cell performs at most three O(1) hash set lookups and three O(1) insertions.
- For a generalized `n × n` board, this would be O(n²).

```python
for r in range(9):                                                  # 9 rows
    for c in range(9):                                              # 9 columns (81 cells total)
        if digit in rows[r] or digit in columns[c] or digit in boxes[box]:  # O(1) lookups
            return False
```

**Space**: O(1)
- The 27 hash sets (9 rows, 9 columns, 9 boxes) each hold at most 9 digits, bounding memory to a constant.
- For a generalized `n × n` board, the sets would take O(n²) auxiliary space.

```python
rows = [set() for _ in range(9)]     # 9 sets × at most 9 digits
columns = [set() for _ in range(9)]  # 9 sets × at most 9 digits
boxes = [set() for _ in range(9)]    # 9 sets × at most 9 digits
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # Check every row for duplicate digits
        for r in range(9):
            seen = set()
            for c in range(9):
                digit = board[r][c]
                if digit != ".":
                    if digit in seen:
                        return False
                    seen.add(digit)

        # Check every column for duplicate digits
        for c in range(9):
            seen = set()
            for r in range(9):
                digit = board[r][c]
                if digit != ".":
                    if digit in seen:
                        return False
                    seen.add(digit)

        # Check every 3x3 sub-box for duplicate digits
        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                seen = set()
                for r in range(box_r, box_r + 3):
                    for c in range(box_c, box_c + 3):
                        digit = board[r][c]
                        if digit != ".":
                            if digit in seen:
                                return False
                            seen.add(digit)

        return True

# Time:  O(1) — three passes over a fixed 9×9 board (O(n²) for an n×n board)
# Space: O(1) — single hash set holds at most 9 digits at a time (O(n) for an n×n board)
```

</details>

<details>
<summary>Optimized: Hash Sets</summary>

```python
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                digit = board[r][c]
                if digit == ".":
                    continue

                # Map (r, c) to one of the 9 sub-boxes (0..8)
                box = 3 * (r // 3) + c // 3
                if digit in rows[r] or digit in columns[c] or digit in boxes[box]:
                    return False

                rows[r].add(digit)
                columns[c].add(digit)
                boxes[box].add(digit)

        return True

# Time:  O(1) — single pass over a fixed 9×9 board with O(1) set operations (O(n²) for n×n)
# Space: O(1) — 27 hash sets storing at most 9 digits each (O(n²) for n×n)
```

</details>

## Bonus
### Bitmasking
- Replace the 27 hash sets with three 9-element integer arrays (`rows`, `columns`, `boxes`), using a 9-bit mask per unit to record which digits `1`–`9` have appeared.
- Map each filled digit `d` to its single-bit flag `1 << (int(d) - 1)` and check for duplicates in O(1) with bitwise AND across the cell's row, column, and 3×3 box masks.
- Set the bit with bitwise OR in all three masks when no conflict is found, achieving lower memory overhead and faster constant-factor lookups than hash sets.

**Time**: O(1) — single pass over 81 cells with O(1) bitwise checks
**Space**: O(1) — 27 integers replace 27 hash sets for lower memory overhead

<details>
<summary>Bitmasking</summary>

```python
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [0] * 9
        columns = [0] * 9
        boxes = [0] * 9

        for r in range(9):
            for c in range(9):
                digit = board[r][c]
                if digit == ".":
                    continue

                # Represent digit '1'..'9' as a single bit in a 9-bit mask
                bit = 1 << (int(digit) - 1)
                box = 3 * (r // 3) + c // 3
                if (rows[r] & bit) or (columns[c] & bit) or (boxes[box] & bit):
                    return False

                rows[r] |= bit
                columns[c] |= bit
                boxes[box] |= bit

        return True

# Time:  O(1) — single pass over 81 cells with O(1) bitwise checks
# Space: O(1) — 27 integers replace 27 hash sets for lower memory overhead
```

</details>
