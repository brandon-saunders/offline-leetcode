import random

import pytest

from problem import Solution


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (1, 2, 3),
        (2, 3, 5),
        (0, 0, 0),
        (-1, 1, 0),
        (-1, -1, -2),
        (-1000, -1000, -2000),
        (1000, 1000, 2000),
        (-1000, 1000, 0),
        (511, 1, 512),
        (1000, -1, 999),
        (-999, 1, -998),
    ],
)
def test_examples_and_carries(a, b, expected):
    assert Solution().getSum(a, b) == expected


def test_small_and_seeded_sums():
    rng = random.Random(371)
    cases = [(a, b) for a in range(-25, 26) for b in range(-25, 26)]
    cases += [(rng.randint(-1000, 1000), rng.randint(-1000, 1000)) for _ in range(500)]
    solve = Solution().getSum
    for a, b in cases:
        assert solve(a, b) == a + b, (a, b)


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
