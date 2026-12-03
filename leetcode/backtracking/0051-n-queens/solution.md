# Solution: N-Queens

## Baseline
- Place exactly one queen per row by recursing row by row from `0` to `n - 1`.
- Track three hash sets for O(1) conflict checks: occupied `cols`, main diagonals (`row - col`), and anti-diagonals (`row + col`).
- For each column in the current row, skip if its column or either diagonal is already occupied.
- Otherwise record the queen's column, add all three identifiers to their sets, recurse to `row + 1`, and remove them on backtrack.
- When `row == n`, render the recorded column positions into `n` board strings and append to the result list.

## Complexity
**Time**: O(n!)
- Row 0 has `n` choices, row 1 has at most `n - 1`, and so on, bounding the search tree by O(n!) nodes.
- Each placement check runs in O(1) using the three sets, and formatting each valid board takes O(n²).

```python
for col in range(n):                                           # <= n - row valid columns
    if col in cols or (row - col) in diag or (row + col) in anti_diag:
        continue                                               # O(1) conflict check
    backtrack(row + 1)                                         # O(n!) total search tree
```

**Space**: O(n)
- The three conflict sets, the `placement` array, and the recursion stack each store at most `n` entries (excluding output boards).

```python
cols, diag, anti_diag = set(), set(), set()  # <= n entries each
placement: list[int] = []                    # length <= n
```

## Code
<details>
<summary>Brute Force</summary>

```python
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        placement: list[int] = []
        results: list[list[str]] = []

        def is_safe(row: int, col: int) -> bool:
            # Linearly check all previously placed queens for column or diagonal attacks
            for prev_row, prev_col in enumerate(placement):
                if prev_col == col or abs(prev_row - row) == abs(prev_col - col):
                    return False
            return True

        def backtrack(row: int) -> None:
            if row == n:
                results.append([
                    "." * col + "Q" + "." * (n - col - 1)
                    for col in placement
                ])
                return

            for col in range(n):
                if is_safe(row, col):
                    placement.append(col)
                    backtrack(row + 1)
                    placement.pop()

        backtrack(0)
        return results

# Time:  O(n · n!) — O(n!) search tree with O(n) linear safety scan per candidate square
# Space: O(n)      — placement list and recursion stack (excluding output boards)
```

</details>

<details>
<summary>Optimized: Backtracking with Hash Sets</summary>

```python
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        cols: set[int] = set()
        diag: set[int] = set()       # row - col identifies each descending diagonal
        anti_diag: set[int] = set()  # row + col identifies each ascending diagonal
        placement: list[int] = []
        results: list[list[str]] = []

        def backtrack(row: int) -> None:
            if row == n:
                results.append([
                    "." * col + "Q" + "." * (n - col - 1)
                    for col in placement
                ])
                return

            for col in range(n):
                d, ad = row - col, row + col
                if col in cols or d in diag or ad in anti_diag:
                    continue

                # Place queen and mark column and both diagonals
                cols.add(col)
                diag.add(d)
                anti_diag.add(ad)
                placement.append(col)

                backtrack(row + 1)

                # Undo placement before trying next column
                placement.pop()
                anti_diag.remove(ad)
                diag.remove(d)
                cols.remove(col)

        backtrack(0)
        return results

# Time:  O(n!) — O(1) conflict checks over an O(n!) search tree (plus O(n²) per output board)
# Space: O(n)  — three sets, placement list, and recursion stack (excluding output boards)
```

</details>

## Bonus
### Bitmask Backtracking
- Represent attacked columns, descending diagonals, and ascending diagonals in the current row as three integer bitmasks instead of hash sets.
- Compute all safe columns in one operation (`full_mask & ~(cols | diag | anti_diag)`) and iterate strictly over valid placements by isolating the lowest set bit (`available & -available`).
- Pass `(diag | bit) << 1` and `(anti_diag | bit) >> 1` into the next row so diagonal attacks shift automatically without mutating or restoring state.

**Time**: O(n!) — iterates only over valid columns via bit manipulation
**Space**: O(n) — integer bitmasks, placement list, and recursion stack (excluding output boards)

<details>
<summary>Bitmask Backtracking</summary>

```python
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        full_mask = (1 << n) - 1
        placement: list[int] = []
        results: list[list[str]] = []

        def backtrack(row: int, cols: int, diag: int, anti_diag: int) -> None:
            if row == n:
                results.append([
                    "." * col + "Q" + "." * (n - col - 1)
                    for col in placement
                ])
                return

            # Bits set to 1 represent columns safe from all attacks in this row
            available = full_mask & ~(cols | diag | anti_diag)
            while available:
                bit = available & -available  # isolate lowest safe column bit
                available ^= bit
                col = bit.bit_length() - 1

                placement.append(col)
                # Shift diagonals by 1 for the next row
                backtrack(row + 1, cols | bit, (diag | bit) << 1, (anti_diag | bit) >> 1)
                placement.pop()

        backtrack(0, 0, 0, 0)
        return results

# Time:  O(n!) — iterates only over valid columns via bit manipulation
# Space: O(n)  — integer bitmasks, placement list, and recursion stack (excluding output boards)
```

</details>
