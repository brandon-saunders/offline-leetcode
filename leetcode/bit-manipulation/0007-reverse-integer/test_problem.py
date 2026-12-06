import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(
    ("x", "expected"),
    [
        param(123, 321, id="example-1"),
        param(-123, -321, id="example-2"),
        param(120, 21, id="example-3"),
        param(0, 0, id="zero", marks=hint("0 reversed is 0; a loop that runs while x != 0 must still return 0.")),
        param(1, 1, id="single-digit", marks=hint("One digit reverses to itself.")),
        param(-10, -1, id="negative-trailing-zero", marks=hint("The trailing 0 becomes a leading 0 and drops; the sign stays negative.")),
        param(1000000000, 1, id="many-trailing-zeros", marks=hint("All nine trailing zeros drop, leaving 1.")),
        param(1534236469, 0, id="overflow-positive", marks=hint("Reversed is 9646324351, above 2^31 - 1, so return 0.")),
        param(-1563847412, 0, id="overflow-negative", marks=hint("Reversed is -2147483651, below -2^31, so return 0.")),
        param(1463847412, 2147483641, id="just-under-max", marks=hint("Reversed is 2147483641, which fits under 2^31 - 1 = 2147483647; do not return 0.")),
        param(-1463847412, -2147483641, id="just-above-min", marks=hint("Reversed is -2147483641, which fits above -2^31; do not return 0.")),
        param(1563847412, 0, id="overflow-last-digit", marks=hint("Reversed is 2147483651, only 4 above 2^31 - 1 = 2147483647, so return 0.")),
        param(2147483647, 0, id="int-max", marks=hint("2^31 - 1 reversed is 7463847412, which overflows.")),
        param(-2147483648, 0, id="int-min", marks=hint("-2^31 reversed is -8463847412, which overflows. Negating -2^31 also overflows in 32-bit languages.")),
    ],
)
def test_examples_and_boundaries(x, expected):
    """Examples and edge cases: the three LeetCode examples plus zero, trailing zeros, and inputs whose
    reversal lands just inside or just outside the signed 32-bit range [-2^31, 2^31 - 1].

    - Return 0 when the reversed value is outside [-2147483648, 2147483647]. Python ints never overflow, so you must check the range yourself.
    - Python's % and // round toward negative infinity: -123 % 10 is 7, not -3. Work on abs(x) and restore the sign, or use math.fmod / int(x / 10).
    - The positive and negative limits differ by one (2147483647 versus -2147483648). Check each side against its own bound.
    """
    assert Solution().reverse(x) == expected


def test_deterministic_digits():
    """Brute-force check: every x from -250 to 250 plus 300 random 32-bit values, compared against
    reversing the digit string of abs(x) and zeroing anything out of range. The Message line shows x.

    - Negative inputs must keep their sign; check that you do not reverse the '-' along with the digits.
    - Most random 10-digit inputs overflow when reversed, so the range check runs often here.
    """
    rng = random.Random(7)
    solve = Solution().reverse
    for x in list(range(-250, 251)) + [
        rng.randint(-(2**31), 2**31 - 1) for _ in range(300)
    ]:
        magnitude = int(str(abs(x))[::-1])
        expected = -magnitude if x < 0 else magnitude
        if not -(2**31) <= expected <= 2**31 - 1:
            expected = 0
        assert solve(x) == expected, x


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
