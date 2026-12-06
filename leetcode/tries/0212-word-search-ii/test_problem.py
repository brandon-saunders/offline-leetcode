from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_case(board, words, expected):
    def valid(result):
        assert isinstance(result, list), "the answer must be a list"
        assert len(result) == len(set(result)), "a word appears more than once in the answer"
        assert set(result) == set(expected), "the set of words found is wrong"
        return True

    check(lambda: Solution().findWords([row[:] for row in board], words[:]), expected,
          inputs={"board": board, "words": words}, valid=valid, note="any order")


@pytest.mark.parametrize("board, words, expected", [
    param([["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]],
          ["oath", "pea", "eat", "rain"], ["eat", "oath"], id="example-1"),
    param([["a", "b"], ["c", "d"]], ["abcb"], [], id="example-2"),
    param([["a"]], ["a", "aa", "b"], ["a"], id="single-cell"),
    param([["a", "b"], ["c", "d"]], ["a", "ab", "abd", "ac", "ad", "aba"], ["a", "ab", "abd", "ac"], id="prefix-words-and-diagonal"),
    param([["a", "a"], ["a", "a"]], ["a", "aa", "aaa", "aaaa", "aaaaa"], ["a", "aa", "aaa", "aaaa"], id="all-same-letter"),
    param([["a", "b", "c", "d"]], ["abcd", "dcba", "ac", "abcda"], ["abcd", "dcba"], id="single-row"),
    param([["a"], ["b"], ["c"]], ["abc", "cba", "aba"], ["abc", "cba"], id="single-column"),
])
def test_examples_and_path_rules(board, words, expected):
    """Examples and edge cases: the two LeetCode examples plus a single cell, words that are prefixes of
    each other, a board of one repeated letter, and one-row and one-column boards. The result must be a
    list with no duplicates; order does not matter."""
    check_case(board, words, expected)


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
    """Brute-force check: 60 random boards up to 3x3 over {a, b} (seed 212), each with 25 of the words over
    {a, b} of length 1-5, compared against a separate backtracking search for each word."""
    rng = Random(212)
    candidates = ["".join(chars) for size in range(1, 6) for chars in product("ab", repeat=size)]
    for _ in range(60):
        board = [[rng.choice("ab") for _ in range(rng.randint(1, 3))]]
        columns = len(board[0])
        board.extend([[rng.choice("ab") for _ in range(columns)] for _ in range(rng.randrange(3))])
        words = rng.sample(candidates, 25)
        check_case(board, words, [word for word in words if exists(board, word)])


def test_maximum_board_and_word_length():
    """Performance: a 12x12 board of all "a" with the words "a" through "a" * 10, plus "b" and "aaaaaaaaab"
    that cannot be found. All ten "a" words must be returned once each."""
    words = ["a" * size for size in range(1, 11)] + ["b", "aaaaaaaaab"]
    check_case([["a"] * 12 for _ in range(12)], words, words[:-2])


def test_large_dictionary_and_reused_solution_object():
    """Performance: 30,000 words (29,999 five-letter words over b-k plus "a") on a 1x1 board ["a"], then a
    second call on the same Solution with board ["z"] and words ["z"]."""
    words = ["".join(chars) for chars in product("bcdefghijk", repeat=5)][:29_999] + ["a"]
    solver = Solution()
    check(lambda: solver.findWords([["a"]], words), ["a"], inputs={"board": [["a"]], "words": words})
    check(lambda: solver.findWords([["z"]], ["z"]), ["z"], inputs={"board": [["z"]], "words": ["z"]})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
