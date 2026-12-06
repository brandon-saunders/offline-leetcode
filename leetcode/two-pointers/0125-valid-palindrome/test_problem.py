from random import Random
import string

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("s", "expected"), [
    param("A man, a plan, a canal: Panama", True, id="example-1"),
    param("race a car", False, id="example-2"),
    param(" ", True, id="example-3"),
    param(".,:;!?", True, id="punctuation-only"),
    param("a", True, id="single-letter"),
    param("0P", False, id="digit-and-letter"),
    param("1a2", False, id="digits-around-letter"),
    param("1A-a1", True, id="case-folded-with-digits"),
    param("ab_a", True, id="underscore-is-not-alphanumeric"),
    param("ab", False, id="two-different-letters"),
    param(" a. ", True, id="letter-between-junk"),
    param("12321", True, id="digits-only"),
    param("No 'x' in Nixon", True, id="apostrophes-and-case"),
])
def test_examples_and_character_rules(s, expected):
    """Examples and edge cases: the three LeetCode examples plus strings with only punctuation,
    digits mixed with letters, underscores, and mixed case. The result must be the bool True or False."""
    check_palindrome(s, expected)


def check_palindrome(s, expected):
    check(lambda: Solution().isPalindrome(s), expected, inputs={"s": s})


@pytest.mark.parametrize("seed", range(100))
def test_printable_ascii_oracle(seed):
    """Brute-force check: per seed, a random string of 1-150 printable ASCII characters compared
    against filtering to lowercase letters and digits and reversing, then a 40-character palindrome
    with swapped case and "! " between every character, which must be True."""
    rng = Random(seed)
    alphabet = ''.join(chr(i) for i in range(32, 127))
    s = ''.join(rng.choice(alphabet) for _ in range(rng.randint(1, 150)))
    retained = ''.join(c.lower() for c in s if c in string.ascii_letters + string.digits)
    check_palindrome(s, retained == retained[::-1])
    core = ''.join(rng.choice(string.ascii_letters + string.digits) for _ in range(20))
    decorated = '! '.join(core + core[::-1].swapcase())
    check_palindrome(decorated, True)


def test_maximum_length():
    """Performance: 200,000 '!' characters (True) and 199,999 'A' followed by 'b' (False)."""
    check_palindrome('!' * 200_000, True)
    check_palindrome('A' * 199_999 + 'b', False)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
