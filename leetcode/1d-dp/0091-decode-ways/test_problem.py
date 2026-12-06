from itertools import product

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(("s", "expected"), [
    param("12", 2, id="example-1"),
    param("226", 3, id="example-2"),
    param("06", 0, id="example-3"),
    param("11106", 2, id="zero-grouping"),
    param("0", 0, id="single-zero"),
    param("1", 1, id="single-one"),
    param("9", 1, id="single-nine"),
    param("10", 1, id="ten"),
    param("20", 1, id="twenty"),
    param("30", 0, id="thirty"),
    param("100", 0, id="double-zero"),
    param("101", 1, id="zero-in-middle"),
    param("2101", 1, id="zero-forces-pair"),
    param("27", 1, id="just-above-26"),
    param("26", 2, id="exactly-26"),
    param("301", 0, id="thirty-in-middle"),
    param("1001", 0, id="zero-zero-middle"),
    param("1" * 45, 1836311903, id="ones-45"),
    param("10" * 50, 1, id="alternating-10"),
    param("9" * 100, 1, id="all-nines"),
    param("1" * 98 + "00", 0, id="trailing-double-zero"),
])
def test_examples_and_boundaries(s, expected):
    """Examples and edge cases: the three LeetCode examples plus zeros in every position, 26 versus 27,
    and 100-character strings."""
    check(lambda: Solution().numDecodings(s), expected, inputs={"s": s})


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
    """Brute-force check: every string of length 1-5 over digits 0, 1, 2, 6, 7, compared against a
    recursive split that tries one digit and then two digits."""
    solver = Solution()
    for size in range(1, 6):
        for digits in product("01267", repeat=size):
            s = "".join(digits)
            check(lambda: solver.numDecodings(s), count_splits(s), inputs={"s": s})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
