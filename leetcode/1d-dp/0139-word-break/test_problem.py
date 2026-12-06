from itertools import product
from random import Random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("s", "words", "expected"), [
    param("leetcode", ["leet", "code"], True, id="example-1"),
    param("applepenapple", ["apple", "pen"], True, id="example-2"),
    param("catsandog", ["cats", "dog", "sand", "and", "cat"], False, id="example-3"),
    param("cars", ["car", "ca", "rs"], True, id="greedy-trap"),
    param("aaaaaaa", ["aaaa", "aaa"], True, id="overlapping-words"),
    param("a", ["a"], True, id="single-char-match"),
    param("a", ["b"], False, id="single-char-miss"),
    param("ab", ["abc", "b"], False, id="word-longer-than-s"),
    param("abcd", ["ab", "bc", "cd"], True, id="skip-middle-word"),
    param("a" * 300, ["a" * 20], True, id="max-length-one-word"),
    param("a" * 299 + "b", ["a" * i for i in range(1, 21)], False, id="max-length-fail"),
])
def test_examples_and_boundaries(s, words, expected):
    """Examples and edge cases: the three LeetCode examples plus greedy traps, words longer than s,
    and 300-character strings."""
    check(lambda: Solution().wordBreak(s, words), expected, inputs={"s": s, "wordDict": words})


def test_maximum_dictionary_size():
    """Performance: 1,000 dictionary words (999 of length 5 plus 'z' * 20) against a 300-character
    string, once segmentable and once not."""
    words = ["".join(chars) for chars in product("abcd", repeat=5)][:999]
    words.append("z" * 20)
    for s, expected in [("z" * 300, True), ("z" * 299 + "y", False)]:
        check(lambda: Solution().wordBreak(s, words), expected, inputs={"s": s, "wordDict": words})


def explicit_splits(s, words):
    if not s:
        return True
    return any(s.startswith(word) and explicit_splits(s[len(word):], words) for word in words)


def test_seeded_small_cases():
    """Brute-force check: 180 seeded random cases with strings of length 1-9 over 'ab' and up to 8
    words of length 1-3, compared against a recursive split."""
    rng = Random(139)
    pool = ["".join(chars) for size in range(1, 4) for chars in product("ab", repeat=size)]
    for _ in range(180):
        words = rng.sample(pool, rng.randrange(1, 9))
        s = "".join(rng.choice("ab") for _ in range(rng.randrange(1, 10)))
        expected = explicit_splits(s, words)
        check(lambda: Solution().wordBreak(s, words), expected, inputs={"s": s, "wordDict": words})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
