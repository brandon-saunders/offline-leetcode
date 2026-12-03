from itertools import product
from random import Random

from problem import WordDictionary


def test_example():
    dictionary = WordDictionary()
    for word in ["bad", "dad", "mad"]:
        assert dictionary.addWord(word) is None
    for pattern, expected in [("pad", False), ("bad", True), (".ad", True), ("b..", True)]:
        assert dictionary.search(pattern) is expected


def test_length_terminal_and_branching():
    dictionary = WordDictionary()
    assert dictionary.search(".") is False
    assert dictionary.search("a") is False
    for word in ["a", "ab", "abcd", "axyd", "z", "abcd"]:
        dictionary.addWord(word)
    expected = {"a": True, ".": True, "..": True, "a.": True, "ab.": False,
                "a..d": True, "a..z": False, "ab..": True, "ab": True,
                "abc": False, "abcde": False, "z.": False, "x": False}
    for pattern, answer in expected.items():
        assert dictionary.search(pattern) is answer
    assert WordDictionary().search("a") is False


def test_maximum_length_and_two_dots():
    dictionary = WordDictionary()
    word = "a" * 24 + "z"
    dictionary.addWord(word)
    assert dictionary.search(word) is True
    assert dictionary.search("." + "a" * 23 + ".") is True
    assert dictionary.search("." + "a" * 23 + "a") is False
    assert dictionary.search(word[:-1]) is False


def test_generated_patterns_against_direct_matching():
    rng = Random(211)
    dictionary = WordDictionary()
    stored = set()
    universe = ["".join(chars) for size in range(1, 6) for chars in product("ab", repeat=size)]
    for _ in range(80):
        word = rng.choice(universe)
        assert dictionary.addWord(word) is None
        stored.add(word)
        for _ in range(20):
            pattern = list(rng.choice(universe))
            for index in rng.sample(range(len(pattern)), rng.randrange(min(2, len(pattern)) + 1)):
                pattern[index] = "."
            pattern = "".join(pattern)
            expected = any(len(word) == len(pattern) and
                           all(p == "." or p == c for p, c in zip(pattern, word))
                           for word in stored)
            assert dictionary.search(pattern) == expected


def test_operation_limit():
    dictionary = WordDictionary()
    for _ in range(5_000):
        assert dictionary.addWord("z") is None
        assert dictionary.search(".") is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
