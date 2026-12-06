from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


def check_answer(s, length):
    answer = Solution().longestPalindrome(s)
    assert isinstance(answer, str)
    assert answer in s
    assert answer == answer[::-1]
    assert len(answer) == length


@pytest.mark.parametrize(("s", "length"), [
    param("babad", 3, id="example-1"),
    param("cbbd", 2, id="example-2"),
    param("a", 1, id="single-char", marks=hint("One character is a palindrome of length 1 by itself.")),
    param("ac", 1, id="two-distinct", marks=hint("No two characters match, so the answer is any single character.")),
    param("aaaa", 4, id="all-same-even", marks=hint("The whole string is a palindrome with an even-length center.")),
    param("abba", 4, id="even-center", marks=hint("The only length-4 palindrome has its center between the two b's.")),
    param("racecar", 7, id="odd-whole-string", marks=hint("The whole string is an odd-length palindrome centered on 'e'.")),
    param("abacdfgdcaba", 3, id="reverse-is-not-palindrome",
          marks=hint("'abacd' reversed appears in s, but the longest real palindrome is 'aba', length 3.")),
    param("aA", 1, id="case-sensitive", marks=hint("'a' and 'A' are different characters.")),
    param("a1b1a", 5, id="digits", marks=hint("Digits count as characters; the whole string is a palindrome.")),
    param("abcdef", 1, id="no-repeats", marks=hint("No repeated characters, so the best is length 1.")),
    param("a" * 1000, 1000, id="max-all-same", marks=hint("1,000 equal characters: the whole string, at max length.")),
    param("a" * 499 + "b" + "a" * 500, 999, id="max-off-center",
          marks=hint("The longest palindrome is 499 a's, b, 499 a's; the last 'a' is left out.")),
])
def test_examples_and_boundaries(s, length):
    """Examples and edge cases: the two LeetCode examples plus single characters, even and odd centers,
    case sensitivity, and two 1,000-character strings. Any palindrome of the right length is accepted.

    - Check both center types: odd (i, i) and even (i, i + 1). Missing the even center fails 'cbbd' and 'abba'.
    - The returned slice must be s[start:start + length]. An off-by-one returns a non-palindrome or a string not in s.
    - Reversing s and taking the longest common substring is wrong without an index check ('abacdfgdcaba').
    - Return a str, not a length or a (start, end) pair. Checking every substring is O(n^3) and is slow at n = 1,000.
    """
    check_answer(s, length)


def test_exhaustive_short_strings():
    """Brute-force check: every string of length 1-6 over 'abc', compared against the longest
    palindromic slice found by checking every s[i:j].

    - The failure does not name the string. Rerun with -l (show locals) to see s and your answer.
    - Short even palindromes such as 'aa' or 'abba' inside a longer string need the (i, i + 1) center.
    - Expansion must stop at the string edges: left >= 0 and right < len(s). A palindrome at index 0 or the end is easy to miss.
    """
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
