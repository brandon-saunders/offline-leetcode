import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        param(43261596, 964176192, id="example-1"),
        param(2147483644, 1073741822, id="example-2"),
        param(0, 0, id="zero", marks=hint("All 32 bits are 0, so the reversal is 0.")),
        param(2, 1073741824, id="bit-1-to-bit-30", marks=hint("Bit 1 moves to bit 30 (31 - 1), giving 2^30. Stopping when n reaches 0 instead of after 32 steps gives 1.")),
        param(2147483646, 2147483646, id="palindrome", marks=hint("Bits 1-30 set with bits 0 and 31 clear reads the same reversed.")),
        param(1073741824, 2, id="bit-30-to-bit-1", marks=hint("2^30 has one set bit at position 30, which moves to position 1.")),
    ],
)
def test_examples_and_fixed_width(n, expected):
    """Examples and edge cases: the two LeetCode examples plus 0, single set bits near either end, and a
    bit pattern that is its own reverse.

    - Loop exactly 32 times. Looping while n > 0 drops the leading zeros, so they never become trailing zeros in the result.
    - Each step: result = (result << 1) | (n & 1), then n >>= 1. Shifting result after the OR, or before reading the bit, moves everything one place.
    - Bit i moves to bit 31 - i, not 32 - i.
    """
    assert Solution().reverseBits(n) == expected


def test_even_patterns():
    """Brute-force check: every single bit 2^1..2^30 plus 250 random even values below 2^31, compared
    against reversing the 32-character binary string. The Message line shows n.

    - Use a 32-bit width. format(n, 'b')[::-1] without zero padding to 32 places gives the wrong value.
    - Low set bits become high bits in the result; check the result is not truncated or masked to 31 bits.
    """
    rng = random.Random(190)
    values = [1 << bit for bit in range(1, 31)]
    values += [rng.randrange(0, 2**30) << 1 for _ in range(250)]
    solve = Solution().reverseBits
    for n in values:
        expected = int(f"{n:032b}"[::-1], 2)
        assert solve(n) == expected, n


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
