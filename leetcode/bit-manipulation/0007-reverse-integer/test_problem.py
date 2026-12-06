import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(
    ("x", "expected"),
    [
        param(123, 321, id="example-1"),
        param(-123, -321, id="example-2"),
        param(120, 21, id="example-3"),
        param(0, 0, id="zero"),
        param(1, 1, id="single-digit"),
        param(-10, -1, id="negative-trailing-zero"),
        param(1000000000, 1, id="many-trailing-zeros"),
        param(1534236469, 0, id="overflow-positive"),
        param(-1563847412, 0, id="overflow-negative"),
        param(1463847412, 2147483641, id="just-under-max"),
        param(-1463847412, -2147483641, id="just-above-min"),
        param(1563847412, 0, id="overflow-last-digit"),
        param(2147483647, 0, id="int-max"),
        param(-2147483648, 0, id="int-min"),
    ],
)
def test_examples_and_boundaries(x, expected):
    """Examples and edge cases: the three LeetCode examples plus zero, trailing zeros, and inputs whose
    reversal lands just inside or just outside the signed 32-bit range [-2^31, 2^31 - 1]."""
    check(lambda: Solution().reverse(x), expected, inputs={"x": x})


def test_deterministic_digits():
    """Brute-force check: every x from -250 to 250 plus 300 random 32-bit values, compared against
    reversing the digit string of abs(x) and zeroing anything out of range."""
    rng = random.Random(7)
    solve = Solution().reverse
    for x in list(range(-250, 251)) + [
        rng.randint(-(2**31), 2**31 - 1) for _ in range(300)
    ]:
        magnitude = int(str(abs(x))[::-1])
        expected = -magnitude if x < 0 else magnitude
        if not -(2**31) <= expected <= 2**31 - 1:
            expected = 0
        check(lambda: solve(x), expected, inputs={"x": x})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
