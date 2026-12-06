import re
from itertools import product

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(
    ("s", "p", "expected"),
    [
        param("aa", "a", False, id="example-1"),
        param("aa", "a*", True, id="example-2"),
        param("ab", ".*", True, id="example-3"),
        param("a", ".", True, id="dot-one-char", marks=hint("'.' matches any single character.")),
        param("ab", ".", False, id="dot-too-short", marks=hint("'.' matches exactly one character, and the match must cover all of s.")),
        param("a", "b*", False, id="star-zero-then-leftover", marks=hint("'b*' can match zero b's, but then 'a' is left unmatched.")),
        param("a", "ab*c*d*", True, id="trailing-stars", marks=hint("After 'a', each x* matches zero characters, so the pattern still matches.")),
        param("a", "ab*c", False, id="required-after-star", marks=hint("'c' is required and s has nothing left for it.")),
        param("aab", "c*a*b", True, id="leading-zero-star", marks=hint("'c*' matches zero c's, 'a*' matches 'aa', then 'b'.")),
        param("ab", ".*b", True, id="dot-star-backtrack", marks=hint("'.*' must give back the 'b' so the final 'b' can match.")),
        param("ab", ".*c", False, id="dot-star-no-rescue", marks=hint("'.*' cannot make up for a 'c' that is not in s.")),
        param("bbbba", ".*a*a", True, id="star-before-literal", marks=hint("'.*' takes 'bbbb', 'a*' takes nothing, and 'a' takes the last a.")),
        param("aaa", "ab*a*c*a", True, id="mixed-stars", marks=hint("a, zero b's, 'a', zero c's, a.")),
        param("aaa", "aaaa", False, id="pattern-longer", marks=hint("The pattern needs four a's and s has three.")),
        param("mississippi", "mis*is*p*.", False, id="mississippi-no", marks=hint("No split works: the pattern ends in p's plus one character, but s ends with 'ippi'.")),
        param("mississippi", "mis*is*ip*.", True, id="mississippi-yes", marks=hint("mi, ss, i, s, i, pp, i.")),
        param("a" * 20, "." * 20, True, id="max-dots", marks=hint("20 dots match 20 characters exactly.")),
        param("a" * 20, "." * 19, False, id="dots-one-short", marks=hint("19 dots leave one character unmatched; the match must be full.")),
        param("a" * 18 + "bc", "a*" * 9 + "bc", True, id="many-stars-match",
              marks=hint("Nine 'a*' tokens share 18 a's. Backtracking without memo tries a huge number of splits.")),
        param("a" * 18 + "bd", "a*" * 9 + "bc", False, id="many-stars-fail",
              marks=hint("The final 'd' fails every split of the a's. Without memo this is exponential.")),
    ],
)
def test_examples_and_boundaries(s, p, expected):
    """Examples and edge cases: the three LeetCode examples plus dots, stars that match zero characters,
    backtracking through '.*', and long star chains.

    - '*' applies to the character before it. Look ahead at p[j + 1] == '*' before matching p[j] alone.
    - x* can match zero: try match(i, j + 2) first, then match(i + 1, j) when s[i] matches x.
    - The whole string must match. When the pattern runs out, return i == len(s).
    - Memoize on (i, j). Plain recursion is exponential on 'a*' * 9 + 'bc'. Return a bool; the test uses `is`.
    """
    assert Solution().isMatch(s, p) is expected


STRINGS = ["".join(chars) for size in range(1, 4) for chars in product("ab", repeat=size)]
ELEMENTS = ("a", "b", ".", "a*", "b*", ".*")
PATTERNS = ["".join(parts) for size in (1, 2) for parts in product(ELEMENTS, repeat=size)]


@pytest.mark.parametrize("s", STRINGS)
@pytest.mark.parametrize("p", PATTERNS)
def test_short_patterns_against_fullmatch(s, p):
    """Brute-force check: every string of length 1-3 over 'ab' against every pattern of one or two tokens
    from a, b, ., a*, b*, .*, compared against Python's re.fullmatch.

    - A pattern like 'a*b*' must match strings with zero of either letter. Check the zero-match branch for x*.
    - When s is used up, the rest of p matches only if it is all x* pairs.
    - '.*' matches any run, including an empty one.
    """
    expected = re.fullmatch(p, s) is not None
    assert Solution().isMatch(s, p) is expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
