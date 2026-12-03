from itertools import product

import pytest

from problem import Solution


BOARD = [list("ABCE"), list("SFCS"), list("ADEE")]


@pytest.mark.parametrize(("board", "word", "expected"), [
    (BOARD, "ABCCED", True), (BOARD, "SEE", True), (BOARD, "ABCB", False),
    ([["a"]], "a", True), ([["a"]], "A", False), ([["a"]], "aa", False),
    ([list("AB"), list("CD")], "AD", False),
    ([list("AB"), list("CD")], "ABDC", True),
    ([list("ABCE"), list("SFES"), list("ADEE")], "ABCESEEEFS", True),
    ([list("aaaaaa") for _ in range(6)], "a" * 15, True),
    ([list("aaaaaa") for _ in range(6)], "a" * 14 + "B", False),
    ([list("ABCDEF")], "FEDCBA", True),
    ([[c] for c in "ABCDEF"], "FEDCBA", True),
])
def test_examples_and_edges(board, word, expected):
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
    board = [list(letters[:2]), list(letters[2:])]
    solver = Solution()
    for length in range(1, 6):
        expected = path_words(board, length)
        for chars in product("AB", repeat=length):
            word = "".join(chars)
            assert solver.exist([row[:] for row in board], word) is (word in expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
