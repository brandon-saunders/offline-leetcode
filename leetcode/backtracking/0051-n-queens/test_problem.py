from itertools import permutations

import pytest
from pytest import param

from problem import Solution
from testinfo import Described, check


def inspect(boards, n):
    assert isinstance(boards, list), "the answer must be a list"
    normalized = []
    for i, board in enumerate(boards):
        assert isinstance(board, list), f"board {i} must be a list of strings"
        assert len(board) == n, f"board {i} has {len(board)} rows, not n = {n}"
        assert all(isinstance(row, str) and len(row) == n for row in board), \
            f"board {i}: every row must be a str of length n = {n}"
        assert all(set(row) <= {".", "Q"} and row.count("Q") == 1 for row in board), \
            f"board {i}: every row must hold exactly one 'Q' and only '.' otherwise"
        columns = [row.index("Q") for row in board]
        assert len(set(columns)) == n, f"board {i} has two queens in the same column"
        assert len({r - c for r, c in enumerate(columns)}) == n, f"board {i} has two queens on the same diagonal"
        assert len({r + c for r, c in enumerate(columns)}) == n, f"board {i} has two queens on the same anti-diagonal"
        normalized.append(tuple(board))
    assert len(normalized) == len(set(normalized)), "a board appears more than once"
    return set(normalized)


def check_boards(n, expected):
    wanted = {tuple(board) for board in expected}

    def valid(boards):
        found = inspect(boards, n)
        missing = sorted(wanted - found)
        extra = sorted(found - wanted)
        assert not missing, f"missing boards: {[list(board) for board in missing[:5]]}"
        assert not extra, f"boards that should not be there: {[list(board) for board in extra[:5]]}"
        return True

    check(lambda: Solution().solveNQueens(n), [list(board) for board in sorted(wanted)],
          inputs={"n": n}, valid=valid, note="boards in any order")


@pytest.mark.parametrize(("n", "expected"), [
    param(4, [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]], id="example-1"),
    param(1, [["Q"]], id="example-2"),
])
def test_examples(n, expected):
    """Examples: n = 4 has two boards and n = 1 has the single board ["Q"]. Each board is a list of n
    strings with one 'Q' per row."""
    check_boards(n, expected)


@pytest.mark.parametrize(("n", "count"), [
    param(1, 1, id="n-1"),
    param(2, 0, id="n-2"),
    param(3, 0, id="n-3"),
    param(4, 2, id="n-4"),
    param(5, 10, id="n-5"),
    param(6, 4, id="n-6"),
    param(7, 40, id="n-7"),
    param(8, 92, id="n-8"),
    param(9, 352, id="n-9"),
])
def test_all_sizes_against_known_counts(n, count):
    """Edge cases: every n from 1 to 9, checked for valid boards and the known number of solutions."""
    def valid(boards):
        found = inspect(boards, n)
        assert len(found) == count, f"{len(found)} boards returned, but n = {n} has {count}"
        return True

    check(lambda: Solution().solveNQueens(n), Described(f"{count} distinct valid boards"),
          inputs={"n": n}, valid=valid, note="boards in any order")


def test_small_boards_against_full_column_permutations():
    """Brute-force check: for n = 1 to 6, every permutation of columns filtered to those with no two
    queens on a diagonal, compared to your boards as a set."""
    for n in range(1, 7):
        expected = set()
        for columns in permutations(range(n)):
            if all(abs(columns[r] - columns[s]) != s - r for r in range(n) for s in range(r + 1, n)):
                expected.add(tuple("." * c + "Q" + "." * (n - c - 1) for c in columns))
        check_boards(n, expected)


def test_repeated_calls():
    """Edge case: one Solution instance solves n = 1 and then n = 2; the first result must still be
    [["Q"]] and the second []."""
    solver = Solution()
    first = check(lambda: solver.solveNQueens(1), [["Q"]], inputs={"n": 1})

    def valid(second):
        assert second == [], "the answer must be [] (n = 2 has no solutions)"
        assert first == [["Q"]], f"the first call's result changed to {first!r} after this call"
        return True

    check(lambda: solver.solveNQueens(2), [], inputs={"n": 2}, valid=valid)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
