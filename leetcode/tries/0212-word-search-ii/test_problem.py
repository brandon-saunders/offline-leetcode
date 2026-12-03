from itertools import product
from random import Random

import pytest

from problem import Solution


def check(board, words, expected):
    result = Solution().findWords([row[:] for row in board], words[:])
    assert isinstance(result, list)
    assert len(result) == len(set(result)), "Return each found word only once"
    assert set(result) == set(expected)


@pytest.mark.parametrize("board, words, expected", [
    ([["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]],
     ["oath", "pea", "eat", "rain"], ["eat", "oath"]),
    ([["a", "b"], ["c", "d"]], ["abcb"], []),
    ([["a"]], ["a", "aa", "b"], ["a"]),
    ([["a", "b"], ["c", "d"]], ["a", "ab", "abd", "ac", "ad", "aba"], ["a", "ab", "abd", "ac"]),
    ([["a", "a"], ["a", "a"]], ["a", "aa", "aaa", "aaaa", "aaaaa"], ["a", "aa", "aaa", "aaaa"]),
    ([["a", "b", "c", "d"]], ["abcd", "dcba", "ac", "abcda"], ["abcd", "dcba"]),
    ([["a"], ["b"], ["c"]], ["abc", "cba", "aba"], ["abc", "cba"]),
])
def test_examples_and_path_rules(board, words, expected):
    check(board, words, expected)


def exists(board, word):
    rows, columns = len(board), len(board[0])

    def visit(row, column, index, used):
        if board[row][column] != word[index]:
            return False
        if index + 1 == len(word):
            return True
        used = used | {(row, column)}
        for nr, nc in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if (0 <= nr < rows and 0 <= nc < columns and (nr, nc) not in used
                    and visit(nr, nc, index + 1, used)):
                return True
        return False

    return any(visit(row, column, 0, set()) for row in range(rows) for column in range(columns))


def test_seeded_boards_against_individual_word_search():
    rng = Random(212)
    candidates = ["".join(chars) for size in range(1, 6) for chars in product("ab", repeat=size)]
    for _ in range(60):
        board = [[rng.choice("ab") for _ in range(rng.randint(1, 3))]]
        columns = len(board[0])
        board.extend([[rng.choice("ab") for _ in range(columns)] for _ in range(rng.randrange(3))])
        words = rng.sample(candidates, 25)
        check(board, words, [word for word in words if exists(board, word)])


def test_maximum_board_and_word_length():
    words = ["a" * size for size in range(1, 11)] + ["b", "aaaaaaaaab"]
    check([["a"] * 12 for _ in range(12)], words, words[:-2])


def test_large_dictionary_and_reused_solution_object():
    words = ["".join(chars) for chars in product("bcdefghijk", repeat=5)][:29_999] + ["a"]
    solver = Solution()
    assert solver.findWords([["a"]], words) == ["a"]
    assert solver.findWords([["z"]], ["z"]) == ["z"]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
