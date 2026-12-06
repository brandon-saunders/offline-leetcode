import random

import pytest
from pytest import param

from problem import Solution
from testinfo import check


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        param(11, 3, id="example-1"),
        param(128, 1, id="example-2"),
        param(2147483645, 30, id="example-3"),
        param(1, 1, id="one"),
        param(2147483647, 31, id="all-31-bits"),
        param(1073741824, 1, id="highest-single-bit"),
        param(1431655765, 16, id="alternating-bits"),
    ],
)
def test_examples_and_boundaries(n, expected):
    """Examples and edge cases: the three LeetCode examples plus 1, all 31 low bits set, the highest single
    bit, and alternating bits."""
    check(lambda: Solution().hammingWeight(n), expected, inputs={"n": n})


def test_sparse_and_dense_patterns():
    """Brute-force check: every power of two up to 2^30, every all-ones mask 1..2^31 - 1, and 250 random
    values, compared against int.bit_count."""
    rng = random.Random(191)
    values = [1 << bit for bit in range(31)]
    values += [(1 << width) - 1 for width in range(1, 32)]
    values += [rng.randint(1, 2**31 - 1) for _ in range(250)]
    solve = Solution().hammingWeight
    for n in values:
        check(lambda: solve(n), n.bit_count(), inputs={"n": n})


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
