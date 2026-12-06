from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


BOARD = [list("ABCE"), list("SFCS"), list("ADEE")]


@pytest.mark.parametrize(("board", "word", "expected"), [
    param(BOARD, "ABCCED", True, id="example-1"),
    param(BOARD, "SEE", True, id="example-2"),
    param(BOARD, "ABCB", False, id="example-3"),
    param([["a"]], "a", True, id="single-cell"),
    param([["a"]], "A", False, id="case-sensitive"),
    param([["a"]], "aa", False, id="no-cell-reuse"),
    param([list("AB"), list("CD")], "AD", False, id="no-diagonal"),
    param([list("AB"), list("CD")], "ABDC", True, id="loop-around-2x2"),
    param([list("ABCE"), list("SFES"), list("ADEE")], "ABCESEEEFS", True, id="restore-visited"),
    param([list("aaaaaa") for _ in range(6)], "a" * 15, True, id="all-same-letter"),
    param([list("aaaaaa") for _ in range(6)], "a" * 14 + "B", False, id="missing-letter-pruning"),
    param([list("ABCDEF")], "FEDCBA", True, id="single-row-reversed"),
    param([[c] for c in "ABCDEF"], "FEDCBA", True, id="single-column-reversed"),
])
def test_examples_and_edges(board, word, expected):
    """Examples and edge cases: the three LeetCode examples plus a one-cell board, case sensitivity,
    diagonal moves, cell reuse, a 6 x 6 board of one letter, and single-row and single-column boards."""
    check(lambda: Solution().exist([row[:] for row in board], word), expected,
          inputs={"board": board, "word": word})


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
    """Brute-force check: every 2 x 2 board over 'AB' and every word over 'AB' of length 1-5, compared
    against all simple paths of that length. One Solution instance answers every word on the board."""
    board = [list(letters[:2]), list(letters[2:])]
    solver = Solution()
    for length in range(1, 6):
        expected = path_words(board, length)
        for chars in product("AB", repeat=length):
            word = "".join(chars)
            check(lambda: solver.exist([row[:] for row in board], word), word in expected,
                  inputs={"board": board, "word": word})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
