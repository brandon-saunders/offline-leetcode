import re
from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(
    ("s", "p", "expected"),
    [
        param("aa", "a", False, id="example-1"),
        param("aa", "a*", True, id="example-2"),
        param("ab", ".*", True, id="example-3"),
        param("a", ".", True, id="dot-one-char"),
        param("ab", ".", False, id="dot-too-short"),
        param("a", "b*", False, id="star-zero-then-leftover"),
        param("a", "ab*c*d*", True, id="trailing-stars"),
        param("a", "ab*c", False, id="required-after-star"),
        param("aab", "c*a*b", True, id="leading-zero-star"),
        param("ab", ".*b", True, id="dot-star-backtrack"),
        param("ab", ".*c", False, id="dot-star-no-rescue"),
        param("bbbba", ".*a*a", True, id="star-before-literal"),
        param("aaa", "ab*a*c*a", True, id="mixed-stars"),
        param("aaa", "aaaa", False, id="pattern-longer"),
        param("mississippi", "mis*is*p*.", False, id="mississippi-no"),
        param("mississippi", "mis*is*ip*.", True, id="mississippi-yes"),
        param("a" * 20, "." * 20, True, id="max-dots"),
        param("a" * 20, "." * 19, False, id="dots-one-short"),
        param("a" * 18 + "bc", "a*" * 9 + "bc", True, id="many-stars-match"),
        param("a" * 18 + "bd", "a*" * 9 + "bc", False, id="many-stars-fail"),
    ],
)
def test_examples_and_boundaries(s, p, expected):
    """Examples and edge cases: the three LeetCode examples plus dots, stars that match zero characters,
    backtracking through '.*', and long star chains."""
    check(lambda: Solution().isMatch(s, p), expected, inputs={"s": s, "p": p})


STRINGS = ["".join(chars) for size in range(1, 4) for chars in product("ab", repeat=size)]
ELEMENTS = ("a", "b", ".", "a*", "b*", ".*")
PATTERNS = ["".join(parts) for size in (1, 2) for parts in product(ELEMENTS, repeat=size)]


@pytest.mark.parametrize("s", STRINGS)
@pytest.mark.parametrize("p", PATTERNS)
def test_short_patterns_against_fullmatch(s, p):
    """Brute-force check: every string of length 1-3 over 'ab' against every pattern of one or two tokens
    from a, b, ., a*, b*, .*, compared against Python's re.fullmatch."""
    expected = re.fullmatch(p, s) is not None
    check(lambda: Solution().isMatch(s, p), expected, inputs={"s": s, "p": p})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
