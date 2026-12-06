from collections import deque
from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_ladder(begin, end, words, expected, solver=None):
    solver = solver or Solution()
    check(lambda: solver.ladderLength(begin, end, words[:]), expected,
          inputs={"beginWord": begin, "endWord": end, "wordList": words})


@pytest.mark.parametrize("begin,end,words,expected", [
    param("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 5, id="example-1"),
    param("hit", "cog", ["hot", "dot", "dog", "lot", "log"], 0, id="example-2"),
    param("a", "c", ["a", "b", "c"], 2, id="one-letter-words"),
    param("a", "z", ["z"], 2, id="begin-not-in-list"),
    param("aaa", "bbb", ["bbb"], 0, id="end-present-but-unreachable"),
    param("hit", "hot", ["hot", "hit"], 2, id="begin-also-in-list"),
    param("aaa", "bbb", ["aab", "abb", "bbb", "aba", "baa", "bba"], 4, id="many-shortest-paths"),
    param("aaaaaaaaaa", "bbbbbbbbbb", ["b" * i + "a" * (10 - i) for i in range(1, 11)], 11, id="ten-step-chain"),
])
def test_examples_and_boundaries(begin, end, words, expected):
    """Examples and edge cases: the two LeetCode examples plus one-letter words, beginWord missing from or
    present in wordList, an unreachable endWord, and a 10-letter chain."""
    check_ladder(begin, end, words, expected)


def pairwise_oracle(begin, end, words):
    # Small-input oracle builds adjacency by comparing whole word pairs,
    # rather than generating letter replacements.
    if end not in words:
        return 0
    universe = set(words) | {begin}
    queue = deque([(begin, 1)])
    visited = {begin}
    while queue:
        current, length = queue.popleft()
        if current == end:
            return length
        for other in universe - visited:
            if sum(a != b for a, b in zip(current, other)) == 1:
                visited.add(other)
                queue.append((other, length + 1))
    return 0


def test_seeded_dictionary_subsets():
    """Brute-force check: 160 random begin/end pairs over 3-letter words from "abc", with random subsets of
    the 27 words as the dictionary, compared against BFS over every word pair."""
    rng = Random(127)
    universe = ["".join(letters) for letters in product("abc", repeat=3)]
    solver = Solution()
    for _ in range(160):
        begin, end = rng.sample(universe, 2)
        words = rng.sample(universe, rng.randint(1, len(universe)))
        expected = pairwise_oracle(begin, end, words)
        check_ladder(begin, end, words, expected, solver)


def test_maximum_dictionary_size():
    """Performance: 5,000 four-letter words, 4,999 of them connected and starting with "a", plus "zzzz",
    which no word reaches; the answer is 0 after BFS explores the whole block."""
    # A connected block with first letter 'a', plus an unreachable final word.
    words = ["a" + "".join(p) for p in product("abcdefghijklmnopqrstuvwxyz", repeat=3)][:4999]
    words.append("zzzz")
    assert len(words) == 5000
    check(lambda: Solution().ladderLength("aaaa", "zzzz", words), 0,
          inputs={"beginWord": "aaaa", "endWord": "zzzz", "wordList": words})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
