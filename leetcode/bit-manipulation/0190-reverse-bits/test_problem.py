import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        param(43261596, 964176192, id="example-1"),
        param(2147483644, 1073741822, id="example-2"),
        param(0, 0, id="zero"),
        param(2, 1073741824, id="bit-1-to-bit-30"),
        param(2147483646, 2147483646, id="palindrome"),
        param(1073741824, 2, id="bit-30-to-bit-1"),
    ],
)
def test_examples_and_fixed_width(n, expected):
    """Examples and edge cases: the two LeetCode examples plus 0, single set bits near either end, and a
    bit pattern that is its own reverse."""
    check(lambda: Solution().reverseBits(n), expected, inputs={"n": n})


def test_even_patterns():
    """Brute-force check: every single bit 2^1..2^30 plus 250 random even values below 2^31, compared
    against reversing the 32-character binary string."""
    rng = random.Random(190)
    values = [1 << bit for bit in range(1, 31)]
    values += [rng.randrange(0, 2**30) << 1 for _ in range(250)]
    solve = Solution().reverseBits
    for n in values:
        expected = int(f"{n:032b}"[::-1], 2)
        check(lambda: solve(n), expected, inputs={"n": n})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
