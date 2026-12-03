from itertools import product

import pytest

from problem import Solution


@pytest.mark.parametrize(("s", "expected"), [
    ("12", 2), ("226", 3), ("06", 0), ("11106", 2),
    ("0", 0), ("1", 1), ("9", 1), ("10", 1), ("20", 1),
    ("30", 0), ("100", 0), ("101", 1), ("2101", 1),
    ("27", 1), ("26", 2), ("301", 0), ("1001", 0),
    ("1" * 45, 1836311903), ("10" * 50, 1), ("9" * 100, 1),
    ("1" * 98 + "00", 0),
])
def test_examples_and_boundaries(s, expected):
    assert Solution().numDecodings(s) == expected


def count_splits(s):
    if not s:
        return 1
    if s[0] == "0":
        return 0
    total = count_splits(s[1:])
    if len(s) >= 2 and int(s[:2]) <= 26:
        total += count_splits(s[2:])
    return total


def test_short_strings_against_explicit_splitting():
    solver = Solution()
    for size in range(1, 6):
        for digits in product("01267", repeat=size):
            s = "".join(digits)
            assert solver.numDecodings(s) == count_splits(s), s


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
