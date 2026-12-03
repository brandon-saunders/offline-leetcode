from itertools import permutations

import pytest

from problem import Solution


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
    (4, [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]]),
    (1, [["Q"]]),
])
def test_examples(n, expected):
    assert inspect(Solution().solveNQueens(n), n) == {tuple(board) for board in expected}


@pytest.mark.parametrize(("n", "count"), [(1, 1), (2, 0), (3, 0), (4, 2), (5, 10), (6, 4), (7, 40), (8, 92), (9, 352)])
def test_all_sizes_against_known_counts(n, count):
    boards = Solution().solveNQueens(n)
    assert len(inspect(boards, n)) == count


def test_small_boards_against_full_column_permutations():
    for n in range(1, 7):
        expected = set()
        for columns in permutations(range(n)):
            if all(abs(columns[r] - columns[s]) != s - r for r in range(n) for s in range(r + 1, n)):
                expected.add(tuple("." * c + "Q" + "." * (n - c - 1) for c in columns))
        assert inspect(Solution().solveNQueens(n), n) == expected


def test_repeated_calls():
    solver = Solution()
    first = solver.solveNQueens(1)
    assert solver.solveNQueens(2) == []
    assert first == [["Q"]]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
