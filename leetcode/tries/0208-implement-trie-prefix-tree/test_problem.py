from itertools import product

from problem import Trie
from testinfo import run_ops


def test_example():
    """Examples: the LeetCode sequence. insert "apple", search "apple" (True) and "app" (False),
    startsWith "app" (True), then insert "app" and search "app" (True)."""
    run_ops(
        Trie,
        ["Trie", "insert", "search", "search", "startsWith", "insert", "search"],
        [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]],
        [None, None, True, False, True, None, True],
    )


def test_empty_duplicates_branches_and_independent_instances():
    """Edge cases: queries on an empty trie, a duplicate insert of "a", branches off a shared prefix
    ("abc", "abd"), misses that run past the end of a stored word ("abcd", "za"), and a second Trie
    that must stay empty."""

    class Pair:
        def __init__(self):
            self.trie, self.other = Trie(), Trie()

        def insert(self, word):
            return self.trie.insert(word)

        def search(self, word):
            return self.trie.search(word)

        def startsWith(self, prefix):
            return self.trie.startsWith(prefix)

        def searchOther(self, word):
            return self.other.search(word)

        def startsWithOther(self, prefix):
            return self.other.startsWith(prefix)

    ops = ["Pair", "search", "startsWith"]
    args = [[], ["a"], ["a"]]
    expected = [None, False, False]
    for word in ["a", "ab", "abc", "abd", "z", "a"]:
        ops.append("insert"), args.append([word]), expected.append(None)
    for word in ["a", "ab", "abc", "abd", "z"]:
        ops.append("search"), args.append([word]), expected.append(True)
    for word in ["ac", "abe", "abcd", "za"]:
        ops += ["search", "startsWith"]
        args += [[word], [word]]
        expected += [False, False]
    ops += ["searchOther", "startsWithOther"]
    args += [["a"], ["a"]]
    expected += [False, False]
    run_ops(Pair, ops, args, expected)


def test_maximum_word_length():
    """Edge case: one 2,000-character word ("a" * 1999 + "z"), queries for its 1,999-character prefix and
    for "a" * 2000, then inserting the prefix as its own word."""
    word = "a" * 1999 + "z"
    run_ops(
        Trie,
        ["Trie", "insert", "search", "search", "startsWith", "search", "insert", "search", "search"],
        [[], [word], [word], [word[:-1]], [word[:-1]], ["a" * 2000], [word[:-1]], [word], [word[:-1]]],
        [None, None, True, False, True, False, None, True, True],
    )


def test_incremental_small_domain_against_set():
    """Brute-force check: all 30 strings over {a, b} of length 1-4 are inserted longest-first. After each
    insert, search and startsWith run for all 30 strings and are compared against a set and str.startswith."""
    words = ["".join(chars) for size in range(1, 5) for chars in product("ab", repeat=size)]
    stored = set()
    ops, args, expected = ["Trie"], [[]], [None]
    for word in reversed(words):
        ops.append("insert"), args.append([word]), expected.append(None)
        stored.add(word)
        for query in words:
            ops += ["search", "startsWith"]
            args += [[query], [query]]
            expected += [query in stored, any(item.startswith(query) for item in stored)]
    run_ops(Trie, ops, args, expected)


def test_operation_limit():
    """Performance: 10,000 rounds of insert "limits", search "limits", and startsWith "limit"."""
    ops = ["Trie"] + ["insert", "search", "startsWith"] * 10_000
    args = [[]] + [["limits"], ["limits"], ["limit"]] * 10_000
    expected = [None] + [None, True, True] * 10_000
    run_ops(Trie, ops, args, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
