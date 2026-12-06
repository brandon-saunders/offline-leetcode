from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check(board, words, expected):
    result = Solution().findWords([row[:] for row in board], words[:])
    assert isinstance(result, list)
    assert len(result) == len(set(result)), "Return each found word only once"
    assert set(result) == set(expected)


@pytest.mark.parametrize("board, words, expected", [
    param([["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]],
          ["oath", "pea", "eat", "rain"], ["eat", "oath"], id="example-1"),
    param([["a", "b"], ["c", "d"]], ["abcb"], [], id="example-2"),
    param([["a"]], ["a", "aa", "b"], ["a"], id="single-cell",
          marks=hint("One cell spells only 'a'. 'aa' would need the same cell twice.")),
    param([["a", "b"], ["c", "d"]], ["a", "ab", "abd", "ac", "ad", "aba"], ["a", "ab", "abd", "ac"], id="prefix-words-and-diagonal",
          marks=hint("a, ab, abd are prefixes of each other and all count. 'ad' is diagonal and 'aba' reuses a cell, so both fail.")),
    param([["a", "a"], ["a", "a"]], ["a", "aa", "aaa", "aaaa", "aaaaa"], ["a", "aa", "aaa", "aaaa"], id="all-same-letter",
          marks=hint("Four cells allow words up to length 4. 'aaaaa' needs a fifth cell. Each word is reachable from many starts but is reported once.")),
    param([["a", "b", "c", "d"]], ["abcd", "dcba", "ac", "abcda"], ["abcd", "dcba"], id="single-row",
          marks=hint("A one-row board: moves go left and right only. 'ac' skips a cell and 'abcda' reuses one.")),
    param([["a"], ["b"], ["c"]], ["abc", "cba", "aba"], ["abc", "cba"], id="single-column",
          marks=hint("A one-column board: moves go up and down only, and 'aba' would reuse the a.")),
])
def test_examples_and_path_rules(board, words, expected):
    """Examples and edge cases: the two LeetCode examples plus a single cell, words that are prefixes of
    each other, a board of one repeated letter, and one-row and one-column boards. The result must be a
    list with no duplicates; order does not matter.

    - Mark a cell as visited before recursing and restore it afterwards. Forgetting to restore hides letters from later paths; never marking allows reuse.
    - Moves are up, down, left, right only. Check row and column bounds separately, since the board may be one row or one column.
    - Do not stop at the first word found on a path. Keep descending so longer words that share the prefix (ab, abd) are found too.
    - The same word can be spelled from several starting cells. Clear the word at its trie node after adding it, or collect into a set.
    """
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
    """Brute-force check: 60 random boards up to 3x3 over {a, b} (seed 212), each with 25 of the words over
    {a, b} of length 1-5, compared against a separate backtracking search for each word.

    - Boards of two letters create many paths that share prefixes. Pruning a trie node too early (before its other children are done) loses words.
    - A visited marker that is not restored on every return path, including early returns, blocks cells for later starts.
    - Words longer than the number of cells cannot be found. The DFS must not loop or reuse cells to reach them.
    """
    rng = Random(212)
    candidates = ["".join(chars) for size in range(1, 6) for chars in product("ab", repeat=size)]
    for _ in range(60):
        board = [[rng.choice("ab") for _ in range(rng.randint(1, 3))]]
        columns = len(board[0])
        board.extend([[rng.choice("ab") for _ in range(columns)] for _ in range(rng.randrange(3))])
        words = rng.sample(candidates, 25)
        check(board, words, [word for word in words if exists(board, word)])


def test_maximum_board_and_word_length():
    """Performance: a 12x12 board of all "a" with the words "a" through "a" * 10, plus "b" and "aaaaaaaaab"
    that cannot be found. All ten "a" words must be returned once each.

    - Running a separate DFS per word walks the same a-paths again for every word. Build a trie and search all words in one DFS.
    - Stop a path as soon as its prefix is not in the trie. "aaaaaaaaab" forces paths of length 10, so the trie is the only bound.
    - Every word is spelled from 144 starting cells. Remove a word from the trie (or use a set) after finding it so it is returned once.
    """
    words = ["a" * size for size in range(1, 11)] + ["b", "aaaaaaaaab"]
    check([["a"] * 12 for _ in range(12)], words, words[:-2])


def test_large_dictionary_and_reused_solution_object():
    """Performance: 30,000 words (29,999 five-letter words over b-k plus "a") on a 1x1 board ["a"], then a
    second call on the same Solution with board ["z"] and words ["z"].

    - Build the trie in O(total characters). Anything that compares words pairwise is O(W^2) and too slow for 30,000 words.
    - The second call must start fresh. A trie or result list stored on self keeps "a" from the first call or misses "z".
    - With a 1x1 board, only a one-letter word can match. Return ["a"], not the whole word list.
    """
    words = ["".join(chars) for chars in product("bcdefghijk", repeat=5)][:29_999] + ["a"]
    solver = Solution()
    assert solver.findWords([["a"]], words) == ["a"]
    assert solver.findWords([["z"]], ["z"]) == ["z"]


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
