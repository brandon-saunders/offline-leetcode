from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("text1", "text2", "expected"), [
    ("abcde", "ace", 3),
    ("abc", "abc", 3),
    ("abc", "def", 0),
    ("a", "a", 1),
    ("a", "b", 0),
    ("abc", "cba", 1),
    ("aaaa", "aa", 2),
    ("abcbdab", "bdcaba", 4),
    ("a" * 1000, "a" * 1000, 1000),
    ("a" * 1000, "b" * 1000, 0),
    ("a" * 1000, "a", 1),
    ("a", "a" * 1000, 1),
])
def test_examples_and_boundaries(text1, text2, expected):
    assert Solution().longestCommonSubsequence(text1, text2) == expected


def test_enumerate_subsequences():
    rng = Random(1143)
    for _ in range(130):
        first = "".join(rng.choices("abc", k=rng.randint(1, 8)))
        second = "".join(rng.choices("abc", k=rng.randint(1, 8)))
        expected = 0
        for mask in range(1 << len(first)):
            candidate = "".join(c for i, c in enumerate(first) if mask & (1 << i))
            remaining = iter(second)
            if all(any(c == other for other in remaining) for c in candidate):
                expected = max(expected, len(candidate))
        assert Solution().longestCommonSubsequence(first, second) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
