from itertools import product
from random import Random

import pytest

from problem import Solution


@pytest.mark.parametrize(("nums", "target", "expected"), [
    ([1, 1, 1, 1, 1], 3, 5),
    ([1], 1, 1),
    ([1], -1, 1),
    ([1], 0, 0),
    ([0], 0, 2),
    ([0, 0, 1], 1, 4),
    ([0, 1, 1], 0, 4),
    ([1, 2], -3, 1),
    ([1, 2], -4, 0),
    ([1, 2], 4, 0),
    ([1000], -1000, 1),
    ([1000], 1000, 1),
    ([0] * 20, 0, 2**20),
    ([0] * 20, -1, 0),
    ([1] * 20, 0, 184756),
])
def test_examples_and_boundaries(nums, target, expected):
    assert Solution().findTargetSumWays(nums, target) == expected


def test_sign_assignments_directly():
    rng = Random(494)
    for _ in range(130):
        nums = [rng.randrange(5) for _ in range(rng.randint(1, 8))]
        target = rng.randint(-20, 20)
        expected = sum(
            sum(sign * value for sign, value in zip(signs, nums)) == target
            for signs in product((-1, 1), repeat=len(nums))
        )
        assert Solution().findTargetSumWays(nums, target) == expected


if __name__ == "__main__":
    import sys
    import pytest

    sys.exit(pytest.main([__file__, "-q", "-x"]))
