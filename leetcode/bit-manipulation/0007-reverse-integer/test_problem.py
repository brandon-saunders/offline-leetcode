import random

import pytest

from problem import Solution


@pytest.mark.parametrize(
    ("x", "expected"),
    [
        (123, 321),
        (-123, -321),
        (120, 21),
        (0, 0),
        (1, 1),
        (-10, -1),
        (1000000000, 1),
        (1534236469, 0),
        (-1563847412, 0),
        (1463847412, 2147483641),
        (-1463847412, -2147483641),
        (1563847412, 0),
        (2147483647, 0),
        (-2147483648, 0),
    ],
)
def test_examples_and_boundaries(x, expected):
    assert Solution().reverse(x) == expected


def test_deterministic_digits():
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
