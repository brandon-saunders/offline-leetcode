from itertools import permutations

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def inspect(boards, n):
    assert isinstance(boards, list)
    normalized = []
    for board in boards:
        assert isinstance(board, list)
        assert len(board) == n
        assert all(isinstance(row, str) and len(row) == n for row in board)
        assert all(set(row) <= {".", "Q"} and row.count("Q") == 1 for row in board)
        columns = [row.index("Q") for row in board]
        assert len(set(columns)) == n
        assert len({r - c for r, c in enumerate(columns)}) == n
        assert len({r + c for r, c in enumerate(columns)}) == n
        normalized.append(tuple(board))
    assert len(normalized) == len(set(normalized)), "Repeated boards"
    return set(normalized)


@pytest.mark.parametrize(("n", "expected"), [
    param(4, [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]], id="example-1"),
    param(1, [["Q"]], id="example-2"),
])
def test_examples(n, expected):
    """Examples: n = 4 has two boards and n = 1 has the single board ["Q"]. Each board is a list of n
    strings with one 'Q' per row.

    - Track used columns, r - c diagonals, and r + c anti-diagonals. Missing one set lets two queens attack on a diagonal.
    - Build row strings as "." * c + "Q" + "." * (n - c - 1). Returning lists of characters fails the type check.
    - Remove the column and both diagonals from their sets after the recursive call.
    """
    assert inspect(Solution().solveNQueens(n), n) == {tuple(board) for board in expected}


@pytest.mark.parametrize(("n", "count"), [
    param(1, 1, id="n-1", marks=hint("One queen on a 1x1 board is the only solution.")),
    param(2, 0, id="n-2", marks=hint("No arrangement works for n = 2. Return [], not [[]].")),
    param(3, 0, id="n-3", marks=hint("No arrangement works for n = 3. Return [], not [[]].")),
    param(4, 2, id="n-4", marks=hint("n = 4 has exactly 2 boards.")),
    param(5, 10, id="n-5", marks=hint("n = 5 has 10 boards.")),
    param(6, 4, id="n-6", marks=hint("n = 6 has only 4 boards, fewer than n = 5.")),
    param(7, 40, id="n-7", marks=hint("n = 7 has 40 boards.")),
    param(8, 92, id="n-8", marks=hint("The classic 8 queens puzzle has 92 boards.")),
    param(9, 352, id="n-9", marks=hint("n = 9, the maximum, has 352 boards. Slow validity checks show up here.")),
])
def test_all_sizes_against_known_counts(n, count):
    """Edge cases: every n from 1 to 9, checked for valid boards and the known number of solutions.

    - n = 2 and n = 3 have no solutions. A search that appends a partial board when it gets stuck returns the wrong count.
    - Checking each new queen against all earlier rows is O(n) per placement. Column and diagonal sets make it O(1) and keep n = 9 fast.
    - The r - c diagonal can be negative. Use a set, or offset by n - 1 if you index a list.
    """
    boards = Solution().solveNQueens(n)
    assert len(inspect(boards, n)) == count


def test_small_boards_against_full_column_permutations():
    """Brute-force check: for n = 1 to 6, every permutation of columns filtered to those with no two
    queens on a diagonal, compared to your boards as a set. The Message line shows n.

    - Wrong or missing boards usually mean one diagonal set uses the wrong key. Use r - c for one direction and r + c for the other.
    - Extra boards mean a placement is not checked against the anti-diagonal.
    """
    for n in range(1, 7):
        expected = set()
        for columns in permutations(range(n)):
            if all(abs(columns[r] - columns[s]) != s - r for r in range(n) for s in range(r + 1, n)):
                expected.add(tuple("." * c + "Q" + "." * (n - c - 1) for c in columns))
        assert inspect(Solution().solveNQueens(n), n) == expected, repr(n)


def test_repeated_calls():
    """Edge case: one Solution instance solves n = 1 and then n = 2; the first result must still be
    [["Q"]] and the second [].

    - Keep the results list and the column and diagonal sets local to the call. Sets left on the instance block placements in the next call.
    - Do not return a list that a later call appends to.
    """
    solver = Solution()
    first = solver.solveNQueens(1)
    assert solver.solveNQueens(2) == []
    assert first == [["Q"]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
