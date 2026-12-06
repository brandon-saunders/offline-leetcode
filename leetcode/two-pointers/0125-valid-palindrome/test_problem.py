from random import Random
import string

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(("s", "expected"), [
    param("A man, a plan, a canal: Panama", True, id="example-1"),
    param("race a car", False, id="example-2"),
    param(" ", True, id="example-3"),
    param(".,:;!?", True, id="punctuation-only", marks=hint("No letters or digits remain, and an empty string is a palindrome.")),
    param("a", True, id="single-letter", marks=hint("One character is a palindrome.")),
    param("0P", False, id="digit-and-letter", marks=hint("Digits count: '0p' is not a palindrome. Filtering with isalpha() drops the 0 and wrongly returns True.")),
    param("1a2", False, id="digits-around-letter", marks=hint("'1a2' keeps its digits, and 1 != 2.")),
    param("1A-a1", True, id="case-folded-with-digits", marks=hint("'1A-a1' becomes '1aa1' after dropping '-' and lowercasing.")),
    param("ab_a", True, id="underscore-is-not-alphanumeric", marks=hint("'_' is not a letter or digit, so 'ab_a' becomes 'aba'. Regex \\w keeps '_' and fails here.")),
    param("ab", False, id="two-different-letters", marks=hint("'ab' is the smallest non-palindrome.")),
    param(" a. ", True, id="letter-between-junk", marks=hint("Spaces and '.' on both sides are skipped, leaving 'a'.")),
    param("12321", True, id="digits-only", marks=hint("A palindrome made only of digits.")),
    param("No 'x' in Nixon", True, id="apostrophes-and-case", marks=hint("Apostrophes and spaces are skipped and case is ignored: 'noxinnixon'.")),
])
def test_examples_and_character_rules(s, expected):
    """Examples and edge cases: the three LeetCode examples plus strings with only punctuation,
    digits mixed with letters, underscores, and mixed case. The result must be the bool True or False.

    - Keep only letters and digits (str.isalnum()), and compare in lowercase. isalpha() drops digits; regex \\w keeps underscores.
    - Skip non-alphanumeric characters on both sides before comparing, and stop when left >= right.
    - Return True or False, not a truthy value such as 1 or a string. The test uses "is".
    """
    assert Solution().isPalindrome(s) is expected


@pytest.mark.parametrize("seed", range(100))
def test_printable_ascii_oracle(seed):
    """Brute-force check: per seed, a random string of 1-150 printable ASCII characters compared
    against filtering to lowercase letters and digits and reversing, then a 40-character palindrome
    with swapped case and "! " between every character, which must be True. The Message line shows the
    string.

    - Every printable ASCII symbol appears here, including '_', '`', and '^'. Only letters and digits count.
    - The second string mirrors upper and lower case, so the comparison must lowercase both sides.
    - When skipping junk, check left < right inside the skip loops so the pointers do not run past each other or off the end.
    """
    rng = Random(seed)
    alphabet = ''.join(chr(i) for i in range(32, 127))
    s = ''.join(rng.choice(alphabet) for _ in range(rng.randint(1, 150)))
    retained = ''.join(c.lower() for c in s if c in string.ascii_letters + string.digits)
    assert Solution().isPalindrome(s) is (retained == retained[::-1]), repr(s)
    core = ''.join(rng.choice(string.ascii_letters + string.digits) for _ in range(20))
    decorated = '! '.join(core + core[::-1].swapcase())
    assert Solution().isPalindrome(decorated) is True, repr(decorated)


def test_maximum_length():
    """Performance: 200,000 '!' characters (True) and 199,999 'A' followed by 'b' (False).

    - A string of only '!' must not make the skip loop run off the end. Bound each inner while by left < right.
    - Slicing s[1:-1] each step or recursing per character is O(n^2) or too deep at this size. Move two indices instead.
    """
    assert Solution().isPalindrome('!' * 200_000) is True
    assert Solution().isPalindrome('A' * 199_999 + 'b') is False


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
