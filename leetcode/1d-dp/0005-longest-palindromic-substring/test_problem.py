from itertools import product

import pytest

from problem import Solution


def check_answer(s, length):
    answer = Solution().longestPalindrome(s)
    assert isinstance(answer, str)
    assert answer in s
    assert answer == answer[::-1]
    assert len(answer) == length


@pytest.mark.parametrize(("s", "length"), [
    ("babad", 3), ("cbbd", 2), ("a", 1), ("ac", 1),
    ("aaaa", 4), ("abba", 4), ("racecar", 7), ("abacdfgdcaba", 3),
    ("aA", 1), ("a1b1a", 5), ("abcdef", 1),
    ("a" * 1000, 1000), ("a" * 499 + "b" + "a" * 500, 999),
])
def test_examples_and_boundaries(s, length):
    check_answer(s, length)


def test_exhaustive_short_strings():
    for size in range(1, 7):
        for letters in product("abc", repeat=size):
            s = "".join(letters)
            expected = max(
                j - i
                for i in range(size)
                for j in range(i + 1, size + 1)
                if s[i:j] == s[i:j][::-1]
            )
            check_answer(s, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
