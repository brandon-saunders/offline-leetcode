from collections import deque
from itertools import product
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize("begin,end,words,expected", [
    ("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 5),
    ("hit", "cog", ["hot", "dot", "dog", "lot", "log"], 0),
    ("a", "c", ["a", "b", "c"], 2),
    ("a", "z", ["z"], 2),
    ("aaa", "bbb", ["bbb"], 0),
    ("hit", "hot", ["hot", "hit"], 2),
    ("aaa", "bbb", ["aab", "abb", "bbb", "aba", "baa", "bba"], 4),
    ("aaaaaaaaaa", "bbbbbbbbbb", ["b" * i + "a" * (10 - i) for i in range(1, 11)], 11),
])
def test_examples_and_boundaries(begin, end, words, expected):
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
    rng = Random(127)
    universe = ["".join(letters) for letters in product("abc", repeat=3)]
    solver = Solution()
    for _ in range(160):
        begin, end = rng.sample(universe, 2)
        words = rng.sample(universe, rng.randint(1, len(universe)))
        expected = pairwise_oracle(begin, end, words)
        assert solver.ladderLength(begin, end, words[:]) == expected


def test_maximum_dictionary_size():
    # A connected block with first letter 'a', plus an unreachable final word.
    words = ["a" + "".join(p) for p in product("abcdefghijklmnopqrstuvwxyz", repeat=3)][:4999]
    words.append("zzzz")
    assert len(words) == 5000
    assert Solution().ladderLength("aaaa", "zzzz", words) == 0


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
