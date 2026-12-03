from itertools import product
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("s", "words", "expected"), [
    ("leetcode", ["leet", "code"], True),
    ("applepenapple", ["apple", "pen"], True),
    ("catsandog", ["cats", "dog", "sand", "and", "cat"], False),
    ("cars", ["car", "ca", "rs"], True),
    ("aaaaaaa", ["aaaa", "aaa"], True),
    ("a", ["a"], True), ("a", ["b"], False),
    ("ab", ["abc", "b"], False), ("abcd", ["ab", "bc", "cd"], True),
    ("a" * 300, ["a" * 20], True),
    ("a" * 299 + "b", ["a" * i for i in range(1, 21)], False),
])
def test_examples_and_boundaries(s, words, expected):
    assert Solution().wordBreak(s, words) is expected


def test_maximum_dictionary_size():
    words = ["".join(chars) for chars in product("abcd", repeat=5)][:999]
    words.append("z" * 20)
    assert Solution().wordBreak("z" * 300, words) is True
    assert Solution().wordBreak("z" * 299 + "y", words) is False


def explicit_splits(s, words):
    if not s:
        return True
    return any(s.startswith(word) and explicit_splits(s[len(word):], words) for word in words)


def test_seeded_small_cases():
    rng = Random(139)
    pool = ["".join(chars) for size in range(1, 4) for chars in product("ab", repeat=size)]
    for _ in range(180):
        words = rng.sample(pool, rng.randrange(1, 9))
        s = "".join(rng.choice("ab") for _ in range(rng.randrange(1, 10)))
        assert Solution().wordBreak(s, words) is explicit_splits(s, words), (s, words)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
