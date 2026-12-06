import math
import pytest
from pytest import param

from problem import Solution
from testinfo import check


def check_pow(solver, x, n, expected, rel_tol):
    check(lambda: solver.myPow(x, n), expected, inputs={"x": x, "n": n},
          valid=lambda actual: math.isclose(actual, expected, rel_tol=rel_tol, abs_tol=0.0),
          note=f"within relative tolerance {rel_tol:g}")


@pytest.mark.parametrize("x,n,expected", [
    param(2.0, 10, 1024.0, id="example-1"),
    param(2.1, 3, 9.261, id="example-2"),
    param(2.0, -2, 0.25, id="example-3"),
    param(0.0, 1, 0.0, id="zero-base"),
    param(0.0, 2147483647, 0.0, id="zero-base-max-exponent"),
    param(3.5, 0, 1.0, id="zero-exponent"),
    param(-2.0, 3, -8.0, id="negative-base-odd"),
    param(-2.0, 4, 16.0, id="negative-base-even"),
    param(-2.0, -3, -0.125, id="negative-base-negative-exponent"),
    param(-1.0, -2147483648, 1.0, id="min-exponent-minus-one"),
    param(-1.0, 2147483647, -1.0, id="max-exponent-minus-one"),
    param(1.0, -2147483648, 1.0, id="min-exponent-one"),
    param(2.0, -2147483648, 0.0, id="min-exponent-underflow"),
    param(0.5, 1000, 0.5**1000, id="tiny-result"),
    param(1.000000001, 2147483647, 1.000000001**2147483647, id="precision-max-exponent"),
])
def test_powers(x, n, expected):
    """Examples and edge cases: the three LeetCode examples plus zero and negative bases, n = 0, and
    the 32-bit extremes n = -2**31 and n = 2**31 - 1. Results are compared with rel_tol=1e-7."""
    check_pow(Solution(), x, n, expected, 1e-7)


def test_small_signed_exponents():
    """Brute-force check: x in (-1.25, -0.75, 0.5, 1.0, 1.125) and every n from -20 to 20,
    compared against Python's x**n with rel_tol=1e-10."""
    solver = Solution()
    for x in (-1.25, -0.75, 0.5, 1.0, 1.125):
        for n in range(-20, 21):
            check_pow(solver, x, n, x**n, 1e-10)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
