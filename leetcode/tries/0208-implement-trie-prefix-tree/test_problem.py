from itertools import product

from problem import Trie


def test_example():
    """Examples: the LeetCode sequence. insert "apple", search "apple" (True) and "app" (False),
    startsWith "app" (True), then insert "app" and search "app" (True).

    - search must check the end-of-word flag on the last node. Without it, "app" is True before it is inserted.
    - startsWith must ignore that flag; it only needs every character edge to exist.
    - insert returns None, and search/startsWith must return real bools. Returning a node or a dict fails the `is True` check.
    """
    trie = Trie()
    assert trie.insert("apple") is None
    assert trie.search("apple") is True
    assert trie.search("app") is False
    assert trie.startsWith("app") is True
    assert trie.insert("app") is None
    assert trie.search("app") is True


def test_empty_duplicates_branches_and_independent_instances():
    """Edge cases: queries on an empty trie, a duplicate insert of "a", branches off a shared prefix
    ("abc", "abd"), misses that run past the end of a stored word ("abcd", "za"), and a second Trie
    that must stay empty.

    - Create the root's children dict in __init__. A class-level `children = {}` or a mutable default argument makes the second Trie see the first one's words.
    - A query longer than any stored word must return False when a character is missing, not raise KeyError.
    - Inserting a word twice must keep it searchable. Do not toggle the end flag.
    """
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
    """Edge case: one 2,000-character word ("a" * 1999 + "z"), queries for its 1,999-character prefix and
    for "a" * 2000, then inserting the prefix as its own word.

    - The prefix is a path in the trie but not a word until it is inserted. search must return False for it at first, startsWith True.
    - Inserting the prefix later only sets the end flag on an existing node. It must not reset that node's children and lose the longer word.
    - "a" * 2000 differs only in the last character. search must check that last edge, not stop one step early.
    """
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
    """Brute-force check: all 30 strings over {a, b} of length 1-4 are inserted longest-first. After each
    insert, search and startsWith run for all 30 strings and are compared against a set and str.startswith.

    - Short words go in after longer words that contain them, so insert must reuse existing nodes and only set the end flag.
    - startsWith on a complete stored word is True; a word is a prefix of itself.
    - The Message line shows the query that broke.
    """
    trie = Trie()
    words = ["".join(chars) for size in range(1, 5) for chars in product("ab", repeat=size)]
    stored = set()
    for word in reversed(words):
        assert trie.insert(word) is None
        stored.add(word)
        for query in words:
            assert trie.search(query) == (query in stored), repr(query)
            assert trie.startsWith(query) == any(item.startswith(query) for item in stored), repr(query)


def test_operation_limit():
    """Performance: 10,000 rounds of insert "limits", search "limits", and startsWith "limit".

    - Each operation should cost O(L) for the word length. Work that grows with the number of inserts, such as rescanning or copying every stored word, adds up over 10,000 rounds.
    - Inserting the same word again must not add new nodes or list entries each time.
    """
    trie = Trie()
    for _ in range(10_000):
        assert trie.insert("limits") is None
        assert trie.search("limits") is True
        assert trie.startsWith("limit") is True


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
