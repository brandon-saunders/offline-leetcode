from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_answer(s, expected):
    def valid(answer):
        assert isinstance(answer, str), "the answer must be a str"
        assert answer in s, "the answer is not a substring of s"
        assert answer == answer[::-1], "the answer is not a palindrome"
        assert len(answer) == len(expected), f"the answer has length {len(answer)}, not {len(expected)}"
        return True

    check(lambda: Solution().longestPalindrome(s), expected, inputs={"s": s}, valid=valid,
          note="any palindromic substring of this length")


@pytest.mark.parametrize(("s", "expected"), [
    param("babad", "bab", id="example-1"),
    param("cbbd", "bb", id="example-2"),
    param("a", "a", id="single-char"),
    param("ac", "a", id="two-distinct"),
    param("aaaa", "aaaa", id="all-same-even"),
    param("abba", "abba", id="even-center"),
    param("racecar", "racecar", id="odd-whole-string"),
    param("abacdfgdcaba", "aba", id="reverse-is-not-palindrome"),
    param("aA", "a", id="case-sensitive"),
    param("a1b1a", "a1b1a", id="digits"),
    param("abcdef", "a", id="no-repeats"),
    param("a" * 1000, "a" * 1000, id="max-all-same"),
    param("a" * 499 + "b" + "a" * 500, "a" * 499 + "b" + "a" * 499, id="max-off-center"),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the two LeetCode examples plus single characters, even and odd centers,
    case sensitivity, and two 1,000-character strings. Any palindrome of the right length is accepted."""
    check_answer(s, expected)


def test_exhaustive_short_strings():
    """Brute-force check: every string of length 1-6 over 'abc', compared against the longest
    palindromic slice found by checking every s[i:j]."""
    for size in range(1, 7):
        for letters in product("abc", repeat=size):
            s = "".join(letters)
            expected = max(
                (s[i:j] for i in range(size) for j in range(i + 1, size + 1) if s[i:j] == s[i:j][::-1]),
                key=len,
            )
            check_answer(s, expected)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
