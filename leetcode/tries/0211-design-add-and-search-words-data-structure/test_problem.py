from itertools import product
from random import Random

from problem import WordDictionary


def test_example():
    """Examples: the LeetCode sequence. Add "bad", "dad", "mad", then search "pad" (False), "bad" (True),
    ".ad" (True), and "b.." (True).

    - "." must match any one letter, so at a dot try every child of the current node.
    - addWord returns None, and search must return a real bool (checked with `is`).
    - A literal letter that has no child edge means no match. Return False there instead of raising KeyError.
    """
    dictionary = WordDictionary()
    for word in ["bad", "dad", "mad"]:
        assert dictionary.addWord(word) is None
    for pattern, expected in [("pad", False), ("bad", True), (".ad", True), ("b..", True)]:
        assert dictionary.search(pattern) is expected


def test_length_terminal_and_branching():
    """Edge cases: "." and "a" on an empty dictionary, then words a, ab, abcd, axyd, z (abcd added twice)
    with patterns that test word length, end-of-word flags, and wildcard branching.

    - At the end of the pattern return node.is_end, not True. "abc" is only a prefix of "abcd", so it is False.
    - "." matches exactly one letter, never zero. "ab." is False even though "ab" is stored, and "z." is False.
    - "a." and ".." are True through "ab", and "a..d" through "abcd" or "axyd". A dot must step down one level into a child, not stay on the current node.
    - A pattern longer than every stored word ("abcde") must return False when it runs out of children.
    """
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
    """Edge case: one 25-character word ("a" * 24 + "z") with patterns that put dots at the first and last
    positions, a pattern that differs only in the last letter, and the 24-character prefix.

    - A dot in the last position must still land on a node whose end flag is set.
    - The pattern ending in "a" differs only at the 25th letter. Check every character, including the last.
    - The 24-character prefix is a path in the trie but not a word, so search returns False.
    """
    dictionary = WordDictionary()
    word = "a" * 24 + "z"
    dictionary.addWord(word)
    assert dictionary.search(word) is True
    assert dictionary.search("." + "a" * 23 + ".") is True
    assert dictionary.search("." + "a" * 23 + "a") is False
    assert dictionary.search(word[:-1]) is False


def test_generated_patterns_against_direct_matching():
    """Brute-force check: 80 random words over {a, b} of length 1-5 (seed 211) added one at a time, each
    followed by 20 patterns with up to 2 dots, compared against direct matching on every stored word of
    the same length. The Message line shows the pattern that broke.

    - A match needs equal lengths. Returning True when the pattern ends early, or when the word continues past it, is the usual bug.
    - After a dot, recurse on each child with index + 1. Reusing the same index or the parent node shifts the match.
    - `for child in children: return dfs(child)` only checks the first child. Return True only when a branch succeeds, and keep trying the others when it fails.
    """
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
            assert dictionary.search(pattern) == expected, repr(pattern)


def test_operation_limit():
    """Performance: 5,000 rounds of addWord "z" and search ".", 10,000 calls in total (the maximum).

    - Each call should cost O(L), plus the dot branching. Copying or rebuilding stored words per call adds up over 10,000 calls.
    - Adding the same word again must reuse the existing node instead of adding a new one each time.
    """
    dictionary = WordDictionary()
    for _ in range(5_000):
        assert dictionary.addWord("z") is None
        assert dictionary.search(".") is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
