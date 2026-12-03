from itertools import product

from problem import Trie


def test_example():
    trie = Trie()
    assert trie.insert("apple") is None
    assert trie.search("apple") is True
    assert trie.search("app") is False
    assert trie.startsWith("app") is True
    assert trie.insert("app") is None
    assert trie.search("app") is True


def test_empty_duplicates_branches_and_independent_instances():
    trie = Trie()
    other = Trie()
    assert trie.search("a") is False
    assert trie.startsWith("a") is False
    for word in ["a", "ab", "abc", "abd", "z", "a"]:
        assert trie.insert(word) is None
    for word in ["a", "ab", "abc", "abd", "z"]:
        assert trie.search(word) is True
    for word in ["ac", "abe", "abcd", "za"]:
        assert trie.search(word) is False
        assert trie.startsWith(word) is False
    assert other.search("a") is False
    assert other.startsWith("a") is False


def test_maximum_word_length():
    trie = Trie()
    word = "a" * 1999 + "z"
    trie.insert(word)
    assert trie.search(word) is True
    assert trie.search(word[:-1]) is False
    assert trie.startsWith(word[:-1]) is True
    assert trie.search("a" * 2000) is False
    trie.insert(word[:-1])
    assert trie.search(word) is True
    assert trie.search(word[:-1]) is True


def test_incremental_small_domain_against_set():
    trie = Trie()
    words = ["".join(chars) for size in range(1, 5) for chars in product("ab", repeat=size)]
    stored = set()
    for word in reversed(words):
        assert trie.insert(word) is None
        stored.add(word)
        for query in words:
            assert trie.search(query) == (query in stored)
            assert trie.startsWith(query) == any(item.startswith(query) for item in stored)


def test_operation_limit():
    trie = Trie()
    for _ in range(10_000):
        assert trie.insert("limits") is None
        assert trie.search("limits") is True
        assert trie.startsWith("limit") is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
