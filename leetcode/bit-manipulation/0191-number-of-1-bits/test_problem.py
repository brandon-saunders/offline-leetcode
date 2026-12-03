import random

import pytest

from problem import Solution


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (11, 3),
        (128, 1),
        (2147483645, 30),
        (1, 1),
        (2147483647, 31),
        (1073741824, 1),
        (1431655765, 16),
    ],
)
def test_examples_and_boundaries(n, expected):
    assert Solution().hammingWeight(n) == expected


def test_sparse_and_dense_patterns():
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
