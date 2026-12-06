import math
import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize("x,n,expected", [
    param(2.0, 10, 1024.0, id="example-1"),
    param(2.1, 3, 9.261, id="example-2"),
    param(2.0, -2, 0.25, id="example-3"),
    param(0.0, 1, 0.0, id="zero-base", marks=hint("0 to a positive power is 0.")),
    param(0.0, 2147483647, 0.0, id="zero-base-max-exponent", marks=hint("Largest positive n: a loop that multiplies n times is far too slow.")),
    param(3.5, 0, 1.0, id="zero-exponent", marks=hint("Any x to the power 0 is 1.0; the accumulator must start at 1.")),
    param(-2.0, 3, -8.0, id="negative-base-odd", marks=hint("A negative base to an odd power stays negative.")),
    param(-2.0, 4, 16.0, id="negative-base-even", marks=hint("A negative base to an even power is positive.")),
    param(-2.0, -3, -0.125, id="negative-base-negative-exponent", marks=hint("Invert the base and negate n; the sign still follows the parity of n.")),
    param(-1.0, -2147483648, 1.0, id="min-exponent-minus-one", marks=hint("n = -2**31 is even, so (-1)**n is 1. Negating n must not overflow or change parity.")),
    param(-1.0, 2147483647, -1.0, id="max-exponent-minus-one", marks=hint("n = 2**31 - 1 is odd, so (-1)**n is -1.")),
    param(1.0, -2147483648, 1.0, id="min-exponent-one", marks=hint("1 to any power is 1, even with the most negative n.")),
    param(2.0, -2147483648, 0.0, id="min-exponent-underflow", marks=hint("2**(-2**31) underflows to 0.0; this needs O(log n) steps, not a recursion of depth n.")),
    param(0.5, 1000, 0.5**1000, id="tiny-result", marks=hint("0.5**1000 is about 1e-301, still a normal float; it must not round to 0.")),
    param(1.000000001, 2147483647, 1.000000001**2147483647, id="precision-max-exponent", marks=hint("Base near 1 with the largest n: squaring must keep relative error under 1e-7.")),
])
def test_powers(x, n, expected):
    """Examples and edge cases: the three LeetCode examples plus zero and negative bases, n = 0, and
    the 32-bit extremes n = -2**31 and n = 2**31 - 1. Results are compared with rel_tol=1e-7.

    - Multiplying x by itself |n| times is O(n) and times out at n = 2**31 - 1. Use binary exponentiation: square the base and halve n.
    - For n < 0, compute (1 / x) ** -n. Forgetting the inverse returns x**|n| instead of its reciprocal.
    - Recursing on n - 1 hits the recursion limit; recurse on n // 2 or use a loop.
    """
    actual = Solution().myPow(x, n)
    assert math.isclose(actual, expected, rel_tol=1e-7, abs_tol=0.0)


def test_small_signed_exponents():
    """Brute-force check: x in (-1.25, -0.75, 0.5, 1.0, 1.125) and every n from -20 to 20,
    compared against Python's x**n with rel_tol=1e-10.

    - Odd n must multiply the answer by the current base once; check the `n % 2` branch inside the loop.
    - Python's -3 // 2 is -2, so halving a negative n directly never reaches 0. Make n positive first.
    - A sign error shows up only for negative bases with odd n.
    """
    solver = Solution()
    for x in (-1.25, -0.75, 0.5, 1.0, 1.125):
        for n in range(-20, 21):
            assert math.isclose(solver.myPow(x, n), x**n, rel_tol=1e-10, abs_tol=0.0), repr((x, n))


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
