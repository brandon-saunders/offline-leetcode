import re
from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(
    ("s", "p", "expected"),
    [
        ("aa", "a", False),
        ("aa", "a*", True),
        ("ab", ".*", True),
        ("a", ".", True),
        ("ab", ".", False),
        ("a", "b*", False),
        ("a", "ab*c*d*", True),
        ("a", "ab*c", False),
        ("aab", "c*a*b", True),
        ("ab", ".*b", True),
        ("ab", ".*c", False),
        ("bbbba", ".*a*a", True),
        ("aaa", "ab*a*c*a", True),
        ("aaa", "aaaa", False),
        ("mississippi", "mis*is*p*.", False),
        ("mississippi", "mis*is*ip*.", True),
        ("a" * 20, "." * 20, True),
        ("a" * 20, "." * 19, False),
        ("a" * 18 + "bc", "a*" * 9 + "bc", True),
        ("a" * 18 + "bd", "a*" * 9 + "bc", False),
    ],
)
def test_examples_and_boundaries(s, p, expected):
    assert Solution().isMatch(s, p) is expected


STRINGS = ["".join(chars) for size in range(1, 4) for chars in product("ab", repeat=size)]
ELEMENTS = ("a", "b", ".", "a*", "b*", ".*")
PATTERNS = ["".join(parts) for size in (1, 2) for parts in product(ELEMENTS, repeat=size)]


@pytest.mark.parametrize("s", STRINGS)
@pytest.mark.parametrize("p", PATTERNS)
def test_short_patterns_against_fullmatch(s, p):
    expected = re.fullmatch(p, s) is not None
    assert Solution().isMatch(s, p) is expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
