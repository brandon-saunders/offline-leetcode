import random

import pytest

from problem import Solution


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (43261596, 964176192),
        (2147483644, 1073741822),
        (0, 0),
        (2, 1073741824),
        (2147483646, 2147483646),
        (1073741824, 2),
    ],
)
def test_examples_and_fixed_width(n, expected):
    assert Solution().reverseBits(n) == expected


def test_even_patterns():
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
