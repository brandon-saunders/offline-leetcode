from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


BOARD = [list("ABCE"), list("SFCS"), list("ADEE")]


@pytest.mark.parametrize(("board", "word", "expected"), [
    param(BOARD, "ABCCED", True, id="example-1"),
    param(BOARD, "SEE", True, id="example-2"),
    param(BOARD, "ABCB", False, id="example-3"),
    param([["a"]], "a", True, id="single-cell", marks=hint("A one-letter word on a one-cell board matches at (0, 0).")),
    param([["a"]], "A", False, id="case-sensitive", marks=hint("Letters are case-sensitive, so 'A' does not match 'a'.")),
    param([["a"]], "aa", False, id="no-cell-reuse",
          marks=hint("A cell can be used once per path, so one cell cannot spell 'aa'.")),
    param([list("AB"), list("CD")], "AD", False, id="no-diagonal",
          marks=hint("Moves are up, down, left, and right only. A and D touch only diagonally.")),
    param([list("AB"), list("CD")], "ABDC", True, id="loop-around-2x2",
          marks=hint("The path A, B, D, C turns twice and visits every cell once.")),
    param([list("ABCE"), list("SFES"), list("ADEE")], "ABCESEEEFS", True, id="restore-visited",
          marks=hint("The path winds back through the E cells. If a failed branch leaves cells marked visited, the correct path is blocked.")),
    param([list("aaaaaa") for _ in range(6)], "a" * 15, True, id="all-same-letter",
          marks=hint("Every cell matches. Return as soon as one path completes instead of exploring all paths.")),
    param([list("aaaaaa") for _ in range(6)], "a" * 14 + "B", False, id="missing-letter-pruning",
          marks=hint("The board has no 'B', so a letter-count check before searching rejects it at once. Plain DFS explores a huge number of 'a' paths.")),
    param([list("ABCDEF")], "FEDCBA", True, id="single-row-reversed",
          marks=hint("A 1 x 6 board read right to left. Bounds checks must allow column 5 and stop at 0.")),
    param([[c] for c in "ABCDEF"], "FEDCBA", True, id="single-column-reversed",
          marks=hint("A 6 x 1 board read bottom to top. Bounds checks must use len(board) for rows and len(board[0]) for columns.")),
])
def test_examples_and_edges(board, word, expected):
    """Examples and edge cases: the three LeetCode examples plus a one-cell board, case sensitivity,
    diagonal moves, cell reuse, a 6 x 6 board of one letter, and single-row and single-column boards.

    - Mark a cell visited before recursing into neighbors and unmark it after. Never unmarking fails 'ABCESEEEFS'.
    - Check bounds and the letter match before indexing. Rows use len(board) and columns use len(board[0]); swapping them breaks non-square boards.
    - For the 6 x 6 cases, compare letter counts of the word and board first, or start the search from the rarer end of the word.
    """
    assert Solution().exist([row[:] for row in board], word) is expected


def path_words(board, length):
    # Enumerate all simple paths once, independently of the word being queried.
    frontier = [(r, c, frozenset({(r, c)}), board[r][c])
                for r in range(2) for c in range(2)]
    for _ in range(length - 1):
        following = []
        for r, c, used, text in frontier:
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < 2 and 0 <= nc < 2 and (nr, nc) not in used:
                    following.append((nr, nc, used | {(nr, nc)}, text + board[nr][nc]))
        frontier = following
    return {text for _, _, _, text in frontier}


@pytest.mark.parametrize("letters", list(product("AB", repeat=4)))
def test_exhaustive_small_boards(letters):
    """Brute-force check: every 2 x 2 board over 'AB' (the Input line shows its four letters) and every
    word over 'AB' of length 1-5, compared against all simple paths of that length. The Message line
    shows the word.

    - Length-5 words never fit on 4 cells, so they must return False. Check that a cell is not reused within one path.
    - One solver answers many words in a row. Restore every cell you mark, or the next query sees a damaged board.
    - Return a real bool; the test uses `is`.
    """
    board = [list(letters[:2]), list(letters[2:])]
    solver = Solution()
    for length in range(1, 6):
        expected = path_words(board, length)
        for chars in product("AB", repeat=length):
            word = "".join(chars)
            assert solver.exist([row[:] for row in board], word) is (word in expected), repr(word)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
