import random

import pytest
from pytest import param

from problem import Solution

hint = pytest.mark.hint


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        param(11, 3, id="example-1"),
        param(128, 1, id="example-2"),
        param(2147483645, 30, id="example-3"),
        param(1, 1, id="one", marks=hint("Smallest input: only bit 0 is set.")),
        param(2147483647, 31, id="all-31-bits", marks=hint("2^31 - 1 has all 31 low bits set; a loop that stops at bit 30 returns 30.")),
        param(1073741824, 1, id="highest-single-bit", marks=hint("2^30 has one set bit at position 30.")),
        param(1431655765, 16, id="alternating-bits", marks=hint("0x55555555 is 0101...0101, which has 16 set bits.")),
    ],
)
def test_examples_and_boundaries(n, expected):
    """Examples and edge cases: the three LeetCode examples plus 1, all 31 low bits set, the highest single
    bit, and alternating bits.

    - n & (n - 1) clears the lowest set bit; count how many times until n is 0. Using n & (n + 1) or n | (n - 1) loops forever or counts zeros.
    - If you test one bit per step, cover all bits: loop while n > 0, or 32 times, and use n & 1 then n >>= 1.
    - bin(n).count("1") is a valid one-liner; make sure you count "1" and not len(bin(n)).
    """
    assert Solution().hammingWeight(n) == expected


def test_sparse_and_dense_patterns():
    """Brute-force check: every power of two up to 2^30, every all-ones mask 1..2^31 - 1, and 250 random
    values, compared against int.bit_count. The Message line shows n.

    - Powers of two must count 1; all-ones masks of width w must count w. An off-by-one in the loop bound shows up on the widest masks.
    - Do not shift n left or compare against a fixed mask that skips bit 0.
    """
    rng = random.Random(191)
    values = [1 << bit for bit in range(31)]
    values += [(1 << width) - 1 for width in range(1, 32)]
    values += [rng.randint(1, 2**31 - 1) for _ in range(250)]
    solve = Solution().hammingWeight
    for n in values:
        assert solve(n) == n.bit_count(), n


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
