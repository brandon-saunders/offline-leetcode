from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(("s", "t", "expected"), [
    ("anagram", "nagaram", True), ("rat", "car", False),
    ("a", "a", True), ("a", "b", False), ("a", "aa", False),
    ("aab", "abb", False), ("ab", "ba", True), ("abc", "abd", False),
    ("zzzz", "zzzz", True),
])
def test_examples_and_multiplicities(s, t, expected):
    assert Solution().isAnagram(s, t) is expected


def test_exhaustive_small_strings():
    words = ["".join(chars) for n in range(1, 5) for chars in product("ab", repeat=n)]
    for s in words:
        for t in words:
            assert Solution().isAnagram(s, t) is (sorted(s) == sorted(t))


def test_maximum_length():
    assert Solution().isAnagram("a" * 25000 + "b" * 25000, "ba" * 25000) is True
    assert Solution().isAnagram("a" * 50000, "a" * 49999 + "b") is False


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
