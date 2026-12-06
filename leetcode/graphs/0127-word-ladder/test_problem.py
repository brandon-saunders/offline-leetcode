from collections import deque
from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("begin,end,words,expected", [
    param("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 5, id="example-1"),
    param("hit", "cog", ["hot", "dot", "dog", "lot", "log"], 0, id="example-2"),
    param("a", "c", ["a", "b", "c"], 2, id="one-letter-words",
          marks=hint("With one-letter words, a changes straight to c, so the ladder is 2 words.")),
    param("a", "z", ["z"], 2, id="begin-not-in-list",
          marks=hint("beginWord does not have to be in wordList; one change reaches z, so the answer is 2.")),
    param("aaa", "bbb", ["bbb"], 0, id="end-present-but-unreachable",
          marks=hint("bbb is in the list but differs from aaa in 3 letters with no words between, so 0.")),
    param("hit", "hot", ["hot", "hit"], 2, id="begin-also-in-list",
          marks=hint("beginWord is also in wordList; mark it visited at the start so it is not counted twice.")),
    param("aaa", "bbb", ["aab", "abb", "bbb", "aba", "baa", "bba"], 4, id="many-shortest-paths",
          marks=hint("Several 4-word ladders exist; BFS by level returns 4, a DFS that stops at the first path may not.")),
    param("aaaaaaaaaa", "bbbbbbbbbb", ["b" * i + "a" * (10 - i) for i in range(1, 11)], 11, id="ten-step-chain",
          marks=hint("Ten one-letter changes in a row. The answer counts words, not steps, so it is 11.")),
])
def test_examples_and_boundaries(begin, end, words, expected):
    """Examples and edge cases: the two LeetCode examples plus one-letter words, beginWord missing from or
    present in wordList, an unreachable endWord, and a 10-letter chain.

    - The answer counts words in the ladder, including beginWord. Start BFS at length 1, not 0.
    - Return 0 when endWord is not in wordList, and also when BFS empties without reaching it.
    - Remove a word from the set (or mark it visited) when it is enqueued, not when it is dequeued, or words are queued many times.
    """
    assert Solution().ladderLength(begin, end, words[:]) == expected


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
    the 27 words as the dictionary, compared against BFS over every word pair. The failure shows the case.

    - Copy the failing (begin, end, words) into the -d block and trace the BFS levels.
    - beginWord is often missing from words and endWord sometimes is too; only endWord must be in the list.
    - Try every position with every letter a-z, not only letters that appear in beginWord or endWord.
    """
    rng = Random(127)
    universe = ["".join(letters) for letters in product("abc", repeat=3)]
    solver = Solution()
    for _ in range(160):
        begin, end = rng.sample(universe, 2)
        words = rng.sample(universe, rng.randint(1, len(universe)))
        expected = pairwise_oracle(begin, end, words)
        assert solver.ladderLength(begin, end, words[:]) == expected, repr((begin, end, words))


def test_maximum_dictionary_size():
    """Performance: 5,000 four-letter words, 4,999 of them connected and starting with "a", plus "zzzz",
    which no word reaches; the answer is 0 after BFS explores the whole block.

    - Comparing every pair of words to find neighbors is O(N^2 * L), 25 million pairs here. Generate the 26 * L one-letter variants of each word and check them in a set.
    - Checking membership in the wordList list instead of a set makes each lookup O(N).
    - Without a visited set, BFS revisits words through the dense block and does not finish.
    """
    # A connected block with first letter 'a', plus an unreachable final word.
    words = ["a" + "".join(p) for p in product("abcdefghijklmnopqrstuvwxyz", repeat=3)][:4999]
    words.append("zzzz")
    assert len(words) == 5000
    assert Solution().ladderLength("aaaa", "zzzz", words) == 0


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
